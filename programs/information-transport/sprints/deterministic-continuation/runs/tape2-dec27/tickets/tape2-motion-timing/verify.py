"""Small walk checks for direction.md and the two controls. Run without -O."""
from collections import Counter
from itertools import product


def crossings(path, a=0, end=None):
    if end is None:
        end = len(path) - 1
    return Counter(max(path[t], path[t + 1]) for t in range(a, end)
                   if path[t] != path[t + 1])


def periods(path, left, b):
    """Greedy complete periods and one trailing piece, all half open."""
    out = []
    counts = {x: 0 for x in range(left, left + b + 1)}
    start = 0
    for t, (u, v) in enumerate(zip(path, path[1:])):
        assert abs(u - v) <= 1
        edge = max(u, v)
        if u != v and edge in counts:
            counts[edge] += 1
            if min(counts.values()) == b:
                assert counts[edge] == b
                out.append((start, t + 1, edge))
                start = t + 1
                counts = dict.fromkeys(counts, 0)
    out.append((start, len(path) - 1, min(counts, key=counts.get)))
    return out


def optimum(path, b):
    # Independent dynamic program over all possible starts of the last period.
    best = [0]
    for t in range(1, len(path)):
        c, ans = Counter(), best[-1]
        for a in reversed(range(t)):
            u, v = path[a:a+2]
            if u != v:
                c[max(u, v)] += 1
            if all(c[e] >= b for e in range(1, b + 2)):
                ans = max(ans, best[a] + 1)
        best.append(ans)
    return best[-1]


def passage(path, a, t, b):
    # Only inspect positions within this period. Report a passage with no
    # intervening endpoint, omitting any dwell on the first neighbor.
    last = None
    for j in range(a, t + 1):
        if path[j] in (0, b + 1):
            if last is not None and path[last] != path[j]:
                assert all(1 <= x <= b for x in path[last+1:j])
                return last, j
            last = j
    raise AssertionError("missing complete passage")


