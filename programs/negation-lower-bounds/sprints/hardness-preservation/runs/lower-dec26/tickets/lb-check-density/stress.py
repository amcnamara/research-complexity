"""Independent small tests. Run with python3 -B, without optimization."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb
from random import Random


def maximal(adj):
    """All maximal cliques of a small labelled all-on graph (Bron-Kerbosch)."""
    def search(chosen, available, excluded):
        if not available:
            if not excluded:
                yield chosen
            return
        pivot = max(available | excluded, key=lambda v: len(adj[v] & available))
        for v in available - adj[pivot]:
            yield from search(chosen + [v], available & adj[v], excluded & adj[v])
            available.remove(v)
            excluded.add(v)
    yield from search([], set(range(len(adj))), set())


def star(v, h, original, rng, count):
    matchings = [set(enumerate(p)) for p in permutations(range(h))
                 if set(enumerate(p)) <= original]
    if not matchings:
        return
    live = sorted(set.union(*matchings))
    k = (v + 1)//2
    a, t = v//4, v//(12*h)
    pool = list(range(v))
    rng.shuffle(pool)
    centers = [pool.pop() for _ in range(a)]
    leaves = {(j, e): pool.pop() for j in range(t) for e in live}
    fillers = [pool.pop() for _ in range(k - 1 - h)]
    assert len(pool) == v - a - t*len(live) - k + 1 + h
    # Build the actual labelled v-vertex graph, including every isolate.
    adj = [set() for _ in range(v)]
    labels = {}

    def insert(x, y, var=None):
        key = tuple(sorted((x, y)))
        assert x != y and key not in labels
        labels[key] = var
        adj[x].add(y)
        adj[y].add(x)

    for i, x in enumerate(fillers):
        for y in fillers[:i] + centers + list(leaves.values()):
            insert(x, y)
    for (j, e), (l, f) in combinations(leaves, 2):
        if j == l and e[0] != f[0] and e[1] != f[1]:
            insert(leaves[j, e], leaves[l, f])
    for i, x in enumerate(centers):
        for (j, e), y in leaves.items():
            insert(x, y, (i, j, e))

    assert len(labels) <= comb(v, 2)
    reads = {var: pair for pair, var in labels.items() if var is not None}
    assert len(reads) == sum(var is not None for var in labels.values()) == a*t*len(live)
    assert all(centers[i] in pair for (i, _, _), pair in reads.items())
    wanted = {frozenset((i, j, e) for e in perm)
              for perm in matchings for i in range(a) for j in range(t)}
    observed = set()
    for clique in maximal(adj):
        assert len(clique) <= k
        if len(clique) == k:
            required = {labels[u, w] for u, w in combinations(sorted(clique), 2)}
            observed.add(frozenset(required - {None}))
    # Every winning assignment contains a minimal support. Equal support
    # families certify equality without enumerating the product cube.
    assert observed == wanted
    assert set().union(*observed) == set(reads)
    assert all(len(term) == h for term in observed)
    count["labelled_graphs"] += 1
    count["with_dead_edges"] += len(original) != len(live)
    count["essential_flags"] += len(reads)
    count["supports"] += len(observed)


def graphs():
    rng, counts = Random(719), Counter()
    for h in range(1, 7):
        cells = list(product(range(h), repeat=2))
        if h <= 3:
            hosts = [{e for j, e in enumerate(cells) if mask >> j & 1}
                     for mask in range(1 << len(cells))]
        else:
            hosts = [{(i, (i + j) % h) for i in range(h) for j in range(degree)}
                     for degree in range(1, 4)]
            hosts.append({(i, i) for i in range(h)} | {(0, 1), (1, 2)})
        for host in hosts:
            for v in [12*h, 12*h+1, 24*h-1, 24*h, 24*h+1]:
                star(v, h, host, rng, counts)
    return dict(counts)


def floors():
    count = Counter()
    for v in [*range(12, 501), *(2**j + i for j in range(9, 71) for i in (-1, 0, 1))]:
        n = comb(v, 2)
        for q in range(n.bit_length() + 3):
            for ratio in (1, 6):
                b = 2**q
                side = min(v//12, n//(96*ratio*b))
                count["choices"] += 1
                # This bound applies even for side zero.
                assert min(v*b, n) < 96*ratio*b*(side + 1)
                if not side:
                    count["zero"] += 1
                    continue
                panels = v//(12*side)
                B = (v//4)*panels
                assert 96*side*B >= n and B >= ratio*b
                assert (v+1)//2 - 1 - side + v//4 + panels*3*side <= v
    return dict(count)


def run_bits(q, score, fixed=None):
    """Positive threshold queries, using true or frozen NOT outputs.

    Read off successive bits of the number of marked first flags.
    A previous zero contributes its positional value to the next sum.
    """
    reads = []
    for j in reversed(range(q)):
        history = reads if fixed is None else fixed[:len(reads)]
        missing = sum((not bit) << (q-1-i) for i, bit in enumerate(history))
        reads.append(score + missing >= (1 << q) - (1 << j))
    return reads


def stress_replay():
    counts = Counter()
    # OR of two-flag ANDs, from the two-edge perfect matching.
    # At stage j all preceding blocks have just their first bit on.
    # Each cyclic shift marks 2^q-1 distinct first bits. Use an exact
    # circuit, and also an equal mixture of exact, always 0, always 1.
    for q in range(5):
        for random in (False, True):
            blocks = (6 if random else 1) * 2**q
            modes = (None, False, True) if random else (None,)
            draws = [(offset, mode) for offset in range(blocks) for mode in modes] if random else [(0, None)]
            best = blocks + 1
            selectable = 0
            for j in range(blocks):
                change, accept = [0]*4, [0]*4
                for off, mode in draws:
                    marks = {(off+i) % blocks for i in range(2**q - 1)}
                    start = sum(i < j for i in marks)
                    old = run_bits(q, start)
                    assert sum(b << (q-1-i) for i, b in enumerate(old)) == start
                    responses = []
                    for z in range(4):
                        hits = start + ((z & 1) and j in marks)
                        new = run_bits(q, hits)
                        fixed = run_bits(q, hits, old)
                        changed = new != old
                        assert new >= old
                        # Make the final NOT output a shared dependency
                        # via the identically false last-bit contradiction.
                        correct = z == 3
                        out = correct if mode is None else mode
                        last = bool(q and fixed[-1] and not old[-1])
                        frozen = out or last
                        reply = frozen or any(b and not a for a, b in zip(old, fixed))
                        assert reply == (changed or out)
                        responses.append(reply)
                        change[z] += changed
                        accept[z] += reply
                        counts["extensions"] += 1
                        counts["multiple_changes"] += sum(a != b for a,b in zip(old, new)) > 1
                    assert responses[0] <= min(responses[1:3]) <= max(responses[1:3]) <= responses[3]
                loss = max(change[:3])
                best = min(best, loss)
                if (random and 6*loss <= len(draws)) or (not random and loss == 0):
                    assert 2*max(accept[:3]) <= len(draws)
                    assert 3*accept[3] >= 2*len(draws)
                    selectable += 1
            assert selectable and blocks*best <= len(draws)*(2**q - 1)
    # A concrete pointwise two-thirds distribution with no fixed draw
    # reading every coordinate. The v=12, h=1 projection has three bits.
    for x in range(8):
        outputs = [bool(x & ~(1 << i)) for i in range(3)]
        assert sum(b == bool(x) for b in outputs) >= 2
    return dict(counts)


if __name__ == "__main__":
    print("native graphs", graphs())
    print("floor controls", floors())
    print("transcript controls", stress_replay())
