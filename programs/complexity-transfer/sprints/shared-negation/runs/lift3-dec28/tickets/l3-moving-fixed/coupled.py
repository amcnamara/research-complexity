"""Small incidence menus after quotienting, with unknown activation order."""
from collections import Counter
from itertools import product
from hidden import close, span, propagate

counts = Counter()


def verify(menus, n, seed):
    # Lists include idle activity.  Test (11) with free permissions
    # after projecting them away, then every independent active choice.
    for i, menu in enumerate(menus):
        rest = span([x for j, L in enumerate(menus) if i != j for x in L])
        assert all(x in rest for x in menu)
    F = [1 << i for i in range(n+1)]
    assert len(span(sum(menus, []))) == 2**(n+1)
    for columns in product(*menus):
        k = sum(bool(x) for x in columns)
        if len(span(columns)) != 2**k:
            assert not seed
            counts['dependent outside first law'] += 1
            continue
        counts['seeded' if seed else 'oriented'] += 1
        for salt in [0, 3, 9]:
            s = [(x*salt + i*salt) % (2 << n) for i, x in enumerate(columns)]
            lists = [{b, x ^ b} for b, x in zip(s, columns)]
            t = 0
            for b in s:
                t ^= b
            answer = [{b} for b in s]
            if propagate(lists, t, F) != answer:
                counts['stalled actual checks'] += 1
            assert close(lists, t, F)[0] == answer
            counts['resolved'] += 1


def cuts():
    # H a four-cycle. Test both orders of incidence options.
    n = 4
    for both in (False, True):
        axes = [{i} for i in range(2*n)]
        for e in range(n):
            for v in (e, (e+1) % n):
                i, j = sorted([2*v, 2*e+1])
                axes[i].add(j)
                if both:
                    axes[j].add(i)
        for mask in range(1, (1 << (2*n))-1):
            a, b = (set().union(*(axes[i] for i in range(2*n) if
                                  (mask >> i) & 1 == bit)) for bit in [0,1])
            split = sum(((mask >> (2*e)) ^ (mask >> (2*((e+1) % n)))) & 1
                        for e in range(n))
            assert len(a & b) * 2 >= split
            counts['cuts'] += 1


if __name__ == '__main__':
    # H a path of length two, first edge distinguished.
    A = []
    for i in range(5):
        d = 1 << i
        L = [d] + [d ^ (1 << j) for j in range(5) if abs(i-j) == 1]
        A.append([0] + L + ([x ^ 32 for x in L] if i <= 2 else []))
    verify(A, 5, False)
    # Two parallel H edges. An even cycle with three extra bits.
    C = []
    for i in range(4):
        x = 1 << i
        opts = [x, x ^ (1 << ((i+1) % 4)), x ^ (1 << ((i+3) % 4))]
        C.append([0] + opts + ([q ^ 16 for q in opts] if i < 3 else []))
    verify(C, 4, False)
    assert counts['stalled actual checks'] > 0
    B = [[0,1,2,4,9], [0,3,5,7]]
    for i in range(5):
        d = 8 << i
        B.append([0,d] + ([d ^ (d << 1)] if i < 4 else []))
    verify(B, 7, True)
    cuts()
    assert 2**38 + 1 + 4816*1201 < 2**40
    print(dict(counts))
