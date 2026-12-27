"""Small independent checks for the matched languages in separation.md."""
from itertools import product

from scan import strings


# First monic irreducibles, ordered by their lower binary coefficients.
MOD = {1: 0b10, 2: 0b111, 3: 0b1011}


def mul(x, y, b):
    v = 0
    while y:
        if y & 1:
            v ^= x
        y >>= 1
        x <<= 1
        if x >= (1 << b):
            x ^= MOD[b]
    return v


def evaluate(coeff, a, b):
    t = 0
    for c in reversed(coeff):
        t = mul(t, a, b) ^ c
    return t


def bits(values, b):
    return ''.join(f'{v:0{b}b}' for v in values)


def codebook(b):
    q = 2**b
    book = {}
    for coeff in product(range(q), repeat=q//2):
        values = [evaluate(coeff, a, b) for a in range(q)]
        u = bits(values[:q//2], b)
        assert u not in book
        book[u] = bits(values + [mul(a, v, b) for a, v in enumerate(values)], b)
    return book


def checks(c, b):
    """Check the multiplier equations and independent evaluation moments."""
    q = 2**b
    w = [int(c[i:i+b], 2) for i in range(0, len(c), b)]
    if any(mul(a, w[a], b) != w[q+a] for a in range(q)):
        return False
    totals = [0] * (q//2)
    for a in range(q):
        term = w[a]
        for j in range(q//2):
            totals[j] ^= term
            term = mul(term, a, b)
    return not any(totals)


def xor(f, g):
    assert len(f) == len(g)
    return ''.join('1' if a != b else '0' for a, b in zip(f, g))


def flip(x, book):
    t = len(next(iter(book)))
    f, u = x[:-t], x[-t:]
    return xor(f, book[u][t:].zfill(len(f))) + u


def partition(items):
    """Canonical labels for equality of rows (or columns) on the YES edges."""
    names = {}
    return [names.setdefault(value, i) for i, value in enumerate(items)]


def profile(seeds, book, k):
    alternate, changed = [], []
    for x in seeds:
        y = flip(x, book)
        assert flip(y, book) == x
        tail = ''.join(x if j % 2 else x[::-1] for j in range(3, k+1))
        alternate.append(x + x[::-1] + tail)
        changed.append(x + y[::-1] + tail)
    n = len(alternate[0])
    for j in range(n+1):
        for region in (slice(j), slice(j, None)):
            assert (partition(w[region] for w in alternate) ==
                    partition(w[region] for w in changed))
    return n+1


def main():
    cuts = candidates = 0
    for b in MOD:
        book = codebook(b)
        t, length = b * 2**(b-1), b * 2**(b+1)
        assert len(book) == 2**t
        # A nonzero difference is itself a codeword.
        weights = [w.count('1') for w in book.values() if '1' in w]
        assert min(weights) > length / 64
        print(f'b={b}, bits={length}, words={len(book)}, minimum weight={min(weights)}')
        good = set(book.values())
        for w in (strings(length) if b <= 2 else good):
            assert checks(w, b) == (w in good)
            candidates += 1
        for extra in (0, 1):
            m = length + extra
            assert 2*b*2**b <= m < 2*(b+1)*2**(b+1)
            for k in (3, 4):
                # Full layers up to 16 seed bits, then one fixed prefix.
                seeds = strings(m) if m <= 16 else ('1'*(m-t)+u for u in book)
                cuts += profile(seeds, book, k)
    print(f'{cuts} paired cuts and {candidates} membership comparisons')


if __name__ == '__main__':
    main()
