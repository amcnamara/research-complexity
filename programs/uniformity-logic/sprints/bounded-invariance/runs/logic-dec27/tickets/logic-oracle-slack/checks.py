"""Finite structural checks for the two slack windows. No oracle is built at infinity."""

from bisect import bisect_left
from itertools import product
from math import isqrt


def time_at(degree, t):
    x = t + 6
    delay = 1
    for _ in range(degree):
        delay = 3 + 2*x + x*delay
    return 7 + 2*t + delay


def concrete(degree, actions, oracle):
    """Walk each head transition of the auxiliary timers, including restoration.

    actions lists the original transitions before first acceptance, including
    the accepting transition. The empty list denotes initial acceptance.
    """
    tapes = [[] for _ in range(degree)]
    ticks = 0
    for bit in "0111111":
        for tape in tapes:
            tape.append(bit)
        ticks += 1

    word = ""
    replies = []
    for op in actions:
        if op == "?":
            replies.append((word, word in oracle))
            word = ""
        elif op != ".":
            assert op in "01"
            word += op
        ticks += 1
        for tape in tapes:
            tape.append("1")
        ticks += 1

    heads = [len(tape) for tape in tapes]

    def run(level):
        nonlocal ticks
        if level == 0:
            ticks += 1
            return
        j = level - 1
        tape = tapes[j]
        assert heads[j] == len(tape)
        heads[j] -= 1
        ticks += 1
        while tape[heads[j]] == "1":
            heads[j] -= 1
            ticks += 1
            run(j)
        assert heads[j] == 0 and tape[heads[j]] == "0"
        heads[j] += 1
        ticks += 1
        while heads[j] < len(tape):
            assert tape[heads[j]] == "1"
            heads[j] += 1
            ticks += 1
        ticks += 1

    run(degree)
    assert all(h == 7 + len(actions) for h in heads)
    return ticks, replies


def timers():
    streams = ["", ".", "?", "0?", "10??", "1?01?", "1?0?10?.", "01??0?1?"]
    count = 0
    for degree, acts, oracle in product(range(1, 5), streams, [set(), {"", "0", "10"}]):
        cost, got = concrete(degree, acts, oracle)
        words = acts.replace(".", "").split("?")[:-1]
        assert got == [(w, w in oracle) for w in words]
        assert cost == time_at(degree, len(acts))
        count += 1
    print("head sweeps and reply traces", count)


def power_gap():
    ns = [*range(80), 255, 256, 257, 997, 1024, 65536, 10**8]
    for n in ns:
        x = n + 6
        t0, t1 = time_at(101, n), time_at(101, n+1)
        query = t0 + 12*x**100
        margin = 8*x**100
        assert t0 + margin < query < t1 - margin
        assert t1 >= t0 + 101*x**100
        assert query <= 8*x**101
        assert query**99 <= margin**100
        # Finiteness is unchanged, with no possible slow call for infinity.
        for t in [0, max(0, n-1), n, n+1, n+2, None]:
            delayed = None if t is None else time_at(101, t)
            assert (t is not None and t <= n) == (delayed is not None and delayed <= query)
            assert delayed is None or abs(delayed-query) > margin
    print("degree-101 horizons, including zero", len(ns))


def choice():
    count = 0
    for p, n in product([2, 3, 7, 13], [2, 4, 12, 60]):
        x = n + 6
        for j in range(5*p, 10*p+1):
            for y in [x**j, x**(j+1)-1]:
                d = j-1
                q = time_at(d, n) + x**(d-1)
                assert q <= y
                assert y**(p-1) <= (x**(j-4))**p
                assert 4*(1+x**(j-4)) < x**(d-1)
                assert q + x**(d-1) <= time_at(d, n+1)
                count += 1
    print("interval endpoints for finite choice", count)


def wide(n):
    divisor = 2**isqrt((n+2).bit_length()-1)
    return (n+divisor-1)//divisor


def point(k, j):
    return 2**k + j*2**(k-isqrt(k+1))


def address(k, i, j):
    return 4*(2**k + i*2**isqrt(k+1) + j)+1


def decode(q):
    if q % 4 != 1:
        return None
    z = q//4
    k = z.bit_length()-1
    if k < 16:
        return None
    i, j = divmod(z-2**k, 2**isqrt(k+1))
    if i >= k.bit_length():
        return None
    return k, i, j


