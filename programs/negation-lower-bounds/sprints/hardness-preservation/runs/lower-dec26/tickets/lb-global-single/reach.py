"""Check deficiency, gluing and sharpness on finite abstract orbit layers."""

from itertools import permutations, product


def check_couplings():
    # Three orbits on each side, five equally weighted tickets.
    laws = [tuple(i for i, c in enumerate(p) for _ in range(c))
            for p in product(range(6), repeat=3) if sum(p) == 5]
    distinct = {row: set(permutations(row)) for row in laws}
    neighbors = [[set(j for j in range(3) if mask >> (3*i+j) & 1)
                  for i in range(3)] for mask in range(512)]
    subsets = [set(i for i in range(3) if s >> i & 1) for s in range(8)]
    cases = 0
    for ys, ns in zip(range(512), neighbors):
        cuts = [(u, set.union(set(), *(ns[i] for i in u))) for u in subsets]
        for left in laws:
            weight = [sum(i in u for i in left) for u, _ in cuts]
            for right in laws:
                deficiency = max(w-sum(j in n for j in right)
                                 for w, (_, n) in zip(weight, cuts))
                failures = min(sum(j not in ns[i] for i, j in zip(left, q))
                               for q in distinct[right])
                assert failures == deficiency, (ys, left, right)
                cases += 1
    return cases


def check_paths():
    # A law is the mass of orbit 1 in thirds. Orbit 0 gets the rest.
    laws = [(0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1)]
    rels = [{(a, b) for a, b in product(range(2), repeat=2)
             if mask >> (2*a+b) & 1} for mask in range(16)]
    choose = {}
    for before, after, r in product(laws, laws, range(16)):
        choose[before, after, r] = min(
            (sum((before[k], after[pi[k]]) not in rels[r] for k in range(3)), pi)
            for pi in permutations(range(3)))
    total = joint = miss = 0
    for a, b, c, d in product(laws, repeat=4):
        for i, j, k in product(range(16), repeat=3):
            x, f = choose[a, b, i]
            y, g = choose[b, c, j]
            z, h = choose[c, d, k]
            total += 1
            if x+y+z >= 3:
                miss += x < 3 and y < 3 and z < 3 and not any(
                    (w, u) in rels[i] and (u, r) in rels[j] and (r, s) in rels[k]
                    for w, u, r, s in product(set(a), set(b), set(c), set(d)))
                continue
            good = 0
            for q in range(3):
                w, u, r, s = a[q], b[f[q]], c[g[f[q]]], d[h[g[f[q]]]]
                good += (w, u) in rels[i] and (u, r) in rels[j] and (r, s) in rels[k]
            assert good >= 3-x-y-z
            joint += 1
    # Each link loses 1/3 and has an edge. There is no complete path.
    le = rels.index({(0, 0), (0, 1), (1, 1)})
    assert [choose[laws[i], laws[i-1], le][0] for i in (3, 2, 1)] == [1, 1, 1]
    assert not any(1 <= b <= c <= 0 for b, c in product((0, 1), repeat=2))
    return total, joint, miss


if __name__ == "__main__":
    print("3-by-3 couplings", check_couplings())
    print("3-link cases, guarantees, local edges without path", *check_paths())
