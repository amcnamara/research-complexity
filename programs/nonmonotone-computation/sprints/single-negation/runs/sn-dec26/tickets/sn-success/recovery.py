"""Rebuild a shared sequence of NOTs for successful finite lists."""
from itertools import product
from random import Random
from boundary import count, disjoin, number
from circuits import DAG


def case(rng, n, p, i, common):
    c = DAG(n)
    y = i % 3
    last = c.zero
    # Every row's actual output is a projection, with no exact majority row.
    # Forced earlier outputs can change both the later guards and the answer.
    for j in range(p):
        a, b = common[j] if i >= 2 else (rng.randrange(n), rng.randrange(n))
        g = c.add("|", a, c.add("&", last, b))
        last = c.add("~", g)
        if (i+j) % 2:
            y = c.add("&", y, c.add("|", last, g))
        else:
            y = c.add("|", y, c.add("&", last, g))
    c.out = y
    return c


def recover(rows, p, low, high):
    """low[j], high[j] count the worst left and right tails in rows."""
    m = len(rows)
    d = DAG(rows[0].n)
    maps = [list(range(d.n+2)) for _ in rows]
    indices = [0]*m
    frozen = [[] for _ in rows]
    negatives, active = [], [d.one]
    for j in range(p+1):
        for i, row in enumerate(rows):
            while indices[i] < len(row.gates):
                op, *args = row.gates[indices[i]]
                indices[i] += 1
                if op == "~":
                    frozen[i].append(maps[i][args[0]])
                    break
                maps[i].append(d.add(op, *(maps[i][v] for v in args)))
            if j < p and len(frozen[i]) <= j:
                frozen[i].append(d.zero)
        if j == p:
            break
        g = count(d, [r[j] for r in frozen])[m//2+1]
        neg = d.add("~", g)
        negatives.append(neg)
        active = [d.add("&", flag, bit) for flag in active for bit in (neg, g)]
        for i in range(m):
            maps[i].append(neg)  # a trailing dummy after a finished row is harmless
    votes = []
    for i, row in enumerate(rows):
        z = maps[i][row.out]
        for j in reversed(range(p)):
            z = d.maj(frozen[i][j], negatives[j], z)
        votes.append(z)
    totals = count(d, votes)
    # Strictly exceed the midpoint of [m/3+high, 2m/3-low].
    d.out = disjoin(d, [d.add("&", flag, totals[(m+high[j]-low[j])//2+1])
                        for j, flag in enumerate(active)])
    assert d.neg() == p
    return d, votes


def check():
    rng = Random(2174)
    cases = words = sweeps = changed = 0
    for p, n, rep in product(range(1, 6), range(3, 7), range(6)):
        common = [(rng.randrange(n), rng.randrange(n)) for _ in range(p)]
        rows = [case(rng, n, rng.randrange(p+1) if i == 0 else p, i, common)
                for i in range(15)]
        low, high = [0]*(1 << p), [0]*(1 << p)
        data = {}
        for x in product(range(2), repeat=n):
            f = int(sum(x[:3]) >= 2)
            outcomes = [c.run(x) for c in rows]
            assert sum(y == f for y, _ in outcomes) >= 10
            r = [number(u+(0,)*(p-len(u))) for _, u in outcomes]
            k = sorted(r)[len(rows)//2]
            low[k] = max(low[k], sum(v < k for v in r))
            high[k] = max(high[k], sum(v > k for v in r))
            expected = [int(2*v+y >= 2*k+1) for v, (y, _) in zip(r, outcomes)]
            changed += sum(z != y for z, (y, _) in zip(expected, outcomes))
            data[x] = f, k, expected
        assert max(a+b for a, b in zip(low, high)) < 5
        d, votes = recover(rows, p, low, high)
        # Packed evaluation of all raw inputs on the same gate list.
        all_one = (1 << len(data))-1
        v = [sum(x[i] << j for j, x in enumerate(data)) for i in range(n)]
        v.extend((0, all_one))
        guards = []
        for op, a, *b in d.gates:
            if op == "~":
                guards.append(v[a])
                v.append(all_one ^ v[a])
            elif op == "&":
                v.append(v[a] & v[b[0]])
            else:
                v.append(v[a] | v[b[0]])
        for j, (f, k, expected) in enumerate(data.values()):
            assert (v[d.out] >> j) & 1 == f
            assert number((g >> j) & 1 for g in guards) == k
            assert [(v[g] >> j) & 1 for g in votes] == expected
            words += 1
            sweeps += len(votes)
        cases += 1
    assert changed
    print("lists, inputs, reconstructed odd votes, differing from raw votes:",
          cases, words, sweeps, changed)


if __name__ == "__main__":
    check()
