"""Finite controls for the two optional dictionaries in short.py."""

from itertools import permutations, product

from check import evaluate, inv, mul, power, relabel, trace
from plat import source
from short import probes, switch, triple


def step(x, y, z):
    return y, z, mul(inv(z), mul(mul(inv(y), mul(x, y)), z))


def run():
    if not __debug__:
        raise SystemExit("Use Python without -O")
    unit = tuple(range(5))
    doubles = [g for g in permutations(unit) if power(g, 2) == unit and trace(g) == 1]
    # Start in the braid presentation, with no classification of the triples.
    accepted = []
    for row in product(doubles, repeat=3):
        end = row
        for _ in range(5):
            end = step(*end)
        if row == end:
            accepted.append(row)
    assert len(accepted) == 135

    active = ((1, 0, 3, 2, 4), (2, 4, 0, 3, 1), (1, 0, 2, 4, 3))
    assert set(accepted) == ({tuple(relabel(g, active)) for g in permutations(unit)} |
                             {(g, g, g) for g in doubles})
    for x, y, z in accepted:
        local = evaluate([x, y, z], [1, 2, 3]*5 + [-1]*15)
        assert local == (unit if x == y == z else x)
        for m in doubles:
            # Third slot of the second triple is top generator five.
            assert evaluate([m, unit, x, y, z], switch(1, 2)) == (
                unit if local == unit else m)

    # Exercise both lists on all closed three-factor down tuples with
    # a fixed first meridian. Check both parities, including every filling.
    data = source(2)
    exact = list(probes(2))
    short_traces = list(probes(2, traces=True))
    assert [len(p["word"]) for p in exact] == [238, 238, 476]
    assert [len(p["word"]) for p in short_traces] == [16, 16, 254]
    longer = source(3)
    exact3, traces3 = list(probes(3)), list(probes(3, traces=True))
    tested = filled = conjugate_only = 0
    for a in accepted:
        if a[0] != active[0]:
            continue
        for b in accepted:
            if a[2] != b[0]:
                continue
            for c in accepted:
                if b[2] != c[0]:
                    continue
                top = a + b[1:] + c[1:]
                tested += 1
                filled += evaluate(top, data["relator"]) == unit
                for p, q, r in zip(data["probes"], exact, short_traces, strict=True):
                    i = p["indices"][0]
                    h = evaluate(top, data["paths"][i-1]["loops"])
                    assert p["indices"] == q["indices"] == r["indices"]
                    value = evaluate(top, p["word"])
                    assert evaluate(top, q["word"]) == value
                    assert evaluate(top, r["word"]) == relabel(inv(h), [value])[0]
                # Make all three visible. Pick the fourth row of the required
                # parity to close the filling. Test the pair anchored at x_2.
                need_active = evaluate(top, data["relator"]) != unit
                tail = next(r for r in accepted if r[0] == top[-1]
                            and (r[0] != r[1]) == need_active)
                four = top + tail[1:]
                assert evaluate(four, longer["relator"]) == unit
                for p, q, r in zip(longer["probes"], exact3, traces3, strict=True):
                    i = p["indices"][0]
                    h = evaluate(four, longer["paths"][i-1]["loops"])
                    value = evaluate(four, p["word"])
                    local = evaluate(four, r["word"])
                    assert evaluate(four, q["word"]) == value
                    assert local == relabel(inv(h), [value])[0]
                    if p["indices"] == [2, 3]:
                        conjugate_only += local != value
    assert (tested, filled) == (729, 536)
    assert conjugate_only > 0

    # Check nonconsecutive supports and an inactive meridian.
    edges = [(1, 4), (2, 5), (3, 4)]
    for p in probes(5, traces=True, edges=edges):
        assert set(map(abs, p["word"])) <= {t for i in p["indices"] for t in triple(i)}
        assert evaluate([unit]*11, p["word"]) == unit

    # Test scope: an exterior with meridian a 3-cycle need not match.
    m = (1, 2, 0, 3, 4)
    top = [m]*5
    assert evaluate(top, source(1)["local_longitudes"][0]) == unit
    assert evaluate(top, switch(1, 1)) != unit
    print(f"{len(accepted)*len(doubles)} local switch checks, {tested} triples, {filled} filled")
    print(f"{conjugate_only} strict changes of representative for the pair (2,3)")
    print("Exact S5 values, trace conjugators, sparse supports and exterior control passed")


if __name__ == "__main__":
    run()
