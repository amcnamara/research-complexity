"""Mask selection, equality rows, and a small deterministic shared list."""
from itertools import product
from products import THROUGH
from cover import ROWS, bits, numbered, outside, sets
from views import best, masks, rows

CHOSEN = [9, 12, 33, 37, 39, 63, 70, 74, 80, 104, 106, 111, 131, 137]


def selection():
    mask = bits(CHOSEN)
    diagonal = tuple(v for i, v in enumerate(ROWS) if i not in THROUGH)
    assert diagonal == rows(9)
    packed = [v for i, v in enumerate(ROWS) if i not in THROUGH and (i < 16 or i in (22, 23))]
    assert all(not a & b for i, a in enumerate(packed) for b in packed[:i])
    assert len(packed) == len(CHOSEN) == 14 and all(z & mask for z in diagonal)
    assert [i for i, v in enumerate(ROWS) if not v & mask] == [5, 10, 13]
    # T has the extra carry and needs no comparison of long fields.
    top = masks(9, 2, True)
    def safe(a):
        return (all(r & a for r in top) and
                all(a & ~z & outside(k) for k in range(4) for z in sets(9, k)[0]))
    assert safe(mask)
    opts = best(diagonal)
    qualifying = [a for a in opts if safe(a)]
    assert len(opts) == 15488 and len(qualifying) == 768 and mask in qualifying
    print('diagonal', len(diagonal), 'disjoint', len(packed), 'optima', len(opts),
          'passing extra tests', len(qualifying))


def parity(a, b):
    return (a & b).bit_count() % 2


def compile_rows(m):
    # Inverse on the whole word. As an example keep the first position
    # and add it into every other slot, including the observation suffix.
    half = m+6
    size = 2*half + 1 + len(CHOSEN)
    # Here physical positions are numbered in reading order, high bit first.
    inverse = [1] + [(1 << i) | 1 for i in range(1, size)]
    def encode(X, Y):
        raw = int((f'{X:0{half}b}'+f'{Y:0{half}b}')[::-1], 2)
        return raw ^ (((1 << size)-2) if raw & 1 else 0)
    def combine(mask):
        coeff = 0
        for i in numbered(mask):
            h = 0 if i == m-1 else half-5-i
            coeff ^= inverse[h] ^ inverse[2*half-5-i]
        return coeff
    coeffs = [combine(mask) for mask in range(1 << m)]
    N = 1 << (m-1)
    count = 0
    for i, j, (a, b) in product(range(2*N), range(2*N), [(7, 0), (15, 7), (0, 7)]):
        word = encode(48*N+16*i+a, 1+16*j+b)
        erased = sum(parity(coeff, word) == 0 for coeff in coeffs)
        assert erased == (1 << m if i == j else 1 << (m-1))
        count += 1
    return count


def inner(r):
    """Derandomized parity pairs on symbols of r bits."""
    q = 1 << r
    t = 1 << (512*r-1).bit_length()
    assert 2 * 17**512 * 4**144 < 16**512 * 5**144
    fails = {}
    for a, b in product(range(q), repeat=2):
        lost = tuple(v for v in range(1, q) if not parity(v, a) and not parity(v, b))
        fails.setdefault(lost, (a, b))
    # At step j the weight is 5^errors 4^(j-errors).
    weight, count = [1]*q, [0]*q
    out = []
    for _ in range(t):
        hit = min(fails, key=lambda s: sum(weight[v] for v in s))
        assert 4 * sum(weight[v] for v in hit) <= sum(weight[1:])
        out.append(fails[hit])
        for v in range(1, q):
            count[v] += v in hit
            weight[v] *= 5 if v in hit else 4
    assert max(count)*32 < 9*t
    print('field bits', r, 'list', t, 'worst nonzero misses', max(count))
    return out


def sample_list():
    # Two coefficients over 64 symbols, evaluated at every point.
    # A complete list of all parity pairs already fits the inner budget here.
    r, m = 6, 12
    q = 1 << r
    assert r*q >= 32*m > (r-1)*(q//2)
    assert q*q == 1 << (512*r-1).bit_length()
    def mul(a, b):
        # x^6+x+1
        z = 0
        for _ in range(r):
            if b & 1:
                z ^= a
            a <<= 1
            if a & q:
                a ^= 67
            b >>= 1
        return z
    products = [[mul(x, y) for x in range(q)] for y in range(q)]
    assert all(len(set(row)) == q for row in products[1:])
    erased = [sum(not parity(x, a) for a in range(q))**2 for x in range(q)]
    worst = max(sum(erased[a ^ v] for v in products[b])
                for a, b in product(range(q), repeat=2) if a or b)
    assert worst*32 < 10*q**3
    print('outer+inner, nonzero differences', 2**m-1, 'worst misses', worst, 'of', q**3)


if __name__ == '__main__':
    selection()
    print('compiled address comparisons', sum(compile_rows(m) for m in range(1, 7)))
    inner(4)
    sample_list()
