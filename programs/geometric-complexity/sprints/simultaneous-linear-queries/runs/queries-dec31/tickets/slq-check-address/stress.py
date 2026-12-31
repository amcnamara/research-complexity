"""Exact adverse checks for signed lookup composition. Standard library only.

Toy stages exercise the identities, not the large-size parameter choices.
Use zero-based local symbols in the five products from the reviewed proof.
The two output dimensions are different. Clear the second decoder by 3.
"""
from collections import defaultdict
from functools import cache
from itertools import combinations, product
from math import comb, gcd, isqrt, prod

# Each entry of a local factor is a signed coefficient and a pair of indices.
A = (((1, 0, 0), (1, 0, 1)), ((1, 0, 0), (1, 0, 2)),
     ((1, 0, 0), (1, 1, 1)), ((1, 0, 0), (1, 1, 2)), ((-1, 0, 0),))
B = (((1, 1, 0), (1, 0, 0)), ((1, 2, 0),),
     ((1, 1, 0), (-1, 0, 1)), ((1, 2, 0), (1, 0, 1)),
     ((1, 1, 0), (1, 2, 0)))
C = (((1, 0, 0),), ((1, 0, 0), (-1, 1, 0)), ((1, 0, 1),),
     ((1, 0, 1), (1, 1, 0)), ((1, 0, 0), (1, 0, 1)))


def det(cols):
    if not cols:
        return 1
    return sum((-1)**i * c[0] * det([x[1:] for j, x in enumerate(cols) if i != j])
               for i, c in enumerate(cols) if c[0])


def solve(cols, target):
    """Require odd determinant, even where the decoder needs denominators."""
    for idx in combinations(range(len(cols)), len(target)):
        basis = [cols[i] for i in idx]
        denom = det(basis)
        if denom % 2:
            nums = [det(basis[:i] + [target] + basis[i+1:]) for i in range(len(idx))]
            assert all(sum(v[i]*x for v, x in zip(basis, nums)) == y*denom
                       for i, y in enumerate(target))
            return idx, nums, denom
    raise AssertionError("no common basis")


def expand(word, leg):
    for cells in product(*(leg[n] for n in word)):
        co, left, right = zip(*cells)
        yield prod(co), left, right


def bit(x, b):
    return (x >> b) & 1


