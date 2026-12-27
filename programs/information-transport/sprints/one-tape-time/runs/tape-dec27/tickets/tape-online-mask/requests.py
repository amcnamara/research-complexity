"""Weighted character and prefix-message checks, all by integer arithmetic.

The matrices here model generic binary interactions and signed tests.
No head transitions or input decision are implemented.
"""

from itertools import product
from math import comb


def weighted_cuts():
    signed = list(product((-1, 0, 1), repeat=4))
    cases = 0
    # Each side has one fair bit and one request with minority chance 1/4.
    # Low bit is the left request, high bit is the right request.
    for a, b in product((1, 3), repeat=2):
        left = [a if not (i & 1) else 4-a for i in range(4)]
        right = [b if i < 2 else 4-b for i in range(4)]
        for mask in range(4):
            r = mask.bit_count()
            mat = [[(-1)**((i & j & mask).bit_count())
                    for j in range(4)] for i in range(4)]
            for u in signed:
                row = [sum(x*z*m[j] for x, z, m in zip(left, u, mat))
                       for j in range(4)]
                mass = sum(x*abs(z) for x, z in zip(left, u))
                for v in signed:
                    s = sum(y*z*t for y, z, t in zip(right, v, row))
                    size = mass * sum(y*abs(z) for y, z in zip(right, v))
                    assert s*s * 4**r <= 64 * 3**r * size
                    cases += 1
    print(cases, "weighted signed cuts")


def messages(k):
    n = 1 << k
    weight = [3**(k-t.bit_count()) for t in range(n)]
    den = 4**k
    H = [[(-1)**((x & t).bit_count()) for t in range(n)] for x in range(n)]
    for x, y in product(range(n), repeat=2):
        v = sum(p*a*b for p, a, b in zip(weight, H[x], H[y]))
        assert v * 2**((x ^ y).bit_count()) == den

    # The absolute value at each query maximizes over arbitrary signed
    # responses for this message, including responses that can abstain.
    opt = [sum(p * abs(sum(H[x][t] for x in range(n) if g >> x & 1))
               for t, p in enumerate(weight)) for g in range(1 << n)]
    radii = [(sum(comb(k, j) for j in range(d)), 2**d) for d in range(1, k+1)]
    count = 0
    for assigned in product(range(4), repeat=n):
        chosen = [0]*4
        for i, j in enumerate(assigned):
            chosen[j] |= 1 << i
        mass = n - chosen[0].bit_count()
        parts = [g for g in chosen[1:] if g]
        if not parts:
            continue
        signed = sum(opt[g] for g in parts)
        for ball, scale in radii:
            assert signed**2 * scale <= den**2 * mass * (len(parts)*ball*scale + mass)
        count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    weighted_cuts()
    print(sum(messages(k) for k in range(1, 4)), "partial message assignments")
