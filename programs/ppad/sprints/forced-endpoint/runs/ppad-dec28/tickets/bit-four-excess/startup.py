"""Finite sign and timing checks on the fixed templates of xor.md."""
from itertools import combinations, product

from signs import kept

# Use positions 0 through 60. Index 10 is normalized time zero.
# Test through time 40, leaving 10 places for the largest lead.
CAP = 10
ORIGIN = CAP
STOP = ORIGIN + 4*CAP
MASK = (1 << (STOP + 1)) - 1


def histories(direct, out, row, delay, m, n):
    """The single normalized row producing the first one fixes both signals."""
    u = [False] * (STOP + CAP + 1)
    v = u.copy()
    values = {'U': u, 'V': v}
    word = values[direct]
    target = values[out]
    other = v if target is u else u
    left, op, right = row
    for t in range(ORIGIN+1, len(u)):
        a = values[left.upper()][t-m] ^ left.islower()
        b = values[right.upper()][t-n] ^ right.islower()
        target[t] = (a and b) if op == '&' else (a or b)
        other[t] = target[t] ^ word[t-delay]
    assert u[ORIGIN+1] and v[ORIGIN+1]
    return tuple(sum(int(b) << t for t, b in enumerate(bits)) for bits in (u, v))


def compare():
    checks = 0
    starts = 0
    for forward_out, reverse in product('UV', ('V&V', 'V&v', 'V&u')):
        for row in sorted(kept(reverse, forward_out)):
            for direct in 'UV':
                for h, m, n in product(range(1, CAP+1), repeat=3):
                    if m == n and row[0].upper() == row[2].upper():
                        # One literal or a constant on the observed sequence.
                        continue
                    u, v = histories(direct, forward_out, row, h, m, n)
                    starts += 1
                    # For all columns the reconstructed U is the AND of
                    # two leads. Python's signed complement is masked below.
                    second = {'V&V': v, 'V&v': ~v, 'V&u': ~u}[reverse]
                    for p, q in combinations(range(1, CAP+1), 2):
                        if direct == 'U' and p <= h:
                            continue
                        checks += 1
                        residual = u ^ ((v >> p) & (second >> q))
                        assert residual & MASK, (forward_out, reverse, row, direct, h, m, n, p, q)
    print('ordered starts', starts, 'lead comparisons', checks, 'consistent prefixes', 0)


if __name__ == '__main__':
    compare()
