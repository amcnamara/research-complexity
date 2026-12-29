"""Verify that one source can offer all of the candidate slots at a given k."""

from math import lcm
from itertools import permutations

from blocks import conjugator, cycles, data, frame, inv, mul, pairs, perm, power, route
from orders import orders, select
from witness import cap, fold, joined, mirror, old_cap, propagate, trace, transitive


def small():
    ops = data["ops"]
    a = ops["A"]
    doubles = [g for g in permutations(range(5)) if inv(g) == g and len(cycles(g)) == 3]
    for P in range(0, 60, 2):
        d, q = (30+P, 15) if P == 30 else (30, 15+P)
        word = ops["expand"](ops["six"](d, 15, q))
        assert len(word) == 74 + P
        count = 0
        for b in doubles:
            for c in doubles:
                top = pairs(a, b, c)
                result = trace(top, word)
                if result and mul(a, power(result[3], 15)) == perm(5):
                    assert transitive(top)
                    count += 1
        assert count == (0 if P == 30 else 8*((q % 3 == 0) + 2*(q % 5 == 0)))
        assert (count == 24) == (P == 0)
    print("degree five: all 30 even residues against the same source", flush=True)


def menu(k):
    assert k >= 6
    for _, r in orders(k):
        for q in range(2, 2*lcm(4, r), 2):
            if (q//2) % r:
                yield r, q


def six():
    k = 6
    # Precompute every paired summand before selecting a period.
    bank = {key: route(k, *key)[:2] for key in menu(k)}
    assert len(bank) == 27
    n = 8*k-10
    parts = [old_cap(k)]
    const = pairs(*([parts[0][0][-2]]*(n//2)))
    for (_, q), (_, w) in bank.items():
        parts.append((const, mirror(n, fold(n, w, q))))
        parts.append((const, fold(n, w, 0)))
    top, source = joined(parts)
    del parts
    assert transitive(top)
    assert len(top) == 6*k + 2*n*len(bank)
    assert len(source) <= 601000*k*k*len(bank)
    assert mul(top[0], power(trace(top, source)[3], 15)) == perm(k)
    print("degree six: slots, strands, source crossings:", len(bank), len(top),
          len(source), flush=True)
    for P in (60, 40, 24):
        r = select(k, P)
        key = (r, P % (2*lcm(4, r)))
        v, w = bank[key]
        u = propagate(v, w)
        rev = [inv(c) for c in reversed(u)]
        a = rev[0]
        labels, word = cap(a, [b for _, b in data["factors"](a)])
        g = conjugator(labels[-2], a)
        labels = [frame(b, g) for b in labels]
        parts = [(labels, word)]
        for entry, (_, other) in bank.items():
            if entry == key:
                parts.append((rev, mirror(n, fold(n, w, entry[1]))))
                parts.append((u, fold(n, w, P)))
            else:
                c = pairs(*([parts[-1][0][-2]]*(n//2)))
                parts.append((c, mirror(n, fold(n, other, entry[1]))))
                parts.append((c, fold(n, other, 0)))
        extra, after = joined(parts)
        del parts
        pos = next(i for i, (a, b) in enumerate(zip(source, after)) if a != b)
        assert after[pos:pos+P] == [source[pos-1]]*P and after[pos+P:] == source[pos:]
        assert transitive(extra)
        for colors in (top, extra):
            out = trace(colors, after)
            assert out and mul(colors[0], power(out[3], 15)) == perm(k)
        assert trace(extra, source) is None
        print("P, order, mirror increment, slot position:", P, *key, pos, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    small()
    six()
