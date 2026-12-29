"""Exact finite controls of the mask identity and full off-law prices."""
from itertools import combinations, permutations, product
from math import prod


def bits(n):
    return product((0, 1), repeat=n)


def keeps(mask, color):
    return (mask & color).bit_count() % 2 == 0


def recover():
    # Every ordering, including adjacent and separated partners, variable
    # supports, the constant and all products. Also exercise a failed span.
    n = failures = 0
    for d in (1, 2, 3):
        for b in (2*d, 2*d+1):
            for colors in permutations(range(2*d+1), 2*d):
                if d == 3 and colors[0] != 0:
                    continue
                groups = [tuple(keeps(v, x) and keeps(v, y)
                                for x, y in zip(colors[::2], colors[1::2]))
                          for v in range(1, 2**b)]
                for needed in bits(d):
                    count = sum(all(t or not keep for t, keep in zip(group, needed))
                                for group in groups)
                    if count:
                        assert count % 2 == 1
                    else:
                        assert sum(needed) * 2 >= b
                    n += 1
    for b in range(1, 9):
        basis = [1 << i for i in range(b)]
        assert not any(all(keeps(v, x) for x in basis) for v in range(1, 2**b))
        failures += 1
    print("ordered pair supports, lost spanning monomials", n, failures)


def all_functions():
    # For d=3 test all 256 label functions. Choose one repeated block color
    # to admit arbitrary arity, and a second, genuinely spanning assignment.
    n = bad = 0
    for colors in [(1, 2, 3), (1, 2, 4), (5, 6, 7), (1, 1, 1)]:
        for f in bits(8):
            ok = True
            for i in range(8):
                total = sum(f[sum(i & (1 << j) for j, c in enumerate(colors) if keeps(v, c))]
                            for v in range(1, 8))
                ok &= (total % 2 == f[i])
                n += 1
            assert ok == (colors in ((1, 2, 3), (1, 1, 1)) or sum(f) % 2 == 0)
            bad += not ok
    print("all functions, losing an essential term", n, bad)


def switch(word, pairs):
    cur = {1}
    for i, j in pairs:
        cur = {b for a in cur for b in (0, 1)
               if (word[i] or a == b) and (word[j] or not b)}
    return cur


def brute(word, pairs):
    choices = [list(product(range(1+word[i]), range(1+word[j]))) for i, j in pairs]
    result = set()
    for paths in product(*choices):
        val = 1
        for a, b in paths:
            if a ^ b != val:
                break
            val = b
        else:
            result.add(val)
    return result


def syntax():
    n = 0
    for d in range(1, 6):
        pairs = [(2*j, 2*j+1) for j in range(d)]
        for word in bits(2*d):
            assert switch(word, pairs) == brute(word, pairs)
            n += 1
    assert switch((1, 0, 1, 1), [(0, 1), (2, 3)]) == {0, 1}
    print("permission path systems", n)


def value(m, k, l, w, z, p):
    t = l + (m-l+w)*z
    return (k+1)*((2*m+1)*((m+1)*l+w) + t) + p


def flags():
    count = 0
    for m, k in product((1, 2, 6), (1, 2, 7, 31, 127)):
        distinct = {}
        cap = value(m, k, m, m, 1, k)
        for l, w, z, p in product(range(m+1), range(m+1), range(2), range(k+1)):
            if (l, w) == (m, 0) and z != p % 2:
                continue
            a = value(m, k, l, w, z, p)
            assert 0 <= a <= cap
            assert distinct.setdefault(a, z) == z
            count += 1
    print("flag and parity states", count)


def off_law():
    # Two products of lengths two and one. The total answer is even parity.
    # Six classes of checks and one unused mark. Move every ordered partner.
    checks = list(combinations(range(4), 2))
    n = laws = 0
    # Colors in 5 dimensions. The first product has at most four sites.
    colors = [1, 2, 4, 8, 16, 7, 14]
    for order in permutations(range(6)):
        pairs = list(zip(order[::2], order[1::2]))
        owner = [next(j for j, c in enumerate(checks) if i % 4 in c and k % 4 in c)
                 for i, k in pairs]
        for word in bits(7):
            vals = [switch(word, g) for g in (pairs[:2], pairs[2:])]
            f = int(bool(vals[0] & vals[1]))
            lower, upper = [1]*6, [0]*6
            upper[checks.index((0, 2))] |= word[6]
            for (i, k), j in zip(pairs, owner):
                lower[j] &= word[i] | word[k]
                upper[j] |= word[i] & word[k]
            l, w = sum(lower), sum(upper)
            t = sum(x | f for x in lower) + sum(y & f for y in upper)
            assert t == l + (6-l+w)*f
            legal = all(word[i] + word[k] == 1 for i, k in pairs) and not word[6]
            assert legal == (l == 6 and w == 0)
            if legal:
                labels = [word[j] for i, j in pairs]
                assert f == (1 ^ (labels[0] & labels[1]) ^ labels[2])
                p = 0
                for v in range(1, 32):
                    s = [x if keeps(v, colors[i]) and keeps(v, colors[j]) else 0
                         for (i, j), x in zip(pairs, labels)]
                    p += 1 ^ (s[0] & s[1]) ^ s[2]
                assert p % 2 == f
                laws += 1
            n += 1
    print("full marked settings, legal", n, laws)


def outer():
    n = 0
    for T in range(1, 12):
        for a in range(T+1):
            for b in range(a+1):
                for M in (1, 31, 392):
                    for q in range(M+1):
                        for l, u in ((0, 0), (1, 0), (1, 1)):
                            result = []
                            for old in a, b:
                                first = T if l else old
                                last = old if u else 0
                                middle = M if u else q if l else 0
                                result.append(first + last + middle + l + u)
                            want = ([T+2+M+a, T+2+M+b] if u else
                                    [T+1+q]*2 if l else [a, b])
                            assert result == want
                            assert 0 <= result[1] <= result[0] <= 2*T + M + 2
                            n += 1
    print("outer masking scores", n)


def finite_optimum():
    # Universal XOR lists of proper retention sets on four independent bits.
    # Exhaust all lists modulo two. Repetitions cancel.
    n = 4
    full = (1 << n)-1
    tests = []
    for d in range(n):
        cases = [u for u in range(1 << n) if u.bit_count() <= d]
        rows = [sum(int((u & v) == u) << j for j, u in enumerate(cases)) for v in range(full)]
        best = full+1
        for family in range(1 << full):
            if family.bit_count() >= best:
                continue
            col = 0
            for i, row in enumerate(rows):
                if (family >> i) & 1:
                    col ^= row
            if col == (1 << len(cases))-1:
                best = family.bit_count()
        assert best == (1 << (d+1))-1
        tests.append(best)
    print("universal arbitrary proper masks at dimension four", tests)


if __name__ == "__main__":
    recover()
    all_functions()
    syntax()
    flags()
    off_law()
    outer()
    finite_optimum()
