"""Finite tests of the common-rank bounds, using only the Python standard library."""
from functools import cache
from itertools import combinations, product


def edges(n):
    return [(x, x | (1 << i)) for x in range(1 << n)
            for i in range(n) if not x & (1 << i)]


def query_depth(n, values):
    @cache
    def depth(lo, hi):
        if values[lo] == values[hi]:
            return 0
        return 1 + min(max(depth(lo | b, hi), depth(lo, hi ^ b))
                       for b in bits(hi ^ lo))
    return depth(0, (1 << n) - 1)


def bits(x):
    while x:
        b = x & -x
        yield b
        x ^= b


def fixed_choice_count(n, choice):
    """Longest number of runs. All comparable pairs are linked by covers."""
    rank = [0] * (1 << n)
    for x in range(1, 1 << n):
        rank[x] = max(rank[x ^ b] + (choice[x] != choice[x ^ b])
                      for b in bits(x))
    return rank[-1] + 1


def all_maps(n):
    """Every monotone function and all admissible choices for n <= 3."""
    domain = range(1 << n)
    cube_edges = edges(n)
    total = words = labels = 0
    for f in product((0, 1), repeat=len(domain)):
        if any(f[x] > f[y] for x, y in cube_edges):
            continue
        total += 1
        D = query_depth(n, f)
        options = [[y for y in domain if f[y] == f[x]
                    and (y & x) == (y if f[x] else x)] for x in domain]
        for w in product(*options):
            assert fixed_choice_count(n, w) >= D + 1
            words += 1
        if f[0] == f[-1]:
            continue
        P = min((x for x in domain if f[x]), key=int.bit_count)
        N = ((1 << n) - 1) ^ max((x for x in domain if not f[x]),
                                  key=int.bit_count)
        a, b = P.bit_count(), N.bit_count()
        choices = [[i for i in range(n) if (x >> i & 1) == f[x]] for x in domain]
        best = n + 1
        for z in product(*choices):
            best = min(best, fixed_choice_count(n, z))
            labels += 1
        assert max(a, b) <= best <= a + b - 1

        # The price of revealing f in a shared score on a nonconstant rank.
        # Use the same bits even where the two minimum certificates overlap.
        vectors = []
        for x in domain:
            count = 2 * (x & 1) + f[x]
            v = [int(count >= i) for i in (1, 2, 3)]
            v += [int(bool(x & i)) for i in bits(P | N)]
            vectors.append(v)
        for x, y in cube_edges:
            assert all(i <= j for i, j in zip(vectors[x], vectors[y]))
        for x, v in enumerate(vectors):
            s = sum(v)
            inverse = [int(sum(v[:j] + v[j+1:]) >= s) for j in range(len(v))]
            assert all(i + j == 1 for i, j in zip(v, inverse))
            test = (v[0] & inverse[1]) | v[2]
            assert test == f[x]
            pool = P if not test else N
            j, bit = next((j, i) for j, i in enumerate(bits(P | N))
                          if pool & i and v[j + 3] == test)
            assert (bit.bit_length() - 1) in choices[x]
            assert inverse[j + 3] == 1 - test
    return total, words, labels


