"""Exact checks for local.md, with a projection onto one row per fine state."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

edges = [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5), (3, 6)]
tree = ((0, (((1, 5), 2), (3, 6))), 4)
bits = [0, 4, 5, 6]
t, h = Q(1, 16), Q(1, 2)
K = 3
stats = Counter()


def letter(v, d, x):
    # Coefficient after rescaling by t^-d in the proof.
    return Q((-1)**((v+d)*x), 256**d) if d else Q(1)


def contacts(v, d):
    return tuple(i for i, e in enumerate(edges) if d and v in e)


def combine(left, right):
    # A state lists (set of incident edges, capped weight) per open component.
    # The only common edge of the two pieces is the joining edge.
    a, b = left[0], right[0]
    joint, = a & b
    out = a ^ b
    ans = {}
    for i, j in product(left[1], right[1]):
        joined = []
        value = 0
        has = False
        for group, k in i+j:
            if joint in group:
                has = True
                value += k
                joined.extend(e for e in group if e != joint)
        groups = [(g, k) for g, k in i+j if joint not in g]
        if joined:
            groups.append((tuple(sorted(joined)), min(value, K)))
        closed = int(has and not joined)
        ans[i, j] = tuple(sorted(groups)), closed, not closed or value >= K
    return out, ans


def typ(state):
    return tuple(g for g, _ in state)


def cap(state):
    return sum(k for _, k in state)


def build(node, word):
    # Store the scalar weights W, squared norms of unnormalized rows M
    # and inner products of those rows with the query B. This avoids
    # floating point even for the orthogonal changes of basis.
    W, M, B = Counter(), Counter(), Counter()
    if isinstance(node, int):
        v = node
        for d in range(3):
            s = ((contacts(v, d), d),) if d else ()
            W[typ(s)] += (t/h)**(2*d)
            if v == 4 and d == 0:
                continue  # Eliminate the constant and require a mark at this site.
            M[s] += sum(letter(v, d, x)**2 for x in range(2 if v in bits and d else 1))
            B[s] += letter(v, d, word.get(v, 0))*t**d
        return set(contacts(v, 1)), M, W, B, energies(M, W, B)
    left, right = (build(c, word) for c in node)
    _, U, L, C, X = left
    _, V, R, D, Y = right
    out, table = combine(left, right)
    # Coarse weights include rejected closures. Include formal states
    # for types with no accepted configuration using a dummy weight K.
    coarse = lambda g: tuple((i, K) for i in g)
    _, coarse_table = combine((left[0], list(map(coarse, L))),
                              (right[0], list(map(coarse, R))))
    for (i, j), (s, c, _) in coarse_table.items():
        W[typ(s)] += L[typ(i)]*R[typ(j)]*h**(2*K*c)
    for (i, j), (s, c, ok) in table.items():
        if not ok:
            stats['rejected'] += 1
            continue
        assert cap(i)+cap(j)-cap(s) >= K*c
        M[s] += U[i]*V[j]
        B[s] += C[i]*D[j]
        stats['two_open'] += len(s) == 2
    Z = energies(M, W, B)
    for g, w in W.items():
        upper, inherited, gap, atten = Q(0), Q(0), Q(0), Q(0)
        values = []
        for (i, j), (s, c, _) in coarse_table.items():
            if typ(s) != g:
                continue
            x, y = X[typ(i)], Y[typ(j)]
            p = L[typ(i)]*R[typ(j)]*h**(2*K*c)/w
            upper += p*x*y
            inherited += p*((1-x*x)+x*x*(1-y*y))
            values.append((p, x*y))
        for (i, j), (s, c, ok) in table.items():
            if typ(s) != g:
                continue
            weight = U[i]*V[j]
            raw = (C[i]*D[j])**2 / (w*weight*h**(2*(cap(i)+cap(j)-K*c)))
            if not ok:
                atten += raw
                continue
            y = C[i]*D[j]/weight
            atten += raw-weight*y*y/(w*h**(2*cap(s)))
            gap += weight*(y-B[s]/M[s])**2/(w*h**(2*cap(s)))
        assert atten >= 0 and gap >= 0 and gap+atten == upper-Z[g]
        variance = sum(p*(v-upper)**2 for p, v in values)
        assert inherited+variance+(gap+atten)*(upper+Z[g]) == 1-Z[g]**2
        stats['type_checks'] += 1
        stats['projection_loss'] += gap > 0
    return out, M, W, B, Z


def energies(M, W, B):
    z = Counter()
    for s in M:
        z[typ(s)] += B[s]**2 / (M[s]*W[typ(s)]*h**(2*cap(s)))
    assert all(0 <= a <= 1 for a in z.values())
    return z


def valid(d):
    active = {i for i, j in enumerate(d) if j}
    while active:
        seen = {active.pop()}
        while True:
            extra = {i for e in edges if seen.intersection(e) for i in e if i in active}
            if not extra:
                break
            active -= extra
            seen |= extra
        if sum(d[i] for i in seen) < K:
            return False
    return True


def check():
    assignments = [d for d in product(range(3), repeat=7) if d[4] and valid(d)]
    for x in product(range(2), repeat=len(bits)):
        word = dict(zip(bits, x))
        _, mass, weight, mean, z = build(tree, word)
        # The final row has its actual coefficient norm, including
        # the root weight from undoing the normalization.
        v = mean[()]
        a = mass[()]*weight[()]
        assert 0 <= a <= 1 and v*v == a*z[()]
        assert 1-v**4 == (1-z[()]**2)+(1-a*a)*z[()]**2
        assert v == sum(prod(letter(i, d[i], word.get(i, 0))*t**d[i] for i in range(7))
                        for d in assignments)
        assert mass[()] < Q(1, 4) and weight[()] < 2
        for sign in (1, -1):
            assert 2*(1+sign*v)**2 + (1-v**2)**2 + 1-v**4 == 4*(1+sign*v)
    assert all(stats[x] for x in ['two_open', 'rejected', 'projection_loss'])
    print("words", 2**len(bits), "contributing marks", len(assignments))
    print(dict(stats))


if __name__ == "__main__":
    check()
