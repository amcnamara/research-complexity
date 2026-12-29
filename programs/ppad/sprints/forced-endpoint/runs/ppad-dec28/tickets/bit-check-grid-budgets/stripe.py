"""Structural check of the cited stripe placement. No oracle or search.

Synthetic predicates have supplied truth tables. The printed label circuit
is evaluated in parallel over ALL heights of each distinct column type.
"""

from collections import defaultdict
from itertools import product


def word(x, width):
    assert 0 <= x < 1 << width
    return format(x, f"0{width}b")


def unary(x):
    return "1" * x + "0"


def field(x):
    n = max(1, x.bit_length())
    return unary(n) + word(x, n)


def print_case(k, L, nu, tables, seed, pad=0):
    assert len(tables) == k and L >= nu + 3
    h = k*L + 2
    c = (2*k+1).bit_length()
    r = h + c
    W = 72 << r
    nx = (2*W).bit_length()
    ny = W.bit_length()
    i = nx + ny
    # Wire indices start at zero. Tables list 00, 01, 10, 11 in order.
    gates = []

    def gate(a, b, table):
        assert max(a, b) < i + 2 + len(gates)
        gates.append((a, b, table))
        return i + 1 + len(gates)

    def equals(start, length, val):
        out = i + 1
        for p in range(length):
            out = gate(out, start+p, "0001" if val >> p & 1 else "0010")
        return out

    def join(a, b):
        return gate(a, b, "0111")

    # Horizontal stripe is a single high nibble. Blank outside it.
    stripe = equals(r+4, nx-r-4, 4)
    on = equals(nx+h, ny-h, 0) if seed else i
    low = i
    for a, table in enumerate(tables, 1):
        success = i
        for y in range(1 << nu):
            if table >> y & 1:
                success = join(success, equals(nx+h-nu, nu, y))
        band = equals(nx+h, ny-h, 2*a)
        shift = (k-a)*L
        use = gate(gate(success, band, "0001"), nx+shift+1, "0010")
        on = join(on, use)
        z = seed ^ (a & 1)
        low = join(low, gate(use, nx+shift, "0010" if z else "0001"))
    high = gate(stripe, on, "1110")
    for _ in range(pad):
        gate(i, i+1, "0110")
    g = len(gates)
    w = (i+g+1).bit_length()
    body = "".join(word(a, w)+word(b, w)+op for a, b, op in gates)
    addr = word(W-1+seed, nx)[::-1] + "0"*ny + "0"
    code = (field(W//2) + field(2) + field(0) + unary(i) + unary(g)
            + body + word(low, w) + word(high, w) + addr)
    assert len(code) == 6*k*L + 66 + 6*c + g*(5+2*w) + 2*w
    return code


def read(code):
    pos = 0

    def take(n):
        nonlocal pos
        pos += n
        assert pos <= len(code)
        return code[pos-n:pos]

    def number():
        return len(take(code.index("0", pos)-pos+1)) - 1

    def get():
        bits = take(number())
        assert len(bits) == 1 or bits[0] == "1"
        return int(bits, 2)

    S, t, R = get(), get(), get()
    assert S > 0 and S % 36 == 0 and t == 2 and R == 0
    W = t*S
    nx, ny = (2*W).bit_length(), W.bit_length()
    i, g = number(), number()
    assert i == nx + ny
    w = (i+g+1).bit_length()
    assert (1 << (w-1)) < i+g+2 <= 1 << w

    def ref(limit):
        x = int(take(w), 2)
        assert x < limit
        return x

    ops = [(ref(i+2+d), ref(i+2+d), take(4)) for d in range(g)]
    outputs = ref(i+g+2), ref(i+g+2)
    given = int(take(nx)[::-1], 2), int(take(ny)[::-1], 2), int(take(1))
    assert pos == len(code)
    return W, nx, ny, ops, outputs, given, w


def column_masks(code):
    W, nx, ny, ops, (low, high), given, _ = read(code)
    all_y = (1 << (W+1)) - 1
    interior_y = all_y ^ (1 << W) ^ 1
    width = 1 << (nx-4)
    assert all(a >= nx-4 and b >= nx-4 for a, b, _ in ops)
    assert min(low, high) >= nx-4

    def bit(r):
        span = 1 << r
        out = ((1 << span)-1) << span
        while 2*span <= W:
            out |= out << (2*span)
            span *= 2
        return out & all_y

    vertical = [bit(p) for p in range(ny)]
    tables = {"0001": lambda a, b: a & b, "0010": lambda a, b: a & ~b,
              "0110": lambda a, b: a ^ b, "0111": lambda a, b: a | b,
              "1110": lambda a, b: all_y ^ (a & b)}

    def simulate(x):
        # Test whether the printed high output is identically one at this
        # column by forward propagation with arbitrary vertical inputs.
        horizontal = [(x >> p) & 1 for p in range(nx)]
        known = horizontal + [None]*ny + [0, 1]
        for a, b, op in ops:
            values = {int(op[2*u+v]) for u, v in product(range(2), repeat=2)
                      if known[a] in (None, u) and known[b] in (None, v)}
            known.append(next(iter(values)) if len(values) == 1 else None)
        if known[high] == 1:
            return 0, 0
        wires = [all_y * p for p in horizontal] + vertical + [0, all_y]
        for a, b, op in ops:
            wires.append(tables[op](wires[a], wires[b]))
        on = interior_y & ~wires[high]
        return on & ~wires[low], on & wires[low]

    raw = [simulate(x) for x in range(0, 2*W+1, width)]

    def column(x):
        u, v = (0, 0) if x in (0, 2*W) else raw[x//width]
        u |= int(x == W-1)
        v |= int(x == W)
        assert not (u & v)
        return u, v, all_y ^ (u | v)

    # Except at a change of high bits, side override or bottom exception,
    # adjacent columns are identical. Both triangles then repeat a label.
    cuts = {0, W-2, W-1, W, 2*W-1}
    cuts.update(x-1 for x in range(width, 2*W, width))
    observed = {}
    for x in cuts:
        sw, se = column(x), column(x+1)
        ne, nw = [m >> 1 for m in se], [m >> 1 for m in sw]
        for orient, (a, b, c) in enumerate(((sw, se, ne), (sw, ne, nw))):
            for sign in (-1, 1):
                mask = 0
                for start in range(3):
                    mask |= a[start] & b[(start+sign) % 3] & c[(start-sign) % 3]
                if mask:
                    observed[x, orient, sign] = mask
    return W, given, observed


def verify(k, L, nu, tables, seed):
    code = print_case(k, L, nu, tables, seed)
    W, given, found = column_masks(code)
    assert given == (W-1+seed, 0, 0)
    expected = defaultdict(int)
    expected[given[0], 0, 1] = 1
    for a, table in enumerate(tables, 1):
        z = seed ^ (a % 2)
        copies = 1 << (a*L-nu)
        step = 1 << ((k-a)*L)
        for u in range(1 << nu):
            if table & (1 << u):
                start = (2*a*(1 << nu)+u) << (k*L+2-nu)
                for r in range(copies):
                    y = start+(4*r+1)*step-1
                    expected[W*8//9-1, 0, 1-2*z] |= 1 << y
                    expected[W*10//9-1, 1, 2*z-1] |= 1 << y
    assert found == expected
    votes = [0, 0]
    boxes = defaultdict(int)
    for (x, _, sign), mask in found.items():
        assert mask.bit_length() <= W//2
        boxes[x//(W//2)] += sign * mask.bit_count()
        votes[(x >= W) ^ (sign < 0)] += mask.bit_count()
    assert set(boxes) <= {1, 2} and all(boxes.values()) and sum(boxes.values()) == 1
    last = max((i for i, table in enumerate(tables, 1) if table), default=0)
    win = seed ^ (last % 2)
    assert (boxes.get(2, 0) > 0) == (votes[1] > votes[0]) == win
    assert (2*min(votes) << (L-nu-2)) <= sum(votes)
    return sum(votes), int(seed != win)


def widths():
    args = (1, 4, 1, (2,), 1)
    code = print_case(*args)
    W, nx, ny, ops, _, _, w = read(code)
    before = column_masks(code)
    start = nx+ny+2+len(ops)
    for r in range(w, w+4):
        for delta in (-1, 0, 1):
            size = (1 << r) + delta
            padded = print_case(*args, pad=size-start)
            assert read(padded)[-1] == r + int(delta > 0)
            assert column_masks(padded) == before
    print("unchanged grids across wire widths", 12, "W", W)


def padding():
    # Deliberately nonmonotone slack of order p(N)^b. Do not allocate
    # enormous coordinate arrays. Use three sizes for the cost of a verifier.
    tested = 0
    branches = set()
    for j, b, C in product((1, 2, 5), (3, 4), (1, 19, 83)):
        for p in (1, 2, 3, 7, 19, 45, 100):
            nu = j*(1+C*p**(b-1))
            total = j*(j*C*p**(b-1)+j*2**j)
            for g in (total, total+1, total+512*j*j):
                L = 1 << (256*p)
                r = j*L+2+(2*j+1).bit_length()
                w = (2*r+15+g+1).bit_length()
                N = 2*((r+6)+2+1)+3 + 2*(2*r+15)+3 + g*(5+2*w)+2*w
                scale = 1 if N % 2 else 4
                branches.add(scale)
                D = (N+1).bit_length()**b // scale
                assert L >= nu+3 and N-D <= 6*j*(L-nu-2)
                tested += 1
    assert branches == {1, 4}
    print("oscillating slack checks at one fixed exponent", tested)


def sample():
    cases = total = minority = 0
    for k, nu in [(0, 0), (1, 1), (1, 2), (2, 1), (2, 2), (3, 0)]:
        for tables in product(range(1 << (1 << nu)), repeat=k):
            for seed in (0, 1):
                n, wrong = verify(k, nu+3, nu, tables, seed)
                cases += 1
                total += n
                minority += wrong
    print("boards, full faces, supplied minority", cases, total, minority)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    widths()
    padding()
    sample()
