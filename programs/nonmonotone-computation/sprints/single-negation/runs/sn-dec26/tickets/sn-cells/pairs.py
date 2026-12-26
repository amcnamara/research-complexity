"""Finite checks of support avoidance, the certificate boundary and fixed masks."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def bits(n):
    return [1 << i for i in range(n)]


def below(x, y):
    return x & y == x


def sets_of_size(x, k):
    return [sum(s) for s in combinations((z for z in bits(x.bit_length()) if x & z), k)]


def padding():
    # A fixed padding leaves the base data completely free. Test for possible
    # containment even with the base guard chosen in favor of the list word.
    count = 0
    for d in range(1, 5):
        pairs = [3 << (2*i) for i in range(d)]
        bank = range(1 << (2*d))
        chosen = [x for x in bank if all((x & w).bit_count() == 1 for w in pairs)]
        assert len(chosen) == 1 << d
        subsets_of_choices = [sum(below(z, y) for y in chosen) for z in bank]
        supersets_of_choices = [sum(below(y, z) for y in chosen) for z in bank]
        for p, q in product(bank, repeat=2):
            i, j = all(p & w for w in pairs), any(below(w, q) for w in pairs)
            if j or i:
                assert subsets_of_choices[p]*subsets_of_choices[q] <= 1 << d
            if not j:
                # A low listed word may have any first bank, J must vanish.
                assert supersets_of_choices[p]*supersets_of_choices[q] <= 1 << d
            count += 1
        # Sharp for the avoidance statement alone. With high base fixed on
        # every point, the 2^d distinct one-hot first banks hit every fixing.
        assert all(sum(below(z, u) for z in chosen) == 1 for u in chosen)
    print("padding bank configurations", count)


def source():
    m = b = 2
    size = m*b
    rows = [3, 12]

    def evaluate(data):
        x, y = data & 15, data >> size
        return bool(x & y) or (x | y == 15 and not any(below(r, x) for r in rows))

    all_words = range(1 << (2*size))
    checks = 0
    for x, y in product(all_words, repeat=2):
        if below(x, y):
            assert not evaluate(x) or evaluate(y)
            checks += 1
    print("ordered raw pairs", checks)


def boundary():
    boxes = comparisons = cases = 0
    dims = [(m, b) for m in range(2, 7) for b in range(2, 7) if m*b <= 12]
    for m, b in dims:
        n = m*b
        whole = (1 << n)-1
        rows = [((1 << b)-1) << (i*b) for i in range(m)]
        guard = [any(below(r, x) for r in rows) for x in range(1 << n)]
        # All possible certificates in the adversarial order, W before Z.
        for q in range(b):
            for w in sets_of_size(whole, q):
                assert not guard[w]
                for p in range(m-1):
                    if p == m-2 and q == b-1:
                        continue
                    for z in sets_of_size(whole ^ w, p):
                        good = [r for r in rows if not (r & z) and (r & ~w).bit_count() >= 2]
                        u, v = good[:2]
                        a, c = [h for h in bits(n) if h & u & ~w][:2]
                        d, e = [h for h in bits(n) if h & v & ~w][:2]
                        base = (w | u | v) ^ (a | c | d | e)
                        points = [base | change for change in (a | c, d | e, a | d, c | e)]
                        assert all(below(w, x) and not z & x for x in points)
                        assert [guard[x] for x in points] == [True, True, False, False]
                        assert all(sum(bool(x & i) for x in points[:2]) ==
                                   sum(bool(x & i) for x in points[2:]) for i in bits(n))
                        boxes += 1
        # Each upper construction. A column entry is mask value, protected
        # ones, weights and cutoff, all on the first data bits.
        for layout in ("rows", "columns", "mixed"):
            p, q = {"rows": (m-1, 0), "columns": (0, b), "mixed": (m-2, b-1)}[layout]
            constrained = {"rows": rows[:-1], "columns": [], "mixed": rows[2:]}[layout]
            for x in range(1 << n):
                holes = whole ^ x
                rowmask = all(r & holes for r in constrained)
                if not guard[x]:
                    assert rowmask
                    zero = sum((r & holes) & -(r & holes) for r in constrained)
                    assert zero.bit_count() <= p and not zero & x
                    assert all(r & zero for r in constrained)
                if layout == "rows":
                    columns = [(False, 0, (x & rows[-1]).bit_count() >= b)]
                elif layout == "columns":
                    columns = [(bool(r & holes), r, True) for r in rows]
                else:
                    columns = [(any(below(r, x) for r in rows[:2]), 0, False)]
                    for i in (0, 1):
                        last = 1 << ((i+1)*b-1)
                        tested = rows[i] ^ last
                        score = b*bool(x & last) + (x & rows[1-i]).bit_count()
                        columns.append((bool(tested & holes), tested, score >= b))
                assert not guard[x] or any(not qm for qm, _, _ in columns)
                for qm, ones, result in columns:
                    if not qm:
                        assert below(ones, x) and ones.bit_count() <= q
                        if rowmask:
                            assert result == guard[x]
                            comparisons += 1
                cases += 1
    print("dimensions", len(dims), "adverse boxes", boxes,
          "upper construction inputs", cases, "live cell tests", comparisons)


def fixed():
    # Test the probability estimate prior to exponentiation, independently
    # counting exact compatible arrays for all masks on up to nine bits.
    count = 0
    for m, b in ((2, 3), (3, 2), (3, 3)):
        n = m*b
        rows = [((1 << b)-1) << (i*b) for i in range(m)]
        for w in range(1 << n):
            q = w.bit_count()
            if q >= b:
                continue
            pools = [r & ~w for r in rows]
            pairs = [sets_of_size(t, min(2, t.bit_count())) for t in pools]
            choices = list(product(*pairs))
            for tapped in range(1 << n):
                r = [Fraction(comb((t & ~tapped).bit_count(), 2),
                              max(comb(t.bit_count(), 2), 1)) for t in pools]
                slack = max(n-tapped.bit_count()-q-m, 0)
                assert sum(r) >= Fraction(slack**2, m*b*b)
                hits = [sum(h.bit_count() == 2 and not h & tapped for h in choice)
                        for choice in choices]
                moment = sum(Fraction(1, 2**z) for z in hits)/len(hits)
                assert moment == prod(1-v/2 for v in r)
                assert sum(z <= 1 for z in hits) <= len(hits)*2*moment
                count += len(hits)
    print("fixed-mask hole patterns", count)


if __name__ == "__main__":
    padding()
    source()
    boundary()
    fixed()
