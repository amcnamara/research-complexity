"""Finite checks for the certificate simulation and the factored domain."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


# The algebra tests use coefficient vectors over the binary field, packed
# low degree first. Lengths are ambient dimensions, including leading zeros.
d = 5
vectors = range(1 << d)
forms = range(1 << (2*d-1))
center = 1 << (d-1)


def dot(x, y):
    return (x & y).bit_count() % 2


def rev(x):
    return int(format(x, "0%db" % d)[::-1], 2)


def span(cols):
    a = {0}
    for v in cols:
        a.update([x ^ v for x in a])
    return frozenset(a)


def perp(g, k, n):
    # Degree-k form g and all its monomial multiples in degree n-1.
    return frozenset(x for x in range(1 << n)
                     if all(not dot(x, g << i) for i in range(n-k)))


def times(u, v):
    ans = 0
    for i in range(d):
        if u >> i & 1:
            ans ^= v << i
    return ans


def apply(rows, x):
    return sum(dot(v, x) << i for i, v in enumerate(rows))


def transpose(rows):
    return tuple(apply(rows, 1 << i) for i in range(d))


def addspace(U, V):
    return frozenset(u ^ v for u in U for v in V)


def extend(U, T):
    return addspace(U, {apply(T, u) for u in U})


def dual(xi):
    # Columns of the matrix of the linear test, on the reversed product.
    return tuple((xi >> (d-1-j)) & ((1 << d)-1) for j in range(d))


spaces = {(k, g): perp(g, k, d) for k in range(3) for g in range(1, 2 << k)}
tests = {(k, g): perp(g, k, 2*d-1) for k, g in spaces}

T = (9, 13, 21, 6, 5)
TT = transpose(T)
channel = {(r, y): times(apply(TT, r), rev(y)) ^ times(r, rev(apply(T, y)))
           for r, y in product(vectors, repeat=2)}
columns = {}


def geometry():
    assert all(not c & center for c in channel.values())
    for key, U in spaces.items():
        k, _ = key
        assert len(U) == len(tests[key]) == 2**k
        assert len(extend(U, T)) == 4**k
        assert len(extend({rev(u) for u in U}, TT)) == 4**k
        assert tests[key] == {xi for xi in forms if set(dual(xi)) <= U}
    for a, b in product(range(1, 4), repeat=2):
        if a != b:
            assert addspace(spaces[1, a], spaces[1, b]) == spaces[2, times(a, b)]

    ranks, small = Counter(), 0
    for xi in forms:
        H = dual(xi)
        C = tuple(apply(T, v) ^ apply(transpose(H), w) for v, w in zip(H, TT))
        image = span(C)
        columns[xi] = image
        ranks[len(image).bit_length()-1] += 1
        for r in vectors:
            for i in range(d):
                assert dot(r, C[i]) == dot(xi, channel[r, 1 << i])
                assert dot(r, H[i]) == dot(xi, times(r, rev(1 << i)))
        for offset in (0, center):
            H0 = dual(xi ^ offset)
            U = span(H0)
            if len(U) <= 4:
                small += 1
                assert U in spaces.values()
                assert extend(U, T) == image
                assert span(transpose(H0)) == {rev(v) for v in U}
    assert ranks[0] == 2 and small == 32
    print("functional ranks", sorted(ranks.items()), "small", small)


def signature(R, B):
    return tuple(tuple(dot(u, r) for u in sorted(B)) for r in R)


def leaves():
    # h=2. A single message bit tests three of the four linear conditions
    # for vanishing on B_X. The remaining condition varies within that class.
    U = spaces[1, 2]
    B = extend(U, T)
    v = min(B - {0})
    rows = list(product(vectors, repeat=2))
    selected = {R for R in rows if not dot(R[1], v)
                and not any(dot(R[0], b) for b in B)}
    assert len(selected) == 128
    for cls in (selected, set(rows)-selected):
        rest = cls
        while rest:
            # This example peels the full class without a leftover.
            leaf = rest
            k, g = 0, 1
            while True:
                found = False
                for a in range(1, 4):
                    key = k+1, times(g, a)
                    target = extend(spaces[key], T)
                    atoms = Counter(signature(R, target) for R in leaf)
                    atom, n = max(atoms.items(), key=lambda item: (item[1], item[0]))
                    if 4*n > len(leaf):
                        leaf = {R for R in leaf if signature(R, target) == atom}
                        k, g = key
                        assert k == 1 and len(leaf)*4**k >= len(rest)
                        found = True
                        break
                if not found:
                    break
            assert len(leaf) <= len(rows)//(4**(2*k))
            assert len({signature(R, extend(spaces[k, g], T)) for R in leaf}) == 1
            yield (k, g), sorted(leaf)
            rest = rest - leaf


def collisions():
    # One common position. Compute every output polynomial for every Y
    # in each leaf and, independently, sum dual collision probabilities.
    S, G = (5, 0), (3, 7)
    base = times(S[0], rev(G[0])) ^ times(S[1], rev(G[1]))
    assert base & center
    sizes = []
    for key, leaf in leaves():
        sizes.append(len(leaf))
        K = addspace(tests[key], {0, center})
        B = len(forms)//len(K)
        direct = 0
        for y, z in product(vectors, repeat=2):
            freq = Counter(base ^ channel[r, y] ^ channel[s, z] for r, s in leaf)
            first = min(freq)
            assert all(not dot(xi, w ^ first) for w in freq for xi in K)
            direct += sum(count**2 for count in freq.values())
        dual_sum = 0
        for xi in forms:
            if xi != min(xi ^ v for v in K):
                continue
            freq = Counter(signature(R, columns[xi]) for R in leaf)
            dual_sum += sum(count**2 for count in freq.values())
        assert B*direct == len(vectors)**2*dual_sum
        print("leaf, slice, normalized collision", len(leaf), B,
              F(dual_sum, len(leaf)**2))
    assert sizes == [64, 64, 896]


# Independent check of the verification gate in a field larger than the
# universe. Here d=2, h=2, N=4, s=2. All operations are modulo 11.
def protocols():
    prime = 11
    pairs = list(product(range(prime), repeat=2))
    tape = range(8)
    A = ((2, 1), (3, 5))
    AT = tuple(zip(*A))

    def mul(M, u):
        return tuple((a*u[0]+b*u[1]) % prime for a, b in M)

    def star(u, v):
        return (u[0]*v[1] % prime, (u[0]*v[0]+u[1]*v[1]) % prime, u[1]*v[0] % prime)

    def ev(P, x):
        return sum(c*x**i for i, c in enumerate(P)) % prime

    def difference(a, b):
        return tuple((x-y) % prime for x, y in zip(a, b))

    changes = set()
    for r, y in product(pairs, repeat=2):
        out = difference(star(mul(AT, r), y), star(r, mul(A, y)))
        assert out[1] == 0
        changes.add(out)
        for x in tape:
            # The supplier sends just evaluations of its three forms.
            mask = ev(mul(AT, r), x)*ev(y[::-1], x) - ev(r, x)*ev(mul(A, y)[::-1], x)
            assert mask % prime == ev(out, x)
            assert ev(star(r, y), x) == ev(r, x)*ev(y[::-1], x) % prime

    # For every fixed S,G,R,Y the map W -> W-Phi is a permutation.
    # Enumerate that difference once for each possible true count.
    check = Counter()
    for c in (0, 1, 2):
        for diff in product(range(prime), repeat=3):
            valid = c == 1 and not any(diff)
            passes = sum((diff[1]+c) % prime == 1 and ev(diff, x) == 0 for x in tape)
            assert passes == len(tape) if valid else passes <= 2
            check[c, valid, passes] += 1

    V = list(product((0, 1), repeat=4))
    subsets = [set(j for j, b in enumerate(a) if b) for a in V]
    small = [S for S in subsets if len(S) == 2]
    assert max(F(len(B)*sum(B <= S for S in small), 2*len(small))
               for B in subsets) == F(1, 4)

    def flip(v, i):
        z = list(v)
        z[0], z[i] = z[i], z[0]
        return tuple(z)

    total = legal = 0
    worst = [0]*5
    for S, G in product(small, subsets):
        common = S & G
        c = len(common)
        idx = next(iter(common)) if c == 1 else 0
        for (count, valid, passes), copies in check.items():
            if c != count:
                continue
            for v in V:
                label = v[idx] if valid else 0
                assert flip(flip(v, idx), idx) == v
                for i in range(4):
                    total += copies
                    # Legality depends on the sets and the index alone.
                    if i not in common:
                        continue
                    legal += copies
                    target = v[i] if valid else 0
                    control = v[0] if valid else 0
                    assert label == target
                    assert flip(flip(v, i), i) == v
                    assert target == valid * flip(v, i)[0] == valid * flip(v, idx)[0]
                    # First decoder, exact label, table chain, full S chain,
                    # and matched control. Each noisy code sends zero on a miss.
                    on = (v[i], label, v[i], v[idx] if c == 1 else 0, v[0])
                    for k, bit in enumerate(on):
                        answer = target if k < 4 else control
                        mistakes = passes*(bit != answer)+(len(tape)-passes)*answer
                        worst[k] = max(worst[k], mistakes)
    assert worst == [2, 0, 2, 2, 2] and total == 4*legal
    print("gate shifts, entries, legal, worst errors", len(changes), total, legal,
          [str(F(w, len(tape))) for w in worst])


def estimates():
    # Constants used in the fixed-column corollary. Bound the binomial
    # estimate by e < 3, then leave the two asymptotically vanishing terms.
    h = 1024
    assert 3-h == -1021 and 2-h == -1022
    assert 2-F(h, 128) == -6
    assert 3*16*F(8, 4096) == F(3, 32) < 1
    margin = F(1, 5)-F(1, 64)-F(1, 4096)-F(1, 16)
    assert margin > F(1, 10)
    print("limiting gap in list probabilities", margin)


if __name__ == "__main__":
    geometry()
    collisions()
    protocols()
    estimates()
