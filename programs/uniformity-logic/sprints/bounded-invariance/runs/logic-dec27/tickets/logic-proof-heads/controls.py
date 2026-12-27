"""Finite checks for head schedules, committing an output and the diagonal.
The small row machine uses binary payloads as stand-ins for formula strings.
The formula check below uses ordered signed literals directly.
"""

from itertools import product


def words(n):
    return map("".join, product("01", repeat=n))


def flip(s, i):
    return s[:i] + ("0" if s[i] == "1" else "1") + s[i+1:]


def schedule(n, d):
    t = n + 2
    w = 3*(t+2)
    m = w**d
    p = m - (t+1)*w
    assert p >= n+1
    return t, w, m, p


FALLBACK = "11"


def source(x):
    # A late failure of the source produces a definite value inside its
    # canonical history, distinct from a rejected target history.
    return x if x.endswith("0") else FALLBACK


def row(x, i, t, w):
    bits = source(x)[:i]
    payload = (bits + "1").ljust(t+1, "0")
    return (x + payload + "1"*i).ljust(w, "0")


def proof(x, d):
    n = len(x)
    t, w, m, p = schedule(n, d)
    y = "1"*n + "0"*(p-n) + "".join(row(x, i, t, w) for i in range(t+1))
    assert len(y) == m
    return y


def check(y, d, layout):
    # Physical offsets count consumed data bits. Offset m is the right marker.
    m = len(y)
    bad = FALLBACK, False
    if m not in layout:
        return bad
    n = layout[m]
    t, w, _, p = schedule(n, d)
    if not y.startswith("1"*n + "0"*(p-n)):
        return bad
    trailer = leader = p
    x = y[leader:leader+n]
    if y[leader:leader+w] != row(x, 0, t, w):
        return bad
    for _ in range(w):
        leader += 1
        assert (leader-trailer)**d <= m
    for i in range(t):
        old = y[trailer:trailer+w]
        new = y[leader:leader+w]
        if new != row(old[:n], i+1, t, w):
            return bad
        for _ in range(w):
            trailer, leader = trailer+1, leader+1
            assert (leader-trailer)**d == m and leader <= m
    assert leader == m and trailer == m-w
    # Release only the verified output field by the trailing head.
    tape = ""
    for j in range(w):
        if n <= j < n+t+1:
            tape += y[trailer]
        trailer += 1
        assert 0 <= leader-trailer <= w
    assert leader == trailer == m
    return tape.rstrip("0")[:-1], True


def histories():
    codes = prefixes = corruptions = 0
    for d in (2, 3):
        layout = {schedule(n, d)[2]: n for n in range(5)}
        for m, n in layout.items():
            for x in words(n):
                y = proof(x, d)
                assert check(y, d, layout) == (source(x), True)
                codes += 1
                for k in range(m):
                    # A memory slice is unnecessary at impossible lengths.
                    if k in layout:
                        assert check(y[:k], d, layout) == (FALLBACK, False)
                    else:
                        assert all(k != size for size in layout)
                    prefixes += 1
                p = schedule(n, d)[3]
                for j in [0, n, p-1, *range(p, m)]:
                    assert check(flip(y, j), d, layout) == (FALLBACK, False)
                    corruptions += 1
    return codes, prefixes, corruptions


def formula(x, y, reverse):
    n = len(x)
    r = n.bit_length()-1
    assert n == 1 << r and n == len(y)
    clauses = []
    for half, bits in enumerate((x, y)):
        for i in (reversed(range(n)) if reverse and half else range(n)):
            guard = [(j, 1-((i >> j) & 1)) for j in range(r)]
            clauses.append(guard + [(r, int(bits[i]) ^ half)])
    clauses.extend([[(j, 0), (j, 1)] for j in range(r+1, r+1+n)])
    return clauses


def diagonals():
    tests = 0
    for n in (2, 4):
        r = n.bit_length()-1
        for reverse in (False, True):
            for x, y in product(words(n), repeat=2):
                f = formula(x, y, reverse)
                assert f == formula(x, x, reverse)[:n] + formula(y, y, reverse)[n:]
                names = [j for clause in f for j, _ in clause]
                assert len(set(names)) >= n
                high = 0
                for j in names:
                    high = max(high, j)
                    assert high-j <= r
                # Test the guarded clauses at every index and shared bit.
                for i, z in product(range(n), range(2)):
                    valuation = [(i >> j) & 1 for j in range(r)] + [z] + [0]*n
                    inner = all(any(valuation[j] == b for j, b in clause)
                                for clause in f)
                    assert inner == (z == int(x[i]) and z != int(y[i]))
                    tests += 1
    return tests


def intervals():
    pairs = 0
    for n in range(6):
        for a, b in product(words(n), repeat=2):
            x, y = "<"+a+">", "<"+b+">"
            for p, q in product(range(n+2), repeat=2):
                l, r = min(p, q), max(p, q)
                if x[l:r+1] != y[l:r+1]:
                    continue
                z = x[:r+1] + y[r+1:]
                assert z[:r+1] == x[:r+1] and z[l:] == y[l:]
                pairs += 1
    # A mixed proof that forgets one of the two currently scanned bits
    # can fail to supply the second continuation.
    x, y = "<01>", "<00>"
    assert x[1:2] == y[1:2] and x[2] != y[2]
    return pairs


