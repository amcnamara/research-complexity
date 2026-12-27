"""Integer Walsh checks of the uniform approximation in shapes.md."""

from math import comb
from random import Random


def walsh(values):
    # Unnormalized transform.
    a = list(values)
    step = 1
    while step < len(a):
        for i in range(len(a)):
            if not i & step:
                j = i | step
                a[i], a[j] = a[i] + a[j], a[i] - a[j]
        step *= 2
    return a


def check(n, r, rows, mode, rng):
    size = 1 << n
    t = (r+1)//2
    masks = [c for c in range(size) if c.bit_count() == t]
    exact, approx = [0]*size, [0]*size
    row_hat = walsh(rows)
    assert sum(x*x for x in row_hat) == size*sum(rows)
    # Encoding: c selects the constants and y is the orientation string
    # including those constants. For fixed z and x, y=z xor (x outside c).
    for c in masks:
        if mode == 0:
            cols = [rng.getrandbits(1) for _ in range(size)]
        elif mode == 1:
            cols = [int((y ^ c).bit_count() <= n//2) for y in range(size)]
        elif mode == 2:
            cols = [int(not any(val and ((x & ~c) ^ y).bit_count() == n//2
                                for x, val in enumerate(rows))) for y in range(size)]
        else:
            # Pick a column section to have the same signs as the projection.
            cols = [rows[y & ~c] for y in range(size)]
        for w in range(size):
            if w & ~c:
                continue
            # Repeating each mixed orientation over all x_C scales the m-bit
            # coefficients by 2^t, so both transforms have denominator 2^n.
            b_hat = walsh(cols[w | (x & ~c)] for x in range(size))
            freq = [row_hat[s]*b_hat[s] for s in range(size)]
            assert all(not freq[s] for s in range(size) if s & c)
            all_terms = walsh(freq)
            low = walsh(v if s.bit_count() <= r-t else 0 for s, v in enumerate(freq))
            for z in range(size):
                if z & c != w:
                    continue
                num = sum(bit*cols[z ^ (x & ~c)] for x, bit in enumerate(rows))
                assert all_terms[z] == num*size
                if mode == 2 and z.bit_count() == n//2:
                    assert num == 0
                exact[z] += num*size
                approx[z] += low[z]
    assert all(a == 0 for s, a in enumerate(walsh(approx)) if s.bit_count() > r)
    err = max(abs(a-b) for a, b in zip(exact, approx))
    # Use the exact mask-avoidance ratio, before the exponential relaxation.
    assert err**2 <= sum(rows)*size**3*len(masks)*comb(n-r+t-1, t)
    return err != 0


if __name__ == "__main__":
    rng = Random(20261227)
    cases = nonzero = 0
    for n in range(2, 8):
        size = 1 << n
        indicators = [[int(i == 0) for i in range(size)],
                      [int(i.bit_count() <= n//2) for i in range(size)],
                      [int(i.bit_count() % 2 == 0) for i in range(size)]]
        indicators += [[rng.getrandbits(1) for _ in range(size)] for _ in range(3)]
        for rows in indicators:
            for r in range(1, n+1):
                for mode in range(4):
                    nonzero += check(n, r, rows, mode, rng)
                    cases += 1
    print("exact rectangular tests", cases, "with nonzero truncation error", nonzero)
