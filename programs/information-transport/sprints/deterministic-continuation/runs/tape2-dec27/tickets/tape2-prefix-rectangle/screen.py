"""Finite field-separation and split-check tests for screen.md."""
from functools import lru_cache
from itertools import product

WIDTH, ROWS, K = 16, 16, 4


def scale(x, y, q):
    """Multiply in GF(2) or GF(4), reducing by X^2 + X + 1."""
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        if x & q:
            x ^= 3 if q == 2 else 7
        y >>= 1
    return z


@lru_cache(maxsize=None)
def index(address, q):
    x, coeff = address % q, address // q
    factor, y = 1, 0
    while coeff:
        y ^= scale(coeff % q, factor, q)
        coeff //= q
        factor = scale(factor, x, q)
    return y*q + x


def equations(q, cell):
    # Eight address bits, low bits fixed to x. At that x, every output
    # bit of the evaluation is a linear form in the higher address bits.
    x = cell % q
    a = q.bit_length()-1
    low = [(1 << j, (x >> j) & 1) for j in range(a)]
    return low + [(sum(1 << j for j in range(a, 8)
                       if (index((1 << j) | x, q) >> bit) & 1),
                   (cell >> bit) & 1) for bit in range(a, 2*a)]


def solve(eqs):
    pivots = {}
    for row, rhs in eqs:
        while row:
            k = row.bit_length()-1
            if k not in pivots:
                pivots[k] = row, rhs
                break
            old, value = pivots[k]
            row ^= old
            rhs ^= value
        if not row and rhs:
            return None
    answer = 0
    for k in sorted(pivots):
        row, rhs = pivots[k]
        if (answer & row).bit_count() % 2 != rhs:
            answer |= 1 << k
    return answer


def affine():
    pairs = {(index(z, 2), index(z, 4)) for z in range(256)}
    witnesses = []
    for a, b in product(range(4), range(16)):
        z = solve(equations(2, a) + equations(4, b))
        assert (z is not None) == ((a, b) in pairs)
        if z is not None:
            assert (index(z, 2), index(z, 4)) == (a, b)
            witnesses.append((a, b, z))
    # The candidate seeds are forced by the first 4 and 16 symbols.
    # Form truth vectors by OR of disjoint bit masks for each seed cell.
    def basis(q):
        return [sum(1 << z for z in range(256) if index(z, q) == j)
                for j in range(q*q)]

    def word(seed, masks):
        return sum(x for j, x in enumerate(masks) if (seed >> j) & 1)

    short, long = basis(2), basis(4)
    equal = different = 0
    for seed in range(1 << 16):
        a = word(seed, short)
        b = word(seed, long)
        probe = next((z for x, y, z in witnesses if ((seed >> x) ^ (seed >> y)) & 1),
                     None)
        assert (a == b) == (probe is None)
        if probe is None:
            equal += 1
        else:
            assert ((a ^ b) >> probe) & 1
            different += 1
    print("solvable index pairs", len(witnesses), "equal", equal, "separated", different)


@lru_cache(maxsize=None)
def sequence(seed):
    return [tuple((seed >> index(z*WIDTH+p, 4)) & 1 for p in range(WIDTH))
            for z in range(ROWS)]


@lru_cache(maxsize=None)
def invert(z, row):
    coords = [index(z*WIDTH+p, 4) for p in range(WIDTH)]
    assert sorted(coords) == list(range(16))
    return sum(value << j for value, j in zip(row, coords))


def checks(left, right, overlap=True):
    seeds = [invert(0, half[0]) for half in (left, right)]
    passes = []
    for i in range(K):
        lo, hi = i*ROWS//K, min(ROWS, (i+1)*ROWS//K + int(overlap))
        valid = all(((seeds[0] ^ seeds[1]) >> j) & 1 == 0
                    for j in range(i, 16, K))
        for half in (left, right):
            model = sequence(invert(lo, half[lo]))
            valid &= half[lo:hi] == model[lo:hi]
        passes.append(valid)
    return passes


def split():
    # Every local range is itself a well-formed field segment, so a
    # missing boundary check can escape all the ordinary local checks.
    choices = [sequence(v) for v in (0, 1, 0x81e7, 65535)]

    def patch(indices):
        return [choices[indices[z*K//ROWS]][z] for z in range(ROWS)]

    bad = leak = valid = 0
    for idx in product(range(4), repeat=2*K):
        left, right = patch(idx[:K]), patch(idx[K:])
        truth = left == right == sequence(invert(0, left[0]))
        assert all(checks(left, right)) == truth
        if truth:
            valid += 1
        else:
            bad += 1
            leak += all(checks(left, right, overlap=False))
    assert leak
    # A single assigned index can be solely responsible for rejecting.
    for bit in range(16):
        answer = checks(sequence(0), sequence(1 << bit))
        assert [i for i, ok in enumerate(answer) if not ok] == [bit % K]
    print("range pairs", valid+bad, "valid", valid, "missed without overlap", leak,
          "single responsible index", 16)


if __name__ == "__main__":
    affine()
    split()
