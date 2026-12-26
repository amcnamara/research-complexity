"""Finite proof controls for the shared-history and rank examples. Python 3.10+."""

from itertools import permutations, product


def below(x, y):
    return x & y == x


def covers(x):
    while x:
        bit = x & -x
        yield bit
        x ^= bit


def pairs(n):
    return [(x, y) for y in range(1 << n) for x in range(y + 1) if below(x, y)]


def marker_tests():
    # Every increasing bit, every increasing ordered pair of bits and
    # every admissible one-bit message on the entire three-dimensional cube.
    domain = range(8)
    order = pairs(3)
    tables = list(product((0, 1), repeat=8))
    inc = [f for f in tables if all(f[x] <= f[y] for x, y in order)]
    assert len(inc) == 20
    cases = strict = 0
    for u, v in product(inc, repeat=2):
        obs = [2 * a + b for a, b in zip(u, v)]
        eq = [(x, y) for x, y in order if obs[x] == obs[y]]
        for B in domain:
            marker = [below(obs[B], f) for f in obs]
            assert all(marker[x] == (obs[x] == obs[B]) for x in domain if below(x, B))
        for f in tables:
            if not all(f[x] <= f[y] for x, y in eq):
                continue
            cases += 1
            strict += f not in inc
            for B in domain:
                clip = [below(obs[B], obs[x]) and f[x] for x in domain]
                assert all(clip[x] <= clip[y] for x, y in order if below(y, B))
    assert strict > 0
    return len(inc) ** 2, cases, strict


def records():
    # Every decreasing potential with C=2,R=3, over five steps.
    count = tight = 0
    for path in product(range(9), repeat=6):
        if any(a < b for a, b in zip(path, path[1:])):
            continue
        count += 1
        h, r = zip(*(divmod(i, 3) for i in path))
        changes = sum(a != b for a, b in zip(h, h[1:]))
        marked = sum(h[i] != h[i+1] or r[i] > r[i+1] for i in range(5))
        assert marked <= 3 * (changes + 1) - 1
        tight += marked == 3 * (changes + 1) - 1
    assert tight > 0
    return count, tight


def masks(m):
    return [sum(1 << (m*i + j) for j in range(m)) for i in range(m)] + [
        sum(1 << (m*i + j) for i in range(m)) for j in range(m)
    ]


def permutations_of_board(m):
    return [sum(1 << (m*i + j) for i, j in enumerate(p)) for p in permutations(range(m))]


def low(x, y, m, lines):
    a = y.bit_count() >= m + 1
    return a, a or all(line & x & y for line in lines)


def high(x, z, m, u):
    weight = z.bit_count()
    q = weight >= 2*u-1
    split = (z & ((1 << m)-1)).bit_count()
    bad_edge = any(
        z & (1 << i) and x & (1 << (m*i + j))
        and (z & ~(1 << (m+j))).bit_count() >= 2*u-1
        for i, j in product(range(m), repeat=2)
    )
    s = weight >= 2*u or (q and (split > u or weight - split >= u or bad_edge))
    return q, s


def certificate_tests(m, u):
    lines = masks(m)
    perms = permutations_of_board(m)
    boards = range(1 << (m*m))
    yes = no = 0
    for x in boards:
        for y in boards:
            a, p = low(x, y, m, lines)
            assert (p and not a) == (y in perms and below(y, x))
            yes += p and not a
        for z in range(1 << (2*m)):
            q, s = high(x, z, m, u)
            rows = [i for i in range(m) if z & (1 << i)]
            cols = [j for j in range(m) if z & (1 << (m+j))]
            excluded = sum(1 << (m*i + j) for i in rows for j in range(m) if j not in cols)
            valid = len(rows) == u and len(cols) == u-1 and x & excluded == 0
            assert (q and not s) == valid
            if valid:
                no += 1
                assert not any(below(w, x) for w in perms)
    return yes, no


def switch_pairs():
    # Exactly the comparable guard pairs. For each top compute all codes below it
    # by propagating through covers of the 12-bit cube (m=2,u=1).
    lines = masks(2)
    perms = permutations_of_board(2)
    flags = []
    for z, y, x in product(range(16), repeat=3):
        flags.append((*low(x, y, 2, lines), *high(x, z, 2, 1),
                      any(below(w, x) for w in perms)))
    down = []
    out = set()
    for y, b in enumerate(flags):
        sub = {b}
        for bit in covers(y):
            sub.update(down[y ^ bit])
        down.append(sub)
        for a in sub:
            assert all(i <= j for i, j in zip(a, b))
            assert not (a[1] and not a[0] and b[2] and not b[3])
            out.add((a, b))
    return out


def join(flags, lower, upper, d, h):
    # Return (prefix length, ordinary optimum rank).
    a, p, q, s, pm = flags
    if not a:
        return lower if p else (0, 0)
    if s:
        return 2*d, h + 1
    if q:
        return d + upper[0], 1 + upper[1]
    return d, 1 + (h-1)*int(pm)


