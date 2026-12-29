"""Validate the short tape on clock cubes with zero, one or two changed rows."""
from itertools import product
from functools import reduce
from operator import and_, or_
from checks import bits, census, clock, number, Passive, patches, reverse, swap_convention, tiles
from compressed import Scheme, Compressed, parity
from check_print import template, verify
from grid import Grid


class Probe(Grid):
    def __init__(self, n):
        self.gates, self.negations, self.start = [], {}, n+2

    def batch(self, inputs, outputs):
        mask = (1 << len(inputs))-1
        cells = [0, mask]
        for col in zip(*inputs):
            cells.append(sum(b << i for i, b in enumerate(col)))
        assert len(cells) == self.start
        for op, src in self.gates:
            if op == "not":
                y = mask ^ cells[src[0]]
            else:
                y = reduce(and_ if op == "and" else or_, map(cells.__getitem__, src))
            cells.append(y)
        return [[cells[g] >> i & 1 for g in outputs] for i in range(len(inputs))]


def test_blocks():
    total = 0
    for radix in (2, 3, 4):
        for k in range(1, 11):
            net = Probe(k)
            switches = list(product((0, 1), repeat=2))
            outputs = [parity(net, list(range(2, 2+k)), radix, odd, mode)
                       for odd, mode in switches]
            inputs = list(product((0, 1), repeat=k))
            labels = net.batch(inputs, outputs)
            for x, v in zip(inputs, labels):
                assert v == [int(sum(x) % 2 == b) for b, _ in switches]
            total += len(inputs)*len(outputs)
    print("block parity comparisons", total)


def large_blocks():
    for radix, k in ((2, 513), (3, 243), (4, 257), (8, 512)):
        net = Probe(k)
        f = parity(net, list(range(2, 2+k)), radix)
        levels = [0]*net.start
        ports = 0
        for op, args in net.gates:
            levels.append(1+max(levels[i] for i in args))
            ports += len(args)
        h = 1
        while radix**h < k:
            h += 1
        assert levels[f] <= h+2
        assert ports <= 4*k*radix*4**radix
        cases = [[int(i == j) for i in range(k)] for j in range(k)]
        cases.extend([[int(i % j == 0) for i in range(k)] for j in range(1, 34)])
        assert net.batch(cases, [f]) == [[sum(x) % 2] for x in cases]
        print("radix", radix, "digits", k, "ports", ports, "depth", levels[f],
              "vectors", len(cases))


def state(m, x, tape, count, tag):
    q = len(tape)
    return number(bits(x, m)[::-1] + tape[:count] + [0]*(q-count)
                  + [1]*count + [0]*(q-count) + list(tag))


def reference(plan, addresses, cut, mask, exhaustive):
    m, k, q = plan.m, plan.k, plan.q
    pairs = list(zip(addresses[::2], addresses[1::2]))
    raw, pins, H = clock.encode(m, k, pairs, cut)
    data = swap_convention(raw, m)
    assert data[plan.cut] == cut and data[plan.mask]
    data[plan.mask] = mask
    f, _ = clock.decode(m, clock.encode(m, k, pairs, False)[0])
    path = [0]
    for _ in range(H+3):
        path.append(reverse(clock.apply(f, reverse(path[-1], m)), m))
    if not mask:
        assert cut
        path[-2] &= (1 << (m-1))-1
    edges = set(zip(path, path[1:]))
    if cut:
        edges.remove((path[-3], path[-2]))
    if exhaustive:
        assert edges == census(m, data)
    expected = {path[-1]: 1}
    if cut:
        expected.update({path[-2]: -1, path[-3]: 1})
    assert len(expected) == 1+2*cut
    assert patches(m, edges) == expected
    odd = sum(data[i] for i in pins) % 2
    assert sum(w*(v >> (m-1)) for v, w in expected.items()) == odd*(2-mask)

    # Independently reconstruct the trace from the name chunks and FIFO pairs.
    tape, leaves = [], []
    for a, b in pairs:
        joined = bits(a, k)+bits(b, k)
        for i in range(0, len(joined), plan.block):
            tape.append(sum(joined[:i+plan.block]) % 2)
        leaves.append(tape[-1])
    while len(leaves) > 1:
        leaves = [sum(leaves[i:i+2]) % 2 for i in range(0, len(leaves), 2)]
        tape.extend(leaves)
    assert len(tape) == q and tape[-1] == odd
    grow = [state(m, 0, tape, i, (0, 0)) for i in range(q+1)]
    first, extra, last = path[-3:]
    grow.append(state(m, first if cut else last, tape, q, (0, 1)))
    links = list(zip(grow, grow[1:]))
    if cut:
        links.append((state(m, extra, tape, q, (1, 0)), state(m, last, tape, q, (1, 1))))
    expanded = patches(plan.width, links)
    assert len(expanded) == len(expected)
    assert {v >> (plan.width-m): sign for v, sign in expanded.items()} == expected
    return data, links


