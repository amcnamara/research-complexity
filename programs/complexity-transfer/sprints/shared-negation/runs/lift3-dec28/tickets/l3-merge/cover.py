"""Small deterministic checks of the alternating cover. Run with python3 -B."""
from bisect import bisect_right
from itertools import combinations, product

from replay import Cuts, Gates, overhead


def blocks(d):
    m = (d + 2) // 8
    b = 2*m + 1
    return [j*(d-1)//b for j in range(b+1)]


def selector(d, starts):
    """Gate DAG for all ranks 0..d, with a count of gates between NOTs."""
    k = (len(starts)-1).bit_length()
    n = 1 << k
    assert starts[0] == 0 and starts[-1] <= d
    keys = starts + [d+1] * (n-len(starts))
    mask = (1 << (d+1)) - 1
    g = Gates(0)
    g.one = mask
    g.w = [0, mask] + [mask & (mask << t) for t in keys]
    ops = []

    def add(*op):
        ops.append(op)
        return len(g.w) + len(ops) - 1

    flags = [1]
    z, nz = 0, 1
    for level in range(k):
        step = n >> (level+1)
        terms = [add("AND", f, 2+(2*i+1)*step) for i, f in enumerate(flags)]
        z = terms[0]
        for term in terms[1:]:
            z = add("OR", z, term)
        nz = add("NOT", z)
        flags = [add("AND", f, rail) for f in flags for rail in (nz, z)]
    c = Cuts(g, ops, k)
    wires = c.direct()
    assert c.u == 4*(n-1)-k
    assert c.middle == (0 if k < 2 else 3*n-k-7)
    for r in range(d+1):
        index = bisect_right(starts, r)-1
        assert (wires[z] >> r) & 1 == index % 2
        assert (wires[nz] >> r) & 1 == 1-index % 2
        assert (wires[flags[index]] >> r) & 1
    assert sum(wires[f].bit_count() for f in flags) == d+1
    return k, [wires[f] for f in flags], wires[z], wires[nz]


def window_cost(n, width, z, q, h, e):
    choose = 2*n-1
    signed = h*e*(4+16*(e+1)) + h-1
    cost = z + choose + 1
    for _ in range(width):
        cost = z + 2*choose + 3 + q + signed + h*cost
    return cost


def rank_checks(d):
    edges = blocks(d)
    b = len(edges)-1
    m = b//2
    assert all(1 <= y-x <= 4 for x, y in zip(edges, edges[1:]))
    k = m.bit_length()
    n = 1 << k
    for parity in (0, 1):
        indices = list(range(parity, b, 2))
        if parity:
            indices.insert(0, -1)  # odd dummy
        starts = [edges[i] if i >= 0 else 0 for i in indices]
        assert selector(d, starts)[0] == k
        for r in range(d+1):
            block = min(b-1, bisect_right(edges, r)-1)
            i = indices[bisect_right(starts, r)-1]
            for live, good in ((False, False), (True, True), (True, False)):
                if live and not good and r >= d-1:
                    continue
                a = edges[i] if i >= 0 else 0
                g = live and r >= a and (r >= a+4 or good)
                branch = live and (g or r >= edges[i+1])
                assert branch == (live and (good or block % 2 != parity))
    assert selector(d, edges[:-1])[0] == k+1
    # Compare formulas with the exact dimensions for an example with
    # d/2 degree-two groups in a cycle, starting from their list bits.
    e = d//2
    z = 4*e-1 + e*(2*6-1+3*4-1) + 2*d*d
    q, h = 6*e, 6*e
    u = 4*(n-1)-k + window_cost(n, 4, z, q, h, e) + (2*n-1)+2
    before = 2*(u+k)+1
    after = 4*(2*n-1)+window_cost(2*n, 4, z, q, h, e)+5
    mid = 0 if k < 2 else 3*n-k-7
    replay = 2*u + ((k+1)*(k+3)-1)*mid + overhead(k) + 1
    assert after < before <= replay

    # Collapse initial pairs, one source overlap per pair.
    for count in {0, m, b-n, b-n-1}:
        left = [i for i in range(b) if i >= 2*count or i % 2 == 0]
        starts = [edges[i] for i in left]
        assert selector(d, starts)[0] == (b-count-1).bit_length()
        for r in range(d-1):
            block = bisect_right(edges, r)-1
            first = left[bisect_right(starts, r)-1]
            if first < 2*count:
                assert edges[first+2]-edges[first] <= 8
                released = (r >= edges[first+1], False)
            else:
                released = (first % 2 == 1, first % 2 == 0)
            assert not released[block % 2]
            assert (not any(released)) == (block < 2*count and block % 2 == 0)
    return b


def refinement(d):
    """Check every overlap budget for the width-four refinement."""
    edges = blocks(d)
    refined = []
    for a, c in zip(edges[:-2], edges[1:-1]):
        refined.extend([a, (a+c)//2])
    refined.extend(edges[-2:])
    size = len(refined)-1
    assert size == 2*(len(edges)-1)-1
    for budget in range(size//2+1):
        starts = [i for i in range(size) if i >= 2*budget or not i % 2]
        intervals = [refined[i] for i in starts]
        assert selector(d, intervals)[0] == (size-budget-1).bit_length()
        outputs = []
        for i, j in zip(starts, starts[1:]+[size]):
            assert 1 <= refined[j]-refined[i] <= 4
            for r in range(refined[i], refined[j]):
                a = bisect_right(refined, r)-1
                bit = ((r >= refined[i+1], False) if j-i == 2
                       else (i % 2 == 1, i % 2 == 0))
                assert not bit[a % 2]
                if r == refined[a]:
                    outputs.append(bit)
        assert len(outputs) == size
        assert sum(not any(z) for z in outputs[:-1]) == budget
        assert sum(x[0] > y[0] or x[1] > y[1]
                   for x, y in zip(outputs, outputs[1:])) == size-budget-1
    return size//2+1


def chain_k5():
    """Actual four-regular graph with charge at 0, a small control only."""
    groups = [(0, 1), (2, 3), (4,)]
    owner = {v: i for i, group in enumerate(groups) for v in group}
    edges = list(combinations(range(5), 2))
    inc = [[e for e in edges if v in e] for v in range(5)]
    crossing = [e for e in edges if owner[e[0]] != owner[e[1]]]
    special = (0, 2)
    free = [(v, e) for e in crossing if e != special for v in e]
    # Only the special edge has a nonconstant table. Address 1 is
    # required at 0 and 0 at 2. Every other table is identically zero.
    previous = set()
    for t in range(len(free)+1):
        word = set()
        for v in range(5):
            choices = [[0, 1] if (v, e) in free[:t] else
                       [int(e == special and v == 0)] for e in inc[v]]
            for row in product(*choices):
                assert sum(x for x, e in zip(row, inc[v]) if e == special) == (v == 0)
                word.add((v, row))
        assert previous < word
        previous = word
        rank = 0
        for group in groups:
            border = [e for e in crossing if set(e).intersection(group)]
            inside = [e for e in edges if set(e).issubset(group)]
            listed = set()
            for bits in product(range(2), repeat=len(border)+len(inside)):
                val = dict(zip(border+inside, bits))
                if all((v, tuple(val[e] for e in inc[v])) in word for v in group):
                    listed.add(bits[:len(border)])
            # Independently verify these lists are subcubes.
            projections = [set(col) for col in zip(*listed)]
            assert listed and set(product(*projections)) == listed
            rank += sum(len(col)-1 for col in projections)
        assert rank == t
    return len(free)+1


def triangle():
    """Test the physical window module on all 2^12 triangle list inputs."""
    from functools import reduce

    g = Gates(12)
    one = g.one
    yes, no = (one, 0), (0, one)
    points = list(product(range(2), repeat=2))
    edges = [(0, 1), (1, 2), (2, 0)]
    planes = []
    for i, (a, b) in enumerate(edges):
        for x, y in points[1:]:
            for rhs in range(2):
                coeff = [0, 0, 0, rhs]
                coeff[a], coeff[b] = x, y
                outside = [s for s, (u, v) in enumerate(points) if x*u ^ y*v != rhs]
                planes.append((i, outside, coeff))

    def both(x, y):
        return g.AND(x[0], y[0]), g.OR(x[1], y[1])

    def either(x, y):
        return g.OR(x[0], y[0]), g.AND(x[1], y[1])

    def consistency(rows):
        pivots = [[no]*4 for _ in edges]
        valid = []
        for row in rows:
            for j, p in enumerate(pivots):
                take = both(row[j], p[j][::-1])
                use = both(row[j], p[j])
                pivots[j] = [either(both(take, r), both(take[::-1], s))
                             for r, s in zip(row, p)]
                row = [both(take[::-1], g.xor(r, both(use, s)))
                       for r, s in zip(row, p)]
            valid.append(row[-1][1])
        return reduce(g.AND, valid)

    def rank(lists):
        live = reduce(g.AND, [reduce(g.OR, row) for row in lists])
        table = [one]+[0]*6
        for row in lists:
            for length in (2, 3):
                bit = reduce(g.OR, [reduce(g.AND, terms)
                                    for terms in combinations(row, length)])
                table = [one]+[g.OR(t, g.AND(bit, prev))
                               for t, prev in zip(table[1:], table)]
        return live, table

    def guard(lists, starts, flags, width):
        live, table = rank(lists)

        def threshold(offset):
            return reduce(g.OR, [g.AND(f, table[a+offset] if a+offset <= 6 else 0)
                                 for a, f in zip(starts, flags, strict=True)])

        low = g.AND(live, threshold(0))
        if not width:
            return low, live
        rows = []
        for i, outside, coeff in planes:
            q = reduce(g.OR, [lists[i][s] for s in outside])
            restricted = lists.copy()
            restricted[i] = [0 if s in outside else v for s, v in enumerate(lists[i])]
            neg = guard(restricted, starts, flags, width-1)[0]
            rows.append([(neg, q) if present else no for present in coeff])
        return g.AND(low, g.OR(threshold(width), consistency(rows))), live

    lists = [g.w[i:i+4] for i in (2, 6, 10)]
    live, table = rank(lists)
    # Expand the selector's per-rank flags onto the 4096 inputs. The root
    # thresholds above are also the root table inside guard. Price once.
    starts = blocks(6)[:-1]
    k, flags, z, nz = selector(6, starts)
    assert k == 2

    def expand(flag):
        return sum((t ^ u) for r, (t, u) in enumerate(zip(table, table[1:]+[0]))
                   if (flag >> r) & 1)

    outputs = []
    sizes = []
    for parity in (0, 1, None):
        before = g.binary
        if parity is None:
            first, root = guard(lists, starts+[7], list(map(expand, flags)), 2)
            pair = [g.AND(root, g.OR(first, expand(bit))) for bit in (z, nz)]
            answer = g.AND(*pair)
            assert pair == outputs
            price = window_cost(4, 2, 149, 18, 18, 3)+5
            sizes.append(price + 4*3)
        else:
            keys, ends = (([0, 3], [1, 5]) if parity == 0 else ([0, 1], [0, 3]))
            options = list(map(expand, selector(6, keys)[1]))
            first, root = guard(lists, keys, options, 2)
            up = reduce(g.OR, [g.AND(f, table[t]) for f, t in zip(options, ends)])
            outputs.append(g.AND(root, g.OR(first, up)))
            price = window_cost(2, 2, 149, 18, 18, 3)+3+2
            sizes.append(price + 4)
        assert live == root and g.binary-before == price and g.unary == 0

    for word in range(1 << 12):
        rows = [{p for j, p in enumerate(points) if (word >> (4*i+j)) & 1}
                for i in range(3)]
        # A three-element list spans the whole binary plane.
        hulls = [row if len(row) < 3 else set(points) for row in rows]
        good = any(all((x[a], x[b]) in hulls[i] for i, (a, b) in enumerate(edges))
                   for x in product(range(2), repeat=3))
        assert (answer >> word) & 1 == good
        r = sum(len(row).bit_length()-1 for row in hulls if row)
        assert all(((t >> word) & 1) == (r >= i) for i, t in enumerate(table))
        block = bisect_right(starts, r)-1
        for i, output in enumerate(outputs):
            assert (output >> word) & 1 == (all(rows) and (good or i != block % 2))
    print("Triangle: 4096 list inputs. Separate with AND / joint with AND:",
          sum(sizes[:2])+1, sizes[2])


if __name__ == "__main__":
    triangle()
    print("K5 negative chain length:", chain_k5())
    print("Blocks tested on 255 even D from 6 to 514:",
          sum(rank_checks(d) for d in range(6, 515, 2)))
    print("Refined overlap budgets on even D from 14 to 130:",
          sum(refinement(d) for d in range(14, 131, 2)))
