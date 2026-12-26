"""Open every NOT at once in the pin's gate lists. Pipe the pinned check.py to stdin."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from sys import stdin
from tempfile import TemporaryDirectory

CHECK_DIGEST = "ad81d397c5ac3fc3940718f874ec38901729bbb5364863ce757361c3659196a7"


def main(source):
    raw = source["RAW"]
    evaluate = source["evaluate"]
    increasing = source["increasing"]
    lift = source["lift"]
    counts = Counter()

    for size in range(1, 5):
        for gates in source["circuits"](2, size):
            f, masks = evaluate(raw[2], gates)
            if not masks or not increasing(f, 2):
                continue
            k = len(masks)
            enlarged = lift(2, gates, k)
            assert len(enlarged) == size + 3*k
            h, left = evaluate(raw[2+k], enlarged)
            assert not left and increasing(h, 2+k)
            # Reconnect the true words and check the threshold on all other words.
            for x in range(4):
                u = tuple(w >> x & 1 for w in masks)
                for a in range(1 << k):
                    z = tuple(a >> i & 1 for i in range(k))
                    value = h >> (x + 4*a) & 1
                    assert value == (z > u or (z == u and (f >> x & 1)))
            counts[k] += 1

    assert sum(counts.values()) == 334666
    print("No remaining NOTs, lifts by prefix length", sorted(counts.items()))
    print("Points", sum(count << (2+k) for k, count in counts.items()))


if __name__ == "__main__":
    data = stdin.buffer.read()
    if sha256(data).hexdigest() != CHECK_DIGEST:
        raise SystemExit("Expected the pinned check.py on standard input.")
    with TemporaryDirectory() as folder:
        pin = Path(folder) / "check.py"
        pin.write_bytes(data)
        main(run_path(str(pin)))
