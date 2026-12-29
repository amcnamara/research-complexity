"""Finite identity checks for the pinned observation arguments. No external data."""

from itertools import permutations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def below(x, y):
    return x & y == x


def check_partial_codes():
    # Three coordinates. Delete any gaps from each of the six maximal chains.
    cube = range(8)
    chains = []
    for order in permutations(range(3)):
        points = [0]
        for i in order:
            points.append(points[-1] | (1 << i))
        chains.append(points)
    count = 0
    for labels in product((-1, 0, 1), repeat=8):
        rank = {p: 0 for p in cube if labels[p] == 1}
        falls = 0
        for chain in chains:
            prev, running = 0, 0
            for x in chain:
                if labels[x] == -1:
                    continue
                running += prev == 1 and labels[x] == 0
                if labels[x] == 1:
                    rank[x] = max(rank[x], running)
                prev = labels[x]
            falls = max(falls, running)

        layers = [{p for p in rank if rank[p] == i} for i in range(falls + 1)]
        mins = [{p for p in a if not any(below(q, p) for q in a - {p})}
                for a in layers]
        maxs = [{p for p in a if not any(below(p, q) for q in a - {p})}
                for a in layers]
        for x in cube:
            passes = [not any(below(x, p) for a in maxs[:i] for p in a)
                      for i in range(falls + 1)]
            assert passes[0] and passes == sorted(passes, reverse=True)
            # The selector has one active node. Pad unused levels with false.
            i = 0
            for depth in reversed(range(falls.bit_length())):
                half = i + (1 << depth)
                if half <= falls and passes[half]:
                    i = half
            assert i == sum(passes) - 1
            assert i == min([falls] + [rank[p] for p in rank if below(x, p)])
            ans = any(below(p, x) for p in mins[i])
            if labels[x] >= 0:
                assert ans == labels[x]
            if labels[x] == 1:
                assert i == rank[x]
            if labels[x] == 0:
                assert all(rank[p] < i for p in rank if below(p, x))
        count += 1
    return count


def check_activation():
    # Two toy blocks, each two sockets joined by one two-cell edge.
    # Enumerate leaf coefficients directly. Only the parity gluing is tested.
    acts = {}
    for mask in range(16):
        allowed = set()
        for coeff in range(16):
            if not below(coeff, mask):
                continue
            x, y = coeff & 3, coeff >> 2
            if x == y:
                allowed.add(x.bit_count() % 2)
        assert 0 in allowed
        assert (1 in allowed) == bool((mask & 3) & (mask >> 2))
        acts[mask] = allowed
    for a, b in product(range(16), repeat=2):
        pair = set(product(acts[a], acts[b]))
        # The two core vertices have prescribed sums one and zero.
        joined = any((x ^ link) == 1 and (y ^ link) == 0
                     for x, y in pair for link in (0, 1))
        assert joined == (1 in acts[a] or 1 in acts[b])
        assert ((1, 1) in pair) == (1 in acts[a] and 1 in acts[b])
    return 16 * 16


def sums(vectors):
    # All literal subset sums, only on the small rows in check_columns.
    out = {0}
    for t in vectors:
        out |= {v ^ t for v in out}
    return out


def check_columns():
    # Squared seven-cycle. Whole vertices 0..5, vertex 6 split at one port.
    # The variable vertices 2,3 are strictly internal to the whole component.
    edges = [(i, (i + step) % 7) for step in (1, 2) for i in range(7)]
    inc = [[k for k, e in enumerate(edges) if v in e] for v in range(7)]
    assert all(len(row) == 4 for row in inc)
    assert set(inc[6]).isdisjoint(inc[2] + inc[3])
    count = 0
    for charged, base in product((2, 6), (0, 0b10100110110110)):
        def column(v, a):
            return (v == charged) + sum(
                1 << (1 + 2 * e + ((a >> j) & 1))
                for j, e in enumerate(inc[v]))

        t = [sum(((base >> e) & 1) << j for j, e in enumerate(ids))
             for ids in inc]
        fixed = [column(v, t[v]) for v in (0, 1, 4, 5)]
        at6 = column(6, t[6])
        for taken in (t[6], t[6] ^ 1):
            # The giant takes exactly the port "taken" of the split vertex.
            other_space = sums([1] + [column(6, a) for a in range(16) if a != taken])
            shared = [at6] if taken == t[6] else []
            exterior = [] if shared else [at6]
            req = 1 if shared else 1 ^ at6
            j_space = sums(shared)
            low = j_space & other_space
            high = (j_space | {p ^ req for p in j_space}) & other_space
            assert req not in low and req in high and len(high) == 2 * len(low)
            for mask in range(256):
                varying = [column(v, t[v] ^ j) for v in (2, 3) for j in range(4)
                           if mask & (1 << (4 * (v-2) + j))]
                local = fixed + shared + varying
                all_sums = sums(local)
                interface = all_sums & other_space
                f = 1 in sums(local + exterior)
                assert f == (req in interface)
                assert interface == (high if f else low)
                r = len(local)
                dim = len(interface).bit_length() - 1
                d0 = len(low).bit_length() - 1
                assert r - dim == r - d0 - f
                # Give the slice circuit a deliberately wrong answer off its slice.
                for i in range(16):
                    ni = (not f) if i == r else f
                    assert ((r >= i+1) or (r >= i and ni)) == (r-f >= i)
                count += 1
    return count


if __name__ == "__main__":
    print("partial message decisions", check_partial_codes())
    print("activation pairs", check_activation())
    print("split-column inputs", check_columns())
