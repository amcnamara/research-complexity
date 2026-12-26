"""Finite stress tests of the prefix review. Run with assertions enabled."""
from itertools import permutations, product


def split(perms):
    """A path at each old label. Even positions are ports, odd ones are links."""
    width = 2 * len(perms) - 1
    n = len(perms[0]) * width
    graph = set()
    mate = {}
    for u in range(n):
        v, a = divmod(u, width)
        for step in (-1, 1):
            if 0 <= a + step < width:
                graph.add((u, u + step))
        if a % 2 == 0:
            graph.add((u, perms[a // 2][v] * width + a))
        if a == 0:
            mate[u] = perms[0][v] * width
        else:
            mate[u] = u + (1 if a % 2 else -1)
    assert set(mate.values()) == set(range(n)) and set(mate.items()) <= graph
    inverse = {old: new for new, old in mate.items()}
    out = {(u, inverse[v]) for u, v in graph}
    for i in (0, 1):
        assert max(sum(e[i] == j for e in out) for j in range(n)) <= 3
    return n, out


def graph_test(n, graph, witness=None, expected=None):
    """Enumerate edge subsets. Cross-check three independent finite witnesses."""
    edges = sorted(graph)
    assert all((i, i) in graph for i in range(n))
    if witness is not None:
        assert witness <= graph
        index = sum(1 << edges.index(e) for e in witness)
    count = 1 << len(edges)
    # Enumerate whole matchings once, then mark all their supersets.
    pm = bytearray(count)
    for perm in permutations(range(n)):
        if set(enumerate(perm)) <= graph:
            pm[sum(1 << edges.index(pair) for pair in enumerate(perm))] = 1
    # The incidence sum for every choice of columns. A subset of available
    # columns can witness acceptance, so propagate to supersets as for PM.
    sums = [0]
    for u, v in edges:
        col = (1 << u) | (1 << (v+n))
        sums += [w ^ col for w in sums]
    span = bytearray(w == (1 << (2*n)) - 1 for w in sums)
    for j in range(len(edges)):
        bit = 1 << j
        for x in range(count):
            if x & bit:
                pm[x] |= pm[x ^ bit]
                span[x] |= span[x ^ bit]
    left = (1 << n) - 1
    different = 0
    for x in range(count):
        # Disjoint sets of vertices, including initial singleton components.
        parts = {1 << v for v in range(2*n)}
        for i, (u, v) in enumerate(edges):
            if x >> i & 1:
                pair = (1 << u) | (1 << (n+v))
                touched = {c for c in parts if c & pair}
                parts.difference_update(touched)
                parts.add(sum(touched))
        even = all(c.bit_count() % 2 == 0 for c in parts)
        assert even == span[x] and pm[x] <= span[x]
        if witness is not None and x == index:
            assert (bool(pm[x]), even) == expected
        different += even and not pm[x]
        # Enumerate attainable right-minus-left surpluses of closed unions.
        gaps = {0}
        for c in parts:
            change = (c >> n).bit_count() - (c & left).bit_count()
            gaps |= {a + change for a in gaps}
        if 1 in gaps:
            assert not pm[x] and not even
    return count, different


def small_graphs():
    total = differences = prefixes = 0
    for v, degree in ((1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (3, 1)):
        for ps in product(permutations(range(v)), repeat=degree):
            n, graph = split(ps)
            slots = [sorted((w for u, w in graph if u == j), key=lambda w: (j != w, w))
                     for j in range(n)]
            for r in range(1, n+1):
                induced = {(j, w) for j in range(r) for w in slots[j] if w < r}
                assert induced == {(u, w) for u, w in graph if max(u, w) < r}
                count, apart = graph_test(r, induced)
                total += count
                differences += apart
                prefixes += 1
    # A spanning double star has even order, but its two left leaves
    # compete for one neighbor. Cutting off the last pair leaves two
    # odd components. Extending only the new row by its diagonal reactivates
    # two old slots, so EVEN changes while the matching answer stays negative.
    short = {(0,0), (0,1)}
    long = short | {(0,2), (1,2), (2,2)}
    assert graph_test(2, short | {(1,1)}, short, (False, False))[1] == 0
    assert graph_test(3, long | {(1,1)}, long, (False, True))[1] > 0
    return prefixes, total, differences


def ensemble():
    """Seven 2-bit OR blocks. No common correct tape or untouched block."""
    k = 7
    probes = [0, 1, 2, 3, 6, 6, 6, 6, 4, 5, 5, 5]
    assert set(probes) == set(range(k))
    wrong = set()
    seen = {}

    def trace(x):
        if x in seen:
            return seen[x]
        f = int(all(x))
        ranks = votes = 0
        for j, block in enumerate(probes):
            p = x[block] & 1

            def frozen(a):
                # a is a guessed NOT input, so 1-a is a constant.
                if j < 8:
                    demand = (x[6] >> (j // 4)) & 1
                    return f & ((1-a) | demand)
                return f | ((1-a) & (x[6] >> 1))

            y = frozen(p)
            wrong.update([j] if y != f else [])
            # Odd cuts 1 and 3 of 2p+y, using only positive gates.
            assert (p | frozen(0)) + (p & frozen(1)) == p + y
            ranks += p
            votes += y
        assert (votes if f else 12-votes) >= 8
        seen[x] = ranks, votes
        return ranks, votes

    for x in product(range(4), repeat=k):
        trace(x)
    assert len(wrong) == 12
    # h=1 and 12 tapes. A failed threshold must lose at least two rank units.
    context = (3,) * k
    losses = []
    for i in reversed(range(k)):
        threshold = trace(context)[0] + 5
        variants = [context[:i] + (w,) + context[i+1:] for w in range(4)]
        answers = [sum(trace(x)) > threshold for x in variants]
        assert not answers[0]
        if all(answers[1:]):
            assert i == 4 and losses == [4, 3]
            return len(seen), losses, i
        nxt = variants[answers.index(False, 1)]
        losses.append(trace(context)[0] - trace(nxt)[0])
        assert losses[-1] >= 2
        context = nxt
    raise AssertionError("No common restriction")


def layout():
    """Enumerate allowable exponents directly, independent of the parent's routines."""
    tested = 0
    for p in (0, 2, 5, 13, 61, 117):
        for j in range(1, 211):
            sizes = [1 << e for e in range(p, j + 3, 2)]
            if not sizes or sizes[0] > (1 << (j-1)):
                continue
            big = max(z for z in sizes if z <= 1 << (j-1))
            for n in [3 * (1 << (j+1)) + t for t in range(-3, 3)]:
                last = (n // 3).bit_length() - 2
                assert last == j - (n < 3 * (1 << (j+1)))
            for i in range(p, j-1):
                cap = 1 << (j-2-i)
                floor = (j+1) << i
                if cap < floor:
                    break
                eligible = [z for z in sizes if floor <= z <= cap]
                if not eligible:
                    assert 4 * floor > cap
                    continue
                block = min(eligible)
                b, rem = divmod(cap, block)
                assert rem == 0 and block < 4 * floor
                # Smallest q for which b <= 6(2^q-1).
                q = ((b + 5) // 6).bit_length()
                assert 6*((1 << (q-1))-1) < b <= 6*((1 << q)-1)
                for n in [3 * (1 << (j+1)), 1 << (j+3), 3 * (1 << (j+2)) - 1]:
                    L = n.bit_length() - 1
                    assert 96 * big > n and 192*(4**i)*(j+1)*b > n
                    assert q >= L - (L.bit_length()-1) - (2*i+11)
                    tested += 1
    return tested


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("split prefixes, subsets, EVEN without PM:", *small_graphs())
    print("assignments, paid drops, common block:", *ensemble())
    print("length and scale checks:", layout())
