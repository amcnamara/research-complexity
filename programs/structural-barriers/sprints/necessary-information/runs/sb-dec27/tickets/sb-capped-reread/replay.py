"""Gate replay and report tests. Invoke from the checkout root with python3 -B."""

from itertools import product
from math import comb
from pathlib import Path
from random import Random
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory

from merges import cap, schedules


def load_scan(rev, ticket):
    path = f"programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/{ticket}/scan.py"
    with TemporaryDirectory() as temp:
        source = Path(temp) / "scan.py"
        source.write_bytes(check_output(["git", "show", rev+":"+path]))
        return run_path(str(source))["Scan"]


Parent = load_scan("eda226422d428139976991bdf2aaa2f9cef40f40", "sb-path-intervals")
Uncapped = load_scan("c3d5a28b33a7af5513a99d3e753a6229c2467d1d", "sb-reread")


class Padded(Parent):
    def __init__(self, n):
        super().__init__(n)
        self.extra = n*n-2*n
        self.length += self.extra

    def gate(self, t, state):
        if t < self.extra:
            return "i", 0, state, state
        return super().gate(t-self.extra, state)


class Merged:
    """A gate version of both exact examples, including the forced merge."""

    initial = (0, 0, 0)

    def __init__(self, n):
        self.n, self.h, self.k = n, 1 << n, cap(n)
        self.length = n*n + self.h
        self.pre, self.post = schedules(n)
        self.cut = len(self.pre[0])
        self.early, self.late = [], []
        for b, word in enumerate(self.pre):
            j = 0 if b else self.h//2
            taken = list(range(j, j+word.count("T")))
            self.early.append(taken)
            self.late.append([v for v in range(self.h) if v not in taken])

    def gate(self, t, state):
        n = self.n
        c, x, ans = state
        if t == 0 or t == self.cut:
            assert state == self.initial
            return "i", 0, (0, 0, 0), (1, 0, 0)
        if t < self.cut:
            child = self.initial if t+1 == self.cut else state
            if self.pre[c][t] == "A":
                return "i", 0, child, child
            return "V", self.early[c][self.pre[c][:t].count("T")], child, child
        u = t-self.cut
        if u < n:
            return "i", u, (2*c, x, ans), (2*c+1, x, ans)
        if u < 2*n:
            return "x", u-n, (c, 2*x, ans), (c, 2*x+1, ans)
        b = c >> (n-1)
        if self.post[b][u] == "A":
            return "i", 0, state, state
        j = self.late[b][self.post[b][:u].count("T")]
        if j == x == c:
            return "V", j, (c, x, 0), (c, x, 1)
        return "V", j, state, state

    @staticmethod
    def output(s):
        return s[2]


def run(p, x, i, table):
    s = p.initial
    probe = cells = intervals = 0
    seen = set()
    used = set()
    last = False
    for t in range(p.length):
        kind, j, lo, hi = p.gate(t, s)
        if kind == "V":
            assert j < p.h
            if isinstance(p, Merged):
                assert j not in used
                used.add(j)
            else:
                assert j == cells
            cells += 1
            intervals += not last
            value = (table >> j) & 1
        else:
            assert kind in ("x", "i") and 0 <= j < p.n
            seen.add((kind, j))
            probe += 1
            value = ((x if kind == "x" else i) >> (p.n-1-j)) & 1
        s = (lo, hi)[value]
        last = kind == "V"
    assert (probe, len(seen), cells) == (p.n**2, 2*p.n, p.h)
    assert intervals <= p.k
    assert p.output(s) == int(i == x) & (table >> i)


