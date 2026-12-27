"""Check the clock and head schedule of delay.md, independent of tape data.

A bit of payload distinguishes a cell (0) from the final delimiter (1).
Each block also has a two-bit digit. This tiny control stops at the first
row after two expansions. The source-step verifier is tested in rows.py.
"""
from fractions import Fraction
from math import ceil


class BadRow(Exception):
    pass


def require(condition):
    if not condition:
        raise BadRow


def row(width, value):
    """Count little-endian in base four. The delimiter carries a digit too."""
    return "".join(str(int(j == width - 1)) + format(value >> (2*j) & 3, "02b")
                   for j in range(width))


def check(word):
    # Only this driver sees absolute positions. At every single move, test
    # the stronger bound for the prefix consumed, including a partial block.
    i = j = peak = 0

    def read(tandem):
        nonlocal i, j, peak
        require(j < len(word))
        pair = (word[i] if tandem else None, word[j])
        j += 1
        i += int(tandem)
        peak = max(peak, j - i)
        assert peak <= 2 * (j+1).bit_length()
        return pair

    def block(tandem):
        a, b = read(tandem)
        left = right = 0
        for _ in range(2):
            x, y = read(tandem)
            if tandem:
                left = 2 * left + int(x)
            right = 2 * right + int(y)
        return a, b, left, right

    try:
        for _ in range(4096):
            require(read(True) == ('0', '0'))
        for bit in '01':
            _, mark, _, digit = block(False)
            require(mark == bit and digit == 0)
        for _ in range(2):
            full = False
            while not full:
                carry = 1
                full = True
                while True:
                    old, new, x, y = block(True)
                    require(old == new)
                    carry, expected = divmod(x + carry, 4)
                    require(y == expected)
                    full &= y == 3
                    if old == '1':
                        break
                require(carry == 0)
            require(block(False)[1:] == ('0', 0, 0))
            while True:
                old, new, _, digit = block(True)
                require(new == '0' and digit == 0)
                if old == '1':
                    break
            require(block(False)[1:] == ('1', 0, 0))
        require(j == len(word))
    except BadRow:
        return False, peak
    return True, peak


def controls():
    prefix = '0' * 4096
    small = [row(2, v) for v in range(16)]
    large = [row(4, v) for v in range(256)]
    final = row(6, 0)
    sections = small + large + [final]
    word = prefix + ''.join(sections)
    assert len(word) == 7282 and check(word) == (True, 18)
    tests = 0

    def reject(bits):
        nonlocal tests
        assert not check(bits)[0]
        tests += 1

    reject('')
    reject(prefix[:-1] + '1' + word[len(prefix):])
    reject(word + '0')
    reject(prefix + small[0] + small[-1] + ''.join(large) + final)
    reject(prefix + ''.join(small) + large[0] + final)
    reject(prefix + ''.join(small) + ''.join(large) + row(6, 1))
    reject(prefix + ''.join(small) + ''.join(large) + row(5, 0))
    reject(prefix + ''.join(small) + ''.join(large) + row(7, 0))

    # Omit, repeat or truncate at each row, including both overflow rows.
    pos = len(prefix)
    for section in sections:
        reject(word[:pos] + word[pos+len(section):])
        reject(word[:pos] + section + word[pos:])
        reject(word[:pos+len(section)-1])
        pos += len(section)
    print(len(word), 'bits, peak 18,', tests, 'malformed histories rejected')

    # Check the general sufficient inequalities without materializing
    # the prefix, the automaton or any exponentially long counters.
    tested = 0
    for slope in (Fraction(2), Fraction(3, 2), Fraction(101, 100)):
        for b in (1, 5, 8, 31):
            r = b // (slope - 1) + 1
            s = b + r
            cutoff = ceil(2 * slope * r / (slope * r - s))
            log_prefix = ceil(s * cutoff / slope)
            for w in (2, 4, 6, cutoff - 1, cutoff, cutoff + 1, 2 * cutoff):
                assert s * w <= slope * max(log_prefix, r * (w - 2))
                tested += 1
    print(tested, 'rational clock inequalities')


if __name__ == '__main__':
    controls()
