"""Finite checks for the two-sided ceiling and the sparse parameter choices."""
from math import comb


def trie(n, h):
    # Bit i of a mask indicates membership of the n-bit word for integer i.
    # Each internal node has one mask per possible next chunk.
    levels = []
    for depth in range(0, n, h):
        advance = min(n - depth, h)
        size = 1 << (n - depth - advance)
        children = [(2**size - 1) << (j*size) for j in range(1 << (depth + advance))]
        fanout = 1 << advance
        levels.append([children[i:i+fanout] for i in range(0, len(children), fanout)])
    return levels


def verify_cover(n, h):
    levels = trie(n, h)
    full = (1 << (1 << n)) - 1
    for yes in range(1, full+1):
        covered = pieces = 0
        for nodes in levels:
            for children in nodes:
                if not yes & sum(children):
                    continue
                cylinder = sum(mask for mask in children if not mask & yes)
                if cylinder:
                    assert not covered & cylinder
                    covered |= cylinder
                    pieces += 1
        assert covered == full ^ yes
        assert pieces <= len(levels) * yes.bit_count()
    return full


def record_bits(n, w, c):
    # q = 16 states and g = 4 symbols. Count snapshot symbol bits separately.
    h = n // 256
    s = n // h
    r = s + c
    rest = w * (r+1) * comb(n+r, r) * (15*16)**r * w**s
    return (rest - 1).bit_length() + 2*w*s


def main():
    cases = sum(verify_cover(n, h) for n in range(1, 5) for h in range(1, n+1))
    print(f'{cases} nonempty catalogues with chunk choices')
    # Arithmetic only. Do not generate the words at these lengths.
    a = 2**24
    for p in (4, 9, 16):
        n = a << p
        w = a // 4096
        c = w // (p + 1)
        bound = record_bits(n, w, c)
        assert w*c > 0 and 2*bound < a
        print(f'n/a={1<<p}, w={w}, c={c}, ceil(log2 U)={bound}, a={a}')


if __name__ == '__main__':
    main()
