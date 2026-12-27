"""Integer audit of the read and return tradeoff. No random sampling.

Both width choices use exactly the same thresholds. Count all admissible
indices even though some descriptions need not be deciders. Python integers
handle the long inputs symbolically by their sizes.
"""
from math import isqrt


def threshold(a, b, n):
    """Floor 2**(a*n/b), including a nonintegral exponent."""
    bound = 1 << (a*n)
    lo = 1 << (a*n//b)
    hi = 2*lo
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**b <= bound:
            lo = mid
        else:
            hi = mid
    assert lo**b <= bound < (lo+1)**b
    return lo


def check(n, B, Z, Q, d, C, t, alternate):
    H = Q*(Q//t)
    assert 0 < t and n*t*t <= Q*Q
    assert Q*Q <= 2*H*t and n*t <= 2*H
    assert H <= Z and H % 16 == 0
    # Per-machine fields include headers only on tiles used during the read.
    split = (n+1)*H
    heavy = 0
    header = 256*n*n*(B//H)
    first = later = 0
    overlap = d*(H//Q)**2
    neighbors = 1
    count = 0
    for i in range(1, n+1):
        j = C*i
        if j**13 > t:
            break
        count += 1
        R = B*t//j**12
        D = B*H//j**10
        assert R >= B*j and D >= R
        W = H*(t//j**7) if alternate else Q**2//j**8
        V = j**3 * W
        copies = V//H
        X, Y = 2*R//W, 2*D//W  # boundary crossings (exclude initial visits)
        assert W >= H and V*j**4 <= Q*Q and copies*j**4 <= 2*t
        assert j**4*X*H <= 4*B
        assert 2*i*W + 256*n*(1 + V//(16*Q)) <= V//16
        # Charge every repeated seed coordinate using a pair of chunks.
        chunks = V//Q
        assert 7*V//8 - d*chunks*(chunks-1)//2 >= (3*V+3)//4
        assert 8*((3*V)//4 - (V+1)//2 - (V//16+1)) >= V
        heavy += 2*(16*Z + 32*Q*(X+1+B//V)) + Q*(X+1)
        split += X*H
        header += copies*(512*n+16*i)
        first += copies*n*X
        later += copies*i*Y
        # At most floor(3 V / Q) distinct side chunks from this tile.
        overlap += d*(H//Q)*(3*V//Q)
        neighbors += copies
    assert count == 0 or (C*count)**13 <= t
    assert count == n or (C*(count+1))**13 > t
    assert C**4*(split-(n+1)*H) <= 8*B
    assert C**9*first <= 8*B and C**6*later <= 4*B
    deleted = split + heavy + 16*(header + 512*first + 16*later)
    assert 2*deleted <= B and 4*overlap <= H
    assert 16*(H.bit_length()+n.bit_length()+2) < H
    m = (32*Z+H-1)//H
    assert 2*H*neighbors*m <= B and 32*Z <= m*H <= 33*Z <= B
    return count, (deleted*10**6+B-1)//B, (overlap*10**6+H-1)//H

def audit(a, b, n, C):
    assert 0 < 8*a < b
    S = threshold(a, b, n)
    L = (S-1).bit_length()
    Z = S*L
    B = 1 << (n-1)
    qbits = (Z.bit_length()-1)//2 - 8
    Q = 1 << qbits
    d = (4*b+a-1)//a
    assert n-1-qbits <= (d+1)*qbits
    w = (n+S+1).bit_length()
    assert w+S*(2+2*w) <= 8*Z
    ell = 1 << ((L//2).bit_length()-1)
    assert 4*Q**2//ell + 2*ell + 2**ell + 100*n*n < S
    top = isqrt(Q*Q//n)
    assert n*top**2 <= Q**2 < n*(top+1)**2
    # Upper endpoint. Check the growth claims by squaring, without floats.
    assert n//b*a <= L <= n
    assert top**2 * 2**22 * b >= S*a
    H = Q*(Q//top)
    assert H**2 * 2**22 * b >= n*n*S*a
    # Outside the allowed range use t=Q as a test of this proof only.
    # The raw read budget for index one then grows with n relative to B.
    W = Q**2//C**8
    raw = (C**3*W//Q)*n*(2*(B*Q//C**12)//W)
    assert raw*C**9 >= n*B//2
    points = {top-1, top, isqrt(top)}
    for i in (1, 2, 4, n):
        enter = (C*i)**13
        if enter <= top:
            points.update((enter-1, enter))
    rows = []
    for t in sorted(points):
        one = check(n, B, Z, Q, d, C, t, False)
        two = check(n, B, Z, Q, d, C, t, True)
        assert one[0] == two[0]
        rows += [one, two]
    print(f"mu={a}/{b} n={n} settings={len(rows)}",
          "eligible", sorted({r[0] for r in rows}),
          "max loss and collision ppm", max(r[1] for r in rows), max(r[2] for r in rows))
    return len(rows)


if __name__ == "__main__":
    total = sum(audit(a, b, n, 32) for a, b, n in (
        (1, 9, 4096), (3, 25, 6400), (1, 101, 22222)))
    print("width and parameter cases", total)
