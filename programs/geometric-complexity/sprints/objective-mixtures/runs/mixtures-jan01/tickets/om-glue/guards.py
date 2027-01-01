"""Integer checks on prescribed uniform-pair mixtures. No fitting to a grid."""
from itertools import combinations, permutations, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def wires(raw, column=False):
    # Small fixed comparator network. The asymptotic proof uses AKS.
    a, terms = list(raw), []
    for k in reversed(range(1, len(a))):
        for h in range(k):
            x, y = a[h:h+2]
            terms.extend((max(y-x, 0), max(x-y, 0)) if column else
                         (max(x-y, 0), max(y-x, 0)))
            a[h:h+2] = min(x, y), max(x, y)
    assert a == sorted(raw)
    assert all(v >= 0 for v in terms)
    return a, terms


def cross(A, m, scale):
    left = [sum(A[j*m:(j+1)*m]) for j in range(m)]
    right = [m*scale-sum(A[l::m]) for l in range(m)]
    parts, shifted, loss = [], [], {}
    for scores in (left, right):
        ordered, row = wires(scores)
        shifted += [v+scale*j for j, v in enumerate(ordered)]
        parts.append(row)
        # Every vertex of the respective negative bank, ties included.
        for perm in permutations(range(m)):
            check = dot(ordered, range(m))-dot(scores, perm)
            assert check == dot(row, wires(perm, True)[1]) >= 0
    values, last = wires(shifted)
    prefix = [sum(values[:j])-scale*comb(j, 2) for j in range(2*m+1)]
    assert min(prefix) >= 0
    for bits in product((0, 1), repeat=2*m):
        b, x = bits[:m], bits[m:]
        value, both = 0, []
        for row, bank in zip(parts, (b, x), strict=True):
            order, col = wires([1-y for y in bank], True)
            both += order
            value += dot(row, col)
        value += dot(last, wires(both, True)[1]) + prefix[sum(bits)]
        direct = sum(A[i*m+j]*g(2+b[i]-x[j]) +
                     (scale-A[i*m+j])*g(1+b[i]-x[j])
                     for i in range(m) for j in range(m))
        assert value == direct >= 0
        loss[b, x] = value
    return loss


def mixture_checks():
    t, m = 10, 2
    choices = [sum(1 << j for j in sub) for sub in combinations(range(t), t//2)]
    Z, whole = len(choices), (1 << t)-1
    guards = {}
    for s, a in product(range(t+1), range(3)):
        guards[s, a] = sum(g(a+(u & ((1 << s)-1)).bit_count()) for u in choices)
        if s >= 2:
            assert 32*guards[s, a] >= Z*(s+1)
    rows = [(choices[0], choices[-1], choices[2], choices[2]),
            (choices[14], choices[23], choices[143], choices[212]),
            (choices[2],)*4]
    rows.append(tuple(whole ^ u for u in rows[0]))
    checks = 0
    for sample in ([rows[0]], [rows[1]], [rows[2]], rows[:3], [rows[0], rows[3]]):
        scale = len(sample)
        M = m*m*scale
        masks = [u | 1 << (t+h//m) | 1 << (t+m+h % m)
                 for row in sample for h, u in enumerate(row)]
        assert all(u.bit_count() == 7 for u in masks)
        one = [cross([sum(row[h] >> i & 1 for row in sample)
                      for h in range(m*m)], m, scale) for i in range(t)]
        marginals = [sum(u >> i & 1 for u in masks) for i in range(t)]
        for word in range(1 << (t+2*m)):
            I = word & whole
            s = I.bit_count()
            b = tuple(word >> (t+i) & 1 for i in range(m))
            x = tuple(1-(word >> (t+m+i) & 1) for i in range(m))
            hits = [(u & word).bit_count() for u in masks]
            pair = sum(comb(j, 2) for j in hits)
            linear = sum(hits)
            assert sum(g(j+1) for j in hits) == pair
            assert sum(g(j+2) for j in hits) == pair + linear
            for a in range(3):
                fixed = M*32*guards[s, a]
                if s == 0:
                    rest = scale*sum(g(1+i-j) for i in b for j in x)
                elif s == 1:
                    rest = one[I.bit_length()-1][b, x]
                else:
                    fixed -= (s+1)*M*Z
                    assert fixed >= 0
                    rest = sum(M-marginals[i] for i in range(t) if I >> i & 1)
                    rest += 2*M-scale*m*(sum(b)+m-sum(x))
                    rest += pair
                direct = M*32*guards[s, a]+Z*sum(g(j) for j in hits)
                assert direct == fixed + Z*rest
                checks += 1
    return checks


def order_checks():
    m = 3
    perms = list(permutations(range(m)))
    prefixes = []
    for left, right in product(perms, repeat=2):
        masks = tuple(int(j > l) for j in left for l in right)
        for rev in (False, True):
            scores = tuple(sum(masks[j*m:(j+1)*m]) for j in range(m))
            scores += tuple(m-sum(masks[l::m]) for l in range(m))
            assert scores == left + tuple(1+j for j in right)
            for v in range(2*m+1):
                b = [int((2*j < v) != rev) for j in left]
                x = [int((2*l+1 < v) != rev) for l in right]
                assert all(g(1+(masks[i*m+j] ^ rev)+b[i]-x[j]) == 0
                           for i, j in product(range(m), repeat=2))
        prefixes.append(masks)
    assert len(set(prefixes)) == len(perms)**2
    # A boundary between two adjacent rank permutations has two winners
    # with all other vertices strictly losing, in one shared bank.
    ranks = (1, 1, 4)
    rows = wires(ranks)[1]
    losses = [dot(rows, wires(p, True)[1]) for p in perms]
    assert losses.count(0) == 2 and min(v for v in losses if v) > 0
    return len(prefixes), losses


if __name__ == "__main__":
    entries = sum(len(cross(A, 3, 1)) for A in product(range(2), repeat=9))
    print("cross, mixture, orders, boundary losses", entries, mixture_checks(), *order_checks())
