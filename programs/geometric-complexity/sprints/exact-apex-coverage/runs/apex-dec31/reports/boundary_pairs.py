"""Exact finite checks for boundary-pairs.md. No numerical tolerances."""
from itertools import combinations, product


def ordered():
    # (pair rather than basis, left/right/tied, two height slopes)
    D = (-1, 0, 1)
    events = ([(False, side, 0, 0) for side in 'LR']
              + [(False, '=', d, 0) for d in D]
              + [(True, side, d, d) for side in 'LR' for d in D]
              + [(True, '=', a, b) for a, b in product(D, repeat=2)])

    def criterion(path):
        live = False
        for pair, side, a, b in path:
            if side == '=' and (live or a != b):
                return True
            live |= pair and (a if side != 'R' else b) != 0
        return False

    # All rows at each step use the same two scalar coefficients. The
    # height error e in the last basis value perturbs subsequent arms.
    rows = [(path, 0, 0) for path in product(events, repeat=3)]
    count, hit, coeff = len(rows), 0, []
    for j in range(3):
        tied = [(a-b+3*e, s) for path, e, s in rows
                for _, side, a, b in [path[j]] if side == '=' and s]
        eta = next(n for n in range(len(tied)+1)
                   if all(d+n*s != 0 for d, s in tied))
        survivors = []
        for path, e, s in rows:
            pair, side, a, b = path[j]
            left, right = a+2*e+eta*s, b-e
            if side == '=' and left != right:
                assert criterion(path)
                hit += 1
                continue
            val = right if side == 'R' else left
            survivors.append((path, e if pair else val-a, s, val if pair else 0))
        banned = [(s, d) for _, _, s, d in survivors if d]
        gamma = next(n for n in range(len(banned)+1)
                     if all(s+n*d != 0 for s, d in banned))
        rows = [(p, e, s+gamma*d) for p, e, s, d in survivors]
        coeff.append((eta, gamma))
    assert all(not criterion(path) for path, _, _ in rows)
    assert hit + len(rows) == count
    print('local patterns', count, 'hits', hit, 'coefficients', coeff)


def fold(x, y):
    # Signed value and derivative. All tested absolute values are strict.
    u, a = x
    v, b = y
    assert u != 3*v and v != 3*u
    s, t = (1 if u > 3*v else -1), (1 if v > 3*u else -1)
    return (4*(u+v)-abs(u-3*v)-abs(v-3*u),
            4*(a+b)-s*(a-3*b)-t*(b-3*a))


def fixed_basis():
    trials = 0
    for j in range(4):
        for a, b, c in product((2, 5, 7), repeat=3):
            q = iter((a, b, c))
            gaps = [(0, 1) if i == j else (next(q), 0) for i in range(4)]
            u = gaps[0]
            v = fold(fold(gaps[1], gaps[2]), gaps[3])
            assert (u[0] == 0) == (j == 0)
            assert (v[0] == 0) == (j != 0)
            assert (v if j else u)[1] > 0
            trials += 1
    print('two-bit open-wall cases', trials)


def masks():
    k = 5
    pairs = list(combinations(range(k), 2))
    m = len(pairs)//2
    labels = [tuple((word >> i) & 1 for i in range(k)) for word in range(1 << k)]
    basis = [tuple(int(i in pair) for i in range(k)) for pair in pairs]
    groups = list(zip(basis[::2], basis[1::2]))
    empty = labels[0]
    signs = list(product((0, 1), repeat=m))
    rows = [(empty, s) for s in signs] + [(x, ()) for x in labels[1:]]

    def prices(x, s):
        # Certified wall prices for the designated labels.
        singles = [1000*(2*bit-1) for bit in x]
        edges = [i+1 for i in range(2*m)] if x != empty else [
            int(i % 2 == s[i//2]) for i in range(2*m)]
        def form(y):
            return sum(t*v for t, v in zip(y, singles)) + sum(
                y[i]*y[h]*a for (i, h), a in zip(pairs, edges))
        scores = {y: form(y) for y in labels}
        assert all(scores[x] > scores[y] for y in labels if x != y)
        assert all(scores[l] != scores[r] for l, r in groups)
        return scores

    table = [prices(*row) for row in rows]
    visited = 0
    for mask in product((-1, 0, 1), repeat=m):
        surviving = set()
        for (x, s), scores in zip(rows, table):
            choices = tuple(bit if bit != -1 else int(scores[r] > scores[l])
                            for bit, (l, r) in zip(mask, groups))
            # Distinct pair coordinates and parity force the original
            # label and zero correction on every mismatching pair.
            if x == empty:
                if choices == s:
                    surviving.add((x, s))
            elif x not in basis or choices[basis.index(x)//2] == basis.index(x) % 2:
                surviving.add((x, s))
            if all(a == -1 for a in mask):
                slots = [scores[p[i]] for p, i in zip(groups, choices)]
                gaps = [scores[x]+2*sum(v-scores[p[i]]
                                        for v, p, i in zip(slots, groups, t)) for t in signs]
                for z in labels[1:]:
                    gap = scores[x]-scores[z]
                    if z in basis:
                        gap += 2*(slots[basis.index(z)//2]-scores[z])
                    gaps.append(gap)
                assert gaps[rows.index((x, s))] == 0
                assert sum(d == 0 for d in gaps) == 1 and all(d >= 0 for d in gaps)
            visited += 1
        assert (len(surviving) == len(rows)) == all(a == -1 for a in mask)
    print('signed masks', 3**m, 'terminal patches', len(rows), 'visits', visited)


if __name__ == '__main__':
    ordered()
    fixed_basis()
    masks()