def audit(path, b, stats, exhaustive=True):
    pieces = periods(path, 1, b)
    m = len(pieces) - 1
    if exhaustive:
        assert m == optimum(path, b)
    stats["walks"] += 1
    stats["completed"] += m
    price = 0
    for j, (a, t, e) in enumerate(pieces):
        c = crossings(path, a, t)
        price += c[e]
        if j == m:
            assert c[e] < b
        else:
            assert c[e] == b and max(path[t-1:t+1]) == e
            assert min(c[i] for i in range(1, b + 2)) >= b
            passage(path, a, t, b)
    # For a cutoff m+1 the block is incomplete. Include even an empty tail.
    assert price < (m + 1) * b
    for v, x in enumerate(path[:-1]):
        if not 1 <= x <= b:
            continue
        stats["editing steps"] += 1
        pre = [q for q in pieces[:-1] if q[1] <= v]
        post = [q for q in pieces[:-1] if q[0] > v]
        assert m - 1 <= len(pre) + len(post) <= m
        chosen, a, t = (pre, 0, v) if len(pre) >= len(post) else (
            post, v + 1, len(path)-1)
        assert len(chosen) >= m // 2
        if m < 2:
            continue
        stats["stationary" if path[v+1] == x else "moving"] += 1
        c = crossings(path, a, t)
        assert min(c[i] for i in range(1, b + 2)) >= b * (m // 2)
        for u, w, _ in chosen:
            s, f = passage(path, u, w, b)
            assert a <= s < f <= t and not s <= v < f


def walks():
    def extend(path, b, left):
        audit(path, b, stats)
        if left:
            for x in (path[-1]-1, path[-1], path[-1]+1):
                if 0 <= x <= b + 1:
                    extend(path + [x], b, left-1)

    stats = Counter()
    for b in (1, 2, 3):
        for start in range(b+2):
            extend([start], b, 8)
    print("all short walks", dict(stats))
    stats.clear()
    for b in range(1, 10):
        # Every edge busy, but most traffic is sequential oscillation.
        path = [0]
        for e in range(1, b + 2):
            path.extend([e, e-1] * (10*b) + [e])
        assert min(crossings(path).values()) > 20*b
        assert len(periods(path, 1, b)) == 2
        audit(path, b, stats, False)
        # Repeated end-to-end sweeps with pauses at every site.
        sweep = list(range(1, b+2)) + list(reversed(range(b+1)))
        path = [0] + [v for v in sweep for _ in (0, 1)] * (4*b)
        assert len(periods(path, 1, b)) - 1 == 8
        audit(path, b, stats, False)
    print("oscillations and sweeps", dict(stats))
    # One step credited to its own earlier tally would produce a false positive.
    path = [0, 1, 2]
    assert min(crossings(path).values()) == 1 and crossings(path, 0, 1)[2] == 0

def data_sites(B, k):
    return [4*k*(i//k) + i % k for i in range(B)]


def retire(word, slots, sentinel, guard):
    """Simulate deposits through the final edit on the negative side."""
    tape = dict(zip(slots, word))
    path, edits, dead = [sentinel], {}, set()

    def go(x):
        while path[-1] != x:
            path.append(path[-1] + (1 if path[-1] < x else -1))

    for i, x in enumerate(reversed(slots)):
        go(x)
        bit = tape.pop(x)
        edits[x] = len(path)-1
        dead.add(x)
        dest = -guard - i - 1
        assert max(y for y in range(dest, -guard) if y not in tape) == dest
        go(dest)
        assert dest not in tape and (dest == -guard-1 or dest+1 in tape)
        tape[dest] = bit
        if x != slots[0]:
            assert min(dead) == x
            go(min(dead))
    assert tuple(tape[y] for y in sorted(tape)) == word
    assert max(tape) == -guard-1
    for i, x in enumerate(slots):
        v = edits[x]
        assert path[v] == x and path[v+1] == x-1
        assert max(path[v+1:]) <= x
        assert crossings(path, v+1)[x+1] == 0
        c = crossings(path, 0, v)
        assert min(c[x], c[x+1]) >= len(word) - 1 - i


def early(suffix, slots, k):
    B = len(suffix)
    sentinel = 4 * B
    path = [sentinel]
    data = dict(zip(slots, suffix))
    scratch, edits = {}, {}
    # Read uses only the forward walk through the four runs of each batch.
    advances = [x-1 for x in slots[1:] + [sentinel]]
    assert len(advances) == B and advances[-1] == sentinel - 1
    assert slots[0] == 0 and all(a >= x for a, x in zip(advances, slots))

    def walk(x):
        y = path[-1]
        step = 1 if x > y else -1
        path.extend(range(y+step, x+step, step))

    for base in reversed(range(0, sentinel, 4*k)):
        for j in range(k):
            x = base+k-1-j
            y = base+2*k+j
            walk(x)
            edits[x] = len(path)-1
            if j % 2:  # stationary edit
                path.append(x)
            walk(y)
            scratch[y] = data.pop(x)
        walk(base)
    recovered = tuple(scratch[base+3*k-1-j]
                      for base in range(0, sentinel, 4*k) for j in range(k))
    assert not data and recovered == suffix
    assert set(edits) == set(slots)
    assert all(abs(x-y) >= k for x in edits for y in list(scratch)+[sentinel+1])
    assert max(crossings(path).values()) <= 2*k + 2
    for x, v in edits.items():
        assert path[v] == x
        c = crossings(path, 0, v)
        assert max(c[x], c[x+1]) <= 2*k+2
    end_transfer = len(path)-1
    for _ in range(B):
        walk(sentinel)
        walk(0)
    c = crossings(path, end_transfer)
    assert all(min(c[x], c[x+1]) >= B for x in slots if x != 0)


def controls():
    stats = Counter()
    for B in (1, 2, 4, 8):
        for suffix in product((0, 1), repeat=B):
            word = (0,) * B + suffix
            retire(word, list(range(2*B)), 2*B, 0)
            stats["plain"] += 1
            if not any(suffix):
                continue
            for k in (1 << j for j in range(B.bit_length())):
                slots = data_sites(B, k)
                early(suffix, slots, k)
                stats["early"] += 1
                retire(suffix, slots, 4*B, k)
                stats["prepared late"] += 1
                stats["selector " + str(suffix[0])] += 1
    print("transfer traces", dict(stats))


def packed():
    """After an all-zero power T, cover every partial q-bit group."""
    scans = full = 0
    for T in (1, 2, 4, 8):
        for q in (1 << i for i in range(T.bit_length())):
            for s in range(T+1):
                for prefix in product((0, 1), repeat=s):
                    if s == T and not any(prefix):
                        continue  # next all-zero power
                    a = T//q
                    k = 1 << ((a.bit_length()-1)//2)
                    slots = data_sites(a, k)
                    symbols, held = [], []
                    x = 0
                    for bit in prefix:
                        assert x == slots[len(symbols)]
                        held.append(bit)
                        if len(held) == q:
                            symbols.append(tuple(held))
                            held = []
                            x = slots[len(symbols)] if len(symbols) < a else 4*a
                    assert tuple(z for group in symbols for z in group) + tuple(held) == prefix
                    assert (x == 4*a) == (s == T)
                    scans += 1
                    if s == T:
                        assert x*q == 4*T and len(symbols) == a
                        assert symbols[0][0] == prefix[0]
                        retire(tuple(symbols), slots, x, k)
                        early(tuple(symbols), slots, k)
                        full += 1
    print("packed prefixes and filled arrays", scans, full)


def scale():
    # Arithmetic only. n is large enough for the filter G <= sqrt(n).
    # Choose exact power-of-two n, mu = 1/16. Never construct the truth table.
    # Use nu = log2(n), q = log2(Q) and the exact H/t = n relation here.
    tests = 0
    for nu, C, i in product(range(40, 129, 2), (8, 64, 1024), range(1, 18)):
        n = 1 << nu
        j = C*i
        G = (1 << (2*i+10))*j
        root = 1 << (nu//2)
        if G > root:
            continue
        q = (n//16 + nu - 4)//2 - 8
        log_t = q - nu//2
        assert log_t >= (j**13).bit_length()
        # a <= 2t/j^12. At this upper bound, b/H = 2G/(j^4 n).
        assert 2*G*root <= 4*n
        assert n//(2*G) >= root//4  # m lower bound
        assert root//4 >= 2
        # For all included indices, m*b*j^4 <= H by round-down.
        # Check both integer inequalities on a cheaper scaled t with H = nt.
        for t in (j**13, 19*j**14+7):
            H = n*t
            for a in (1, 2, 1 + t//j**12):
                b = G*j**8*a
                m = H//(j**4*b)
                assert m >= root//4
                assert H <= 2*m*b*j**4 <= 2*H
                assert 8*b*(m//2)*j**4 >= H
                assert 1 + (b.bit_length()) <= 2*b
                tests += 1
    print("scale checks", tests)


if __name__ == "__main__":
    walks()
    controls()
    packed()
    scale()
