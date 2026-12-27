"""The 'ends' example of tables.py expanded with only two name slots.

Entry (i,j) of a truth table is a bit vector over ALL labelled E. Bit k
corresponds to the table with row-major integer k. Only sizes 1..4 are used.
"""

from functools import reduce
from operator import and_, or_
from tables import pin_answers


def ends(n, pin):
    x, y = 0, 1
    args = [(i, j) for i in range(n) for j in range(n)]
    ones = (1 << (1 << (n*n))) - 1
    # The kth bit of a table is one on alternating runs of length 2**k.
    planes = [(ones // ((1 << (1 << k)) + 1)) << (1 << k) for k in range(n*n)]
    word = [pin] + [i for i in range(n) if i != pin]
    arcs = set(zip(word, word[1:]))

    def E(i, j): return [planes[n*a[i] + a[j]] for a in args]
    def T(i, j): return [ones if (a[i], a[j]) in arcs else 0 for a in args]
    def equal(i, j): return [ones if a[i] == a[j] else 0 for a in args]
    def both(*ps): return [reduce(and_, v) for v in zip(*ps, strict=True)]
    def either(*ps): return [reduce(or_, v) for v in zip(*ps, strict=True)]
    def neg(p): return [v ^ ones for v in p]
    def imp(p, q): return either(neg(p), q)
    def iff(p, q): return both(imp(p, q), imp(q, p))
    def ex(i, p):
        by_other = [reduce(or_, (p[k] for k, a in enumerate(args) if a[1-i] == b))
                    for b in range(n)]
        return [by_other[a[1-i]] for a in args]

    def all2(p): return neg(ex(x, ex(y, neg(p))))
    def L(i): return E(i, i)
    def R(i): return neg(L(i))
    def F(i): return neg(ex(1-i, T(1-i, i)))
    def B(i): return both(R(i), ex(1-i, both(F(1-i), E(1-i, i))))
    def lt(s, i, j): return both(s(i), s(j), neg(equal(i, j)), E(i, j))
    def after(s, p, i): return ex(1-i, both(p(1-i), lt(s, 1-i, i)))
    def before(s, p, i): return ex(1-i, both(p(1-i), lt(s, i, 1-i)))
    def C(i, k):
        return L(i) if not k else ex(1-i, both(lt(L, 1-i, i), C(1-i, k-1)))
    def bit(i, k):
        return ex(1-i, both(E(i, 1-i), C(1-i, k), neg(C(1-i, k+1))))
    def pinned(k): return ex(y, both(B(y), bit(y, k)))
    def some_pair(p): return ex(x, ex(y, both(L(x), R(y), E(x, y), p)))

    guard = both(ex(x, R(x)), ex(x, both(L(x), F(x))))
    checks = [
        neg(ex(x, both(L(x), neg(ex(y, both(R(y), E(x, y))))))),
        neg(ex(y, both(R(y), neg(ex(x, both(L(x), E(x, y))))))),
        all2(imp(both(B(x), B(y)), equal(x, y))),
        all2(imp(both(L(x), B(y), E(x, y)), F(x))),
    ]
    for side, marker in ((L, F), (R, B)):
        checks.append(all2(imp(both(side(x), side(y), neg(equal(x, y))),
                               iff(E(x, y), neg(E(y, x))))))
        checks.append(all2(imp(both(after(side, marker, x), lt(side, x, y)),
                               after(side, marker, y))))

    next_x = both(after(L, F, x), neg(ex(y, both(after(L, F, y), lt(L, y, x)))))
    prev_y = both(before(R, B, y), neg(ex(x, both(before(R, B, x), lt(R, y, x)))))
    big = ex(x, C(x, 1))
    checks.append(imp(big, both(
        all2(imp(both(R(y), C(x, 2)), neg(E(y, x)))),
        iff(pinned(0), some_pair(either(next_x, prev_y))),
        iff(pinned(1), some_pair(neg(bit(y, 0)))),
        pinned(1))))
    checks.append(imp(neg(big), all2(imp(both(R(y), L(x)), neg(E(y, x))))))
    sentence = both(guard, neg(both(*checks)))
    assert len(set(sentence)) == 1  # Closed in both name slots.
    return sentence[0]


if __name__ == "__main__":
    for n in range(1, 5):
        actual = [ends(n, a) for a in range(n)]
        expected = [bytearray((2**(n*n)+7)//8) for _ in range(n)]
        for table in range(2**(n*n)):
            for a in pin_answers(n, table, False):
                expected[a][table//8] |= 1 << (table % 8)
        assert actual == [int.from_bytes(row, "little") for row in expected]
        print(n, "table/start checks", n*2**(n*n), "support", reduce(or_, actual).bit_count())
