"""Test ordering of the last-slot witness, small replies and chosen paths."""
from itertools import product


def check():
    slow = hit = 0
    decay = 0
    # Four slots at equally spaced typed lengths. The first and last
    # have an unused private row after all high contributions are fixed.
    for start, width in product(range(3), range(1, 4)):
        lo = start
        M = start+3*width
        # Four possible truth tables for a small test of the last raw bit.
        for mask in range(4):
            reply = (mask >> 1) & 1  # last slot made successful first
            stale = mask & 1
            for branches in range(1 << (M-lo)):
                # At each clean horizon two possible accepting paths. The
                # selected one depends on the true small reply.
                candidates = [(n, reply) for n in range(lo, M)
                              if branches >> (n-lo) & 1]
                if not candidates:
                    assert all(n < M and not (branches >> (n-lo) & 1)
                               for n in range(lo, M))
                    slow += 1
                    continue
                n, sign = candidates[-1]
                # One fresh row among five avoids both signs of two probes.
                raw = (0, 1, 0, 0, 0)
                observed = {n % 5, (n+1) % 5}
                spare = next(i for i in (2, 3, 4) if i not in observed)
                after = tuple(v | int(i == spare) for i, v in enumerate(raw))
                assert all(raw[i] == after[i] for i in observed)
                assert not any(raw[2:]) and any(after[2:])
                assert sign == reply and lo <= n < M
                decay += stale != sign
                hit += 1
    assert decay and hit and slow
    print("windows with selected path", hit, "all slow", slow,
          "stale if last success installed late", decay)


def estimates():
    count = certified = 0
    for i, C, b in product([0, 1, 3, 7, 15], [1, 4, 19, 70], [16, 32, 64]):
        a = 4*(C+1)*(i+1)*b
        spent = C*b
        W = (a+2)**3//8
        # Compare log sizes by bit lengths without allocating the graph row.
        assert a % 4 == 0 and a*3//4+1+W.bit_length() <= a+1
        assert W >= max(a*a, (a+1)*3*(a*a//64))
        assert (i+1)*4*spent < a
        overhead = 3+W.bit_length()
        for p in (1, 2, 4, 8, 16, 32):
            if (a+overhead)*p <= (a-spent-1)*(p+1):
                certified += 1
            count += 1
    print("log-width budgets", count, "certified power comparisons", certified)


if __name__ == "__main__":
    check()
    estimates()
