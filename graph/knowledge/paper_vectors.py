"""Full-abstract static embeddings. Searches share the read-only matrix across processes."""

from contextlib import closing
from functools import lru_cache
import os
from pathlib import Path
import tempfile

from knowledge.sources import PAPER_HASHES, PAPER_MODEL
from knowledge.store import CACHE, digest, manifest, open_readonly, snapshot


def path_for(info):
    # A rebuild can coexist with readers of the previous immutable snapshot.
    return CACHE / f"papers-{PAPER_MODEL[:12]}-mean-v1-{info['digest']}.npy"


@lru_cache(maxsize=1)
def encoder():
    from tokenizers import Tokenizer
    from safetensors.numpy import load_file

    home = CACHE / "paper-model"
    for name, sha in PAPER_HASHES.items():
        if not (home / name).is_file() or digest(home / name) != sha:
            raise ValueError(
                "Missing or incorrect paper model. Run ontology.py fetch paper-model"
            )
    tok = Tokenizer.from_file(str(home / "tokenizer.json"))
    tok.no_truncation()
    tok.no_padding()
    weights = load_file(home / "model.safetensors")["embeddings"]
    if weights.shape != (tok.get_vocab_size(), 256):
        raise ValueError("Unexpected paper model dimensions")
    return tok, weights


def encode(texts):
    import numpy as np

    tok, weights = encoder()
    unk = tok.token_to_id("[UNK]")
    values = np.zeros((len(texts), weights.shape[1]), dtype=np.float32)
    for i, row in enumerate(tok.encode_batch(texts, add_special_tokens=False)):
        ids = [j for j in row.ids if j != unk]
        if ids:
            values[i] = weights[ids].mean(axis=0)
    return values / np.maximum(np.linalg.norm(values, axis=1, keepdims=True), 1e-9)


def build():
    import numpy as np

    os.environ.setdefault("RAYON_NUM_THREADS", "3")
    with closing(open_readonly(snapshot("papers"))) as db:
        info = manifest(db)
        count = info["nodes"].get("paper", 0)
        if not count:
            raise ValueError("No indexed papers")
        path = path_for(info)
        if path.is_file():
            print("Already built", path)
            return
        rows = db.execute(
            "SELECT n,title,body FROM nodes WHERE kind='paper' ORDER BY n"
        )
        dtype = [("row", "<i8"), ("vector", "<f4", (256,))]
        with tempfile.NamedTemporaryFile(dir=CACHE, delete=False) as tmp:
            temp = Path(tmp.name)
        try:
            data = np.lib.format.open_memmap(
                temp, mode="w+", dtype=dtype, shape=(count,)
            )
            offset = 0
            while batch := rows.fetchmany(256):
                part = data[offset : offset + len(batch)]
                part["row"] = [r["n"] for r in batch]
                part["vector"] = encode([r["title"] + " " + r["body"] for r in batch])
                if not np.isfinite(part["vector"]).all():
                    raise ValueError("Nonfinite paper embedding")
                offset += len(batch)
                if offset % 32768 == 0:
                    print(offset, "of", count, flush=True)
            if offset != count:
                raise ValueError("Paper manifest count mismatch")
            data.flush()
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)
        print(count, "paper vectors", path)


def nearest(info, query, limit):
    import numpy as np

    data = np.load(path_for(info), mmap_mode="r", allow_pickle=False)
    if len(data) != info["nodes"]["paper"]:
        raise ValueError("Invalid paper vector count")
    q = encode([query])[0]
    if not q.any():
        return []
    scores = np.einsum("ij,j->i", data["vector"], q)
    if not np.isfinite(scores).all():
        raise ValueError("Nonfinite paper vector similarity")
    order = np.argsort(-scores, kind="stable")[:limit]
    return [(int(data["row"][i]), float(scores[i])) for i in order if scores[i] > 0]
