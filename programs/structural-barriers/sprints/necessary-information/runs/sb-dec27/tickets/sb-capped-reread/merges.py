"""Counterexamples on the full input and exhaustive small tests of prefix costs."""

from collections import Counter
from itertools import product
from math import comb


def cap(n):
    return next(k for k in range(1, n+1) if n**k >= 2**n)


def schedules(n):
    # The first probe reads the high bit of i. Repeat it at the merge.
    # No earlier state is retained at the merge.
    if n == 3:
        return ("AT", "AA"), ("A"*8 + "T"*7, "A"*6 + "T" + "A" + "T"*7)
    assert n == 5
    return ("ATATAA", "ATTTTA"), ("A"*21 + "T"*30, "A"*22 + "T" + "A" + "T"*27)


def execute(n, x, i, V):
    """Execute the merge followed by an exact lookup on a real input."""
    left, right = schedules(n)
    h = 1 << n

    def discarded(b):
        start = 0 if b else h//2
        return list(range(start, start+left[b].count("T")))

    # Prefix control uses (layer, first reply). Every prefix A reads i[0].
    first = i >> (n-1)
    early = iter(discarded(first))
    trace = []
    for kind in left[first]:
        if kind == "A":
            trace.append(("i", 0))
            _ = i >> (n-1)
        else:
            j = next(early)
            trace.append(("V", j))
            _ = (V >> j) & 1

    # From the single merged label, read i[0] again, then the other
    # address wires. The layer and new reply determine all later roles.
    b = i >> (n-1)
    unused = iter(j for j in range(h) if j not in discarded(b))
    word = right[b]
    assert word.startswith("A"*(2*n))
    a = c = result = 0
    for t, kind in enumerate(word):
        if kind == "T":
            j = next(unused)
            trace.append(("V", j))
            v = (V >> j) & 1
            if j == c:
                result = int(a == c) & v
        elif t < n:
            trace.append(("i", t))
            c = b if t == 0 else 2*c + ((i >> (n-1-t)) & 1)
        elif t < 2*n:
            trace.append(("x", t-n))
            a = 2*a + ((x >> (2*n-1-t)) & 1)
        else:
            trace.append(("i", 0))
            _ = i >> (n-1)
    assert len(trace) == n*n+h
    assert sorted(j for q, j in trace if q == "V") == list(range(h))
    assert {j for q, j in trace if q == "i"} == {j for q, j in trace if q == "x"} == set(range(n))
    roles = "".join("T" if q == "V" else "A" for q, _ in trace)
    assert roles.count("A") == n*n and roles.count("AT") == cap(n)
    assert result == int(x == i) & (V >> i)


def examples():
    for n in (3, 5):
        h = 1 << n
        # All tables at n=3. At n=5 the scan selects a single cell,
        # so use zero, all ones, and all singletons.
        tables = range(1 << h) if n == 3 else [0, (1 << h)-1] + [1 << j for j in range(h)]
        for x, i, V in product(range(h), range(h), tables):
            execute(n, x, i, V)
        P, Q = schedules(n)
        tests = {}
        for j, k in product(range(2), repeat=2):
            roles = P[j] + Q[k]
            assert len(roles) == n*n+h
            tests[j, k] = roles.count("A"), roles.count("AT")
        assert tests[0, 0] == tests[1, 1] == (n*n, cap(n))
        assert tests[0, 1] == ((8, 3) if n == 3 else (27, 4))
        assert tests[1, 0] == ((10, 1) if n == 3 else (23, 2))
        print("n, inputs, (prefix, suffix) to (probes, runs)", n, h*h*len(tables), tests)


def diamonds():
    # Five two-layer diamonds, two fixed address bits. Each constant
    # diamond specifies both roles. A switch queries one bit, chooses
    # the second role by its reply, then merges irrespective of reply.
    # Distinguish nodes by layer and role, which suffices in this family.
    options = [(word,)*4 for word in ("AA", "AT", "TA", "TT")]
    for j, flip in product(range(2), repeat=2):
        options.append(tuple("A" + "AT"[((x >> j) & 1) ^ flip] for x in range(4)))
    counts = Counter()
    for parts in product(options, repeat=5):
        actual = {"".join(path) for path in zip(*parts)}
        paths = ["".join(path) for path in product(*(set(p) for p in parts))]
        D = max(1, max(w.count("A") for w in actual))
        K = max(("A"+w).count("AT") for w in actual)
        H = D*(K+1)
        counts["graphs"] += 1
        counts["excess probes"] += any(w.count("A") > D for w in paths)
        counts["excess runs"] += any(("A"+w).count("AT") > K for w in paths)
        counts["both"] += any(w.count("A") > D and ("A"+w).count("AT") > K for w in paths)
        if all(w.count("A") == D for w in actual):
            counts["fixed probes"] += 1
            counts["fixed probes mixed excess"] += any(
                w.count("A") > D or ("A"+w).count("AT") > K for w in paths)

        distances = {}
        for w in paths:
            cost = 0
            for t, role in enumerate(w):
                node = (t, role)
                distances[node] = min(cost, distances.get(node, cost))
                cost += (role == "A") + D*(w[t:t+2] == "AT")

        live = {t for (t, role), cost in distances.items() if role == "A" and cost < H}
        seen = {t for w in actual for t, role in enumerate(w) if role == "A"}
        assert seen <= live
        # Every tight prefix spends exactly the corresponding distance.
        reached = set()
        for w in paths:
            cost = 0
            for t, role in enumerate(w):
                if cost >= H or cost != distances[t, role]:
                    break
                if role == "A":
                    reached.add(t)
                prefix = w[:t+1]
                assert prefix.count("A") <= H
                assert ("T"+prefix).count("TA") <= K+1
                cost += (role == "A") + D*(w[t:t+2] == "AT")
        assert reached == live
        starts = []
        for t in sorted(live):
            if not starts or t >= starts[-1]+H:
                starts.append(t)
        assert len(starts) <= comb(2+K, K)
        assert len(live) <= H*(comb(2+K+1, K+1)-1)
    print("two-coordinate role graphs", dict(counts))
    assert counts == {"graphs": 8**5, "excess probes": 13140, "excess runs": 9508,
                      "both": 0, "fixed probes": 4303, "fixed probes mixed excess": 3280}


if __name__ == "__main__":
    examples()
    diamonds()
