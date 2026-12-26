"""Check the indexing, switch counts, parity classes and degree cutoffs.

All loops concern specified small examples or arithmetic identities. No
optimization or clique search is used.
"""

from collections import Counter
from itertools import combinations, product
from math import comb, isqrt


def swept():
    checked = 0
    for m in range(1, 6):
        b = max(m**4, 2*m+3)
        for q in (1, 2, 5):
            M = q*b
            starts = range(q*(m+1), q*(b-m-1)+1)
            assert M * len(starts) == M*(q*(b-2*m-2)+1)
            for t, d in product(starts, range(m)):
                shifts = q*(d+1)
                assert 0 < t < t+shifts < M
                for j in range(q):
                    w = (t+q-j-1)//q
                    assert (t+shifts+q-j-1)//q == w+d+1
                    for a in range(m-d+1):
                        extra = w-a-(j == 0)
                        assert 0 <= extra <= b-m-1
                        assert extra+a+d+1+(j == 0) == w+d+1
                checked += 1
    # Worst one-sided errors relative to chain values. Choose a unit jump
    # anywhere and arbitrary lower/upper deviations around the reference.
    comparisons = 0
    for m, q in product(range(1, 4), (1, 2, 3)):
        b = 3*m+4
        M = q*b
        start = [i*M+t for i in range(M) for t in range(q*(m+1), q*(b-m-1)+1)]
        assert len(start) == len(set(start))
        for shift in [q*i for i in range(1, m+1)]:
            ends = set(z+shift for z in start)
            assert len(ends) == len(start)
            changes = Counter(start)
            changes.subtract(ends)
            upward = lambda z: (3*z+5) % 11
            downward = lambda z: (7*z+2) % 13
            cost = sum(downward(z) for z in start) + sum(upward(z) for z in ends)
            assert cost <= sum(upward(z)+downward(z) for z in set(start) | ends)
            crossing = 0
            for u in range(M*M+1):
                crossing += changes[u]
                assert 0 <= crossing <= shift
                comparisons += 1
            assert crossing == 0
    print('section offsets', checked, 'unit crossings', comparisons)


def triangle_check(m):
    # The cycle has m even and h=m/2. Vertices in the degree construction
    # are represented by integer bitsets of neighbours.
    h = m//2
    f = 6*m-h-1
    avail = iter(range(12*m))
    block = lambda n: [next(avail) for _ in range(n)]
    F, R, D, S, P, spare = [block(n) for n in (f, m, m, m, m, 1)]
    G = [0]*(12*m)

    def cross(X, Y):
        for u, v in product(X, Y):
            assert u != v
            G[u] ^= 1 << v
            G[v] ^= 1 << u

    def triangles():
        total = sum((G[u] & G[v]).bit_count() for u, v in combinations(range(len(G)), 2)
                    if G[u] >> v & 1)
        assert total % 3 == 0
        return total//3

    for u, v in combinations(F, 2):
        cross([u], [v])
    cross(R+D, F)
    cross(S[:1], F)
    cross(S[1:], F[1:]+spare)
    for u, v in combinations(range(m), 2):
        if (v-u) not in (1, m-1):
            cross([R[u]], [R[v]])
    cross(D, P)
    cross(R, P[:3])
    l = m//10
    toggles = [(S[-l:], F[1:l+1]), (D[:l], P[:l]), (S[-l:], D[:l]), (F[1:l+1], P[:l])]
    for z in range(m*m):
        before, degree = triangles(), list(map(int.bit_count, G))
        assert len([d for d in degree if d >= 8*m]) <= f
        for block_pair in toggles:
            cross(*block_pair)
        assert degree == list(map(int.bit_count, G))
        assert triangles()-before >= l*l*(m-l)
        for block_pair in toggles:
            cross(*block_pair)
        cross([S[z//(2*m)]], [(R+D)[z % (2*m)]])
    return m*m


def patterns():
    # No cylinder on a proper subset equals either parity class.
    checked = 0
    for domain in range(255):
        for values in range(256):
            if values & ~domain:
                continue
            free = ((~domain) & 255) & -((~domain) & 255)
            assert values & domain == (values ^ free) & domain
            assert (values.bit_count() ^ (values ^ free).bit_count()) & 1
            checked += 1
    print('proper restrictions', checked)


def marks():
    checked = 0
    for p, exponent in product((5, 7, 11), (6, 10, 20)):
        m = 1 << exponent
        M, b, q = m**p, m**4, m**(p-4)
        V, W = 2048*M, 1404*M
        # Conservative bound for the number of missing edges of a control.
        assert 256*(1+8*(1+isqrt(M)))+max(M//2, b) < 3*M//4
        r = (M-1).bit_length()
        A, B = W-3*M//4, W-7*M//4
        for t in (0, M//2, M//2+1, 3*M//4):
            sel = W-2*M-128*r+t
            assert 3*sel >= 2*V
            assert sel < A and (sel >= B) == bool(t)
            for x in (0, 1):
                dem = W-M-2+x
                assert A > dem >= B
                assert dem-(M-1)-x == W-2*M-1 != sel-t
            # Number of removed edges and size of the fixed-weight report.
            C = comb(W, 2) - 100*M*M
            image = C+t-comb(M, 2)-t+(W-2*M)+(W-M+1)
            assert image == C-comb(M, 2)+2*W-3*M+1
            checked += 1
        assert M == q*b
    print('degree cutoff examples', checked)


if __name__ == '__main__':
    swept()
    print('degree-preserving triangle switches', sum(triangle_check(m) for m in (10, 20)))
    patterns()
    marks()
