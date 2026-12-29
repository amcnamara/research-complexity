"""Check (10), (13), linear compensation and an explicit scale for (12)."""
from pathlib import Path
import subprocess
import sys

OLD = Path(__file__).resolve().parents[1] / "bit-joint-cell" / "menus.py"
PIN = "e5e55cc0101bef0e6e8853ed905ece324a549f91"
assert OLD.read_bytes() == subprocess.check_output(
    ["git", "show", f"{PIN}:{OLD.relative_to(Path.cwd())}"])
sys.path.insert(0, str(OLD.parent))
from menus import bases, dot, span


def mask_test(U, t):
    short = [u for u in U if u.bit_count() <= 2*t]
    V = span(short)
    # Every frequency product present in a degree-t square has the same
    # character mean on the two kernels. Also check actual translated fibers.
    assert all((u in V) == (u in U) for u in range(64) if u.bit_count() <= 2*t)
    D = [u for u in range(64) if u.bit_count() <= t]
    if U != V:
        H = [x for x in range(64) if all(not dot(x, u) for u in U)]
        T = [x for x in range(64) if all(not dot(x, u) for u in V)]
        assert len(H) < len(T)
        def square(x):
            return sum((i+1)*(-1)**dot(x ^ 27, u) for i, u in enumerate(D))**2
        assert sum(map(square, H))*len(T) == sum(map(square, T))*len(H)
    return U != V


def ranks(rows):
    # Three windows of two activity bits each. The i-th active window has
    # t,t,t,t in place of the dummy's t,t,1-t,1-t. A change of constants
    # is allowed, but these same six exterior columns must work for every i.
    cols = [sum(dot(1 << j, u) << i for i, u in enumerate(rows)) for j in range(6)]
    rank = len(rows)
    assert len(span(cols)) == 1 << rank
    costs = []
    for j in (0, 2, 4):
        a = cols[j:j+2]
        other = cols[:j]+cols[j+2:]
        # Eliminate each active column in the same basis of the other images.
        # Store the preimage of every pivot to construct simultaneous inputs.
        pivots = {}
        def reduce_with_word(y, word):
            for pivot in sorted(pivots, reverse=True):
                col, source = pivots[pivot]
                if y >> pivot & 1:
                    y ^= col
                    word ^= source
            return y, word
        for i, y in enumerate(other):
            y, word = reduce_with_word(y, 1 << i)
            if y:
                pivots[y.bit_length()-1] = (y, word)
        (b, s), (c, t) = [reduce_with_word(y, 0) for y in a]
        outputs = set()
        for x in range(4):
            word = (s if x & 1 else 0) ^ (t if x & 2 else 0)
            actual = (a[0] if x & 1 else 0) ^ (a[1] if x & 2 else 0)
            for i, col in enumerate(other):
                if word >> i & 1:
                    actual ^= col
            assert actual == (b if x & 1 else 0) ^ (c if x & 2 else 0)
            outputs.add(actual)
        d = rank-len(pivots)
        assert len(outputs) == 1 << d
        costs.append(d)
    assert sum(costs) <= rank
    return sum(costs) < rank


def scale():
    K = 1 << 16
    n, N = 1 << K, K**3
    m = (8*n-1).bit_length()
    M = 1 << m
    S = 512*(2*m-1)*M//2
    B = (1 << 18)*N
    h = B.bit_length()-1
    a, b = m//h, n//B
    D = N//(64*4097)
    q = D//8
    t, A = 4*K, 32*S+4*M
    # Round the adverse base-two exponent upward, with integer arithmetic.
    upper = 2+K*(1+A).bit_length()+(q+3)//4-90*D
    assert 2*t <= q and upper < 0
    # Every r through bound is therefore excluded by (12).
    bound = (a*b*q)//(4*(2*t+a))
    assert bound and 4*(2*t+a)*bound <= a*b*q
    e = K+1-bound.bit_length()
    assert n >> e <= bound < n >> (e-1)
    print("K, log2(N), a, q, exponent upper bound, rank exceeds n/2^e for e",
          K, N.bit_length()-1, a, q, upper, e)


if __name__ == "__main__":
    count = compressed = shared = 0
    for rows in bases(6):
        U = span(rows)
        count += 1
        shared += ranks(rows)
        for t in (1, 2):
            compressed += mask_test(U, t)
    assert count == 2825
    print("spaces, strict savings in (13), strict kernel enlargements", count, shared, compressed)
    for t in (1, 2, 3):
        a = (1 << t)-1
        b = a << t
        # A weight-2t equation really can be necessary. The two signs coincide
        # on its zero fiber and differ on the translated fiber.
        assert (a ^ b).bit_count() == 2*t
        for x in range(64):
            assert (dot(a, x) == dot(b, x)) == (not dot(a ^ b, x))
        assert dot(a, 1) != dot(b, 1)
    scale()
