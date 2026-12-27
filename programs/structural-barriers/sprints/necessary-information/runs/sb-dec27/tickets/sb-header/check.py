"""Finite checks of the displayed constructions. Only the standard library is used."""
from itertools import combinations, permutations, product


def endpoint():
    legal = 0
    for size in (2, 4, 8):
        symbols = range(1, size + 1)
        for t in (1, 2, 3):
            for x in product(symbols, repeat=t):
                for u, h, i in product(range(t), range(size + 1), symbols):
                    if x[u] != i:
                        label = h or x[u]
                        assert (label == i) == (h == i)
                        legal += 1
            start = (1,) * t
            witnesses = [(start, (0, 2))]
            for u in range(t):
                word = start[:u] + (2,) + start[u + 1:]
                witnesses.append((word, (u, 1)))
            assert len(witnesses) == t + 1
            for r, (x, (u, i)) in enumerate(witnesses):
                assert x[u] != i
                assert all(w[u] == i for w, _ in witnesses[:r])
            for a, b in combinations(symbols, 2):
                assert all(a != i or b != i for i in symbols)
                patterns = {tuple(h == i for i in symbols) for h in range(size + 1)}
                assert len(patterns) == size + 1
    print("endpoint legal tests", legal)


def fixed_order():
    count = 0
    for m in (1, 2, 3):
        for order in permutations(range(2 * m + 2)):
            left, right = order[-2:]
            for x, y, same in ((left, right, order[:m]), (right, left, order[m:-2])):
                lost = [{x, v} for v in same]
                assert all(x in S and y not in S for S in lost)
                assert {min(S, key=order.index) for S in lost} == set(same)
                count += 1
    print("fixed-order children", count)


def crossing():
    comparisons = 0
    for n in range(1, 33):
        # One canonical ordering suffices up to renaming endpoints.
        rows = []
        for i in range(n):
            for a, b in product((0, 1), repeat=2):
                if a != b or (i == 0 and not a) or (i == n - 1 and a):
                    rows.append((i, [1] * (2 * i) + [a, b] + [0] * (2 * (n - 1 - i))))
        assert len(rows) == 2 * n + 2
        for (i, V), (j, W) in combinations(rows, 2):
            if i == j:
                assert V[2*i:2*i+2] != W[2*i:2*i+2]
            else:
                a = V.index(0, 2*i, 2*i+2)
                b = W.index(1, 2*j, 2*j+2)
                assert V[a] == V[b] == 0 and W[a] == W[b] == 1
            comparisons += 1
    print("common-question comparisons", comparisons)


def sampling():
    count = 0
    for h in range(1, 65):
        for a in range(1, h + 1):
            c = a
            # The relaxed necessary range c < h log2(2h/a).
            while 2**c * a**h < (2*h)**h:
                assert 2**(6*h) * a**a * (2*h - a)**c >= (2*h)**(c + a)
                count += 1
                c += 1
    print("exact sampling inequalities", count)


def removal():
    # Identity incidence on 33 suppliers. Q permits an ordered pair of
    # the first 16 with prescribed opposite bits, and all 17 later positions
    # with arbitrary bits. Test a particular removal and the entire residue.
    R, p = 33, 28
    H = 2
    assert (2**(H-1)) * p < 2*R <= (2**H) * p
    assert 2 * 16 > p
    assert (H * R + p - 1) // p == 3  # band (33/4, 33/2]
    # The two forced blocks have counts (1,1). 2 * 2^(-1/3) > 1.
    assert 2**3 > 2
    # For every surviving rank > 14, a balanced split is available.
    for m in range(15, 18):
        j = int(2 * m <= R)
        h = (2 * H * R + (2**j) * p - 1) // ((2**j) * p)
        assert m // 2 >= h and (m + 1) // 2 <= p // 2
    # A public list of the four bit positions and their complements.
    tables = [[((x >> j) & 1) ^ b for x in range(16)]
              for j, b in product(range(4), (0, 1))]

    # First split 8 versus 9, then distinguish positions inside each child.
    # The reader sees a 3-bit table number and a label, regardless of leaf.
    first = [0] * 16 + list(range(8)) + list(range(16, 25))
    assert max(first) < 2**p
    def report(x, tab, word):
        leaf = first[x]
        offset = leaf if leaf < 16 else 8 + (leaf - 16)
        return (tab << 1) + ((word >> offset) & 1)

    def read(index, z):
        return tables[index >> 1][z] if z < 16 else index & 1

    for a, b in permutations(range(16), 2):
        tab = next(i for i, V in enumerate(tables) if V[a] == 0 and V[b] == 1)
        for word in (0, 2**17-1):
            assert read(report(a, tab, word), a) == 0
            assert read(report(b, tab, word), b) == 1
    for word in range(2**17):
        for x in range(16, 33):
            index = report(x, word % 8, word)
            assert read(index, x) == int(bool(word & (1 << (x - 16))))
    print("removed ordered pairs, residual tables", 16 * 15, 2**17)


def menus():
    tested = 0
    # h=8, one fixed menu of two reports, three disjoint 2-sets
    # and two leftover symbols. Every pattern pair on each set is allowed.
    words = list(product(range(4), repeat=3))
    for menus_per_set in product(combinations(range(4), 2), repeat=3):
        allowed = 4 * sum(all(v in S for v, S in zip(w, menus_per_set))
                          for w in words)
        assert allowed == 2**(2 + 3)
        tested += 1
    print("menu products", tested)


def budgets():
    for j in range(2, 81):
        for h, bits in ((2**j, j-1), (2**(2*j), j)):
            t = (h**3 + bits**4 - 1) // bits**4
            p = t * bits
            # R=ceil(p^(4/3)), checked without floating point.
            lo, hi = 0, 1 << ((4 * p.bit_length() + 2) // 3)
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if mid**3 >= p**4:
                    hi = mid
                else:
                    lo = mid
            assert (hi - 1)**3 < p**4 <= hi**3 < (p + 1)**4
            assert hi >= t * h
    print("rounded budgets", 2 * 79)


if __name__ == "__main__":
    endpoint()
    fixed_order()
    crossing()
    sampling()
    removal()
    menus()
    budgets()
