"""Exact checks including bit strings which represent no label."""
from itertools import product, combinations
from collections import Counter


def weights(law):
    P = Counter()
    for t in law:
        P.update(combinations(sorted(t), 2))
    return P


def corners(a, b):
    return [tuple(b[j] if k else a[j] for j, k in enumerate(bits))
            for bits in product(range(2), repeat=3)]


def exchange(t, base):
    # Six mixed corners plus base. The three corners with one
    # label from t are present twice after reversal.
    box = corners(base, t)
    old = [base]+box[1:-1]
    new = [t]+2*[box[j] for j in (1, 2, 4)]
    assert weights(old) == weights(new)
    return new


def doubled():
    base, second = (0, 1, 2), (3, 4, 5)
    other = (6, 7, 8)
    J = [corners(base, other)[i] for i in (3, 5, 6)]
    P = list(product((9, 10), (11, 12), (13, 14)))
    pad = corners(base, second)[1]
    distinct = set()
    for x in product((0, 1), repeat=6):
        old = (12*len(P))*(J+J)
        new = list(old)
        for e in P:
            bits = [x[i-9] for i in e]
            if sum(bits) == 3:
                row = corners(base, e)[1:-1]
                repl = exchange(e, base)
            elif sum(bits) == 0:
                row = corners(base, second)[1:-1]+corners(second, e)[1:-1]
                repl = exchange(second, base)[1:]+exchange(e, second)
            else:
                row = [e]
                repl = [e, base]
            old += [base]+row+[pad]*(12-len(row))
            new += repl+[pad]*(12-len(row))
        w = weights(new)
        assert weights(old) == w
        assert [e for e in new if sum(i >= 9 for i in e) >= 2] == P
        free = {jk: c for jk, c in w.items() if min(jk) >= 9}
        assert free == weights(P)
        distinct.add(tuple(sorted(w.items())))
    return len(distinct)


def incidence(e, v):
    return [int(i in e)*v for i in range(6)]


def columns():
    count = wrong = 0
    for e in product((0, 1), (2, 3), (4, 5)):
        # Background on all triples, in arbitrary integral units.
        measure = e[0] ^ 1
        for base, mass in ((10**40, 1), (1, 10**40)):
            p = [base*10 + q for q in incidence(e, mass)]
            phat = [q-p[measure] for q in p]
            assert phat == incidence(e, mass)
            # Within a pair use 00 or 11. All four strings are independent choices.
            sigma = [2*(i % 2)-1 for i in e]
            for choices in product((-1, 1), repeat=6):
                z = [choices[2*i:2*i+2] for i in range(3)]
                r = [2*i+int(z[i] == (1, 1)) for i in range(3)]
                miss = [[b for b in range(2) if z[i][b] != sigma[i]] for i in range(3)]
                D = sum(mass*len(M)*2 for M in miss)
                spare = D-sum(mass*len(M) for M in miss)
                assert spare >= 0
                wrong += sum(len(v) for v in miss)
                for x in [None, *product((0, 1), repeat=6)]:
                    def cut(i, j):
                        return int(x is not None and x[i] != x[j])

                    def mono(t):
                        return int(x is not None and len({x[j] for j in t}) == 1)

                    paid = 2*(spare+mass*mono(r))
                    for j, k in combinations(range(3), 2):
                        d = (cut(r[j], r[k])-cut(e[j], r[k]),
                             cut(e[j], r[k])-cut(e[j], e[k]))
                        for u, diff in zip((j, k), d):
                            assert miss[u] or diff == 0
                            for bit in miss[u]:
                                term = 1+int(bit == miss[u][0])*diff
                                assert term >= 0
                                paid += mass*term
                    assert paid == 2*(D+mass*mono(e))
                    count += 1
    return count, wrong


if __name__ == "__main__":
    print("64 doubled laws, distinct profiles", doubled())
    print("columns and missed bits", columns())
    # A legitimate endpoint can give a negative extracted incidence.
    p = incidence((0, 2, 4), 1)
    assert min(q-p[0] for q in p) == -1