def stage(d, t, masks, scale):
    # m=1. A column is specified by one nonzero symbol and its position.
    M = 1 + 2*d
    zero = (0,)*M
    eye = [tuple(int(b == h) for b in range(M)) for h in range(M)]
    p = {zero: (1, 1), **{row: (h % 2, 1-h % 2) for h, row in enumerate(eye)}}
    q = {tuple(int(b in pos) for b in range(M)): tuple(bit(x, i) for i in range(t))
         for pos, x in zip(combinations(range(M), d), masks, strict=True)}
    left, right = {}, {}
    for h, row in enumerate(eye):
        ks = [k for k in q if k[h] == 0]
        idx, nums, den = solve([q[k] for k in ks], [1 << b for b in range(t)])
        assert scale % den == 0
        for sym in (1, 2):
            j = tuple(sym*x for x in row)
            e = 2*h + sym-1
            for i in range(2):
                _, weights, sign = solve([p[zero], p[row]], (1-i, i))
                assert abs(sign) == 1
                for r, w in zip((zero, row), weights):
                    left.setdefault((r, j), {})[i, e] = w*sign
            for z, n in zip(idx, nums):
                right[j, ks[z]] = (e, n*(scale//den))
    fixed = []
    for word in product(range(5), repeat=M):
        if all(s == 4 for s in word):
            continue
        D, v = defaultdict(int), defaultdict(int)
        for w, i, j in expand(word, A):
            for ij, x in left.get((i, j), {}).items():
                D[ij] += w*x
        for w, j, k in expand(word, B):
            if (j, k) in right:
                e, x = right[j, k]
                v[e] += w*x
        if not any(D.values()) or not any(v.values()):
            continue
        H = [0]*(2*t)
        for w, k, i in expand(word, C):
            if i in p and k in q:
                for r, b in product(range(2), range(t)):
                    H[r*t+b] += w*p[i][r]*q[k][b]
        assert sum(map(abs, H)) <= 2*t*2**M
        # Flatten (input column, output column) only after fixing the decoder.
        coeff = {(i, j, e): x*y for (i, j), x in D.items() for e, y in v.items() if x*y}
        if any(H):
            fixed.append((tuple(H), coeff))
    assert scale == 1 or any(x % scale for _, coeff in fixed for x in coeff.values())
    return fixed


def signed(a, H):
    t = len(H)//2
    assert len(a) == 2 and max(map(abs, a)) < 2**t
    return sum(h*bit(abs(a[i//t]), i % t)*(-1 if a[i//t] < 0 else 1)
               for i, h in enumerate(H))


def ray(a, b):
    """Canonical line for nonzero label pairs. Retain zero separately."""
    if not (a or b):
        return (0, 0)
    g = gcd(a, b)*(-1 if (a or b) < 0 else 1)
    return (a//g, b//g)


def counts(u):
    # Count by the number of uses of product five, in the opposite order
    # from the pinned sum. No logarithms or floating-point approximations.
    L = u.bit_length()-1
    t0 = (u**4-1).bit_length()
    t, R, J, N, depth = t0, 1, 1, 1, 0
    while t >= 65536:
        d, m = (2*t-1).bit_length(), t//64
        M = m+2*d
        r = (1 << m)-2*M-2
        j = comb(M, 2*d) << m
        n = sum(comb(M, e) << (2*(M-e)) for e in range(2*d+1))
        k = t.bit_length()-1
        assert ((n-r*j) << k) <= 513*(k+2)*n
        assert r > 0 and t*r << M < (1 << (t//2))
        R, J, N = r*R, j*J, n*N
        assert R*J <= N <= 2*R*J
        t //= 2
        depth += 1
    g = L//(t+1)
    table = ((1 << (t+1))-1)**g
    assert table <= u
    square = u*u
    probes = square
    if g:
        untrimmed = (-(-u//(R*g)))*(-(-u//J))*N
        probes = min(square, untrimmed)
    assert probes * L <= 1048576 * square
    assert probes * (1 if probes == square else table) <= square*u
    assert L <= 1048576 or probes < square
    return t0, depth, g, (probes*10000)//square


def jumps():
    # Left and right of t0 = 2^k, which occurs strictly before u = 2^(2^(k-2)).
    # The next outer digit length changes one step after the exact power.
    for k in (16, 17, 18, 19, 20, 22):
        T = 1 << k
        u = isqrt(isqrt(1 << (T-1)))
        a, b = counts(u), counts(u+1)
        assert a[0] == T-1 and b[0] == T and a[1]+1 == b[1]
        v = 1 << (T//4)
        c, d = counts(v), counts(v+1)
        assert c[0] == T and d[0] == T+1
        print("k", k, "before/after depth jump, before/after digit jump",
              a[1:], b[1:], c[1:], d[1:])
    print("just beyond the sufficient size", counts((1 << 1048577)+1))


def main():
    assert __debug__
    first = stage(1, 2, [3, 1, 2], 1)
    second = stage(2, 5, [22, 21, 19, 14, 7, 8, 26, 14, 22, 26], 3)
    print("active paths", len(first), len(second), "of", 5**3-1, 5**5-1)
    queries = list(product(range(4), repeat=4))

    @cache
    def inner(c):
        # The same selected numbers apply to every matrix unit and output.
        values = tuple(signed(c, H) for H, _ in second)
        acc = defaultdict(int)
        for y, (_, coeff) in zip(values, second):
            for key, x in coeff.items():
                acc[key] += y*x
        return values, {key: x for key, x in acc.items() if x}

    ranges = [[set() for _ in second] for _ in first]
    seen = set()

    def evaluate(a, mode):
        # Flatten the inner sums before accumulating the outer products.
        acc = defaultdict(int)
        for l, (H, coeff) in enumerate(first):
            c = tuple(signed(a[r::2], H) for r in range(2))
            if mode == "drop sign":
                c = tuple(map(abs, c))
            elif mode == "keep two low bits":
                c = tuple((abs(x) % 4)*(-1 if x < 0 else 1) for x in c)
            labels, block = inner(c)
            if mode == "exact":
                seen.update(c)
                for choices, y in zip(ranges[l], labels):
                    choices.add(y)
            for (i, j, e), x in coeff.items():
                for (r, s, f), y in block.items():
                    acc[2*i+r, 10*j+s, 10*e+f] += x*y
        return {key: x for key, x in acc.items() if x}

    def target(a):
        return {(i, j, j): 3*x for i, x in enumerate(a) if x for j in range(60)}

    for a in queries:
        assert evaluate(a, "exact") == target(a)
    assert min(seen) < 0 and max(map(abs, seen)) >= 4
    print(len(queries), "queries on 4 x 60 units, all outputs. Intermediate range", sorted(seen))
    for mode in ("drop sign", "keep two low bits"):
        for a in queries:
            actual = evaluate(a, mode)
            goal = target(a)
            bad = sorted(k for k in actual.keys() | goal.keys() if actual.get(k, 0) != goal.get(k, 0))
            if bad:
                key = bad[0]
                print(mode, "fails at", a, key, "scaled", actual.get(key, 0), "expected", goal.get(key, 0))
                break
        else:
            raise AssertionError(mode)

    # Independent row slices realize the Cartesian square for each path.
    best = max((len(xs), l, k) for l, row in enumerate(ranges) for k, xs in enumerate(row))
    n, l, k = best
    xs = ranges[l][k]
    assert 0 in xs
    pairs = set(product(xs, repeat=2))
    assert len(pairs) == n*n
    rays = {ray(a, b) for a, b in pairs}
    print("largest address set", (l, k), sorted(xs), "pairs", len(pairs),
          "projective classes incl. zero", len(rays))


if __name__ == "__main__":
    main()
    jumps()
