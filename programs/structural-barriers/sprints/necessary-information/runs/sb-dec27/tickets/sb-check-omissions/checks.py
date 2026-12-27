"""Independent adversarial tests for sb-check-omissions. Python 3.10+."""

from collections import Counter, defaultdict
from itertools import product
from math import log


def bit(a, k):
    return (a >> k) & 1


def mixed():
    """n=2. Vary both past table sets, including incompatible pairs."""
    count = clashes = 0
    for known, i, j, table in product(range(16), range(4), range(4), range(16)):
        touched = (known | (known >> 2)) & 3
        # Fill the untested address wires with i on both continuations.
        addr = ((j | (j << 2)) & known) | ((i | (i << 2)) & ~known)
        x, k = addr & 3, addr >> 2
        for p, q in product(range(16), repeat=2):
            if bit(p, i) or bit(q, j):
                continue
            a = [bit((table & p) | ((b << i) & ~p), i) for b in range(2)]
            c = [(x == k) & bit((table & q) | ((b << i) & ~q), k) for b in range(2)]
            assert a == [0, 1]
            assert (a == c) == (not ((i ^ j) & touched) and not bit(q, i))
            if (i ^ j) & touched:
                assert c[0] == c[1]
                clashes += 1
            count += 1
    print("two probes", count, "clashes", clashes)


