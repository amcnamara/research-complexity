"""Test the fixed-length alternative and the sparse witness in order.md."""

from itertools import chain
from math import gcd
from random import Random

from checks import bits, decide, positives


def schedule(b):
    m = b*b
    n = 5*m+4*b
    for field in (range(2*m, 2*m+2*b, 2), range(0, 2*m, 2)):
        for k in field:
            yield from (k, k+1, n-1-k, n-2-k)
            if k < 2*m:
                yield 2*m+2*b+k//2


def rearranged(w, b):
    # First b four-bit blocks traverse a unary strip. At its end stay
    # stationary, using only finite flags and the position within a block.
    phase = seen = sign = parity = 0
    position, left, right, moves = 0, 0, 0, 0
    for x in w:
        if position == 0:
            left = x
        elif position == 1:
            right = x
            if left+right+seen > 1:
                return False, moves
            seen |= left | right
            sign ^= right
        elif position == 2:
            if x != left:
                return False, moves
        elif position == 3:
            if x != right:
                return False, moves
        else:
            parity ^= x
        position += 1
        if position == 4 + phase:
            position = 0
            if not phase:
                moves += 1
                if moves == b:  # sentinel
                    if not seen:
                        return False, moves
                    phase, seen = 1, 0
    return bool(phase and not position and seen and parity == sign), moves


def promised():
    for b in (1, 2, 3):
        m = b*b
        A = [0]*m
        perm = tuple(schedule(b))
        n = 5*m + 4*b
        assert sorted(perm) == list(range(n))
        tests = successes = 0
        if b == 1:
            words = (bits(z, n) for z in range(1 << n))
        else:
            def neighbors(w):
                yield w
                for i in range(n):
                    yield w[:i] + (1-w[i],) + w[i+1:]
            words = chain.from_iterable(neighbors(w) for w in positives(A, b))
        for w in words:
            entered = tuple(w[z] for z in perm)
            answer, moves = rearranged(entered, b)
            assert answer == decide(A, b, w) and moves <= b
            successes += answer
            tests += 1
        witness = next(positives(A, b))
        assert rearranged(tuple(witness[z] for z in perm) + (0,)*5, b)[0]
        assert not decide(A, b, witness + (0,)*5)
        print(f"b={b} promised inputs={tests} accepted={successes} extra group accepted")


def sparse():
    # Test the geometry with P=2 and a conservative protected margin b/8.
    # The period lemma itself is a hand argument for arbitrary controls.
    rng = Random(99)
    b, P = 256, 2
    m, n = b*b, 5*b*b + 4*b
    margin, q, D = b//8, b//2, m//16
    paired = {x: 0 for x in (False, True)}
    maximum = 0
    for trial in range(102):
        a, c = rng.randrange(n), rng.randrange(n)
        while gcd(a, n) != 1:
            a = rng.randrange(n)

        def slot(z):
            if trial == 0:  # pack the copies of J together
                if 2*m <= z < 2*m+2*b:
                    return 2*(z-2*m)
                if n-2*m-2*b <= z < n-2*m:
                    return 2*(n-1-z-2*m)+1
                if z < 2*m:
                    return 4*b+z
                if z >= n-2*m:
                    return z
                return z+2*b
            if trial == 1:  # original layout
                return z
            if trial % 2 == 0:  # mapped adjacent mirror pairs
                k = 2*min(z, n-1-z) + int(z >= n//2)
                return (k + c) % n
            return (a*z+c) % n

        cols = [(slot(z), slot(n-1-z)) for z in range(2*m, 2*m+2*b)]
        col_slots = set(chain.from_iterable(cols))
        assert len(col_slots) == 4*b
        j, (x, y) = next((j, sorted(pair)) for j, pair in enumerate(cols)
                         if min(pair) >= q and max(pair) < n-q)
        for i in range(m):
            # Use a fixed example table indexed by the two base indices.
            alpha = (i * (j//2) + j) % 2
            z = 2*i + alpha
            rows = (slot(z), slot(n-1-z))
            if all(abs(u-v) >= D for u in rows for v in (x, y)):
                break
        else:
            raise AssertionError("no row")
        assert set(rows).isdisjoint(col_slots)
        close = y-x < b//4
        paired[close] += 1
        before = x-1-max([-1] + [z for z in rows if z < x])
        after = min([n] + [z for z in rows if z > x] + ([] if close else [y]))
        after -= 1 + (y if close else x)
        assert min(before, after) >= margin
        if close:
            assert max(before, after) >= D-1
            direction = 1 if after >= before else -1
            assert max(before, after) - P*(4*b+1) >= margin
            t = next(t for t in range(1, 4*b+2) if x+direction*P*t not in col_slots)
            maximum = max(maximum, t)
            moved = {x+direction*P*t, y+direction*P*t}
        else:
            assert after-P >= margin
            moved = {x+P, y}
        assert len(set(rows) | moved) == 4
        assert not any(set(pair) == moved for pair in cols)
    print(f"isolated marker={paired[False]} clustered pair={paired[True]} max t={maximum}")


if __name__ == "__main__":
    promised()
    sparse()
