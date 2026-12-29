"""Small row thresholds, annotated labels and unannotated partial tests."""
from itertools import combinations, product
from collections import Counter
from controls import DEFAULT, FREE, MATE, sign, switch


def thresholds():
    pairs = hard = 0
    for size in (1, 3, 5, 7, 9, 11):
        positive = range(size//2+1)
        negative = range(size//2+1, size)
        for k in range(1, size+1, 2):
            rows = [set(a+b) for u in range(k//2, size//2+1)
                    for a in combinations(positive, u+1)
                    for b in combinations(negative, u)]
            # All larger odd rows are allowed too.
            pair = next(((a, b) for a in rows for b in rows if not a & b), None)
            assert (pair is not None) == (size > 2*k)
            pairs += 1
            if pair is None:
                continue
            hard += 1
            root = next(S for S in rows if len(S) == max(3, k))
            mark = min(set(negative) & root)
            for j in range(1, 6):
                mass = sum((-1)**sum(c in negative for c in w)
                           for w in product(root, repeat=j)
                           if len({c == mark for c in w}) == 1)
                assert mass == 2**j+(-1)**j
    return pairs, hard


def annotated(n):
    """Compare complete role tests with and without the selected sign bits."""
    stats = Counter()
    for f in product(range(n), repeat=n):
        for flip in product((0, 1), repeat=n):
            for low in product((0, 1), repeat=n):
                def row(y, j):
                    return 2*(y[j] ^ flip[j])+low[j]

                def canonical(y):
                    return tuple(DEFAULT[row(y, j)] for j in range(n))

                def step(v, y):
                    for j, c in enumerate(v[n:]):
                        if c != DEFAULT[row(y, j)]:
                            return switch(v, n+j, MATE[row(y, j)][c]), y
                    for i, a in enumerate(v[:n]):
                        if a:
                            u = switch(v[:n], i, 4 if a == 1 else 1)
                            z = tuple(y[j] ^ int(p == i) for j, p in enumerate(f))
                            return u+canonical(z), z
                    return None

                old = {}
                for u in product(sorted(FREE[2]), repeat=n):
                    true = tuple(int(u[p] == 4) for p in f)
                    for w in product(range(5), repeat=n):
                        raw = all(c in FREE[row(true, j)] for j, c in enumerate(w))
                        hits = []
                        for y in product((0, 1), repeat=n):
                            stats["candidate names"] += 1
                            if not all(c in FREE[row(y, j)] for j, c in enumerate(w)):
                                continue
                            cut = {j for j, p in enumerate(f) if u[p] == 4}
                            if cut == {j for j, bit in enumerate(y) if bit}:
                                hits.append(y)
                        assert hits == ([true] if raw else [])
                        if raw:
                            old[u+w, true] = step(u+w, true)
                assert sum(sign(v) for v, _ in old) == 1
                holes = [z for z, a in old.items() if a is None]
                assert len(holes) == 1 and sign(holes[0][0]) == 1
                stats["old answers"] += len(old)
                stats["survivors"] += 1
                for z, a in old.items():
                    if a is not None:
                        assert old[a] == z and sign(a[0]) == -sign(z[0])
    return stats


if __name__ == "__main__":
    print("threshold cases, disjoint cases", *thresholds())
    print(dict(annotated(1)+annotated(2)))
