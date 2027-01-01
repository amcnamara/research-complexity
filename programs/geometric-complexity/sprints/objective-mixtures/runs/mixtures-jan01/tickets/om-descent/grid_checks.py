"""Exact scalar checks on the private-label rows of the direct table only."""
from itertools import combinations, combinations_with_replacement, product
from random import Random


def moments(k, row):
    # Label zero represents the common constant, labels 1 through k are priced.
    return [[sum((i in a or i == 0) and (j in a or j == 0) for a in row)
             for j in range(k+1)] for i in range(k+1)]


def digits(x, L):
    b = []
    for i in reversed(range(L)):
        t = min(1, max(0, x-(1 << i)+1))
        x -= t << i
        assert t in (0, 1) and 0 <= x < (1 << i)
        b.append(t)
    return b[::-1]


class Fixture:
    def __init__(self, k, N):
        self.k, self.N, self.L = k, N, N.bit_length()
        self.A = range(1, k+1)
        self.pairs = list(combinations_with_replacement(self.A, 2))
        self.slots = ([("p", i, j, 1 << d) for i, j in self.pairs for d in range(self.L)]
                      + [("w", i, 0, 1 << d) for i in self.A for d in range(self.L)]
                      + [("a", i, j, 1) for i, j in product(self.A, repeat=2)])
        B = 2*k*(1 << self.L)+5
        self.u = [B**(1 << j) for j in range(k+1)]
        self.S = sum(self.u)
        # K in units multiplied by N. Nonzero integer discrepancies have
        # magnitude at least one. Bound every corner, including unused ones.
        self.K = 1+(1 << self.L)+k*(1 << self.L)*4*(1 << self.L)*self.S**2

    def true(self, row):
        A, N, L = self.A, self.N, self.L
        assert len(row) == N and all(len(a) == self.k//3 for a in row)
        p = moments(self.k, row)
        q = {i: max(0, min(1, p[i][i]) -
                    max(min(p[i][j], p[i][i]-p[i][j]) for j in A)) for i in A}
        s = {i: max(0, q[i]-sum(min(q[j], p[i][j]) for j in A if j < i)) for i in A}
        w = {i: min(p[i][i], N*s[i]) for i in A}
        a = {(i, j): min(s[i], p[i][j]) for i, j in product(A, repeat=2)}
        for mask in set(row):
            least = min(i for i in mask if all(i not in b or b == mask for b in row))
            assert w[least] == row.count(mask)
            assert all(a[least, j] == (j in mask) for j in A)
        assert sum(w.values()) == N
        code = ([b for i, j in self.pairs for b in digits(p[i][j], L)]
                + [b for i in A for b in digits(w[i], L)]
                + [a[i, j] for i, j in product(A, repeat=2)])
        assert self.decode(code)[-1] == 0
        return code

    def decode(self, code):
        A, u = self.A, self.u
        p = {ij: 0 for ij in self.pairs}
        w = {i: 0 for i in A}
        x = {i: u[0] for i in A}
        for b, (kind, i, j, d) in zip(code, self.slots, strict=True):
            if kind == "p":
                p[i, j] += d*b
            elif kind == "w":
                w[i] += d*b
            else:
                x[i] += u[j]*b
        form = self.N*u[0]**2
        for (i, j), y in p.items():
            form += y*(u[i]**2 + 2*u[0]*u[i] if i == j else 2*u[i]*u[j])
        return p, w, x, form-sum(w[i]*x[i]**2 for i in A)

    def compare(self, alpha, beta, word):
        """Check (5), the four-corner payment and (6), clearing denominators."""
        A, u, N, S, K = self.A, self.u, self.N, self.S, self.K
        s, t, *v = word
        v = [0]+v
        p, w, x, zero = self.decode(alpha)
        q, _, y, R = self.decode(beta)
        assert zero == 0

        def coeff(i, j):
            return v[i]*(s-t) if i == j else v[i]*v[j]

        def target(m):
            return N*t*(1-s)+sum(coeff(i, j)*m[i, j] for i, j in self.pairs)

        H, G = target(p), target(q)
        assert H >= 0 and (G >= 0 or R)
        den = abs(R) or 1
        num = min(G, 0)*((R > 0)-(R < 0))  # eta = num/den
        U = N*S
        paid = delta = wrong = 0
        for a, b, (kind, i, j, d) in zip(alpha, beta, self.slots, strict=True):
            if a == b:
                continue
            wrong += 1
            h = base = ex = ey = 0
            if kind == "p":
                h = d*coeff(i, j)
                base = d*(u[i]**2 + 2*u[0]*u[i] if i == j else 2*u[i]*u[j])
            elif kind == "w":
                base = -d*y[i]**2
            else:
                ex, ey = -u[j]*N*y[i], -u[j]*U
            # Normalized pair is (w[i]/N,w[i]*x[i]/U).
            wx, wy = w[i], w[i]*x[i]
            subtotal = 0
            for left, right in product((0, 1), repeat=2):
                c = base + ex*left + ey*right
                val = K*den + (a-b)*(den*h-num*c)
                weight = (wx if left else N-wx)*(wy if right else U-wy)
                assert val >= 0 and weight >= 0
                subtotal += weight*val
            c = base - (u[j]*w[i]*(x[i]+y[i]) if kind == "a" else 0)
            delta += (a-b)*c
            assert subtotal == N*U*(K*den+(a-b)*(den*h-num*c))
            paid += subtotal
        assert delta == -R
        assert paid + N*U*den*max(G, 0) == N*U*den*(H+K*wrong)
        return G < 0


def all_small():
    # Every 18-bit list, including nonphysical counts and all invalid tags.
    f = Fixture(3, 1)
    assert len(f.slots) == 18
    good = 0
    for bits in product(range(2), repeat=18):
        p, w, _, R = f.decode(bits)
        lists = [set(j for j in f.A if bits[9+3*(i-1)+j-1]) for i in f.A if w[i]]
        ok = len(lists) == 1 and all(p[i, j] == int(i in lists[0] and j in lists[0])
                                     for i, j in f.pairs)
        assert (R == 0) == ok
        good += ok
    return 2**18, good


def test_words():
    rng = Random(1405)
    cases = [
        (3, [(1,)]),
        (6, [(1, 2), (1, 2), (1, 3), (1, 4), (1, 4)]),
        (6, [(1, 2), (3, 4), (5, 6)]),
        (6, [(2, 6)]*7 + [(3, 6)]*2 + [(4, 6), (5, 6)]),
    ]
    tested = bad = 0
    for k, row in cases:
        f = Fixture(k, len(row))
        a = f.true(row)
        probes = [a, [1-b for b in a], [0]*len(a),
                  [int(kind == "p" and i == j) for kind, i, j, _ in f.slots]]
        probes += [[rng.randrange(2) for _ in a] for _ in range(5)]
        for b in probes:
            for word in product((0, 1), repeat=k+2):
                bad += f.compare(a, b, word)
                tested += 1
    assert bad > 0
    return tested, bad


if __name__ == "__main__":
    print("lists, consistent", all_small())
    print("entries, negative provisional", test_words())
