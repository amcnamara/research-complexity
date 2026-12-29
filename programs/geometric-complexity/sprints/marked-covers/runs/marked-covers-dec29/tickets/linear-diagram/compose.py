"""Compare supplied tuples with two pinned, published modules. Run in this checkout."""

from pathlib import Path
import json
import subprocess
import sys
import tempfile

from linear import replace


def compare(source, period, top):
    data = replace(source, period)
    small = {k: source[k] for k in ("strands", "crossings", "start_down")}
    assert json.dumps(data) == json.dumps(replace(small, period))
    original = source["crossings"]
    old = trace(top, original)
    extended, w = list(top), list(original)
    if source["strands"] == 2:
        bottom = list(top)
        for a in original:
            x, y = bottom
            bottom = [y, frame(x, y)] if a > 0 else [frame(y, inv(x)), x]
        v = bottom[-1]
        extended += [v, inv(v)]
        w += [2]
    stable = trace(extended, w)
    new = trace(extended, data["crossings"])
    assert old[3] == stable[3] == new[3]
    assert stable[:4] == new[:4] and (new[4] - stable[4]) % period == 0
    assert data["top_directions"] == [dict(new[1])[i] for i in range(len(extended))]

    # Compare the two facing colors at every cut and the words inside each slot.
    cuts = data["slot_cuts"]
    slots, printed = [], []
    for j, (start, stop) in enumerate(zip(cuts, cuts[1:])):
        a = data["crossings"][start]
        k = j - data["source_start"]
        e = 0 if not 0 <= k < len(w) else (1 if w[k] > 0 else -1)
        slots.append((abs(a), e))
        printed.append((abs(a), (stop - start) * (1 if a > 0 else -1)))
    compare_cuts(extended, slots, printed)
    filled = mul(top[0], power(new[3], 15)) == ONE
    print("period, crossings, writhe (old, stable, new), fills",
          period, len(data["crossings"]), old[4], stable[4], new[4], filled)
    return filled


def run():
    x, y = perm((1, 2, 3)), perm((3, 4, 5))
    assert not compare(dict(strands=2, crossings=[-1], start_down=1), 120, pairs(x))
    assert not compare(dict(strands=4, crossings=[2]*5, start_down=1),
                       120, [x, inv(x), inv(y), y])
    for d in (0, 30):
        test = dict(strands=6, crossings=expand(six(d, 3, 5)), start_down=1)
        assert compare(test, 60, pairs(A, M, B)) == (d == 30)
    data = source(2)
    top = pairs(*([A] * 5), perm((2, 3), (4, 5)), perm((1, 5), (3, 4)))
    assert compare(data, 60, top)
    assert [read(top[::2], w) for w in data["local_longitudes"]] == [ONE, ONE, A]
    assert [read(top[::2], p["word"]) for p in data["probes"]] == [ONE] * 3
    for k in (2, 3, 10, 100):
        data = source(k - 1, include_probes=False)
        for period in (2, 60, 120):
            assert len(replace(data, period)["crossings"]) == (16 * period + 10) * k


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"],
                                        text=True).strip())
    base = Path(__file__).resolve().parent.parent.relative_to(root)
    with tempfile.TemporaryDirectory() as tmp:
        for rev, path in (
            ("9d1a19ddd6e66811604dcea96859f04cf56db2f9", "based-plat/plat.py"),
            ("db02bcb1da6574e877bec3ecf573867ea53c1534", "framed-period/replay.py"),
        ):
            (Path(tmp) / Path(path).name).write_bytes(
                subprocess.check_output(["git", "show", f"{rev}:{base}/{path}"]))
        sys.path.insert(0, tmp)
        from plat import source
        from replay import (A, B, M, ONE, compare_cuts, expand, frame, inv, mul,
                            pairs, perm, power, read, six, trace)
        run()