def exercise(plan, cases, exhaustive):
    m, w = plan.m, plan.width
    net = Probe(w+plan.n)
    pos = list(range(2, net.start))
    moves = plan.moves(net, pos[:w], pos[w:])
    both = [v for flag, word in moves for v in [flag]+word]
    mesh = Compressed(plan)
    cost = mesh.costs()
    assert cost["depth"] <= 64+plan.exponent
    header, body = template(mesh)
    assert len(header)+plan.n+len(body) == cost["bits"]
    vertices = sites = graphs = 0
    for a in cases:
        for cut, mask in ((0, 1), (1, 1), (1, 0)):
            data, links = reference(plan, a, cut, mask, exhaustive)
            f, g = Passive(links), Passive([(v, u) for u, v in links])
            if not graphs:
                verify(mesh, data, header+''.join(map(str, data))+body)
            graphs += 1
            live = set(f.a) | set(g.a)
            assert len(live) == plan.q+2+2*cut
            positions = range(w) if exhaustive else [0, 1, w-1, w-2, w-m, w-m-1, plan.q+2]
            sample = sorted(live | {v ^ (1 << i) for v in live for i in positions})
            got = net.batch([bits(x, w)[::-1]+data for x in sample], both)
            for x, ans in zip(sample, got):
                assert ans[0] == (x in f.a) and number(ans[1:1+w]) == f[x]
                assert ans[w+1] == (x in g.a) and number(ans[w+2:]) == g[x]
            vertices += len(sample)
            # Full endpoint tiles, selected turns and external boundary vertices.
            side = 64 << w
            origin = 24 << w
            pts = {(0, 0): 1, (origin+7, 0): 1, (origin+8, 0): 2,
                   (side, 0): 2, (0, side): 0, (0, 1): 0}
            for x in (set(f.a) ^ set(g.a)) | {0}:
                tx, ty = origin+16*x, 1+16*x
                for (i, j), c in tiles.tile(tiles.ports(f, g, x, x)).items():
                    pts[tx+i, ty+j] = c
            for j, i in links:
                tile = tiles.tile(tiles.ports(f, g, i, j))
                for u, v in product((0, 7, 8, 15), repeat=2):
                    pts[origin+16*i+u, 1+16*j+v] = tile[u, v]
            assert mesh.batch(list(pts), data) == list(pts.values())
            sites += len(pts)
    print("m", m, "q", plan.q, "ell", w, "graphs", graphs, "moves", vertices,
          "mesh points", sites, "depth", cost["depth"], "ports+outputs", cost["wires"]+2,
          "printed bits", cost["bits"])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    test_blocks()
    large_blocks()
    for m, k, t, h in ((12, 1, 1, 1), (15, 1, 2, 2), (16, 2, 1, 2)):
        exercise(Scheme(m, k, t, h), product(range(1 << k), repeat=2*t), True)
    m = 64
    k, t = clock.sizes(m)
    for h in (2, None):
        exercise(Scheme(m, k, t, h), [[0]*(2*t), [(3*i+1) % (1 << k) for i in range(2*t)]], False)
