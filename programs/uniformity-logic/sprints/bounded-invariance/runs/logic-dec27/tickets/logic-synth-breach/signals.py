"""Adverse schedule tests. No search for a source computation or decision procedure."""
from itertools import accumulate, product


def root_bounds():
    checks = 0
    for d, c, payload in product(range(2, 11), (1, 2, 5, 17), (1, 3, 15)):
        b = payload + d - 2
        k = 4 * (c + 1)
        a = 2 * b * k
        cycles = 2 * d * b ** (d - 1) * k ** d
        f = (2 * b) ** d
        for x in range(1, 257):
            y = 2 * b * x
            assert y ** d <= f  # gap paid even before a partial growth
            f += y * cycles * (2*x) ** (d-2)
            u = a * (x+1)
            n = u**d - 1
            assert (a*x)**d <= f and f + a**d * x <= n+1
            assert f + (y+2*b) * cycles * (2*x+2)**(d-2) > n
            for plus in (0, 1):
                moves = y*c*k + c*a + plus
                assert f + moves <= n
                # For q = floor((g-1)/c), breach requires the rounded root
                # to be <= q. Test the integer boundaries without floats.
                def breach(g, m):
                    q = (g - 1) // c
                    return m+1 <= q**d if plus else m < (q+1)**d
                assert breach(moves, n) and not breach(moves, n+1)
                assert not breach(y, f)
                checks += 1
    return checks


# Literal two-bit toy data projection for d=2, c=1. A row is all
# continue (00) or all STOP (01), then a delimiter (10).
K, A, C, HEADER = 8, 32, 512, 16


def toy_word(t):
    return "0"*HEADER + "".join(
        (("01" if i == t else "00") * (2*i+1) + "10") * C for i in range(t+1))


class End(Exception):
    pass


def toy_scan(word, plus):
    near = far = peak = 0
    release = None

    def read(paired):
        nonlocal near, far, peak
        start = far
        for _ in range(2):
            if far == len(word):
                raise End
            far += 1
            near += paired
            peak = max(peak, far - near)
            assert peak**2 <= far
        return word[near-2:near] if paired else None, word[start:far]

    def advance(paired):
        nonlocal near, far, peak
        if far == len(word):
            raise End
        far += 1
        near += paired
        peak = max(peak, far-near)

    try:
        if not word.startswith("0"*HEADER):
            raise End
        near = far = HEADER
        _, tag = read(False)
        if tag not in ("00", "01") or read(False)[1] != "10":
            raise End
        while True:
            for _ in range(1, C):
                while True:
                    old, new = read(True)
                    if old != new:
                        raise End
                    if old == "10":
                        break
            if tag == "01":
                break
            _, tag = read(False)
            if tag not in ("00", "01"):
                raise End
            while True:
                old, new = read(True)
                if new != tag:
                    raise End
                if old == "10":
                    break
            if read(False)[1] != "10":
                raise End

        release = far
        while True:
            block = ""
            for _ in range(2):
                block += word[near]
                for j in range(K):
                    advance(j == 0)
            if block == "10":
                break
        for _ in range(A+plus):
            advance(False)
    except End:
        pass
    return release, peak, far