def all_replies(p):
    # Check counter invariants on both replies at every reachable gate
    # of the padded scan. Counters do not enter the state or select a gate.
    live = {(p.initial, False): (0, 0, 0)}
    peak = edges = 0
    for t in range(p.length):
        peak = max(peak, len({s for s, _ in live}))
        new = {}
        for (s, last), (a, cells, runs) in live.items():
            assert a+cells == t and runs <= p.k
            kind, j, lo, hi = p.gate(t, s)
            if kind == "V":
                assert j == cells < p.h
                cells += 1
                runs += not last
            else:
                q = a-p.extra
                assert (kind, j) == (("i", 0) if q < 0 else ("ix"[q % 2], q//2))
                a += 1
            for child in (lo, hi):
                key = child, kind == "V"
                old, position, count = new.get(key, (a, cells, 0))
                assert (old, position) == (a, cells)
                new[key] = a, cells, max(count, runs)
                edges += 1
        live = new
    for (s, last), (a, cells, runs) in live.items():
        assert (a, cells, runs, last) == (p.n**2, p.h, p.k, True)
        assert p.output(s) in (0, 1)
    assert len(live) <= peak <= p.width <= 16*p.n*p.k
    return peak, edges


def encode(p, table):
    # Build the full fixed-table graph. Explore all address replies,
    # even when they contradict a previous reply.
    D, H = p.n**2, p.n**2*(p.k+1)
    graph, distance = [], [{p.initial: 0}]
    for t in range(p.length):
        layer, new = {}, {}
        for s, d in distance[t].items():
            kind, j, lo, hi = p.gate(t, s)
            if kind == "V":
                lo = hi = (lo, hi)[(table >> j) & 1]
                j = -1
            layer[s] = j, lo, hi
            for y in (lo, hi):
                end = t+1 == p.length or p.gate(t+1, y)[0] == "V"
                value = d + (1 + D*end if j >= 0 else 0)
                new[y] = min(new.get(y, value), value)
        distance.append(new)
        graph.append(layer)
    names = {}
    for t, layer in enumerate(graph):
        for s, (j, _, _) in layer.items():
            if j >= 0 and distance[t][s] < H:
                names[t, s] = 2+len(names)
    w = max(map(len, distance))
    assert len(names) <= H*(comb(w+p.k+1, p.k+1)-1)
    starts = []
    for t, _ in names:
        if not starts or t-starts[-1] >= H:
            starts.append(t)
    assert len(starts) <= comb(w+p.k, p.k)

    def dest(t, s):
        while t < p.length:
            j, lo, hi = graph[t][s]
            if j >= 0:
                return names.get((t, s))  # No default may be used in a real prediction.
            assert lo == hi
            s = lo
            t += 1
        return p.output(s)

    # The report contains neither the distances nor the table.
    entries = {}
    for (t, s), name in names.items():
        j, lo, hi = graph[t][s]
        entries[name] = j, dest(t+1, lo), dest(t+1, hi)
    report = dest(0, p.initial), entries

    # Separately detect real predictions that pass through a deleted
    # edge before reaching another address test.
    crossed = 0
    for i in range(p.h):
        s, deleted = p.initial, False
        for t, layer in enumerate(graph):
            j, lo, hi = layer[s]
            if j >= 0:
                assert (t, s) in names
            y = (lo, hi)[(i >> (p.n-1-j)) & 1] if j >= 0 else lo
            if t+1 < p.length:
                probe = graph[t+1][y][0] >= 0
                d = distance[t][s] + (1+D*(not probe) if j >= 0 else 0)
                if d != distance[t+1][y] and probe:
                    deleted = True
            s = y
        crossed += deleted
    return report, crossed


def decode(n, i, report):
    step, rows = report
    d = 0
    while step not in (0, 1):
        assert step in rows and d < n*n
        j, lo, hi = rows[step]
        step = (lo, hi)[(i >> (n-1-j)) & 1]
        d += 1
    assert d == n*n
    return step


def count_runs(p, i, answer):
    # Equal addresses i and the all-one table. Count maximal runs of
    # table reads, regardless of how many child blocks they traverse.
    intervals = cells = probes = 0
    last = False
    s = p.initial
    for t in range(p.length):
        kind, j, lo, hi = p.gate(t, s)
        if kind == "V":
            assert j == cells
            intervals += not last
            cells += 1
            s = hi
        else:
            probes += 1
            s = (lo, hi)[(i >> (p.n-1-j)) & 1]
        last = kind == "V"
    assert probes == p.n**2 and cells == 1 << p.n and answer(s) == 1
    return intervals


def compare():
    for n in [*range(3, 11), 16]:
        old, new = Uncapped(n), Padded(n)
        indices = range(1 << n) if n <= 10 else [(1 << n)-1]
        excess = high = 0
        for i in indices:
            before = count_runs(old, i, old.answer)
            after = count_runs(new, i, new.output)
            assert after <= new.k
            high = max(high, before)
            excess += before > new.k
        # At the last index every trial of the uncapped scan fails,
        # and its final table scan is adjacent to the last failed skip.
        assert high == before == sum(g.radix-1 for g in old.levels)
        assert after == new.k
        print("n, indices, over cap, runs at last index before/after", n, len(indices),
              excess, before, after)


def main():
    compare()
    rng = Random(71203)
    edges = long = 0
    for n in range(2, 17):
        p = Padded(n)
        peak, count = all_replies(p)
        edges += count
        print("n, cap, peak, reply edges", n, p.k, peak, count)
        if n >= 4:
            for i in (0, 1, p.h//2, p.h-1, rng.randrange(p.h)):
                for x in (i, i ^ 1, i ^ (p.h//2)):
                    run(p, x, i, rng.getrandbits(p.h))
                    long += 1
    print("reply edges, larger executions", edges, long)
    for cls, n in ((Padded, 2), (Padded, 3), (Merged, 3), (Merged, 5)):
        p = cls(n)
        tables = range(1 << p.h) if n < 5 else [0, (1 << p.h)-1] + [1 << j for j in range(p.h)]
        for x, i, v in product(range(p.h), range(p.h), tables):
            run(p, x, i, v)
        total = crossed = 0
        for v in tables:
            report, missed = encode(p, v)
            crossed += missed
            for i in range(p.h):
                assert decode(n, i, report) == (v >> i) & 1
                total += 1
        if cls is Merged:
            assert crossed == total//2
        print(cls.__name__, n, "executions, predictions, deleted ingress",
              p.h*p.h*len(tables), total, crossed)
    for n in range(2, 4097):
        p = Padded(n)
        assert n**(p.k-1) < 2**n <= n**p.k
        if n >= 1024:
            assert 126*n**5*(p.k+1) <= 2**(p.k+1)
    print("exact cap through 4096, polynomial bound from 1024 through 4096")


if __name__ == "__main__":
    main()
