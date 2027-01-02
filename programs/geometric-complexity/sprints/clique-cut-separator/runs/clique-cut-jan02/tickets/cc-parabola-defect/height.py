"""Integer checks. Each word and score is in units of six."""
from itertools import combinations, product
from collections import Counter


def bits(n):
    return list(product((0, 1), repeat=n))


def box(a, b):
    return [tuple(b[i] if k else a[i] for i, k in enumerate(v)) for v in bits(3)]


even = [0, 3, 5, 6]
odd = [1, 2, 4, 7]
t0 = (0, 2, 4)
t1 = (6, 7, 8)
opposite = (1, 3, 5)
corners = box(t0, opposite)
J = [corners[i] for i in even[1:]]
shift = 4096


def pairs(law):
    return Counter(frozenset((i, j)) for e in law for i, j in combinations(e, 2))


def old(e):
    return 6*(len(set(t0) & set(e))-2)


def score(i, e):
    return -6*sum(set((i, j, k)) == set(t0) for j, k in combinations(e, 2)
                  if i != j and i != k) - 18*int(i not in e)


def support(n, law):
    initial = max(0, sum(map(old, law)))
    adjusted = initial+max(sum(score(i, e) for e in law) for i in range(n))
    m = len(law)
    p = [sum(i in e for e in law) for i in range(n)]
    distance = sum(min(s, m-s) for s in p)
    return initial, adjusted-shift*distance


def comparison_laws():
    test = (9, 10, 11)
    for x in bits(3):
        colors = [0]*6+[1]*3+list(x)
        if x == (1, 1, 1):
            law = box(test, t0)[1:-1]
        elif x == (0, 0, 0):
            law = box(test, t1)[1:-1]+box(t1, t0)[1:-1]
        else:
            law = [test]
        law += [box(t0, t1)[1]]*(12-len(law))
        mono = lambda e: len({colors[i] for i in e}) == 1
        assert not any(map(mono, law)) and mono(t0)
        yield law, colors


def trades():
    a = [corners[i] for i in even]
    b = [corners[i] for i in odd]
    assert pairs(a) == pairs(b)
    assert [sum(max(0, old(e)) for e in u) for u in (a, b)] == [6, 0]
    assert support(6, a) == support(6, b)
    assert all(support(6, [e])[1] == 0 for e in combinations(range(6), 3))
    # A segment comparing labels 0 and 1 has a strictly positive drop for both laws.
    for u in (a, b):
        levels = [int(0 in e)-int(1 in e) for e in u]
        assert sum(max(0, v) for v in levels)-max(0, sum(levels)) == 2
    count = 0
    for mu, x in comparison_laws():
        left = 12*(2*J+[t0])+mu
        right = 12*(J+b)+mu
        assert pairs(left) == pairs(right)
        assert support(12, left) == support(12, right)
        # The restored monochromatic mass is one, in units of twelve.
        restored = 12*[t0]+mu
        assert sum(len({x[i] for i in e}) == 1 for e in restored) == 12
        for u in (left, right):
            assert sum(support(12, [e])[1] for e in u) == 0
        count += 1
    return support(6, a), count


def all_pure():
    n = 6
    E = list(combinations(range(n), 3))
    edge = list(combinations(range(n), 2))
    # For active mismatches at i pay g_i plus linear functions of earlier bits.
    # Negative slopes become nonnegative coefficients on (1-a_j).
    checked = 0
    for sign, r, x in product((0, 1), range(n), [None]+bits(n)):
        b = {}
        for i, j in edge:
            loss = 0 if x is None else 2-3*int(x[i] != x[j])
            q = sign*(3*(int(i in t0)+int(j in t0))-4)
            q += -6+9*int(r in (i, j))-6*int({r, i, j} == set(t0))
            b[i, j] = loss-q
        for p in bits(n):
            base = sum(b[i, j]*p[i]*p[j] for i, j in edge)
            excess = sum(p)-3
            lam = (1 if excess > 0 else -1)*abs(base) if excess else 0
            base += lam*excess
            assert base >= 0
            cells = []
            for i in range(n):
                s = 1-2*p[i]
                slopes = [s*b[j, i] for j in range(i)]
                const = shift+s*(lam+sum(b[i, j]*p[j] for j in range(i+1, n)))
                const += sum(min(0, a) for a in slopes)
                assert const >= 0
                cells.append((const, slopes))
            for e in E:
                calc = base
                for i, (const, slopes) in enumerate(cells):
                    if (i in e) != p[i]:
                        calc += const
                        for j, a in enumerate(slopes):
                            if (j in e) == (a > 0):
                                calc += abs(a)
                word = 6*int(x is not None and len({x[i] for i in e}) == 1)
                dist = sum((i in e) != p[i] for i in range(n))
                assert calc == word-sign*old(e)-score(r, e)+shift*dist
                checked += 1
    return checked


if __name__ == "__main__":
    print("parity heights, doubled comparisons", trades())
    print("pure entries", all_pure())
