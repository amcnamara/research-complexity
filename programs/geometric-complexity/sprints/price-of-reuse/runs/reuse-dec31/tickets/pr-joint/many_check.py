"""Exact checks of (14), (17) and the shared triangular change (21)."""
from itertools import combinations, permutations, product

d = m = U = 3
H = 17
L = H + 1
M = 3*(2*d + 2*U + 2*L*L)
masks = range(1 << d)
payload = range(m)
bits = range(d)


def bit(a, i):
    return (a >> i) & 1


def reading(a, x, y, u, w, close):
    q = (a & x).bit_count() - u
    return sum(w[j]*q*(q+1-2*bit(y, j)) for j in payload) + 2*close*q*q


def right(sign, i, x, y, shear):
    # Twice the coordinates in (21).
    r = tuple(sign*bit(x, i)*(1-2*bit(y, j)) for j in payload)
    return [2*L + r[j] - (shear*r[0] if j else 0) for j in payload]


def left(w, shear):
    return [w[0] + shear*sum(w[1:]), *w[1:]]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def words():
    count = 0
    for f, shear in product(range(1, d+1), (0, H)):
        for order in permutations(payload):
            close = int(order[0] == 0)
            w = [3**(m-1-order.index(j)+close) for j in payload]
            c = sum(w) + 2*close  # twice c
            l = left(w, shear)
            for A, B in product(range(1 << f), masks):
                C = B & ((1 << f)-1)
                box = {i: M*abs(sum(w)*(1-2*bit(A, i)) + 4*close*(1-bit(A, i)))
                       for i in bits if bit(A ^ B, i)}
                gaps = sum(box.values())
                for x, y, u in product(masks, range(1 << m), range(U+1)):
                    # An old interval with an arbitrary signed row price.
                    old_price = 7*A-5
                    old = old_price*bit(B, 0)-min(0, old_price)
                    value = old + reading(C, x, y, u, w, close)
                    for i, gap in box.items():
                        if i >= f:
                            value += gap
                            continue
                        sign = bit(A, i)-bit(C, i)
                        s = sign*bit(x, i)
                        z = right(sign, i, x, y, shear)
                        remainder = gap - (2*d+2*U)*c - 2*L*sum(l)
                        assert min(z) >= 0 and remainder >= 0
                        value += remainder + dot(l, z)
                        value += c * (d+s*(A & x).bit_count())
                        value += c * (d+s*(C & x).bit_count())
                        value += 2*c*(U-s*u)
                    assert value == old + gaps + reading(A, x, y, u, w, close)
                    count += 1
    print("Joined translated entries:", count)


def common_menu():
    systems = deletions = 0
    for A, shear in product(masks, (0, H)):
        # Fixed current end mask zero. Form the mixed matrices from columns.
        D, coeff = {}, {}
        for i in bits:
            if not bit(A, i):
                continue
            for j in payload:
                mat = {}
                for k, p in product(bits, payload):
                    def value(x, y):
                        return right(1, i, x, y, shear)[j]
                    z = value(1 << k, 1 << p)-value(0, 1 << p)
                    z -= value(1 << k, 0)-value(0, 0)
                    assert z % 2 == 0
                    mat[k, p] = z//2
                D[i, j] = mat
                prev = 0
                u = []
                for p in payload:
                    w = [3**(p-b) if b <= p else 0 for b in payload]
                    current = left(w, shear)[j]
                    u.append(3*prev-current)
                    prev = current
                coeff[i, j] = u
        for k, p, j in product(bits, payload, payload):
            value = sum(coeff[r][p]*D[r][k, j] for r in D)
            assert value == bit(A, k)*(p == j)
            systems += 1
        v = {r: [sum((3*bit(A, k)-1)*D[r][k, j] for k in bits)
                 for j in payload] for r in D}
        norm = {r: dot(coeff[r], coeff[r])*sum(x*x for x in D[r].values()) for r in D}
        for p, j in product(payload, payload):
            assert sum(coeff[r][p]*v[r][j] for r in D) == 2*A.bit_count()*(p == j)
        for size in (0, 1):
            for E in combinations(D, size):
                # Scale the orthogonal projection by the squared norm.
                a = coeff[E[0]] if E else [0]*m
                scale = dot(a, a) if E else 1
                lhs = sum(scale*dot(coeff[r], v[r])-dot(a, coeff[r])*dot(a, v[r])
                          for r in D if r not in E)
                assert lhs == scale*(m-size)*2*A.bit_count()
                total = sum(norm[r] for r in D if r not in E)
                assert total >= ((m-1)*A.bit_count()-size)*(1+shear**2)
                if shear == 0:
                    assert total == m*A.bit_count()-size
                deletions += 1
    print("Mixed equations:", systems, "trace and erasure checks:", deletions)


if __name__ == "__main__":
    words()
    common_menu()