def bisection(K, r):
    nodes = [(0, K, True)]
    binary = nots = 0
    while any(hi - lo > 1 for lo, hi, _ in nodes):
        work = [(lo, hi, live) for lo, hi, live in nodes if hi - lo > 1]
        mids = [(lo, (lo + hi)//2, hi, live) for lo, hi, live in work]
        right = any(live and r >= mid for _, mid, _, live in mids)
        left = not right
        nots += 1
        binary += 4 * len(work) - 1
        nodes = [(lo, hi, live) for lo, hi, live in nodes if hi - lo == 1]
        for lo, mid, hi, live in mids:
            nodes += [(lo, mid, live and left), (mid, hi, live and right)]
    assert binary <= 4 * (K - 1) and nots == (K - 1).bit_length()
    assert [lo for lo, _, live in nodes if live] == [r]


def groups(n, t, d):
    """Sharp AND menu with one virtual final position."""
    full = (1 << n) - 1
    K = n // (t * d) + 1
    outputs = []
    for x in range(1 << n):
        i = (x ^ (x + 1)).bit_length() - 1
        rank = i // (t * d)
        for k in range(K):
            prefix = (1 << (k*t*d)) - 1
            assert (rank >= k) == (x & prefix == prefix)
        valid, row = [], []
        for slot in range(t):
            start = rank*t*d + slot*d
            real = range(start, min(start + d, n))
            mask = sum(1 << j for j in real)
            word = x | (full ^ mask)
            band = list(range(n - len(real), n))
            if start <= n < start + d or not band:
                band.append(n)
            assert 1 <= len(band) <= d
            if word.bit_count() in band and (word == full) == (x == full):
                valid.append((slot, band.index(word.bit_count())))
                assert word & x == x
            row.append(word)
        assert valid and (all(y == full for y in row) == (x == full))
        outputs.append((rank, row, valid))
    for x, y in edges(n):
        r, u, _ = outputs[x]
        s, v, _ = outputs[y]
        assert r < s or (r == s and all(a & b == a for a, b in zip(u, v)))
    # Follow one adversarial chain. The selected slot need not signal validity.
    x, seen = 0, set()
    while True:
        r, row, valid = outputs[x]
        j, h = valid[-1]
        assert (r, j, h) not in seen
        seen.add((r, j, h))
        if x == full:
            break
        x |= next(bits(full ^ row[j]))
    assert len(seen) == n + 1 <= K*t*d
    return len(outputs)


def merge(L, B):
    count = 0
    for r, f, b in product(range(L), range(2), range(B)):
        R = r + b
        ge = [any(b >= j and 2*r + f >= k - 2*j for j in range(B))
              for k in range(2*(L+B-1) + 1)]
        assert ge == [2*R + f >= k for k in range(len(ge))]
        for i, j in product(range(L+B-1), range(B)):
            test = ge[2*i+2] or (b >= j and r >= i-j)
            assert test == (2*R + (b == j) >= 2*i+1)
            count += 1
    return count


def projection_test(s):
    n = 2*s + 3
    axis = range(1 << n)
    f = [int((x & 1) + (x >> 1 & 1) + ((x >> 2).bit_count() > s) >= 2)
         for x in axis]
    rank = [f[x] + (x & 1) for x in axis]
    name = [int(i == 1) for i in rank]
    assert all((x >> name[x] & 1) == f[x] for x in axis)
    assert fixed_choice_count(n, name) == 3
    # Each entry of spec fixes a bit to 0 or 1, or leaves it free.
    least = n
    for spec in product((-1, 0, 1), repeat=n):
        cost = n - spec.count(-1)
        if cost >= least:
            continue
        lo = sum(1 << j for j, b in enumerate(spec) if b == 1)
        hi = sum(1 << j for j, b in enumerate(spec) if b != 0)
        for bit in bits(hi ^ lo):
            # Monotonicity extends these two endpoint tests to the whole face.
            if f[lo | bit] and not f[hi ^ bit]:
                least = cost
    assert least == s + 2
    return least


def depths(n):
    """Balanced in-order tree on weights zero through n."""
    out = {}

    def place(lo, hi, level):
        if lo <= hi:
            mid = (lo + hi)//2
            out[mid] = level
            place(lo, mid-1, level+1)
            place(mid+1, hi, level+1)
    place(0, n, 0)
    assert max(out.values()) + 1 == (n+1).bit_length()
    return out


def named_layers(n):
    """Check both depth encodings, including wrong-side total values."""
    domain = range(1 << n)
    cube_edges = edges(n)
    depth = depths(n)
    p = max(depth.values()) + 1
    levels = [[j for j in depth if depth[j] == d] for d in range(p)]
    seen = 0
    for f in product((0, 1), repeat=len(domain)):
        if any(f[x] > f[y] for x, y in cube_edges):
            continue
        record = []
        for x in domain:
            no = {y.bit_count() for y in domain if not f[y] and x & y == x}
            yes = {y.bit_count() for y in domain if f[y] and x & y == y}
            allowed = no | yes
            assert allowed == set(range(min(allowed), max(allowed)+1))
            e = min(depth[j] for j in allowed)
            name, = allowed.intersection(levels[e])
            rank = 2*p - 1 - e if f[x] else e
            # Force every off-side A' low or B' high only when compatible
            # with positivity, here through down/up closure of actual tests.
            A = [any(not f[z] and z & x == z and
                     all(f[y] or z & y != z or y.bit_count() != j for y in domain)
                     for z in domain) for j in range(n+1)]
            B = [all(not f[z] or z & x != x or
                     any(f[y] and z & y == y and y.bit_count() == j for y in domain)
                     for z in domain) for j in range(n+1)]
            U = [int(all(A[j] for j in depth if depth[j] <= d)) for d in range(p)]
            V = [int(any(B[j] for j in depth if depth[j] <= d)) for d in range(p)]
            target = p - sum(V) if f[x] else sum(U)
            assert target == e
            flags = [B[j] if f[x] else all(A[k] for k in levels[e] if k != j)
                     for j in levels[e]]
            assert sum(flags) == 1 and levels[e][flags.index(True)] == name
            for k in range(2*p+1):
                if k <= p:
                    assert (rank >= k) == all(depth[j] >= k for j in no)
                if k >= p:
                    assert (rank >= k) == any(depth[j] <= 2*p-1-k for j in yes)
            charged = 2*(x & 1) + f[x] + sum(U) + sum(V)
            record.append((rank, charged, name, A+B))
            seen += 1
        for x, y in cube_edges:
            assert all(i <= j for i, j in zip(record[x][3], record[y][3]))
            for col in (0, 1):
                assert record[x][col] <= record[y][col]
                if record[x][col] == record[y][col]:
                    assert (record[x][2], f[x]) == (record[y][2], f[y])
    return seen


def marker_tree(h):
    """Use leaf containment, independently of the prefix formulas."""
    leaves = []
    for j in range(1 << h):
        markers = sum(1 << (2*k + (j >> (h-1-k) & 1)) for k in range(h))
        leaves.append(markers | (((1 << ((h+1)*j))-1) << (2*h)))
    intervals = {}
    for k in range(h, -1, -1):
        for prefix in range(1 << k):
            lo = prefix << (h-k)
            hi = ((prefix+1) << (h-k)) - 1
            node = leaves[lo] & (((1 << (2*k))-1) | (-1 << (2*h)))
            ext = [i for i, y in enumerate(leaves) if node & y == node]
            assert ext == list(range(lo, hi+1))
            pair = (node.bit_count(), max(leaves[i].bit_count() for i in ext))
            assert pair == (k+(h+1)*lo, h+(h+1)*hi)
            intervals[k, prefix] = pair
            if k < h:
                assert intervals[k+1, 2*prefix][1] < intervals[k+1, 2*prefix+1][0]
    return len(intervals)


def rows(m):
    n = m*m
    masks = [((1 << m)-1) << (i*m) for i in range(m)]
    f = [int(all(x & block for block in masks)) for x in range(1 << n)]
    sensitivity = max(sum(f[x] != f[x ^ (1 << i)] for i in range(n))
                      for x in range(1 << n))
    assert query_depth(n, f) == n and sensitivity == m
    return n, sensitivity


def extreme_faces():
    """Enumerate missing-edge subgraphs by bitsets on two small faces.

    Independence numbers for the seven-vertex block and the two shores
    are measured directly by subsets, without a characterization of
    equality in the degree bound.
    """
    masks = {}

    def independent(c, graph):
        if c not in masks:
            pairs = list(combinations(range(c), 2))
            masks[c] = [
                [sum(1 << i for i, (a, b) in enumerate(pairs)
                     if a in vertices and b in vertices)
                 for vertices in combinations(range(c), size)]
                for size in range(c, 0, -1)]
        return next(c-i for i, family in enumerate(masks[c])
                    if any(graph & mask == 0 for mask in family))

    block_cases = face_cases = 0
    for c, m in [(6, 1), (7, 2)]:
        v = c + 2*m
        h = (v+1)//2
        budget = 2*v - 3*(h-1)
        # For each number of missing edges, keep the minimum measured
        # independence number on the complete block.
        minimum = []
        for z in range(budget + 1):
            hist = [independent(c, sum(1 << j for j in chosen))
                    for chosen in combinations(range(c*(c-1)//2), z)]
            block_cases += len(hist)
            minimum.append(min(hist))
        shore_pairs = list(combinations(range(2*m), 2))
        positions = [shore_pairs.index((i, j+m)) for i in range(m) for j in range(m)]
        for absent in range(1 << (m*m)):
            # Direct one- or two-pair criterion for the complement matrix.
            complete = (absent == 1 if m == 1 else
                        (absent & 9) == 9 or (absent & 6) == 6)
            possible = set()
            for kept in range(1 << (m*m)):
                if kept & absent != kept:
                    continue
                graph = sum(1 << k for i, k in enumerate(positions) if kept & (1 << i))
                alpha = independent(2*m, graph)
                for z, block_alpha in enumerate(minimum):
                    if alpha + block_alpha < h:
                        possible.add(z + kept.bit_count())
            assert all(k >= budget for k in possible)
            assert (budget in possible) == complete
            assert 2*m+1 < h  # even the top of this face is a no
            face_cases += 1
    return block_cases, face_cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to retain the checks.")
    print("functions, completions, coordinates",
          tuple(map(sum, zip(*(all_maps(n) for n in range(1, 4))))))
    print("projection pins", [projection_test(s) for s in range(1, 5)])
    print("slot inputs", sum(groups(n, t, d) for n in range(1, 10)
                             for t in range(1, 5) for d in range(1, 5)))
    print("odd block cuts", sum(merge(L, B) for L in range(1, 10)
                                for B in range(1, 10)))
    for K in range(1, 66):
        for r in range(K):
            bisection(K, r)
    print("bisection leaves", sum(range(1, 66)))
    print("layer-name inputs", sum(named_layers(n) for n in range(1, 5)))
    print("prefix nodes", sum(marker_tree(h) for h in range(1, 9)))
    print("depth and sensitivity", [rows(m) for m in range(1, 4)])
    print("block subgraphs, face matrices", extreme_faces())
