"""Check a tie and the padding control through published versions of the row printer and crossing walk.

Run in a checkout containing PIN. The two trusted dependencies are extracted to
a temporary directory, independent of changes to their working copies.
"""

from io import StringIO
import json
from pathlib import Path
import runpy
from subprocess import check_output
from tempfile import TemporaryDirectory

from check import apply_words, check_action, trace
from plat import source, trace_weights
from short import compact


PIN = "c6ce5106c6df4bc6e9ac3c8f9dbf2c873f61efc3"


def published(relative):
    here = Path(__file__).resolve().parent
    contents = check_output(["git", "show", f"{PIN}:../{relative}"], cwd=here)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / Path(relative).name
        path.write_bytes(contents)
        return runpy.run_path(str(path))


def run():
    if not __debug__:
        raise SystemExit("Use Python without -O")
    metric = published("one-filling/filling.py")
    twist = published("framed-period/replay.py")
    data = source(3)
    out = StringIO()
    metric["emit"](data, 60, out)
    new = json.loads(out.getvalue())
    exact, traces = compact(3), compact(3, traces=True)
    for source_data in (exact, traces):
        again = StringIO()
        metric["emit"](source_data, 60, again)
        assert out.getvalue() == again.getvalue()
    for field in ("strands", "start_down", "top_caps", "bottom_caps", "slope",
                  "right_over_positive", "top_directions", "bottom_directions"):
        assert new[field] == data[field]
    k, b, period = 4, 9, 60
    size = 4 * period * (2*b - 1) * (60*k + b) + (1 - 2*period) * 10*k
    assert len(new["crossings"]) == size

    m = (1, 0, 3, 2, 4)
    active = [(0, 2, 4, 3, 1), (4, 3, 1, 0, 2)]
    offset, coefs = trace_weights([1, -1, -1], [0, 1, 0])
    for x, expected in [("000", 0), ("100", 1), ("101", 1)]:
        bits = x + ("1" if x.count("1") % 2 == 0 else "0")
        cap = [m]
        for bit in bits:
            cap.extend(active if bit == "1" else [m, m])
        top, filled, original, _ = check_action(data, cap)
        assert filled
        geometric = twist["pairs"](*top)
        old = twist["trace"](geometric, data["crossings"])
        expanded = twist["trace"](geometric, new["crossings"])
        assert old[:4] == expanded[:4] and expanded[3] == m
        assert (expanded[4] - old[4]) % period == 0
        copied = geometric[::2]
        assert apply_words(copied, data["top_to_summands"]) == cap
        assert apply_words(copied, [p["word"] for p in exact["probes"]]) == original
        endpoint = apply_words(copied, [p["word"] for p in traces["probes"]])
        assert list(map(trace, endpoint)) == list(map(trace, original))
        assert (endpoint[-1] != original[-1]) == (x == "101")
        score8 = offset + sum(c * trace(v) for c, v in zip(coefs, endpoint, strict=True))
        assert score8 == 8 * expected
        print(f"x={x} padding={bits[-1]} letters={size} writhe={expanded[4]} score={expected}")


if __name__ == "__main__":
    run()
