"""Small adaptive example and exact integer budgets for the shared-law proof."""
from collections import defaultdict


def adaptive():
    # Four parallel rows J_c = (x,c) over GF(4) and two possible tile partners
    # from two layouts, p=c+1 and p=c+x. Addition is xor in a binary basis.
    # Bit 4*c+x is U[x,c]. The second partner meets J_c only at x=0.
    def row(c):
        return [4*c+x for x in range(4)]

    def side(c):
        return row(c ^ 1) + [4*(c ^ x) + x for x in range(4)]

    def project(u, positions):
        return sum(((u >> p) & 1) << j for j, p in enumerate(positions))

    private = []
    keep = []
    for c in range(4):
        missing = set(row(c)) - set(side(c))
        assert missing == set(row(c)[1:])
        private.append(sorted(missing))
        keep.append(sorted(set(range(16)) - missing))
    patterns = defaultdict(set)
    codes = set()
    hits = [0] * 4
    bad = 0
    for seed in range(1 << 16):
        offered = [c for c in range(4) if project(seed, private[c]) == 0]
        for c in offered:
            hits[c] += 1
        if not offered:
            continue
        c = min(offered)
        bad += 1
        patterns[c, project(seed, side(c))].add(project(seed, row(c)))
        # The missing bits have rank zero. No side string in the code.
        code = (c, project(seed, keep[c]))
        assert code not in codes
        codes.add(code)
    assert hits == [8192] * 4 and bad == 16 * (8**4 - 7**4)
    assert max(map(len, patterns.values())) == 1
    assert max(hits) < bad == len(codes) <= 4 * 2**13
    print("Fixed event, adaptive union, code capacity", hits[0], bad, 4 * 2**13)


def root2(power, degree):
    """Floor of 2**(power / degree) using integer arithmetic."""
    whole, rem = divmod(power, degree)
    if not rem:
        return 1 << whole
    x = 1 << (whole+1)
    value = 1 << power
    while True:
        y = ((degree-1)*x + value // x**(degree-1)) // degree
        if y >= x:
            assert x**degree <= value < (x+1)**degree
            return x
        x = y


def margins(a, b, n, r, s):
    assert 0 < 8*a < b and 128 <= r <= n
    d = (4*b+a-1)//a
    B = 1 << (n-1)
    L = (s-1).bit_length()
    Z = s * L
    t = (Z.bit_length()-1)//2 - 8
    Q = 1 << t
    W = Q*Q//r**8
    V = r**3*W
    H = Q * (W // (r**3 * Q))
    D = B * W // r**12
    assert n-1 >= t and n-1-t <= (d+1)*t
    assert Z < 2**18*Q*Q <= 4*Z
    assert W > 0 and V > H >= Q and 2*r**3*H >= W
    assert 2**20*r**11*H >= Z and 2**20*r**20*D >= B*Z
    assert r*B + D < 2**(2*n)
    assert 33*Z <= B
    # Catalogue bit bound and a conservative circuit cost.
    wbits = (n+s+1).bit_length()
    assert wbits + (2+2*wbits)*s <= 8*Z
    ell = 1 << ((L//2).bit_length()-1)
    assert 4*Q*Q//ell + 2*ell + 2**ell + 100*n*n < s

    # X and Y are visit caps including the initial or terminal fragment.
    X, Y = 1 + 2*r*B//W, 1 + 2*D//W
    M = B//V
    assert 2*r*W + 192*n*(1+V//(16*Q)) <= V//16
    assert 4*d*V <= Q*Q
    # Each portion exceeding the visit cap costs at most 16Q per visit.
    lost_loaded = 2 * (16*Z + 16*Q * (2*(X+M)))
    lost_scattered = Q * X
    lost = r*(lost_loaded + lost_scattered)
    lost += (r+1)*H + r*(X-1)*H
    # Full headers only on tiles visited while reading.
    total_bits = 192*n*r*(B//H)
    total_bits += (V//H)*r*(384*n*X + 16*r*Y)
    lost += 16*total_bits
    assert 2 * lost <= B
    assert 4*d*(H + 3*r*V) <= Q*Q
    m = (32*Z + H-1)//H
    assert 2*m*(H + r*V) <= B and 32*Z <= m*H <= 33*Z
    assert m*(H//2) >= 16*Z
    for size in (H, V):
        saving = (3*size)//4 - (size+1)//2 - (size//16+1)
        assert 8*saving >= size


def main():
    adaptive()
    trials = 0
    for a, b, n in ((1, 9, 18001), (3, 25, 15000), (1, 257, 257*1800)):
        s = root2(a*n, b)
        for r in (128, 129, n//2, n):
            margins(a, b, n, r, s)
            trials += 1
    print("Integer budgets passed", trials)


if __name__ == "__main__":
    main()
