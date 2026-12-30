"""Integral scaling of sharp witnesses and paired affine payments."""
from itertools import product


def split(m, k):
    cells = list(product(range(m), repeat=2))
    return ([e for e in cells if (e[1]-e[0]) % m < k],
            [e for e in cells if (e[1]-e[0]) % m >= k])


def witness(m, k):
    # Units of 1/4. The only mismatch is the first left bit.
    shared, full = split(m, k)
    x = [3] + [0]*(m-1)
    y = [2]*k + [4]*(m-k)
    z = {(a, b): int(a == 0) for a, b in shared}
    if k:
        z[1, 1] += k
    for a, b in shared:
        assert z[a, b] >= max(0, x[a]+y[b]-4)
    assert sum(z.values()) == 2*k
    for a in range(m):
        assert (2*k if a == 0 else 0) <= min(
            k*x[a], sum(y[j] for i, j in shared if i == a))
    for b in range(m):
        assert (2 if b < k else 0) <= min(
            k*y[b], sum(x[i] for i, j in shared if j == b))
    for a, b in full:
        z[a, b] = x[a]
        assert max(0, x[a]+y[b]-4) <= z[a, b] <= min(x[a], y[b])
    assert sum(abs(v - (y[b] if a == 0 else 0))
               for (a, b), v in z.items()) == m+k


def paired(m, k):
    # Weights 2 and 3, scale 5. Left fixed at label 0, right at label 1.
    # Values are feasible by independent or extremal coupling per pair.
    s = [2, 3]
    x = [[(i+1) % 3 for i in range(m)], [(2*i+1) % 4 for i in range(m)]]
    y = [[(2*i) % 3 for i in range(m)], [(i+2) % 4 for i in range(m)]]
    shared, full = split(m, k)
    def uv(j, a, b):
        return (y[j][b], x[j][a]) if j else (x[j][a], y[j][b])
    def z(j, a, b):
        u, v = uv(j, a, b)
        return min(u, v) if (a+b+j) % 2 else max(0, u+v-s[j])
    # Move one unit of pooled mass while keeping the private caps intact.
    def shift(a, b):
        return int(a == b == 1)-int(a == b == 0) if k else 0
    count = 0
    for q in product(range(2), repeat=2*m):
        def bit(j, a, b):
            return q[m+b] if j else q[a]
        def loss(j, i):
            w = (y if j else x)[j][i]
            return s[j]-w if q[m*j+i] else w
        total = sum(loss(j, i) for j in range(2) for i in range(m))
        cap = 0
        for a, b in shared:
            for j in range(2):
                u, v = uv(j, a, b)
                cap += (v if bit(j, a, b) else u) - z(j, a, b)
        assert cap >= 0
        for price in product((-1, 1), repeat=m*m):
            paid = cap
            expected = (m+k)*total
            for a, b in shared + full:
                t = price[a*m+b]
                g = shift(a, b)
                expected += t*g
                for j in range(2):
                    u, v = uv(j, a, b)
                    c = bit(j, a, b)
                    h = z(j, a, b)
                    expected += t*(h-c*v)
                    if (a, b) in shared:
                        g += h-c*(u+v-s[j])
                        paid += (1-c*t)*(s[j]-u if c else u)
                    else:
                        slope = v-h if c else h
                        flat = (s[j]-u if c else u)-slope
                        assert min(flat, slope) >= 0
                        paid += flat + (1+(1-2*c)*t)*slope
                assert g >= 0
                paid += (1+t)*g
            assert paid == expected >= 0
            count += 1
    return count


if __name__ == "__main__":
    cases = [(m, k) for m in range(2, 20) for k in range(m+1)]
    for params in cases:
        witness(*params)
    print("sharp witnesses", len(cases), "corner payments",
          sum(paired(2, k) for k in range(3)))
