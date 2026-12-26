"""Finite checks for the degree shift in the fourth hourly report. No search."""
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tickets" / "ge-unary-minimal"))
from pair import Pair
from guard import assignments, cube, poly, signs


def check(raw, extra, width):
    # Each seed entry is a unit term. In the second test the seeds overlap.
    F = Pair(raw)
    assert poly([(1, cube(*r, *e)) for r, e in zip(raw, extra)]) == poly([(1, frozenset())])
    assert width >= 7 + max(map(len, raw))
    old = list(assignments(F.n))
    controls = set(map(abs, F.b))
    M = main = survivors = private = differences = cancelled = 0
    proof, default = [], []
    price = sum(2 ** (width - 3 - len(r)) for r in raw)
    lifted = baseline = 0
    for key, source in F.sources.items():
        copies = 2 ** (width - len(source))
        M += copies
        terms = []
        if key[0] == "main":
            _, j, i, f = key
            main += copies
            terms += [(f, (F.y[i],)), (-f, (F.y[i+1],))]
            if F.modes[j][1] == 1:
                terms.append((1, (-F.b[j], *extra[i])))
                lifted += copies
                default.append((1, cube(*source, *extra[i])))
            # No settings of the untested old bits may spoil isolation.
            h = frozenset(x for x in F.private[key] if abs(x) > F.n)
            for x in old:
                if set(raw[i]) <= x:
                    assert [k for k, p in F.sources.items() if p <= h | x] == [key]
                    private += copies
            # Condition on all controls off. Unused pad bits may be fixed
            # arbitrarily. Each pattern on this clause's pads has one copy.
            assert len([a for a in source if abs(a) > F.n and abs(a) not in controls]) == 2
            assert 4 * copies == 2 ** (width - 3 - len(raw[i]))
            survivors += 1
            # Compare a fixed default setting against this private setting.
            # Read up to three free bits, including a fresh outside pad.
            ext = F.N + 1
            free = sorted(set(range(1, ext+1)) - set(map(abs, source)))
            dh = (F.default | {ext}) - {-abs(x) for x in source} - {abs(x) for x in source}
            dh |= {x for x in source if abs(x) > F.n}
            assert source <= dh | set(raw[i])
            for d in (1, 2, 3):
                for ids in combinations(free, d):
                    for lits in product(*map(signs, ids)):
                        a = {x for x in lits if abs(x) > F.n}
                        delta = int(a <= dh) - int(a <= h | {-ext})
                        if not a:
                            assert delta == 0
                            cancelled += copies
                        if delta:
                            assert d - len(a) <= d-1 and abs(delta) == 1
                            differences += copies
        elif key[0] == "miss":
            _, j, _, e, _ = key
            t = F.modes[j][1] * F.t
            terms += [(e, (t,)), (-e, (-t,))]
        else:
            terms.append((1, ()))
        baseline += copies * min(len(terms), 2)
        for c, lits in terms:
            term = cube(*source, *lits)
            assert term is not None and len(term) - len(source) <= 1 + max(map(len, extra))
            proof.append((c, term))
    assert main == 2*price and lifted == price and survivors == 8*len(raw)
    assert baseline <= 2*M and private >= main
    # Eliminate each pad partition analytically. Then check the exact identity
    # coefficient by coefficient on the full cube and on the default promise.
    assert poly(proof) == poly([(1, frozenset())])
    assert poly([(c, w | frozenset(F.off)) for c, w in default]) == poly([(1, frozenset(F.off))])
    print("K, M, main, weighted cost, private completions, differences, old cancellations",
          width, M, main, price, private, differences, cancelled)


if __name__ == "__main__":
    check([(1,), (-1,)], [(), ()], 8)
    check([(1,), (2,), (-1, -2)], [(), (-1,), ()], 9)
