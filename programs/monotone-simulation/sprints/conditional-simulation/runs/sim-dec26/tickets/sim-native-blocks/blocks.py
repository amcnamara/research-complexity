"""Integer checks for the incidence, wiring and exposure estimates."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod


def affine(s):
    rows = [tuple(s*x+(a*x+c) % s for x in range(s))
            for a in range(s) for c in range(s)]
    assert all(len(set(r) & set(t)) <= 1 for r, t in combinations(rows, 2))
    assert set(Counter(x for r in rows for x in r).values()) == {s}
    return [sum(1 << x for x in r) for r in rows]


def chunks(s):
    rows = affine(s)
    a = (s+1)//2
    tested = 0
    for Q in range(1 << (s*s)):
        heavy = [r for r in rows if (r & Q).bit_count() >= a]
        m, q = len(heavy), Q.bit_count()
        d = [sum(r >> i & 1 for r in heavy) for i in range(s*s) if Q >> i & 1]
        assert m*a <= sum(d) <= m*s
        assert sum(x*(x-1) for x in d) <= m*(m-1)
        assert m*(a*a-q) <= q*s
        tested += 1
    return tested


def incidence():
    # Four columns of injections from three left indices. At a given
    # column x, the rank j uses a shift by j*x over a field of order 11.
    rows = {(p, j): {11*x+(p+j*x) % 11 for x in range(4)}
            for p in range(3) for j in range(4)}
    assert all(len(r & t) <= 1 for r, t in combinations(rows.values(), 2))
    cases = 0
    for choice in product(range(-1, 4), repeat=3):
        picked = [rows[p, j] for p, j in enumerate(choice) if j >= 0]
        d = Counter(x for row in picked for x in row)
        shared = sum(x for x in d.values() if x >= 2)
        assert shared <= 2*(4*len(picked)-len(d))
        groups = [{x for x in row if d[x] == 1} for row in picked]
        assert sum(map(len, groups)) + shared == 4*len(picked)
        assert not any(r & t for r, t in combinations(groups, 2))
        cases += 1
    return cases


def matched_vector():
    # Two left blocks of length 4 and four chunks of length 3.
    # Two rank indices. Four additional private bits. Column 0 uses
    # identity for both ranks and column 1 switches with the rank.
    edges = [(p, j, p, 2+(p ^ j)) for p in range(2) for j in range(2)]
    sizes = (4, 4, 3, 3, 3, 3, 1, 1, 1, 1)
    masks = tuple(1 << (2*i) for i in range(4))

    def wire(c):
        out, required = [], 0
        for p in range(2):
            out.extend([c[p] >= 1, c[p] >= 4])
        for r in range(4):
            out.append(c[2+r] >= 1)
        for i, (p, j, v, w) in enumerate(edges):
            signals = [c[p] >= 2+j, c[2+v] >= 2+j, c[2+w] >= 2+j, c[6+i]]
            # OR of the two rank wires (threshold one), then with the
            # private bit and left rank. Keep all comparison outputs.
            a = signals.pop()
            for b in signals:
                out.append(a & b)
                a |= b
            out.append(a)
            if a:
                required |= masks[i]
        assert len(out) == sum(sizes)
        value = sum(b << i for i, b in enumerate(out))
        return value | (value << sum(sizes)), required

    cube = {}
    steps = high = breaks = total = 0
    for c in product(*(range(t+1) for t in sizes)):
        word, on = wire(c)
        assert word.bit_count() == 2*sum(c)
        total += prod(comb(n, u) for n, u in zip(sizes, c))
        accepted = on == sum(masks)
        high += accepted
        for k, u in enumerate(c):
            if not u:
                continue
            sub, low = cube[c[:k]+(u-1,)+c[k+1:]]
            assert sub | word == word and (sub ^ word).bit_count() == 2
            steps += 1
            if k >= 2 or not accepted:
                continue
            forced = [2+j for i, (p, j, v, w) in enumerate(edges) if p == k
                      and not c[6+i] and c[2+v] < 2+j and c[2+w] < 2+j]
            assert (low != on) == (u == max(forced, default=0))
            if low != on:
                assert low ^ on == masks[2*k+u-2]
                breaks += 1
        cube[c] = word, on
    assert total == 1 << sum(sizes)
    return len(cube), steps, high, breaks


def support_caps():
    # Distinguish the affine family from the larger-row construction.
    cases = 0
    for s in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        b = s*s
        k = 9*b
        for p in range(b):
            a, c = divmod(p, s)
            chunks_used = {x*s+(a*x+c) % s for x in range(s)}
            assert b+len(chunks_used)*(8*s) == k
            assert 2*b < k <= 100*b
            cases += 1
    return cases


def central():
    # Constants from the growing family. Validate sizes and budgets.
    L, A = 2**14, 2**22
    for ell in range(4, 84):
        s = 2**ell
        b = A*s*s
        P = b*b+8*L*b*s*s+b*s*ell
        assert 16*P <= 17*b*b and P >= b*b
        assert b+8*s*s+ell <= 2*b
        assert 6*s+s <= 7*s < 8*s
        assert 2*(3*s//4-s//8) > s
        assert 16*(P*32-4*b*b) >= 32*8*P  # (lambda-1/32)*b^2/2 >= P/16
    return 80


if __name__ == "__main__":
    print("chunk sets", sum(chunks(s) for s in [2, 3]))
    print("incidence selections", incidence())
    print("vectors, steps, high, breaks", matched_vector())
    print("size checks", central())
    print("affine row supports", support_caps())
