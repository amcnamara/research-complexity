"""Compare two joint proof-table rules with direct support expansion."""
from functools import lru_cache
from random import Random

N = 4
POS = (1 << N)-1
NEG = POS << N
ALL = (1 << (1 << N))-1


def opposite(word):
    return ((word & POS) << N) | ((word & NEG) >> N)


def test(dag, cutoff, distinct):
    labels = [1 << i for i in range(2*N)]
    for _, a, b in dag:
        labels.append(labels[a] | labels[b])
    raw = [sum(1 << x for x in range(1 << N) if x >> i & 1) for i in range(N)]

    @lru_cache(maxsize=None)
    def table(g, request):
        # Output word for each projected support and count.
        if g < 2*N:
            amount = int(g >= N)
            if amount >= cutoff:
                return {}
            return {(labels[g] & request, amount): ALL if amount else raw[g]}
        op, a, b = dag[g-2*N]

        def child(u, v):
            extra = opposite(labels[v])
            if distinct:
                extra |= NEG & labels[v]
            return table(u, labels[u] & (request | (extra if op == "and" else 0)))

        left, right = child(a, b), child(b, a)
        out = {}

        def add(s, c, truth):
            key = (s & request, c)
            if c < cutoff:
                out[key] = out.get(key, 0) | truth

        if op == "or":
            for child_table in [left, right]:
                for (s, c), truth in child_table.items():
                    add(s, c, truth)
        else:
            for (s, c), x in left.items():
                for (t, d), y in right.items():
                    if not s & opposite(t):
                        same = (s & t & NEG).bit_count() if distinct else 0
                        add(s | t, c+d-same, x & y)
        return out

    result = 0
    for bits in table(len(labels)-1, 0).values():
        result |= bits
    return result


def reference(dag):
    # All full supports and unfolded negative occurrence counts, including
    # inconsistent proofs until the end. No use of requests or thresholds.
    forms = [{(1 << i, int(i >= N))} for i in range(2*N)]
    for op, a, b in dag:
        l, r = forms[a], forms[b]
        forms.append(l | r if op == "or" else
                     {(s | t, c+d) for s, c in l for t, d in r})
    result = []
    for s, c in forms[-1]:
        if not (s & (s >> N)):
            result.append((s & POS, c, (s & NEG).bit_count()))
    return result


def main():
    rng = Random(9587)
    different = cases = 0
    for trial in range(501):
        if trial == 0:
            dag = [("and", N, N)]
        else:
            dag = []
            for i in range(15):
                a = rng.randrange(2*N+i)
                b = a if rng.randrange(6) == 0 else rng.randrange(2*N+i)
                dag.append((rng.choice(["and", "or"]), a, b))
        forms = reference(dag)
        for limit in range(1, N+2):
            actual = []
            for distinct in (False, True):
                val = test(dag, limit, distinct)
                want = sum(1 << x for x in range(1 << N)
                           if any((d if distinct else c) < limit and not (s & ~x)
                                  for s, c, d in forms))
                assert val == want
                cases += 1 << N
                actual.append(val)
            assert not (actual[0] & ~actual[1])
            different += (actual[0] ^ actual[1]).bit_count()
    assert different > 0
    print("filtered assignments", cases, "distinct-only acceptances", different)


if __name__ == "__main__":
    main()
