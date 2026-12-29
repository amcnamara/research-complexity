"""Full-grid replay with one bit per height per colour.

Each case supplies t addresses and signs, makes r adaptive reads, fixes a
transcript and checks the entire remaining Boolean cube. The three colour
masks are computed from threshold comparisons, with a separate scalar
check of each piece. No external array library is needed.
"""
from itertools import product
from math import comb
from compact import Adversary, orders
from gaps import increment, width


def pack(vals):
    masks = [0, 0, 0]
    for y, v in enumerate(vals):
        masks[(v+2) % 3] |= 1 << y
    return masks


def less(vals, H):
    # threshold indexed by t + H + 1, entry y set if vals[y] < t
    buckets = [0]*(2*H+3)
    for y, v in enumerate(vals):
        buckets[v+H+2] |= 1 << y
    for i in range(1, len(buckets)):
        buckets[i] |= buckets[i-1]
    return buckets


def strip(word, ref, cap, length):
    H = len(word)-1
    m = (1 << (H+1))-1
    assert max(map(abs, word)) <= cap and cap+abs(ref[-1]) <= length
    original, center = pack(word), pack(ref)
    lower = sum(1 << y for y, (a, b) in enumerate(zip(word, ref)) if a < b)
    higher = sum(1 << y for y, (a, b) in enumerate(zip(word, ref)) if a > b)
    lt, small = less(word, H), less(ref, H)
    for x in range(length+1):
        t = x-cap
        low = lower & lt[H+1+t]
        high = higher & ~lt[H+2-t]
        middle = (low & small[H+2+t]) | (high & ~small[H+1-t])
        result = [(a & ~(low | high)) | (b & middle)
                  for a, b in zip(original, center)]
        result[(2+t) % 3] |= low & ~middle
        result[(2-t) % 3] |= high & ~middle
        assert result[0] | result[1] | result[2] == m
        if x in (0, 1, cap//2, cap-1, cap, length):
            assert result == pack(min(max(v, min(c, t)), max(c, -t))
                                  for v, c in zip(word, ref))
        yield result


def join(a, b, acap, bcap, length):
    assert a[0] == b[0] == 0 and a[-1] == b[-1]
    C = a[-1]
    ref = [min(y, abs(C)) * (1 if C >= 0 else -1) for y in range(len(a))]
    cut = acap+abs(C)
    left = list(strip(a, ref, acap, cut))
    right = list(strip(b, ref, bcap, length-cut))
    assert left[-1] == right[-1]
    return left + right[-2::-1]


def add(word, y, sign):
    assert word[y+1] == word[y+2] == 2
    word[y+1], word[y+2] = (0, 1) if sign == 1 else (1, 0)


def lift(word):
    heights = [0]
    for a, b in zip(word, word[1:]):
        heights.append(heights[-1]+increment(a, b))
    return heights


def assemble(n, votes, z):
    H, W = len(z)-1, (len(z)-1)//2
    exterior = [-1 if y <= 3 else -2 for y in range(H+1)]
    pulse = [2]*(H+1)
    add(pulse, 2, -1)
    left, right = pulse.copy(), [2]*(H+1)
    slots = []
    for i, v in enumerate(votes):
        y = 6+3*i
        sign = 1 if i < n else -1
        if v == (sign == 1):
            add(right, y, -sign)
            slots.append((H-1, y+1, 0, sign))
        else:
            add(left, y, sign)
            slots.append((1, y+1, 1, sign))
    cols = [pack(exterior), pack(lift(pulse))]
    cols += join(lift(left), z, 3*n, W-13*n, W-2)
    other = join(z, lift(right), W-13*n, 3*n, W-1)
    assert cols[-1] == other[0] == pack(z)
    cols += other[1:]+[pack([0]*(H+1))]
    assert len(cols) == H+1
    return cols, slots


def inspect(cols):
    H = len(cols)-1
    assert cols[0] == [((1 << (H+1))-1) ^ 15, 15, 0]
    assert cols[H][2] == (1 << (H+1))-1
    ends = 1 | (1 << H)
    found = set()
    for x, (l, r) in enumerate(zip(cols, cols[1:])):
        assert r[2] & ends == ends
        up_l, up_r = [a >> 1 for a in l], [a >> 1 for a in r]
        # CCW order for lower left and upper right faces.
        for which, (a, b, c) in enumerate(((l, r, up_l), (up_r, up_l, r))):
            for step in (1, -1):
                mask = 0
                for i in range(3):
                    mask |= a[i] & b[(i+step) % 3] & c[(i-step) % 3]
                while mask:
                    bit = mask & -mask
                    found.add((x, bit.bit_length()-1, which, step))
                    mask ^= bit
    return found


def check_case(n, L, t, u, order):
    H = 9*L
    f = 2*n-1
    b = min(f-t, width(u))
    fixed = [i % 2 for i in range(f-b)]
    assert sum(fixed) == (n-1)-b//2
    tree = Adversary(L, n, b)
    sites = list(range(1, H))
    # Addresses and signs of t fixed slots are determined before any reads.
    supplied = []
    for i, v in enumerate(fixed[:t]):
        s = 1 if i < n else -1
        right = v == (s == 1)
        supplied.append((H-1 if right else 1, 7+3*i, int(not right), s))
    seed = 1+sum(x+y+j+s for x, y, j, s in supplied)
    for k in range(H-1-u):
        y = sites.pop(seed % len(sites)) if order is None else order[k]
        seed = (13*seed + 31*tree.read(y) + k) % H
    walks = {}
    coefficient = 0
    for free in product((0, 1), repeat=b):
        D = sum(free)-b//2
        if D not in walks:
            walks[D] = tree.realize(D)[0]
        z = walks[D]
        cols, slots = assemble(n, fixed+list(free), z)
        faces = inspect(cols)
        assert faces == set(slots) and slots[:t] == supplied
        assert sum(s for x, y, j, s in faces if x >= H//2) == D
        assert all((cols[H//2][c] >> y) & 1 for y, c in tree.colours.items())
        coefficient += (-1)**(b-sum(free))*int(D > 0)
    h = b//2+1
    assert coefficient == (-1)**(b-h)*comb(b-1, h-1)
    return 2**b


def neutral(n, g, t, u):
    """Supply g cancelling pairs plus t more slots, then read the seam."""
    L = 128*n
    H = 9*L
    m = 2*(n-g)-1
    b = min(m-t, width(u))
    ids = list(range(n-g))+list(range(n, 2*n-1-g))
    known = [i % 2 for i in range(m-b)]
    marked = ids[:t]+[i for i in range(2*n-1) if i not in ids]
    tree = Adversary(L, n, b)
    for y in range(1, H-u):
        tree.read(y)
    witness = None
    coefficient = 0
    for free in product((0, 1), repeat=b):
        votes = [None]*(2*n-1)
        for j in range(g):
            i = n-g+j
            votes[i], votes[i+n-1] = j % 2, 1-(j % 2)
        for i, v in zip(ids, known+list(free), strict=True):
            votes[i] = v
        D = sum(votes)-(n-1)
        assert D == sum(free)-b//2
        cols, slots = assemble(n, votes, tree.realize(D)[0])
        assert set(slots) == inspect(cols)
        supplied = [slots[i] for i in marked]
        if witness is None:
            witness = supplied
        assert supplied == witness
        assert all((cols[H//2][c] >> y) & 1 for y, c in tree.colours.items())
        # A complete seam always suffices, including these neutral rows.
        seam = [next(c for c in range(3) if (cols[H//2][c] >> y) & 1) for y in range(H+1)]
        assert lift(seam)[-1] == -3*D
        coefficient += (-1)**(b-sum(free))*int(D > 0)
    assert coefficient != 0
    return 2**b


def unanimous():
    count = 0
    for k in range(1, 65):
        for rp, rn in product(range(k+1), range(k)):
            lp, ln = k-rp, k-1-rn
            votes = rp+ln
            assert (votes in (0, 2*k-1)) == (not rp*rn and not lp*ln)
            if not rp*rn and not lp*ln:
                assert rp-ln == int(rp-rn > 0)
            count += 1
    return count


def main():
    total = faces = 0
    for n, t, u, kind in ((1, 0, 1, None), (2, 0, 4, 0), (2, 1, 3, 3),
                          (2, 2, 1, 1), (3, 0, 7, None), (3, 1, 2, 6),
                          (2, 0, 2176, None), (3, 2, 6, 4)):
        L = 128*n
        order = list(orders(9*L))[kind] if kind is not None else None
        count = check_case(n, L, t, u, order)
        print("n", n, "supplied", t, "unread", u, "grids", count)
        total += count
        faces += count*2*(9*L)**2
    for n, g, t, u in ((3, 1, 0, 4), (4, 2, 1, 7)):
        count = neutral(n, g, t, u)
        total += count
        faces += count*2*(9*128*n)**2
    print(total, "grids,", faces, "triangle tests,", unanimous(), "sign profiles")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
