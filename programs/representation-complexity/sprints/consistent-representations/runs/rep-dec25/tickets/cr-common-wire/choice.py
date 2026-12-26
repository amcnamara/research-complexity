"""Minimize the number of failed grids under a fixed width cap. Run with -B."""

from random import Random

from compiler import GridFailure, Positive, Table, grid, supports
from joins import keep_on_support, make_permutations, producer


def profile(source, root, keep):
    P, C = supports(source, root)
    tables = {v: Table(P[v], C[v], keep, True) for v in P}
    counts = {}
    for v, (op, l, r) in source.gates.items():
        missing = 0
        if op == '&':
            for d in tables[v].c:
                try:
                    grid(tables[l], tables[r], d, keep)
                except GridFailure:
                    missing += 1
        counts[v] = (len(tables[v].r), len(tables[v].c), missing)
    return counts


def decide(source, counts, w):
    columns = set()
    total = 0
    for v, (_, x, y) in source.gates.items():
        r, c, missing = counts[v]
        if r > w or x in columns or y in columns:
            if c > w:
                return None
            columns.add(v)
            if x in columns and y in columns:
                total += missing
    return total, columns


def exhaustive(source, counts, w):
    feasible = []
    for mask in range(1 << len(counts)):
        columns = {v for i, v in enumerate(counts) if mask & (1 << i)}
        if any(counts[v][int(v in columns)] > w for v in counts):
            continue
        if any(v not in columns and (x in columns or y in columns)
               for v, (_, x, y) in source.gates.items()):
            continue
        cost = sum(counts[v][2] for v, (_, x, y) in source.gates.items()
                   if x in columns and y in columns)
        feasible.append((cost, columns))
    if not feasible:
        return None
    return min(x for x, _ in feasible), set.intersection(*(c for _, c in feasible))


def main():
    rng = Random(2026)
    tested = failed = forced = 0
    for _ in range(100):
        s = Positive(5)
        pool = list(range(2, 7))
        for _ in range(8):
            pool.append(s.add(rng.choice('&|'), rng.choice(pool), rng.choice(pool)))
        K = rng.getrandbits(32)
        counts = profile(s, pool[-1], lambda p: (K >> p) & 1)
        for w in (1, 2, 3):
            choice = decide(s, counts, w)
            assert choice == exhaustive(s, counts, w)
            tested += 1
            failed += choice is None

    # One side forced to columns. Six probes, eight incomparable rows.
    s = Positive(12)
    L = s.fold('&', (s.add('|', 2+i, 5+i) for i in range(3)))
    R = s.fold('|', range(8, 14))
    root = s.add('&', L, R)
    counts = profile(s, root, lambda p: (p >> 6) & p)
    for w in range(1, 10):
        choice = decide(s, counts, w)
        assert choice == exhaustive(s, counts, w)
        assert (choice is None) == (w < 6)
        if choice is not None:
            assert choice[0] == 0 and (L in choice[1]) == (w < 8)
            forced += bool(choice[1])
    print('random caps', tested, 'infeasible', failed, 'index caps 9, forced', forced)
    for w, t in [(4, 1), (6, 3), (8, 4)]:
        s, L, R, join, root, _ = producer(w, t)
        pi = make_permutations(w, t, False)
        counts = profile(s, root, lambda p: keep_on_support(p, w, pi))
        cost, columns = decide(s, counts, w)
        assert {L, R, join} <= columns and cost == t
        assert decide(s, counts, w-1) is None
        print('cap', w, 'minimum missed columns', cost)


if __name__ == '__main__':
    main()
