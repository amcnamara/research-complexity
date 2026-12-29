"""Use the published MARKS source and TWIST walk. See checks.md for the pins."""

from io import StringIO
import json

from filling import emit
from plat import source
from replay import A, B, M, ONE, expand, frame, inv, mul, pairs, perm, power, read, six, trace


def compare(data, period, top):
    out = StringIO()
    emit(data, period, out)
    diagram = json.loads(out.getvalue())
    bare = {k: data[k] for k in ("strands", "crossings", "start_down")}
    again = StringIO()
    emit(bare, period, again)
    assert out.getvalue() == again.getvalue()
    word = data["crossings"]
    old = trace(top, word)
    # Insert the new top pair (v, v^-1) for each right stabilization.
    # Follow the changing bottom rightmost label, including the added crossing.
    bottom = list(top)
    for t in word:
        j = abs(t) - 1
        x, y = bottom[j:j + 2]
        bottom[j:j + 2] = (y, frame(x, y)) if t > 0 else (frame(y, inv(x)), x)
    new_top = list(top)
    stabilized = list(word)
    while len(new_top) < 8:
        stabilized.append(len(new_top))
        v = bottom[-1]
        new_top.extend((v, inv(v)))
        bottom.extend((v, inv(v)))  # The two participants both carry v.
    middle = trace(new_top, stabilized)
    new = trace(new_top, diagram["crossings"])
    assert new_top[:len(top)] == top
    assert old[3] == middle[3] == new[3]
    assert middle[:4] == new[:4] and (middle[4] - new[4]) % period == 0
    assert [dict(new[1])[i] for i in range(len(new_top))] == diagram["top_directions"]
    assert diagram["slope"] == [1, 15]
    filled = mul(top[0], power(new[3], 15)) == ONE
    print("crossings", len(diagram["crossings"]), "writhe", old[4], middle[4], new[4],
          "satisfies filling", filled)
    return new_top, filled


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    x, y = perm((1, 2, 3)), perm((3, 4, 5))
    data = {"strands": 4, "crossings": [2] * 5, "start_down": 1}
    assert not compare(data, 120, [x, inv(x), inv(y), y])[1]
    for d in (0, 30):
        data = {"strands": 6, "crossings": expand(six(d, 3, 5)), "start_down": 1}
        assert compare(data, 60, pairs(A, M, B))[1] == (d == 30)
    data = source(2)
    top = pairs(*([A] * 5), perm((2, 3), (4, 5)), perm((1, 5), (3, 4)))
    new_top, filled = compare(data, 60, top)
    assert filled
    assert [read(new_top[::2], w) for w in data["local_longitudes"]] == [ONE, ONE, A]
    assert [read(new_top[::2], p["word"]) for p in data["probes"]] == [ONE] * 3
