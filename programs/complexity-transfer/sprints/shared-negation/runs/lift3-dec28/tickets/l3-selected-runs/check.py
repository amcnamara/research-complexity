"""Finite tests for the comparison, failure, and cost bounds. No external inputs."""
from itertools import combinations_with_replacement, product


def test_rotation():
    # All Boolean win matrices for a full four-word bin and four probes.
    for pattern in range(1 << 16):
        def wins(r):
            return (pattern >> (4*r)) & 15

        score = [sum(wins(r) >> ((a+r) % 4) & 1 for r in range(4))
                 for a in range(4)]
        assert sum(score) == pattern.bit_count()
        assert 4*max(score) >= pattern.bit_count()
        for quota in range(1, 5):
            rows = [r for r in range(4) if wins(r).bit_count() >= quota]
            used = 0
            for r in rows[:quota]:
                mask = wins(r) & ~used
                assert mask
                used |= mask & -mask
            assert 4*used.bit_count() >= quota*len(rows)
    return 1 << 16


def trial(x, ys, Q):
    M = len(ys)
    # Include all eligible cells and a single chosen tie at each retained step.
    wins = {(t, i) for i, y in enumerate(ys) for t in range(1, len(x))
            if y[t-1] > x[t]}
    occupied = {}
    for t, i in wins:
        assert x[t-1] >= ys[i][t-1] > x[t]
        occupied.setdefault((x[t] // Q, (i-x[t] % Q) % M), []).append((t, i))
    steps = skipped = 0
    if not wins:
        return 0, 0
    for group in occupied.values():
        group.sort()
        assert len({i for t, i in group}) == len({x[t] for t, i in group}) == len(group)
        for (r, _), (t, i) in zip(group, group[1:]):
            probe = ys[i][r]
            assert probe >= ys[i][t-1] > x[t]
            # Even placing all possible lower positive and negative values works.
            pos = [x[r], *range(x[t]+1)]
            neg = [probe, *range(x[t]+1)]
            assert max(a for a in pos if a < max(neg)) == x[t] < x[r]
            steps += 1
            skipped += (t-r > 1)
        assert x[group[0][0]]-x[group[-1][0]] < Q
    return steps, skipped


def lists():
    count = steps = skipped = 0
    for x0 in combinations_with_replacement(range(4), 5):
        x = x0[::-1]
        ss = [y[::-1] for y in combinations_with_replacement(range(4), 4)
              if all(v <= t for v, t in zip(y[::-1], x))]
        for pair in product(ss, repeat=2):
            a, b = trial(x, pair, 2)
            steps += a
            skipped += b
            count += 1
    assert skipped > 0
    return count, steps, skipped


def failures():
    # Slices with a common surviving column. Each repair has its own chain.
    count = 0
    for y0 in combinations_with_replacement(range(4), 4):
        y = y0[::-1]
        ss = [x[::-1] for x in combinations_with_replacement(range(4), 5)
              if all(t >= v for t, v in zip(x[::-1], y))]
        for repairs in product(ss, repeat=2):
            wins = [sum(y[r] > x[r+1] for x in repairs) for r in range(4)]
            for threshold in (1, 2):
                assert threshold*sum(a >= threshold for a in wins) <= 2*3
            count += 1
    return count


def holes():
    count = 0
    for k in range(2, 9):
        for b in range(1, k):
            H = 1 << b
            words = [(x//H)*(2*H) + x % H for x in range(1 << k)]
            assert all(words[x]//(2*H) == x//H for x in range(len(words)))
            for y, v in enumerate(words):
                for x, u in enumerate(words[:y]):
                    assert 0 < v-u <= 2*(y-x)+H-1
                    if x//H != y//H:
                        assert v-u > H
                    count += 1
    return count


def conjunctions():
    # Three possible additions per column, each selecting one repair port.
    M, L = 3, 3
    choices = [tuple(1 << (i*L+a) for i, a in enumerate(row))
               for row in product(range(L), repeat=M)]
    # Include incompatible and cross-region terms, and one pinnable port.
    pin = 1 << (M*L)
    family = range(2*pin)
    weight = [(a % 17)+1 for a in family]
    h = 5
    sums = [[0]*M for _ in choices]
    pairs = 0
    for a in family:
        count = 0
        for j, repairs in enumerate(choices):
            word = pin | sum(repairs)
            for i, bit in enumerate(repairs):
                loss = (word & a == a) and ((word ^ bit) & a != a)
                pinned = word ^ pin
                assert not (pinned & a == a and (pinned ^ bit) & a != a) or loss
                if loss:
                    sums[j][i] += min(h, weight[a])
                    count += 1
                pairs += 1
        assert count*L <= len(choices)
    assert L*sum(map(sum, sums)) <= len(choices)*sum(min(w, h) for w in weight)
    return pairs


def incidence(n):
    edges = [(i, (i+d) % n) for d in (1, 2) for i in range(n)]
    adj = [[] for _ in range(n)]
    for e, (u, v) in enumerate(edges):
        adj[u].append(e)
        adj[v].append(e)
    return edges, adj


def tuple_at(adj, v, bits):
    return sum(1 << i for i, e in enumerate(adj[v]) if e in bits)


def dimension(rows):
    assert rows
    base = min(rows)
    basis = {}
    for row in rows:
        z = row ^ base
        while z:
            b = z.bit_length()
            if b not in basis:
                basis[b] = z
                break
            z ^= basis[b]
    return len(basis)


def triangle(n, adj, start, repair):
    slopes = {start, start+1, start+n}
    path = set(range(start, start+repair))
    raw = {}
    for v in range(start, start+3):
        mask = tuple_at(adj, v, slopes)
        raw[v] = {t for t in range(16)
                  if (t & mask).bit_count() % 2 == int(v == start)}
    v = start+repair
    port = tuple_at(adj, v, path)
    assert port not in raw[v]
    return raw, (v, port), path, slopes


def mixed_groups():
    # Two adjacent nonaffine repaired regions sharing a group.
    n = 9
    edges, adj = incidence(n)
    groups = ({0, 1, 3, 4}, {2, 5, 6}, {7, 8})
    table = []
    for group in groups:
        touch = [e for e, (u, v) in enumerate(edges) if u in group or v in group]
        cross = [e for e in touch if sum(v in group for v in edges[e]) == 1]
        rows = []
        for a in range(1 << len(touch)):
            bits = {e for j, e in enumerate(touch) if a >> j & 1}
            rows.append((sum(1 << e for e in cross if e in bits),
                         [(v, tuple_at(adj, v, bits)) for v in group]))
        table.append((group, cross, rows))

    tests = 0
    for choices in product(range(3), repeat=2):
        word = [set(range(16)) for _ in range(n)]
        ports = []
        for i, a in enumerate(choices):
            raw, (v, t), _, slopes = triangle(n, adj, 3*i, a)
            for w, rows in raw.items():
                word[w] = rows
            word[v].add(t)
            ports.append((v, t, slopes))
        for v, t, slopes in ports:
            group, cross, rows = next(q for q in table if v in q[0])

            def boundary():
                return {a for a, data in rows if all(b in word[w] for w, b in data)}

            before = boundary()
            word[v].remove(t)
            after = boundary()
            word[v].add(t)
            assert after and after <= before
            assert any(before <= after | {a ^ (1 << e) for a in after}
                       for e in slopes if e in cross)
            assert dimension(before)-dimension(after) <= 1
            tests += 1
    return tests



def selector(width):
    # Square of a cycle with singleton groups and one physical charge at n-1.
    # The hard factor is replaced only here by a one-bit control.
    Q = 4
    m = Q-1
    N = 94
    n = 5*m+2*N
    edges, adj = incidence(n)
    base = [set(range(16)) for _ in range(n)]
    free = [5*m+2*i for i in range(N)]
    factor = [3*m+2*i for i in range(m)]
    mask = {(v, e): 1 << row.index(e) for v, row in enumerate(adj) for e in row}
    tags = []
    probes = []
    for i in range(m):
        raw, (v, t), path, slopes = triangle(n, adj, 3*i, 1+i % 2)
        for w, rows in raw.items():
            base[w] = rows
        base[v].add(t)
        probes.append((v, t, path, slopes))
        # These tags target the direct zero-tuple repairs at the marks.
        tags.append((13, [(3*i, 0)]))
    tags += [(9, [(free[0], mask[free[0], free[0]]), probes[0][:2]]),
             (7, [(free[0], mask[free[0], free[0]])]),
             (6, [(free[-1]+1, 0)])]

    def side(word, edge, end, bit):
        v = edge+end
        assert edges[edge][end] == v
        word[v] = {t for t in word[v] if bool(t & mask[v, edge]) == bit}

    def evaluate(word):
        ok = True
        for e, (v, w) in enumerate(edges):
            left = {bool(t & mask[v, e]) for t in word[v]}
            right = {bool(t & mask[w, e]) for t in word[w]}
            if not (left & right):
                ok = False
                break
        rank = sum(dimension(row) for row in word)
        rank += sum(cost for cost, a in tags if all(t in word[v] for v, t in a))
        # Each level routes the unique active flag by its midpoint threshold.
        high = (4*n+sum(cost for cost, _ in tags))//width
        k = high.bit_length()
        path = 0
        for j in range(k-1, -1, -1):
            cut = ((path << 1)+1) << j
            bit = int(ok and rank >= width*cut)
            path = 2*path+bit
        assert path == (rank//width if ok else 0)
        return rank, path, ok, k

    def neutral(count):
        x = base.copy()
        for e in factor+free[:count]:
            side(x, e, 0, 0)
        return x

    # Pre-kill the pin tags, align, and go to a complete bin.
    rank, value, ok, k = evaluate(neutral(1))
    assert ok
    start = 1+(rank-1) % width
    _, after, _, _ = evaluate(neutral(start))
    start += width*((after+1) % Q)
    assert start+width*m < N
    first, origin, _, _ = evaluate(neutral(start))
    assert first % width == 1 and origin % Q == Q-1

    def certificate(word, mark, slopes):
        # A path of unit offsets from the fixed physical charge to the mark.
        offset = set(range(mark, n-1))
        for v in range(n):
            rhs = (v == n-1) ^ bool(tuple_at(adj, v, offset).bit_count() % 2)
            assert rhs == (v == mark)
            coeff = tuple_at(adj, v, slopes)
            assert all((t & coeff).bit_count() % 2 == rhs for t in word[v])

    trace = [origin]
    pos_count = neg_count = 0
    for i in range(m):
        positives, negatives = [], []
        save = None
        block = free[start+width*i:start+width*(i+1)]
        for f, u, z, a in product(range(2), repeat=4):
            word = neutral(start+width*i)
            v, t, _, slopes = probes[i]
            if not f:
                side(word, factor[i], 1, 1)
            if not u:
                word[v] = word[v]-{t}
            for e in block:
                if not z:
                    side(word, e, 0, 0)
                if not a:
                    side(word, e, 1, 1)
            rank, label, passes, _ = evaluate(word)
            if f and u and (z or a):
                bits = set().union(*(p[2] for p in probes))
                if not a:
                    bits.update(block)
                assert all(tuple_at(adj, w, bits) in word[w] for w in range(n))
                assert passes
                positives.append(label)
                pos_count += 1
                if not z:
                    save = label
                    assert word == neutral(start+width*(i+1))
            else:
                if not f:
                    certificate(word, factor[i]+1, {factor[i]})
                elif not u:
                    certificate(word, 3*i, slopes)
                else:
                    certificate(word, block[0]+1, {block[0]})
                negatives.append(label)
                neg_count += 1
                if not f or not (z or a):
                    assert not passes and label == 0
                elif not u and z and a:
                    assert passes and label == trace[-1]
                    assert rank == first-width*i-1
        b = max(negatives)
        assert b == trace[-1]
        assert save == max(v for v in positives if v < b) == b-1
        trace.append(save)
    assert len(set(trace)) == Q and len({v//Q for v in trace}) == 1
    assert (1 << (k-2))*len(trace) == 1 << k
    return n, k, pos_count, neg_count, trace


if __name__ == "__main__":
    for test in (test_rotation, lists, failures, holes, conjunctions, mixed_groups):
        print(test.__name__, test())
    for width in (4, 7):
        print("selector", width, selector(width))