def diamond():
    """A deliberately biased seed. Wires 0..7 are table, 8..10 i, 11..13 x."""
    nodes = [None, None]

    def gate(j, low, high):
        nodes.append((j, low, high))
        return len(nodes) - 1

    def chain(labels, exit_gate):
        for j in reversed(labels):
            exit_gate = gate(j, exit_gate, exit_gate)
        return exit_gate

    # V[4] determines the answer and two distinct exits. The first exit
    # still has to read cell 5, the second one has just passed it.
    left = chain([11, 5, 6, 12, 13], 0)
    right = chain([11, 6, 12, 13], 1)
    common = gate(4, left, chain([5], right))

    def branch(i, z):
        missed = (i + z) % 4
        cells = [j for j in range(4) if j != missed or (i >= 4 and z)]
        return chain(cells, common)

    level = [gate(7, branch(i, 0), branch(i, 1)) for i in range(8)]
    for a in (10, 9, 8):
        level = [gate(a, level[j], level[j+len(level)//2]) for j in range(len(level)//2)]
    root, = level

    def run(start, word):
        path = []
        v = start
        while v > 1:
            path.append(v)
            wire, lo, hi = nodes[v]
            v = hi if bit(word, wire) else lo
        return (*path, v)

    past, future = defaultdict(set), defaultdict(set)
    history = set()
    paths = {}
    for word in range(1 << 14):
        row = run(root, word)
        wires = [nodes[v][0] for v in row[:-1]]
        assert row[-1] == bit(word, 4)
        assert len(set(wires)) == len(wires) >= 13 and set(range(8, 14)) <= set(wires)
        for a, v in enumerate(row):
            past[v].update(wires[:a])
            future[v].update(wires[a:])
        history.add(frozenset(wires[:row.index(common)]))
        if word >> 11 == (word >> 8) & 7:
            paths[word & 255, word >> 11] = row
    assert len(history) == 5 and len(past[common] - set.intersection(*map(set, history))) == 4
    assert all(len(past[common] - p) <= 1 for p in history)
    assert all(past[v].isdisjoint(future[v]) for v in past)
    rank = {v: len(p) for v, p in past.items()}
    masks = {v: sum(1 << j for j in p if j < 8) for v, p in past.items()}
    cases = Counter()
    chosen = defaultdict(set)
    for (table, i), row in paths.items():
        ranks = [rank[v] for v in row]
        assert all(a < b for a, b in zip(ranks, ranks[1:])) and len(set(range(15))-set(ranks)) <= 1
        wires = [nodes[v][0] for v in row[:-1]]
        missing = set(range(14)) - set(wires)
        for a, v in enumerate(row):
            lost = (past[v] - set(wires[:a]), set(range(14)) - past[v] - future[v],
                    future[v] - set(wires[a:]))
            assert set.union(*lost) == missing and sum(map(len, lost)) == len(missing)
        for v in row[:-1]:
            if nodes[v][0] < 8:
                j = row.index(v)
                while row[j] > 1 and nodes[row[j]][0] < 8:
                    j += 1
                chosen[v, table].add(row[j])
                assert len(chosen[v, table]) == 1
    assert {masks[w] & ~masks[common] for w in (left, right)} == {16, 48}

    def marks(row, f, r):
        first = set()
        fresh = True
        for v in row[:-1]:
            if nodes[v][0] >= 8:
                fresh = True
            elif fresh and rank[v] % f == r:
                first.add(v)
                fresh = False
        return first

    # Check each proposed exit against every table even if not selected.
    exits = defaultdict(set)
    for (v, _), ws in chosen.items():
        exits[v].update(ws)
    # Compute the actual choice for each table, whether or not any diagonal
    # path visits the gate. This is one menu shared across all indices.
    selected = {}
    for v in exits:
        for table in range(256):
            u = v
            while u > 1 and nodes[u][0] < 8:
                label, low, high = nodes[u]
                u = high if bit(table, label) else low
            assert u in exits[v] and chosen.get((v, table), {u}) == {u}
            selected[v, table] = u
    for f in (1, 2, 4, 8):
        for r in range(f):
            visited = {k: marks(row, f, r) for k, row in paths.items()}
            assigned = {}
            for v, ws in exits.items():
                if rank[v] % f != r:
                    continue
                gains = 0
                frequencies = Counter()
                for w in ws:
                    mask = masks[w] & ~masks[v]
                    guesses = {}
                    for table in range(256):
                        forecast = tuple(
                            (i, run(w, table | (i << 8) | (i << 11))[-1])
                            for i in range(8) if bit(mask, i) and v in visited[table, i])
                        assert guesses.setdefault(table & ~mask, forecast) == forecast
                        if selected[v, table] != w:
                            continue
                        frequencies[w] += 1
                        for i, y in forecast:
                            assert (table, i) not in assigned
                            assert y == paths[table, i][-1]
                            assigned[table, i] = v
                            gains += 5 if y == bit(table, i) else -7
                    cases["exit tables"] += 256
                assert sum(frequencies.values()) == 256
                entropy = sum(k * log(256/k) for k in frequencies.values())
                assert gains <= 18 * entropy + 1e-9
                if v == common and f == 8:
                    assert frequencies == {left: 128, right: 128}
                    assert all(assigned[t, 4] == common for t in range(256))
                    # The selected exit reveals V[4] perfectly despite its fair prior.
                    assert all((right in chosen[common, t]) == bool(bit(t, 4)) for t in range(256))
            for (table, i), row in paths.items():
                if i in {nodes[v][0] for v in row[:-1]}:
                    continue
                alt = (table ^ (1 << i), i)
                assert paths[alt] == row and assigned.get(alt) == assigned.get((table, i))
                cases["assigned skip" if (table, i) in assigned else "residual skip"] += 1
                assert sum(5 if bit(t, i) == row[-1] else -7 for t in (table, alt[0])) == -2
    assert cases["assigned skip"] and cases["residual skip"]
    print("diamond", len(history), "pasts,", 1 << 14, "inputs,", dict(cases))


def exact():
    """Classify cells by highest differing bit. No recursive scan compiler."""
    total = 0
    for n in range(1, 8):
        h = 1 << n
        for s in range(h):
            u = (s+1).bit_length()-1
            for i in range(h):
                block = i >> u
                seen = {i}
                for e in range(u, n):
                    start = (block ^ 1) << e
                    child = set(range(start, start + (1 << e)))
                    assert child.isdisjoint(seen)
                    assert all((j ^ i).bit_length() == e+1 for j in child)
                    seen.update(child)
                    block //= 2
                assert len(seen) == h-(1 << u)+1 >= h-s and block == 0
                total += 1
    print("exact (width, allowance, target)", total)


def chunk():
    """A whole proof-regime group. Count huge later subtrees by products."""
    q, trials = 2, 8
    g = q * trials
    size = 1 << g
    children = [set() for _ in range(trials+1)]
    for z in range(size):
        bucket = next((k for k in range(trials) if (z >> (k*q)) % 4 == 0), trials)
        children[bucket].add(z)
    sizes = list(map(len, children))
    assert sizes == [3**j * 4**(trials-j-1) for j in range(trials)] + [3**trials]
    assert max(sizes)*4 == size
    redirected = internal = 0
    for cells in children:
        prefixes = [{z % (1 << k) for z in cells} for k in range(g+1)]
        internal += sum(map(len, prefixes[:-1]))
        for z in range(size):
            j = 0
            for k in range(g):
                j |= bit(z, k) << k
                if j not in prefixes[k+1]:
                    j ^= 1 << k
            assert j in cells and ((j == z) == (z in cells))
            redirected += (j != z)
            if cells is children[0] and z == 1:
                # If x=0 and both checks used the redirected bit, this
                # false match would survive every coefficient choice.
                assert j == 0
                def accepts(a, coefficient):
                    return (coefficient if bit(a, 0) else 0) == 0
                assert sum(accepts(z, c) for c in range(4)) == 1
                assert sum(accepts(j, c) for c in range(4)) == 4

    for m in (1, 2, 3, 4, 5, 7):
        n = 128*m + 1
        h = 1 << n
        p = (m+q-1)//q
        c = p*g
        assert 128*m < n <= 256*m and 2*c < n
        assert max(sizes)**p * (1 << (n-c)) <= h >> m
        # For each successive group, earlier groups contribute all
        # complete words and later groups only a choice of child.
        degree = len(children)
        leaves = degree**p
        early = sum(size**d * internal * degree**(p-d-1) for d in range(p))
        assert early <= (1 << (2*c)) <= h
        later = h - (1 << c)
        x_cost = (8*g + 4*q*sum(range(trials))) * ((leaves-1)//trials) + 4*(n-c)*leaves
        rejected = 4*p*(h-h*sizes[-1]//size)
        gates = x_cost + rejected + 4*(early+later+h) + 2*h+2
        assert gates <= (16+4*p)*h
    print("group sizes", sizes, "internal", internal, "redirected", redirected)


def thresholds():
    count = 0
    for n in range(1, 1025):
        for m in range(n+1):
            b = ((n-1)//max(1, m)).bit_length()
            assert n <= (1 << b)*max(1, m)
            if b:
                assert n > (1 << (b-1))*max(1, m)
            if m >= 32:
                f = 1 << (n-m//2)
                s_max = (1 << (n-m+1))-2
                assert f >= n*n and 32*s_max <= f
                assert f % (1 << (6+b)) == 0
                assert 32*2*n <= (1 << (6+b))*m
                assert 32*(m//2)*(f - 2*s_max) - m*f >= 8*m*f
            if b >= 8 and m:
                q = b//4
                p = (m+q-1)//q
                assert (1+b)*p <= 1+b+9*m and 2*p*q*q*(1 << q) < n
            count += 1
    print("integer (n,m) pairs", count)


if __name__ == "__main__":
    mixed()
    diamond()
    exact()
    chunk()
    thresholds()