def meshes():
    count = lookups = 0
    for k in [*range(16, 66), 79, 80, 81, 98, 99, 100, 120, 121]:
        a = isqrt(k+1)
        J = 2**a
        assert point(k, J) == point(k+1, 0)
        assert decode(address(k, k.bit_length(), 0)) is None
        for j in range(J):
            z, y = point(k, j), point(k, j+1)
            for i in range(k.bit_length()):
                q = address(k, i, j)
                assert 4*2**k < q < 8*2**k
                assert decode(q) == (k, i, j)
                other = address(k+1, i, 0) if j+1 == J else address(k, i, j+1)
                assert q+other < 24*z and decode(other) is not None
                count += 1
            for n in [z, z+1, (z+y)//2, y-2, y-1]:
                assert (n-2**k)//(y-z) == j
                assert y-z <= wide(n)
                for first in [None, 0, z, z+1, n-1, n, n+1, y, y+1]:
                    low = first is not None and first <= z
                    high = first is not None and first <= y
                    truth = first is not None and first <= n
                    if n == z or low:
                        assert low == truth
                    elif not high:
                        assert not truth
                    else:
                        assert abs(n-first) <= wide(n)
                    lookups += 1
    print("linear addresses, threshold comparisons", count, lookups)


def sharp():
    count = 0
    for growth in (lambda x: (x-1).bit_length(), lambda x: x):
        seen = set()
        for i, z in product(range(1, 256), range(1, 258)):
            length = i.bit_length()+1
            a = length * max(2, growth(length))
            b = max((a+1)//2, z.bit_length())
            q = 4*(2**(2*b) + z*2**b + i) + 1
            assert q not in seen and q % 4 == 1
            seen.add(q)
            h = (q//4).bit_length()-1
            assert h == 2*b and divmod(q//4-2**h, 2**(h//2)) == (z, i)
            assert 4*z*z < q < 8*max(2**(a+1), 4*z*z)
            count += 1
    print("quadratic slots, including nongrid candidates", count)


def scales():
    # Only r, K and D are expanded. This checks the exact ceilings for
    # the linear layout even when m itself is intractable to store.
    trials = 0
    for e, d in product([0, 2, 4], [1, 2, 4, 8]):
        r = 2**22
        K = 2*d*r
        U = (K+1) * 2**isqrt(K+1)
        D = (U+1)**K.bit_length()
        logD = (D-1).bit_length()
        assert (e+2)*logD <= r
        assert (e+d).bit_length() <= r-4-logD
        assert (r+logD+K+e+2).bit_length() <= r
        trials += 1
    print("symbolic table budgets", trials)


def adaptive():
    """Exhaust the monotone cuts of two synthetic rows at charged addresses.

    These predicates test the finite counting lemma. They are not asserted
    to be the machines of indices 0 and 1, or the full table at this cap.
    """
    m = 512
    cap = m**4
    js = [0, 4, 8, 12]
    A, B = [tuple(address(k, i, j) for j in js) for i, k in [(0, 16), (1, 20)]]
    az, bz = [tuple(point(k, j) for j in js) for k in (16, 20)]
    assert A[2]+1+2*m < min(bz)  # B can consult A and a raw witness.

    def cut(l):
        ta = 128*(l+1)
        assert l+1 <= ta
        # When A drops at its third point, B can become true on a negative
        # summary reply. Its effective threshold also depends on the marker.
        tb = bz[0] + (2*m-4-l)*2048 if ta > az[2] else bz[-1]+1
        return bisect_left(az, ta), bisect_left(bz, tb)

    def path(n, table, marker=None):
        ca, cb = table
        j = (n//4) % 4
        b = j >= cb
        h = 2 if b else n % 4
        a = h >= ca
        raw = (4*(n//4), int(a))
        hit = marker == raw
        last = (j+int(a)+int(hit)) % 4
        assert B[j]+A[h]+raw[0]+B[last]+4 <= cap
        return ((B[j], b), (A[h], a), (raw, hit), (B[last], last >= cb))

    lengths = range(m, 2*m, 4)
    terms = range(m, 2*m)
    avoid = {l: set() for l in lengths}
    patterns = list(product(range(5), repeat=2))
    for table in patterns:
        for n in terms:
            l, item = path(n, table)[2][0]
            avoid[l].add(item)

    classes = {}
    misses = 0
    checked = 0
    for l in lengths:
        table = cut(l)
        assert table in patterns
        # Avoiding only the all-zero transcript would choose payload 1.
        assert all(path(n, (4, 4))[2][0] != (l, 1) for n in range(l, l+4))
        if any(path(n, table, (l, 1))[2][1] for n in range(l, l+4)):
            misses += 1
        payload = 0
        while payload in avoid[l]:
            payload += 1
        assert payload < 2**(l-2)
        for n in terms:
            assert path(n, table, (l, payload)) == path(n, table)
            checked += 1
        classes.setdefault(table, []).append(l+1)
    assert misses and len(classes) > 1
    group = max(classes.values(), key=len)
    w = (len(group)-1)//2
    assert w > 0
    lo, mid, hi = group[0], group[w], group[2*w]
    assert lo <= mid-w < mid <= mid+w < hi
    for n, answer in product(range(lo, hi), (False, True)):
        wrong = hi if answer else lo
        assert answer != (wrong <= n)
    print("tables simulated, realized, failed single-table choices, replays, largest class",
          len(patterns), len(classes), misses, checked, len(group))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    timers()
    power_gap()
    choice()
    meshes()
    sharp()
    scales()
    adaptive()
