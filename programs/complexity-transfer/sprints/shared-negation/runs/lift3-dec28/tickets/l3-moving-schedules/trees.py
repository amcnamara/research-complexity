"""Check reconstruction from translated interiors of trivalent trees."""
from itertools import combinations, product
from collections import Counter


def star_codes(kind, active):
    # Return a bit mask on the three tree incidences.
    if kind == 2:
        return (0, 3, 5, 6)
    return (0, active) if active else (0,)


def family(n):
    # Caterpillar, n consecutive trivalent interiors. Zero and the
    # last interior have two pendant leaves. Each other one has one.
    leaf_edges = [(i, 1) for i in range(n)] + [(0, 2), (n-1, 4)]
    masks = {(0,)*n: 0}
    for k in range(1, len(leaf_edges)+1):
        for used in combinations(leaf_edges, k):
            lo, hi = min(i for i, _ in used), max(i for i, _ in used)
            support = [0]*n
            for i, b in used:
                support[i] |= b
            for i in range(lo, hi):
                support[i] |= 4
                support[i+1] |= 2
            assert tuple(support) not in masks
            masks[tuple(support)] = 1
    # For each pattern, enumerate arbitrary translations, at least as
    # general as the common translations in a physical block.
    rows = {}
    for pat, kind in list(masks.items()) + [((0,)*n, 2)]:
        choices = []
        for active in pat:
            symbols = star_codes(kind, active)
            choices.append({sum(1 << (a ^ z) for a in symbols)
                            for z in range(8)})
        for tables in product(*choices):
            score = int(max(b.bit_count() for b in tables) >= 2)
            score += int(max(b.bit_count() for b in tables) >= 3)
            assert score == kind
            code = (kind, pat)
            assert rows.setdefault(tables, code) == code
    return rows


def audit(n):
    rows = family(n)
    # Enumerate all comparable pairs by sublists of the upper rows,
    # filtering by per-interior admissibility first.
    parts = {b for w in rows for b in w}
    under = {b: [a for a in parts if a | b == b] for b in parts}
    totals = Counter()
    for w, (s, pat) in rows.items():
        totals["states"] += 1
        for small in product(*(under[b] for b in w)):
            if small in rows:
                t, p = rows[small]
                assert t <= s
                if t == s:
                    assert (small, p) == (w, pat)
                if s == 2 and t == 1:
                    totals["copy_to_parity"] += 1
                totals["comparisons"] += 1
    return totals


def main():
    total = sum((audit(n) for n in (2, 3, 4)), Counter())
    assert total["copy_to_parity"] > 0
    # One selected variable and one coefficient can sit at either
    # end. Distance through the tree changes how many copying rows
    # are live, with score one throughout.
    sizes = {sum(b.bit_count() for b in w)
             for w, (s, p) in family(4).items()
             if s == 1 and sum(a.bit_count() for a in p if a) ==
             2*sum(bool(a) for a in p)}
    assert sizes == {5, 6, 7, 8}
    print(dict(total), "path interior weights", sorted(sizes))


if __name__ == "__main__":
    main()