def crossing_run(path, rows):
    """One guard clause per data departure. Return released and pending output."""
    x, first = rows[0]
    n = len(x)
    pending = []
    if first != (0,)*(n+1) or len(rows) != 2*(n+1)+1:
        return FALLBACK, pending
    for k, (p, q) in enumerate(zip(path, path[1:])):
        old, counts = rows[k]
        if 1 <= p <= n:
            i = p-1
            r = n.bit_length()-1
            guard = [(j, 1-((i >> j) & 1)) for j in range(r)]
            pending.append(guard + [(r, int(old[i]) ^ (p > q))])
            if p == 1 and q == 0:
                pending.extend([[(j, 0), (j, 1)] for j in range(r+1, r+n+1)])
        if k+1 == len(rows):
            return FALLBACK, pending
        new, after = rows[k+1]
        if old != new or any(after[j] != counts[j] + (j == min(p, q))
                             or after[j] > 2 for j in range(n+1)):
            return FALLBACK, pending
    return pending, pending


def counted_moves():
    tests = 0
    for n in (2, 4, 8):
        path = list(range(n+2)) + list(reversed(range(n+1)))
        for x in words(n):
            counts = [0]*(n+1)
            rows = [(x, tuple(counts))]
            for p, q in zip(path, path[1:]):
                counts[min(p, q)] += 1
                rows.append((x, tuple(counts)))
            assert counts == [2]*(n+1) and len(rows) == 2*(n+1)+1
            raw = formula(x, x, True)
            assert crossing_run(path, rows) == (raw, raw)
            # A missing terminal increment or an altered last copy is
            # discovered only after a full syntactically valid output.
            for last in (rows[-2], (flip(x, 0), rows[-1][1])):
                bad = rows[:-1]+[last]
                assert crossing_run(path, bad) == (FALLBACK, raw)
            assert crossing_run(path+[1], rows) == (FALLBACK, raw)
            # Swapping every later copy on the return is also caught.
            mixed = rows[:n+1]+[(flip(word, 0), cs) for word, cs in rows[n+1:]]
            assert crossing_run(path, mixed)[0] == FALLBACK
            tests += 1
    return tests


def buffered(word, cap, moves):
    # Only the closed interval of previously exposed symbols is retained.
    tape = "<"+word+">"
    p, q, hi, view = 0, 0, 0, "<"
    for dp, dq in moves:
        lo = min(p, q)
        assert (view[p-lo], view[q-lo]) == (tape[p], tape[q])
        a, b = min(len(word)+1, p+dp), min(len(word)+1, q+dq)
        if abs(a-b) > cap:
            return False  # prospective violation, even at the last move
        if max(a, b) > hi:
            hi += 1
            view += tape[hi]
        view = view[min(a, b)-lo:]
        assert len(view) == abs(a-b)+1
        p, q = a, b
    return True


def gap_checks():
    tests = 0
    for n in range(4):
        moves = list(product(range(2), repeat=2))
        for word in words(n):
            for trace in product(moves, repeat=5):
                p = q = peak = 0
                for a, b in trace:
                    p, q = min(n+1, p+a), min(n+1, q+b)
                    peak = max(peak, abs(p-q))
                for cap in (1 if n else 0, (n+1).bit_length()**2):
                    assert buffered(word, cap, trace) == (peak <= cap)
                    tests += 1
    for m, cap in [(0, 0), (4, 2), (64, 49)]:
        assert buffered("0"*m, cap, [(1, 0)]*cap)
        assert not buffered("0"*m, cap, [(1, 0)]*(cap+1))
        assert buffered("0"*m, cap, [(1, 1)]*(m+2))
    return tests


def ceil_root(z, d):
    lo, hi = -1, z+1
    while hi > lo+1:
        mid = (lo+hi)//2
        if mid**d >= z:
            hi = mid
        else:
            lo = mid
    return hi


def powers():
    tests = 0
    for d in range(2, 7):
        for e in range(d+1, 9):
            previous = -1
            for m in range(257):
                target = ceil_root(m**e, d)
                assert target > previous and target >= m
                previous = target
                for g in range(m+2):
                    if g**d <= m:
                        assert g**e <= target
                        tests += 1
    return tests


def long_padding():
    tests = 0
    # d=1 controls the full-input storage case.
    for d in range(1, 7):
        previous = -1
        for m in range(8193):
            a = ceil_root(m, 2*d)
            target = m + (1 << a)
            assert previous < target
            previous = target
            cap = (target+1).bit_length()**2
            assert cap**d >= m
            tests += 1
    return tests


if __name__ == "__main__":
    print("codes, proper prefixes, mutations", *histories())
    print("guard valuations", diagonals())
    print("agreed cut intervals", intervals())
    print("power transfers", powers())
    print("long padding", long_padding())
    print("counted two-sweep runs and late failures", counted_moves())
    print("moving window traces and terminal checks", gap_checks())