def recursive_tests():
    # Exact comparable pairs of (length, rank) via the independent child cubes.
    # This avoids any inference that consecutive image comparisons concatenate.
    switches = switch_pairs()
    child = {((x, x), (y, y)) for x, y in pairs(1)}
    counts = []
    for j in range(1, 5):
        d = 2**(j-1)
        parent = set()
        for (a, b), (l, ll), (r, rr) in product(switches, child, child):
            x = join(a, l, r, d, j)
            y = join(b, ll, rr, d, j)
            parent.add((x, y))
        lengths = set()
        for (t, v), (w, z) in parent:
            assert 0 <= t <= w <= 2*d
            assert 0 <= v <= z <= j+1
            assert (t == w or v < z) and (t % 2 == 0 or w % 2 == 0 or t == w)
            assert (t == 0) == (v == 0)
            assert (t == 2*d) == (v == j+1)
            # Odd positions alone must distinguish all falls.
            if t % 2 == 0 and w % 2:
                assert (t+1)//2 < (w+1)//2
            if t % 2:
                # Test an increasing composite above an odd bottom.
                assert (w % 2 == 0) == (w >= t+1)
            lengths.add((t, w))
        assert all((i, i+1) in lengths for i in range(2*d))
        for t in range(2*d+1):
            rank = (t+1)//2
            assert (t >= 2*rank) == (t % 2 == 0)
            assert all((rank >= i) == (t >= 2*i-1) for i in range(d+1))
        # Prefix length changes on the explicit chain through the lower copy.
        chain = [0, 1] + [1 << k for k in range(1, j + 1)]
        assert all((a, b) in lengths for a, b in zip(chain, chain[1:]))
        assert sum((a+1)//2 != (b+1)//2 for a, b in zip(chain, chain[1:])) == j
        counts.append(len(parent))
        child = parent
    return len(switches), counts

def weight_clips():
    # Test the signed simulation and all 10 choices of the number of bins
    # on a 3 by 3 board. Evaluate the actual threshold signs in each clip.
    m = 3
    M = m*m
    perms = permutations_of_board(m)
    def first_match(x, signs):
        # OR the terms claiming a particular permutation is first present.
        # Earlier terms must each have a missing edge. Uses only positive
        # operations on raw bits and the signs supplied as arguments.
        return any(below(p, x) and
                   all(any(signs[i] for i in range(M) if q & (1 << i))
                       for q in perms[:index])
                   for index, p in enumerate(perms))

    cases = 0
    for x in range(1 << M):
        wt = x.bit_count()
        truth = any(below(p, x) for p in perms)
        # Each sign uses its own one-bit history. Test dual signs on
        # an ordinary matching expression built from exclusion witnesses.
        private = [not (x & (1 << i)) for i in range(M)]
        assert first_match(x, private) == truth
        single = []
        for w in range(M+1):
            signs = [(x & ~(1 << i)).bit_count() >= w for i in range(M)]
            if wt == w:
                assert signs == private
            guarded = first_match(x, signs)
            single.append(bool(wt > w or (wt >= w and guarded)))
            assert single[w] == (wt > w or (wt == w and truth))
        for bins in range(1, M + 2):
            starts = [i*(M+1)//bins for i in range(bins+1)]
            selected = []
            for start, end in zip(starts, starts[1:]):
                groups = [(w, w+1, single[w]) for w in range(start, end)]
                levels = 0
                while len(groups) > 1:
                    merged = []
                    for i in range(0, len(groups), 2):
                        a, b, left = groups[i]
                        if i+1 == len(groups):
                            merged.append(groups[i])
                            continue
                        middle, z, right = groups[i+1]
                        assert middle == b
                        T = wt >= middle
                        value = (left and not T) or (right and T)
                        assert value == (wt >= z or (wt >= a and truth))
                        merged.append((a, z, value))
                    groups = merged
                    levels += 1
                assert levels <= ((M+bins)//bins - 1).bit_length()
                selected.append((wt >= start) and not (wt >= end) and groups[0][-1])
            assert any(selected) == truth
            cases += 1
    return cases


def many_images(bits):
    w = bits//2
    full = (1 << bits)-1
    def obs(x):
        return full if x.bit_count() > w else x if x.bit_count() == w else 0
    longest = []
    for x in range(1 << bits):
        longest.append(max((longest[x ^ b] + (obs(x ^ b) != obs(x))
                            for b in covers(x)), default=0))
    assert longest[-1] == 2
    return len(set(map(obs, range(1 << bits)))), longest[-1]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("maps, admissible pairs, nonglobal pairs", marker_tests())
    print("potential sequences, tight", records())
    print("valid yes and no certificates", certificate_tests(3, 2))
    print("switch pairs, child pair counts", recursive_tests())
    print("boards times bin counts", weight_clips())
    print("distinct observations, changes", many_images(12))
