"""Read rings on actual shuffled graphs. The payload here is just sheet and sign."""
from functools import cache

from pole import PORT, GOOD, designate
from square import core, expand, word, euler


class Failure(Exception):
    pass


def need(p):
    if not p:
        raise Failure


def reader(g, d=3):
    L = 4*d
    codes = {word(j, L): (j//3, j % 3-1) for j in range(6)}

    @cache
    def cross(row, p):
        u = row[PORT[p]]
        v, = g[u]-set(row)
        readings = [(designate(g, t, v, u), k) for k, t in enumerate(PORT)]
        result = [x for x in readings if x[0] is not None]
        need(len(result) == 1)
        return result[0]

    rings = {}

    def ring(start):
        if start in rings:
            return rings[start]
        positions, arriving = [], []
        u = start
        for _ in range(L):
            positions.append(u)
            u, t = cross(u, 0)
            need(t in (1, 2))
            arriving.append(t)
        need(u == start and len(set().union(*positions)) == 23*L)
        arriving = arriving[-1:] + arriving[:-1]
        bits = "".join(str(t-1) for t in arriving)
        alignments = [i for i in range(L) if (bits+bits)[i:i+L] in codes]
        need(len(alignments) == 1)
        i = alignments[0]
        label = codes[(bits+bits)[i:i+L]]
        cycle = tuple(positions[i:]+positions[:i])
        for j, pos in enumerate(cycle):
            rings[pos] = cycle, j, 3-arriving[(i+j) % L], label
        return rings[start]

    @cache
    def intervals(cycle):
        sheet, sign = ring(cycle[0])[3]
        mates, steps = set(), []
        for k in range(4):
            bundle = set()
            for i in range(d):
                u = cycle[k*d+i]
                v, t = cross(u, ring(u)[2])
                other, j, spare, label = ring(v)
                need(other != cycle and t == spare)
                if label[0] == sheet:
                    need(j == ((k+2) % 4)*d+d-1-i)
                else:
                    need(j == k*d+i)
                    mates.add(other)
                bundle.add(other)
            need(len(bundle) == 1)
            y, = bundle
            steps.append(None if y in mates else y)
        need(len(mates) <= 1)
        return tuple(steps), next(iter(mates), None)

    def geometry(cycle):
        steps, mate = intervals(cycle)
        if mate is not None:
            across, rev = intervals(mate)
            need(rev == cycle)
            for y, z in zip(steps, across):
                need((y is None) == (z is None))
                if y is not None and intervals(y)[1] is not None:
                    need(intervals(y)[1] == z)
        actual = {x for x in steps if x is not None}
        need(len(actual) == sum(x is not None for x in steps))
        need(all(not actual.intersection(intervals(x)[0]) for x in actual))
        for i in (0, 2):
            for j in (1, 3):
                a, b = steps[i], steps[j]
                if a is not None:
                    need((intervals(a)[0][j] is None) == (b is None))
                if b is not None:
                    need((intervals(b)[0][i] is None) == (a is None))
                if a is not None and b is not None:
                    need(intervals(a)[0][j] == intervals(b)[0][i])
        for axis, factor in enumerate((1, -1)):
            s = factor*ring(cycle[0])[3][1]
            if steps[axis+2] is None:
                need(s <= 0)
            if steps[axis] is None:
                need(s >= 0)
            else:
                need((s, factor*ring(steps[axis][0])[3][1]) in
                     ((-1, -1), (-1, 0), (0, 1), (1, 1)))

    def run(point):
        for seed in GOOD:
            u = designate(g, seed, point)
            if u is None:
                continue
            try:
                cycle, j, _, _ = ring(u)
                need(seed in GOOD[:12-j % 2])
                geometry(cycle)
                return True
            except Failure:
                continue
        return False
    return run


def main():
    for s, count, twist in [(1, 2, False), (2, 2, False), (2, 4, True)]:
        _, ends, turns = core(s, sheets=count, twist=twist)
        g, rot, ids = expand(ends, turns)
        vote = reader(g)
        # A seeded position in the bottom left corner. The reader has no ids.
        assert vote(ids[0][0]) == (not twist)
        print("corner read", s, count, twist, not twist, flush=True)
        if s == 1:
            observed = {x for x in range(len(g)) if vote(x)}
            planned = {row[u] for i, row in enumerate(ids) for u in GOOD[:12-i % 2]}
            assert observed == planned and len(observed) == 276
            print("all starts, accepted", len(g), len(observed), flush=True)
            # Swap the spare and incoming port roles of every 1-bit. The
            # underlying cubic core stays fixed, while the words turn all zero.
            for u, row in enumerate(ends):
                if row[2] == (u//12)*12+(u-1) % 12:
                    row[1], row[2] = row[2], row[1]
            bad, rot, ids = expand(ends, turns)
            assert euler(bad, rot) == 278
            assert not reader(bad)(ids[0][0])
            print("zero word rejected", flush=True)


if __name__ == "__main__":
    main()
