"""Exact checks for proof.md. Run with python3 -B check.py.

The small layout uses direct masks on a restricted alphabet. It tests list
coverage and the actual intervals, not the asymptotic random dictionaries.
The large calculations use integers and fractions without allocating a grid.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, isqrt

ALPHA = F(1, 10000)
L0 = F(3000, 3499)
J_UP, K_UP = F(5, 12), F(4, 15)


def triples(radii, shift):
    """Pairs of signed offsets whose sum is in shift +/- the third radius."""
    a, b, c = radii

    def triangle(z):
        return (z + 1) * (z + 2) // 2 if z >= 0 else 0

    def through(z):
        u = z + a + b
        return (triangle(u) - triangle(u - 2*a - 1) - triangle(u - 2*b - 1)
                + triangle(u - 2*a - 2*b - 2))

    return through(shift + c) - through(shift - c - 1)


def union_size(D, widths, full):
    return D * sum(widths) - sum(i*j for i, j in combinations(widths, 2)) + full


def grid(D, ordinary, special, shift):
    """Enumerate every vertical, tagging its selected fields in slope order."""
    m = D // 3
    offsets = {}
    for kind, centers, radii in [('o', (0, 0, shift), ordinary),
                                  ('s', (m, m, -2*m), special)]:
        for j, (center, radius) in enumerate(zip(centers, radii), 1):
            for v in range(center-radius, center+radius+1):
                key = j, v % D
                assert key not in offsets
                offsets[key] = kind
    lines = {}
    for x, y in product(range(D), repeat=2):
        w = y-x, -2*(y-2*x), y-3*x
        assert sum(w) == 0
        keys = [(j, z % D) for j, z in enumerate(w, 1)]
        lines[x, y] = tuple((j, z, offsets[j, z]) for j, z in keys if (j, z) in offsets)
    sizes = Counter(k for fields in lines.values() for k in fields)
    assert len(sizes) == len(offsets) and set(sizes.values()) == {D}
    counts = Counter(''.join(k[2] for k in fields) for fields in lines.values())
    n, s = triples(ordinary, shift), (2*special[0]+1)*(2*special[2]+1)
    assert counts['ooo'] == n and counts['sss'] == s
    assert sum(counts[k] for k in counts if len(k) == 3) == n+s
    widths = [2*(i+j)+2 for i, j in zip(ordinary, special)]
    assert D**2-counts[''] == union_size(D, widths, n+s)
    assert counts['os'] > 0 and counts['so'] > 0
    return lines, counts


def layout(D, lines, repeated):
    """Pack one choice-A message. Decode verticals only from interval replies."""
    h = D**3
    limit = h // 8
    # Use one D-bit mask per local set and a padded common field longer
    # than a short read. The last letter is always present on special triples.
    common = 1 << (D-1)
    permission = defaultdict(int)
    attached = defaultdict(list)
    layers = [[0]*3 for _ in range(D)]
    needed = {}
    for (x, y), fields in lines.items():
        v = x, y
        kind = fields[0][2] if len(fields) == 3 else None
        mask = 0
        for z in range(D):
            letter = (x + 3*y + z % 4) % (D-1) if repeated else (x + y) % (D-1)
            if kind == 's' and (z == 0 or not repeated):
                letter = D-1
            bit = 1 << letter
            mask |= bit
            level = {None: 0, 's': 1, 'o': 2}[kind]
            if not (kind == 's' and bit & common):
                for i in range(level, 3):
                    layers[z][i] |= bit
        needed[v] = mask
        for k in fields:
            permission[k] |= mask & ~common if kind == 's' else mask
        if 0 < len(fields) < 3:
            attached[fields[0]].append(v)

    # Each string character is one bit. Only the offset map and lengths
    # are public. A residual is in its first strip's field.
    message = format(common, f'0{h//16}b')
    common_end = block_end = len(message)
    assert common_end > 3*D**2
    spans, residual = {}, {}

    def in_block(k):
        return k[0] == 3 and k[2] == 's'

    for k in sorted(permission, key=lambda key: (not in_block(key), key)):
        start = len(message)
        message += format(permission[k], f'0{D}b')
        for v in attached[k]:
            residual[v] = len(message) - start
            message += format(needed[v], f'0{D}b')
        spans[k] = start, len(message)
        assert len(message) - start <= 3*D**2
        if in_block(k):
            block_end = len(message)
    assert block_end <= limit
    layer_start = len(message)
    message += ''.join(format(bits, f'0{D}b') for layer in layers for bits in layer)
    assert len(message) <= h
    message = message.ljust(h, '0')

    # Full access on horizontals. Checking each row on every incident
    # horizontal is equivalent to checking the entire requested lines.
    c = int(message[:common_end], 2)
    for z in range(D):
        pos = layer_start + 3*D*z
        a0, a1, a2 = [int(message[i:i+D], 2) for i in range(pos, pos+3*D, D)]
        assert a0 | a1 == a1 and a1 | a2 == a2
        for (x, y), fields in lines.items():
            bit = 1 << ((x + 3*y + z % 4) % (D-1) if repeated else (x + y) % (D-1))
            if len(fields) == 3 and fields[0][2] == 's' and (z == 0 or not repeated):
                bit = 1 << (D-1)
            if len(fields) < 3:
                assert bit & a0
            for k in fields:
                i, _ = spans[k]
                p = int(message[i:i+D], 2)
                decoded = (p & a2) if k[2] == 'o' else c | (p & a1)
                assert bit & decoded

    essential = inside = 0
    used_thirds = set()
    for v, fields in lines.items():
        reads = []

        def read(start, stop):
            reads.append((start, stop))
            assert len(reads) <= 3 and 0 <= start < stop <= h
            assert stop-start <= (limit if len(reads) == 3 else 3*D**2)
            return message[start:stop]

        replies = [read(*spans[k]) for k in fields[:2]]
        if len(fields) < 3:
            if fields:
                pos = residual[v]
                mask = int(replies[0][pos:pos+D], 2)
                inside += any(in_block(k) for k in fields)
            else:
                assert not reads
                continue
            exception = 0
        else:
            k = fields[2]
            if in_block(k):
                block = read(0, block_end)
                used_thirds.add(k)
                exception = int(block[:common_end], 2)
                i, j = spans[k]
                replies.append(block[i:j])
            else:
                exception = 0
                replies.append(read(*spans[k]))
            mask = (1 << D) - 1
        for reply in replies:
            mask &= int(reply[:D], 2)
        assert len(reads) == len(fields)
        assert needed[v] & ~(mask | exception) == 0
        if needed[v] & ~mask:
            assert len(reads) == 3 and in_block(fields[2])
            essential += 1
    assert inside > 0 and essential > 0
    assert used_thirds == {k for k in spans if in_block(k)}
    return block_end, inside, essential


def radius(D, target, gamma=F(0)):
    """Exact floor of (p-gamma)*D/2, using the monotone lower branch."""
    def fits(n):
        y = F(2*n, D) + gamma
        assert 0 <= y <= F(1, 2)
        return 3*y*(1-y) <= target

    lo, hi = 0, D//8
    assert fits(lo) and not fits(hi)
    while hi - lo > 1:
        n = (lo+hi)//2
        if fits(n):
            lo = n
        else:
            hi = n
    return lo


def large(D, epsilon):
    h = D**3
    eta = min(ALPHA, epsilon/4)
    sigma = ALPHA * eta
    t = sigma/100
    x, a = F(1001, 2501)+t, F(502, 3003)+3*t
    b, c = F(499, 3000)-t, F(2501, 1001000)-t
    L = L0+t/2
    assert F(6, 7) < L0 < L < F(8574, 10000)
    gamma = (ALPHA, 2*ALPHA, eta)
    N = radius(D, a-c)
    ordinary = [radius(D, a-c, g) for g in gamma]
    special = [floor(g*D/2) for g in gamma]
    assert special[0]+special[2] <= special[1]
    assert (4*N+1)*100 < 13*D and (max(special)+2)*1000 < D
    assert 6*N+1 < D
    lo, hi = 0, 3*N+1
    target = (c-sigma)*D**2
    assert triples(ordinary, lo) > target > triples(ordinary, hi) == 0
    while hi-lo > 1:
        mid = (lo+hi)//2
        if triples(ordinary, mid) <= target:
            hi = mid
        else:
            lo = mid
    n = triples(ordinary, hi)
    assert n <= target < triples(ordinary, lo) <= n + 2*(2*N+1)
    spec = [2*k+1 for k in special]
    m = spec[0] * spec[2]
    widths = [2*k+1+j for k, j in zip(ordinary, spec)]
    union = union_size(D, widths, n+m)
    assert 0 < m < n and 400*(n+m) < D**2
    assert x*F(n+m, D**2) < F(1, 1000)
    b_layers = ceil(b*D)
    v_miss = x*(1-F(union, D**2))
    h_miss = (1-x)*(1-F(b_layers, D))*2/3
    # At most 4D+1 common tests, 4D^2 lists and D^2+4D+1 fields.
    # For these sizes exp(-2D) and exp(-h^3) are both at most D^(-8).
    assert 2*D > 8*D.bit_length() and h**3 > 2*D
    assert 2*(4*D+1) < D**8
    assert max(v_miss, h_miss)+F(10*D**2, D**8) < F(1, 3)

    # Public field rounding, tilted search and first-acceptable overheads.
    rho = isqrt(h)+1
    extra = 1 + 3*h.bit_length()
    strip = J_UP*(D**2+rho)+D**2*L+(D+1)*extra
    assert strip < 3*D**2 <= floor(epsilon*h)
    common = K_UP*m*D + 2*D**2 + 1 + extra
    block = common + 3*D**2*spec[2]
    assert block <= floor(epsilon*h)
    charge = (h+union*D-2*(n+m)*D)*L + n*D*(5*L/3) + m*D*(5*J_UP/2)
    A = common + charge + (sum(spec)+2*D)*J_UP*rho + (D**2+4*D)*extra
    B = (D+b_layers)*(L*D**2+extra)
    assert A < h and B < h
    # d0-d = d*(2^(t/2)-1) > t/8 since d>1/2 and ln(2)>1/2.
    assert 8*D**2 + 1 + (1+2*h).bit_length() < h*t/8
    print('size bits', D.bit_length(), 'epsilon', epsilon,
          'supplier slacks / (h*t) at least', floor((h-A)/(h*t)*1000)/1000,
          floor((h-B)/(h*t)*1000)/1000,
          'block/allowance at most', ceil(1000*block/(epsilon*h))/1000)


def main():
    assert F(4, 3)**12 < 2**5 and F(81, 56)**15 < 2**8
    assert F(5, 3)*F(6, 7)-K_UP-5*J_UP/2 > F(1, 10)
    z = F(2, 9) + F(7, 9)*F(3, 4)**3
    assert z == F(317, 576) and z + (1-z)/400 < F(55193, 100000)
    assert 2**6 * F(9, 16)**7 > 1 and F(9, 16)**3 < F(1, 4)
    shifts = bases = addresses = 0
    for D, o, s in [(61, (2, 1, 2), (1, 2, 1)),
                    (97, (3, 2, 3), (2, 4, 1)),
                    (127, (4, 3, 4), (3, 6, 2))]:
        for off in range(3*max(o)+2):
            lines, counts = grid(D, o, s, off)
            shifts += 1
            bases += D**2
            if off == 1:
                for repeated in [False, True]:
                    block, inside, essential = layout(D, lines, repeated)
                    assert essential == counts['sss']
                    addresses += D**2
                    print('D', D, 'vary with height', repeated, 'block', block,
                          'cap', D**3//8, 'short inside', inside,
                          'mixed pairs', counts['os']+counts['so'],
                          'ordinary triples', counts['ooo'], 'need common', essential)
    print(shifts, 'shifts', bases, 'base points', addresses, 'vertical address tests')
    for power in [0, 3, 4, 6, 9, 12, 24]:
        large(2**(127 if power <= 12 else 521)-1, F(1, 10**power))


if __name__ == '__main__':
    main()
