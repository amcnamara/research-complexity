"""Construct and test the expansion with the optimal odd interaction cost."""
from math import comb

from digits import ONE, H, expansion, product, profiles, test_expansion
from moments import rows


def correction(q):
    # V = C_(q-1)(B+2*J(floor((W+q+1)/2))).
    parts = {0: ONE}
    p = 1
    while 2*p <= q-1:
        order = 2*p
        shift = q+1+2*(p//3)
        factor = {(0, 0, j) for j in range(order+1) if comb(shift, order-j) % 2}
        for i, terms in list(parts.items()):
            if i+order <= q-1:
                parts[i+order] = product(terms, factor)
        p *= 4
    V = set()
    for i, terms in parts.items():
        V ^= product({(q-1-i, 0, 0)}, terms)
    R = {(q-1, 0, 0)}
    assert all(i <= q-3 for i, _, _ in V ^ R)
    # C_j(F-1) = sum_{i<=j} C_i(F) over the binary field.
    E = {(0, j, 0) for j in range(q)}
    s = E ^ {(0, q, 0)}
    t = ONE ^ {(0, 0, 1)}
    a = ONE ^ {(0, 0, q)}
    return product(E, product(s, R ^ product(t, R ^ V)) ^ product(t, V, a))


def optimal(q):
    R = {(q-1, 0, 0)}
    removed = product(R, {(0, 0, 1)}, {(2*q, 0, 0), (0, 2*q, 0)})
    raw = expansion(q)
    assert removed == {t for t in raw if t[2] % 2 and sum(t[:2]) > 3*q-4}
    result = raw ^ removed ^ correction(q)
    assert max(sum(t) for t in result) == 3*q
    assert max(i+j for i, j, l in result if l % 2) == 3*q-4
    return result


def boundary(q, B, F, W):
    v = 4*q-1-W
    C = int(B % q == q-1)
    shift = 2*H((q-v)//2)
    V = int((B+shift) % q == q-1)
    s = (F-1)//q % 2
    return int(F % q == 0) * (s*(C + (v % 2)*(C+V)) + (v % 2)*V*(v//q % 2)) % 2


def verify_boundary(q):
    n = 0
    for F in (q, 2*q):
        for B in range(3*q-F):
            for v in range(-1-B, F+1):
                if B+F <= 3*max(v, -1-v)+1:
                    W = 4*q-1-v
                    assert boundary(q, B, F, W) == (B == q-1 and F == 2*q and W % 2)
                    n += 1
    return n


def positive_supply():
    p = {
        (0,0,0), (0,0,4), (0,0,6), (0,0,8), (0,0,10), (0,0,12),
        (3,0,4), (3,0,8), (0,4,2), (0,4,6), (3,1,4), (3,1,8),
        (4,0,4), (4,0,8), (2,3,6), (3,2,0), (3,2,2), (3,2,4),
        (4,1,6), (3,3,0), (3,3,2), (3,3,4), (4,2,0), (4,2,2),
        (4,2,4), (3,4,2), (7,0,0), (7,0,2), (0,8,2), (3,5,2),
        (4,4,2), (7,1,0), (7,1,2), (8,0,0), (8,0,2), (3,8,0), (11,0,0)
    }
    # Reflect W to 31-W, swap the sides and complement the label.
    mirror = ONE.copy()
    for i, j, l in p:
        mirror ^= {(j, i, h) for h in range(l+1) if h & l == h}
    left = [r for r in profiles(4) if r[0] - r[2] + 16 > 0]
    right = [r for r in profiles(4) if r[1] + r[2] - 15 > 0]
    for terms, inputs in ((p, left), (mirror, right)):
        assert all(l % 2 == 0 and i+j+l <= 12 for i, j, l in terms)
        assert len(inputs) == 324
        test_expansion(4, terms, inputs)
    print("positive supplies", len(p), len(mirror), "products, 324 profiles each")


def main():
    positive_supply()
    total = 0
    for q in (4, 8, 16, 32, 64, 128, 256, 512):
        total += verify_boundary(q)
        if q <= 64:
            p = optimal(q)
            if q <= 16:
                test_expansion(q, p, (r for r in profiles(q) if r[1]))
            else:
                test_expansion(q, p, rows(q))
            odd = [t for t in p if t[2] % 2]
            print(q, len(p), "products,", len(odd), "odd, maximum",
                  max(i+j for i, j, _ in odd))
    print(total, "boundary profiles")


if __name__ == "__main__":
    main()
