"""Finite checks of the block clock with small constants, independent of asymptotics."""

from collections import Counter
from itertools import product
from math import gcd


def integer(digits, a):
    return sum(value * a**index for index, value in enumerate(digits))


def canonical(bits, K, J):
    r = len(bits)
    rotations = {bits[i:] + bits[:i] for i in range(r)}
    if len(rotations) != r:
        return False

    def eligible(b):
        return (b[:K] == "1"*K and b[-K:] == "0"*K
                and "0"*K not in b[K:K+J])

    return bits == min(filter(eligible, rotations), default=None)


def records(k, r, K, J):
    a = 2**k
    M = a**r - 1
    for bit_tuple in product("01", repeat=r):
        bits = "".join(bit_tuple)
        if not canonical(bits, K, J):
            continue
        b = tuple(map(int, bits))
        B = integer(b, a)
        g = gcd(M, B)
        H = max(i for i in range(1, 2**J + 1) if g % i == 0)
        for j in range(H):
            X = a**r - a**(r-K) + a**K*j
            assert B + 1 < X < M
            row = tuple((bit, X // a**i % a) for i, bit in enumerate(b))
            yield row, M // g


def proposal(row, a, K):
    """Run a proposed stop on the original stream followed by required appends."""
    E, Z = (1, 0), (0, a-1)
    r = len(row)
    if row[:K] != (E,)*K:
        return "prefix", None
    tape = list(row)
    run = 0
    for i in range(r + K):
        old = tape[i]
        tape.append(Z if i < K else old)
        run = run + 1 if old == Z else 0
        if run == K:
            t, p, l = i+1, r, r+i+1
            assert max(t, p, l) - min(t, p, l) <= r+K
            if t != p:
                return ("early" if t < p else "late"), None
            return "meeting", (E,)*K + tuple(tape[t+K:l])
    raise AssertionError("The forced prefix failed to terminate the scan")


def test(k, r, K=2, J=2):
    # Use small K,J with room for the payload and a blank before the marker.
    assert 2*K+J < r
    a = 2**k
    launches = dict(records(k, r, K, J))
    counts = Counter()
    for initial, period in launches.items():
        row = initial
        carry = 0
        for ticks in range(1, r*period+1):
            bit, digit = row[0]
            carry, out = divmod(digit + bit + carry, a)
            row = row[1:] + ((bit, out),)
            counts["ticks"] += 1
            if not carry and row[0][0]:
                outcome, restored = proposal(row, a, K)
                if outcome == "meeting":
                    assert restored == row
                    if row in launches:
                        assert row == initial and ticks == r*period
                        outcome = "valid"
                    elif ticks % r:
                        outcome = "misaligned"
                    else:
                        outcome = "bad payload"
                counts[outcome] += 1
        assert row == initial and carry == 0
    assert counts["valid"] == len(launches)
    print(k, r, dict(counts), flush=True)
    return counts


if __name__ == "__main__":
    assert __debug__
    totals = Counter()
    for params in [(1, r) for r in range(8, 13)] + [(2, 8), (2, 9)]:
        totals += test(*params)
    print("total", dict(totals))
    for name in ("valid", "misaligned", "bad payload", "prefix", "early", "late"):
        assert totals[name] > 0
