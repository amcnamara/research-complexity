"""Check only fixed tied-face certificates and small parity-layer examples."""
from itertools import combinations, product
from math import comb


def fixtures(m):
    # Indices 0,...,2m-1 are ordinary bits. Index j is the anchor bit.
    j = 2*m
    ordinary = range(j)
    terms = [(i,) for i in ordinary] + list(combinations(ordinary, 2))
    fields = terms + [(j,)] + [(i, j) for i in ordinary]
    q, v = (0,), (0, 1)
    h = 12*m
    base = {s: h*(2*m-1 if len(s) == 1 else -2) for s in terms}
    base[j,] = h*m*m
    base.update({(i, j): -2*m*h for i in ordinary})
    noise = {s: (k*k+5*k+3) % 11 - 5 for k, s in enumerate(fields)}
    supports = [tuple(s for s in fields if all(mask >> i & 1 for i in s))
                for mask in range(1 << (j+1))]
    offsets = {q: m, v: comb(2*m, 2)-comb(m, 2)}
    checked = covered = grid = gaps = 0
    # The two center supports agree. Every proper comparison is tied.
    assert 2*base[q]+(2*m-1)*base[v] == 0
    assert m*base[q]+comb(m, 2)*base[v] == base[j,]
    for X in combinations(ordinary, m):
        mask = sum(1 << i for i in X)
        name = set(supports[mask])
        grid += sum(i < m for i in X) == m//2
        for case in ('given', 'perturbed', 'lost', 'error'):
            good = case in ('given', 'perturbed')
            w = base.copy()
            for i in ordinary:
                if good:
                    w[i,] += 1 if i in X else -1
                else:
                    w[i,] -= 2 if i == X[0] else 1 if i in X else 3
            w[j,] += m if good else -m-1
            if case == 'perturbed':
                w = {s: 10000*m*m*w[s]+noise[s] for s in fields}
                w[j,] += sum(noise[s] for s in name)-noise[j,]
            if case == 'error':
                w = {s: 2*w[s] for s in fields}
                w[j,] -= 1
            assert all(w[s]*base[s] > 0 for s in fields)
            named = sum(w[s] for s in name)
            assert named-w[j,] == int(case == 'error')
            for word, support in enumerate(supports):
                score = sum(w[s] for s in support)
                if word == mask:
                    assert score == named
                elif word == 1 << j:
                    assert score == w[j,]
                else:
                    assert score < w[j,]
                checked += 1
            # Directly audit the indicated branches, including every raw slope.
            marks = [2*w[i,]+(2*m-1)*w[v] for i in ordinary]
            assert marks[0]
            common = {s: 0 for s in fields}
            carried = set()
            for s in terms:
                ref = q if len(s) == 1 else v
                b = 4*sum(marks[i] for i in s)+2*marks[0]
                c = 4*marks[0] if marks[0] > 0 else 0
                assert (b-c)*(b+w[s]-c-w[ref]) > 0
                on = b > c
                assert on == (good and s in name)
                # Compare the linear forms of the two strictly selected arms.
                pads = ([(i, 4) for i in s]+[(0, 2)] if on else
                        [(0, 4)] if marks[0] > 0 else [])
                for i, factor in pads:
                    common[i,] += 2*factor
                    common[v] += (2*m-1)*factor
                assert b*on + c*(not on) == sum(marks[i]*k for i, k in pads)
                if on:
                    carried.add(s)
                gaps += 2
            assert all(c % 2 == 0 for c in common.values())
            left = common.copy()
            right = common.copy()
            for s in terms:
                left[s if s in carried else q if len(s) == 1 else v] += 1
            for s, k in offsets.items():
                left[s] += k
                right[s] += 2*k
            right[j,] += 1
            gap = sum((left[s]-right[s])*w[s] for s in fields)
            assert all(right[s] % 2 == (s == (j,)) for s in fields)
            if good:
                assert gap == 0
                assert all(left[s]-right[s] == int(s in name)-int(s == (j,))
                           for s in fields)
                assert all(left[s] % 2 == (s in name) for s in fields)
                covered += 1
            else:
                assert gap < 0
                if case == 'error':
                    assert (sum(right[s]*w[s] for s in fields)-named) % 2 == 1
    assert grid == comb(m, m//2)**2
    print(m, "grid", grid, "all walls", comb(2*m, m), "good contacts", covered,
          "word scores", checked, "entry inequalities", gaps)


def layers():
    # Pairs (anchor height, remaining coordinate) over the fixed interval [0,1].
    samples = [[(0, 0), (1, 0), (0, 1)], [(0, 0), (2, 0), (0, 2)],
               [(0, 1), (1, 0)], [(0, 0), (1, 0)], [(3, -1), (6, 2)]]
    counts = [0, 0]
    for wires in product(samples, repeat=3):
        for y in range(-4, 5):
            t = (y+abs(y))//2
            colors = []
            for wire in wires:
                vals = [(k*t+b*y, k % 2) for k, b in wire]
                best = max(a for a, _ in vals)
                colors.append({p for a, p in vals if a == best})
            tuples = [(sum(k*t+b*y for k, b in z), sum(k for k, _ in z) % 2)
                      for z in product(*wires)]
            hi = max(a for a, _ in tuples)
            tie = len({p for a, p in tuples if a == hi}) == 2
            assert tie == any(len(c) == 2 for c in colors)
            counts[tie] += 1
    print("layer controls, one parity and both", counts)


if __name__ == "__main__":
    for size in (2, 3, 4, 5):
        fixtures(size)
    layers()