def toy_edits():
    bad = tails = 0
    for t in range(3):
        prefix = toy_word(t)
        f = len(prefix)
        assert f == HEADER + A*A*(t+1)*(t+2)
        # Whole first word, then each side of selected row boundaries.
        positions = range(f) if t == 0 else {
            z for i in range(t+1) for end in (len(toy_word(i)),)
            for k in (0, 1, C//2, C-1) for j in range(-4, 5)
            if 0 <= (z := end - 4*(i+1)*k + j) < f}
        for pos in positions:
            edit = prefix[:pos] + str(1-int(prefix[pos])) + prefix[pos+1:]
            for w in (prefix[:pos], edit + "0"*256):
                trigger, gap, _ = toy_scan(w, 0)
                assert trigger is None and gap**2 <= len(w)
                bad += 1
        u = A*(t+2)
        n = u*u-1
        for plus in (0, 1):
            quota = u + plus
            for length in [*range(f, f+quota+1), n-1, n, n+1, n+100]:
                tail = ("011010" * ((length-f)//6+1))[:length-f]
                trigger, gap, used = toy_scan(prefix + tail, plus)
                assert trigger == f and gap <= quota
                assert used == min(f+quota, length)
                if length >= f+quota:
                    assert gap == quota
                    violation = (gap-1)**2 >= length+1 if plus else gap**2 > length
                    assert violation == (length <= n)
                tails += 1
    return bad, tails


def square_bounds():
    tests = 0
    for p in (16, 32, 64):
        b, L = p*p, 4*p
        beta = b.bit_length()-1
        paid, previous, older = 1 << p, 0, 0
        for j in range(1, 257):
            assert paid >= 1 << (p*j)
            paid += b*j*j << (p*(j+1))
            r = (j*j).bit_length()
            h = L*j+beta+r
            peak = h*h+1
            assert older <= h*h
            for N in sorted({1 << (j-1), 3*(1 << (j-1))//2, (1 << j)-1}):
                f = paid + b*j*j*((1 << (L*j))+40*N)
                target = f+peak
                assert N.bit_length() == j and previous < f
                assert peak < 40*b*j*j
                assert (f+1).bit_length() == (target+1).bit_length() == h
                assert target+1 - (b*j*j << (L*j)) < (1 << (L*j))
                assert peak == (target+1).bit_length()**2 + 1
                previous = target
                tests += 1
            older = peak
    return tests


def weighted_row(j, p=16):
    # Counts constructed independently from the sum-of-squares formula.
    layout = [1]
    for _ in range(1, j):
        layout = [v for s in layout for v in ([1, 0, 0] if s else [0])] + [1]
    assert len(layout) == j*j and sum(layout) == j
    r = len(layout).bit_length()
    b, L = p*p, 4*p
    beta = b.bit_length()-1

    def slots(total, width):
        return [min(width, max(0, total - i*width)) for i in range(len(layout))]

    weights = [L*L+2*L*beta*s+2*beta*a+2*L*e+z
               for s, a, e, z in zip(layout, slots(r, 2), slots(r*j, 2), slots(r*r, 4))]
    spans = [v for cost in weights for v in ((b, True), (cost-b, False))]
    spans.append((beta*beta+1, False))
    peak = (L*j+beta+r)**2+1
    assert min(weights) >= b and sum(weights)+beta*beta+1 == peak

    # Cut on both sides of each change of motion and feed an overlong suffix.
    cuts = {0, peak+500}
    for end in accumulate(size for size, _ in spans):
        cuts.update((end-1, end, end+1))
    for length in cuts:
        gap, left = b*len(layout), length
        for width, simultaneous in spans:
            used = min(width, left)
            left -= used
            if not simultaneous:
                gap += used
            if not left:
                break
        assert (gap == peak) == (length >= peak)
        assert gap <= peak
    return len(cuts)


def tail_rows():
    checks = 0
    # Model only the countdown and release gate, after a verified success.
    def passes(N, rows):
        digit, copies = N, 0
        for new, identical in rows:
            if new != digit or not identical:
                return False
            copies += 1
            if copies == 40:
                if digit == 1:
                    return True
                copies = 0
                digit -= 1
        return False

    for N in (1, 2, 3, 4, 7, 8, 15, 16):
        rows = [(v, True) for v in range(N, 0, -1) for _ in range(40)]
        assert passes(N, rows + [(0, False)])
        for i in range(len(rows)):
            assert not passes(N, rows[:i])
            for replacement in ((rows[i][0], False), (rows[i][0] ^ 1, True)):
                assert not passes(N, rows[:i] + [replacement] + rows[i+1:])
            checks += 3
    return checks


if __name__ == "__main__":
    print("root arithmetic", root_bounds())
    print("root truncations/edits, suffixes", toy_edits())
    print("square endpoints", square_bounds())
    print("weighted motion cuts", sum(weighted_row(j) for j in range(1, 13)))
    print("countdown truncations/edits", tail_rows())
