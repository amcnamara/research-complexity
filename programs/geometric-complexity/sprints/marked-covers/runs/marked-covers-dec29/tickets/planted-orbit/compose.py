"""Compare against the other published printers. See applications.md for replay."""

from io import StringIO
import json

from filling import emit
from plat import source, trace_weights
from transport import (
    GROUP, M, ONE, P, Q, append_cap, conj, dot, evaluate, example, expand, join,
    propagate, relabel, response_top, score_case, split, tour, trace,
)


def shifted_input(q, beta):
    """The downward top port that reaches the based seam fixes the orientation."""
    word, seam = append_cap(q, beta)
    origins = list(range(1, 2*q + 1))
    for letter in word[:seam]:
        j = abs(letter) - 1
        origins[j], origins[j+1] = origins[j+1], origins[j]
    return {
        "strands": 2*(q + 2),
        "crossings": list(word),
        "start_down": origins[2*q - 2],
    }, seam


def forward(q, beta, old_top, p):
    """Input is an existing compatible pair of actions, as in source.md."""
    top = join(q, beta, old_top, p)
    if q == 1:
        word, _ = append_cap(q, beta)
        top += (propagate(top, word)[-1],)
    return top


def backward(q, beta, top):
    """Input is an existing action of the filled output."""
    return split(q, beta, top[:q+2])


def compare(data):
    out = StringIO()
    emit(data, P, out)
    actual = json.loads(out.getvalue())
    pairs = data["strands"] // 2
    stabilized = data["crossings"] + [2*j for j in range(pairs, 4)]
    b = max(4, pairs)
    expanded, cuts = expand(b, stabilized)
    assert actual["strands"] == 2*b and actual["slope"] == [1, 15]
    assert actual["start_down"] == data["start_down"]
    assert actual["crossings"] == list(expanded)
    return actual, cuts


def check_shifted(q, beta, actions):
    data, seam = shifted_input(q, beta)
    diagram, cuts = compare(data)
    classes = set()
    for old_top, p in actions:
        original = join(q, beta, old_top, p)
        word = data["crossings"]
        port = 2*q - 2
        before = tour(original, word, range(len(word) + 1), seam, port)
        top = forward(q, beta, old_top, p)
        after = tour(top, diagram["crossings"], cuts, seam, port)
        assert after.meridian == before.meridian == M
        assert after.longitude == before.longitude == M
        assert len(after.retained) >= len(before.retained)
        assert all(row[:len(src)] == src
                   for row, src in zip(after.retained, before.retained))
        assert backward(q, beta, after.top) == (old_top, p)
        assert forward(q, beta, *backward(q, beta, after.top)) == after.top
        for g in GROUP:
            moved = relabel(g, after.top)
            assert forward(q, beta, *backward(q, beta, moved)) == moved
        classes.add(min(relabel(g, top) for g in GROUP))
    assert len(classes) == len(actions)
    print("shifted pairs", q, "crossings", len(diagram["crossings"]),
          "start down", diagram["start_down"], "witness bits", len(top)*7,
          "tested classes", len(classes))


def check_eight():
    """Keep one surjective old action fixed and change only the cap."""
    _, beta, _, active = example()
    block = beta[:30]
    second = tuple(e + (4 if e > 0 else -4) for e in block)
    braid = block + second + tuple(range(1, 10, 2))
    old_top = relabel((1, 4, 2, 5, 3), active) + active[1:]
    old = tour(old_top, braid, range(len(braid) + 1), len(braid), 8, filled=False)
    assert old.meridian == M and old.longitude == ONE
    shifted = braid + tuple(range(-9, 0))
    products = {conj(g, Q) for g in GROUP if conj(g, M) == M}
    assert len(products) == 8
    actions = [(old_top, p) for p in sorted(products)]
    check_shifted(5, shifted, [((M,)*5, Q), *actions])


def check_marks():
    data = source(2)
    braid, probes = score_case(2)
    assert data["crossings"] == braid
    assert [entry["word"] for entry in data["probes"]] == list(map(list, probes))
    diagram, cuts = compare(data)
    for bits in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        top = response_top(bits)
        after = tour(top, diagram["crossings"], cuts, 0, 0)
        tr = [trace(evaluate(after.top, w)) for w in probes]
        x, y = bits
        for a, b, c in [(-1, 1, 1), (-1, -1, 2), (0, 0, 0)]:
            offset, weights = trace_weights([a, b], [c])
            assert offset + dot(weights, tr) == 8*(a*x + b*y + c*x*y)
    print("marked crossings", len(braid), len(diagram["crossings"]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the assertions")
    check_shifted(1, (), [((M,), Q)])
    size, shifted, constant, active = example()
    check_shifted(size, shifted, [(constant, Q), (active, M)])
    check_eight()
    check_marks()
