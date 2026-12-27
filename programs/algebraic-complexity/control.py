"""Check the context construction on small shared arithmetic DAGs over F2."""
from functools import cache
from random import Random


def verify(dag):
    scopes = []
    for v, (op, a, b) in enumerate(dag):
        scopes.append((1 << a) if op == 'x' else scopes[a] | scopes[b])
    table = list(range(16))
    gates = bound = 0
    contexts = set()

    @cache
    def compile_node(v, fixed, values):
        nonlocal gates, bound
        op, a, b = dag[v]
        overlap = scopes[a] & scopes[b] if op == '*' else 0
        if (v, fixed) not in contexts:
            contexts.add((v, fixed))
            bound += 4 << (fixed | overlap).bit_count()
        assert not (values & ~fixed or fixed & ~scopes[v])
        if op == 'x':
            return (0 if fixed else scopes[v], tuple(
                ((values if fixed else x) >> a) & 1 for x in table))

        def split(mask, bits):
            nonlocal gates
            fresh = overlap & ~mask
            if fresh:
                i = fresh & -fresh
                u, left = split(mask | i, bits)
                w, right = split(mask | i, bits | i)
                assert not (i & (u | w))
                gates += 3
                return (u | w | i, tuple(q if x & i else p
                        for x, p, q in zip(table, left, right)))
            u, left = compile_node(a, mask & scopes[a], bits & scopes[a])
            w, right = compile_node(b, mask & scopes[b], bits & scopes[b])
            assert op == '+' or not (u & w)
            gates += 1
            return (u | w, tuple(p ^ q if op == '+' else p & q
                                 for p, q in zip(left, right)))
        return split(fixed, values)

    _, output = compile_node(len(dag)-1, 0, 0)
    for x in table:
        raw = []
        for op, a, b in dag:
            raw.append((x >> a) & 1 if op == 'x' else
                       raw[a] ^ raw[b] if op == '+' else raw[a] & raw[b])
        assert output[x] == raw[-1]
    assert gates <= bound
    return len(contexts) > len({v for v, _ in contexts})


if __name__ == "__main__":
    rng = Random(1729)
    shared = 0
    for _ in range(512):
        dag = [('x', j, j) for j in range(4)]
        for j in range(4, 19):
            dag.append((rng.choice('+*'), rng.randrange(j), rng.randrange(j)))
        shared += verify(dag)
    assert shared
    print(512 * 16, "Boolean evaluations,", shared, "DAGs with multiple contexts")
