"""Exact arithmetic checks for the projection, erasure and menu comparisons."""
from fractions import Fraction as F
from itertools import product, combinations
from math import ceil, log, sqrt


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def subsets(seq):
    for size in range(len(seq)+1):
        yield from combinations(seq, size)


def questions(y):
    """A signed orthonormal Hadamard system, ordered adaptively."""
    rows = [[F((-1)**((i & j).bit_count()), 2) for j in range(4)]
            for i in range(4)]
    first = rows[0]
    i = 1 if y[0] < 0 else 2
    second = rows[i]
    # A 3,4,5 rotation splits the tags based on earlier real replies.
    a, b = (rows[3-i], rows[3]) if y[1] <= 0 else (rows[3], rows[3-i])
    third = [(3*x+4*z)/5 for x, z in zip(a, b)]
    fourth = [(4*x-3*z)/5 for x, z in zip(a, b)]
    result = [first, second, third, fourth]
    assert all(dot(x, z) == int(i == j) for i, x in enumerate(result)
               for j, z in enumerate(result))
    return result


def replays():
    checked = fails = together = mixed = 0
    for y in product((-1, 0, 1), repeat=4):
        qs = questions(y)
        for length in (3, 4):
            rows = qs[:length]
            tags = {}
            for j in range(length):
                for e in range(4):
                    if sum(v[e]**2 for v in rows[:j+1]) > F(3, 4):
                        tags.setdefault(e, j)
            assert any(x == z for x, z in combinations(tags.values(), 2))
            seen = set()
            # Two rows each with two unknown labels or null.
            for theta in product((None, 0, 1), (None, 2, 3)):
                S = {e for e in theta if e is not None}
                for erased in subsets(sorted(S & set(tags))):
                    base = S - set(erased)
                    slots = tuple(i for i, e in enumerate(tags) if e in erased)
                    key = (tuple(sorted(base)), slots)
                    assert key not in seen
                    seen.add(key)
                    inserted = {tuple(tags)[i] for i in slots}
                    assert inserted | base == S
                    mu = 3
                    true = [mu*sum(v[e] for e in S) for v in rows]
                    def alternate(late):
                        return [mu*(sum(v[e] for e in base) +
                                    sum(v[e] for e in inserted if tags[e]+late <= j))
                                for j, v in enumerate(rows)]
                    w = [mu*sum(v[e] for e in erased if j < tags[e])
                         for j, v in enumerate(rows)]
                    val = sum(2*x*(yy-p)+x*x for x, yy, p in zip(w, y, true))
                    def cost(late):
                        return sum((yy-r)**2-(yy-p)**2
                                   for yy, p, r in zip(y, true, alternate(late)))
                    assert cost(0) == val
                    fails += (cost(1) != val)
                    together += len(set(tags[e] for e in erased)) < len(erased)
                    mixed += sum(x*x for x in w) != sum(
                        mu**2*v[e]**2 for e in erased
                        for j, v in enumerate(rows) if j < tags[e])
                    checked += 1
    assert fails and together and mixed
    return checked, fails, together, mixed


def erasure_energy():
    count = 0
    for y in product((-1, 1), repeat=4):
        rows = questions(y)
        for cuts in product((0, 1, 3, 4), repeat=4):
            cols = [tuple(row[e] if j < cuts[e] else 0 for j, row in enumerate(rows))
                    for e in range(4)]
            def square(indices):
                return sum(sum(cols[e][j] for e in indices)**2 for j in range(4))
            full = square(range(4))
            diag = sum(dot(c, c) for c in cols)
            for p in (1, 2, 3, 4):
                sample = [square(T) for T in combinations(range(4), p)]
                assert sum(sample)/len(sample) == p*diag/4+F(p*(p-1), 12)*(full-diag)
                count += 1
    return count


def menus():
    count = 0
    for k, M in ((2, 3), (4, 2), (6, 2)):
        mu = 64
        lam = F(1, k*mu)
        fixed = 2-F(5, 4*k)
        for active in combinations(range(k), k//2):
            for labels in product(range(M), repeat=k//2):
                planted = dict(zip(active, labels))
                for shift in (-2, -1, 0, 1, 2):
                    rows = []
                    for i in range(k):
                        noise = [(-1)**(j+i)*7 for j in range(M)]
                        if i in planted:
                            noise[planted[i]] = mu + (shift if i == active[0] else 0)
                        p = [fixed]+[fixed+lam*(v-mu//2) for v in noise]
                        assert min(p) > 0 and max(p) < 2
                        assert p.index(max(p)) == planted.get(i, -1)+1
                        rows.append(p)
                    x = 1+sum(max(p) for p in rows)
                    y = sum(max(2, *p) for p in rows)
                    assert (x-y)/lam == shift
                    count += 1
    return count


def budgets():
    count = 0
    for logk in (96, 128, 256):
        k = 2**logk
        m = k*k
        M = m-2
        d = m*M
        mu = 32*ceil(sqrt(log(2*d)))
        B = (1+(d-1).bit_length())**2
        s, l = k//(128*B*mu**2), k//(128*mu**2)
        assert s > 0 and l >= s
        for H in (1, d, 2**4096):
            R, J = 64*d, 16*d*k*(64*d)
            A = F(1, 2**24*H*d**4*R*mu)
            eps = A/(2**12*R*d**2*H*J)
            assert d*(A/(32*R*d*d)+13*H*J*eps) < A/(4*R*d)
            assert 2*(mu//8+J*eps)*J*eps < F(1, 4)
            assert 4*H*d*A*A < A/(256*32*R*d*d)
            # e^-40 < 2^-56 and e^11 < 2^16. Test a conservative bound.
            T = F(k*M, (2**56)*mu**2)
            assert 8*2**16*(1+2*(T+2)/l) < F(M, 2)
            assert 8*2**16*T*mu**2 < F(k*M, 2)
            L, V = d**3, d**2
            E = (2*V+1)**2
            bound = 2*L*k*(d+1)*(k+1)*k*(1+2*R*d)*(3+2*E)
            assert bound.bit_length()+1 < s
            count += 1
    return count


if __name__ == "__main__":
    print("replays, late failures, simultaneous tags, mixed terms", replays())
    print("sample means", erasure_energy())
    print("menu values", menus())
    print("large budgets", budgets())
