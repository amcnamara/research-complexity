"""Finite replay of the vertex switching code. Signed DNF terms are lists
of (edge, required bit), with no repeated variable in a term."""
from itertools import combinations, product
from random import Random


def vertices(edges):
    return {a for e in edges for a in e}


def names(term):
    return sorted(vertices(e for e, _ in term))


def bad_path(terms, env, s, past):
    term = next((t for t in terms if all(env.get(e, b) == b for e, b in t)), None)
    if term is None:
        return None
    free = [(e, b) for e, b in term if e not in env]
    if not free:
        return None
    now = vertices(e for e, _ in free)
    pos = tuple(names(term).index(i) for i in sorted(now-past))
    for values in product([0, 1], repeat=len(free)):
        path = [(pos, values, free)]
        if len(past | now) >= s:
            return path
        new = {e: z for (e, _), z in zip(free, values)}
        tail = bad_path(terms, env | new, s, past | now)
        if tail:
            return path + tail
    return None


def decode(terms, edges, output, code):
    env = dict(output)
    past, asked = set(), set()
    for pos, values in code:
        term = next(t for t in terms if all(env.get(e) == b for e, b in t))
        past.update(names(term)[i] for i in pos)
        queries = [e for e, _ in term if e not in asked and set(e) <= past]
        assert len(queries) == len(values)
        env.update(zip(queries, values))
        asked.update(queries)
    retained = vertices(e for e in edges if e not in output)
    # An output with only one live vertex needs its set recorded explicitly.
    return past, retained


def check(terms, edges, live, env, s, rng=None):
    assert all(len(names(t)) <= s for t in terms)
    path = bad_path(terms, env, s, set())
    if not path:
        return 0, 0, 0
    code = tuple((pos, values) for pos, values, _ in path)
    sat = dict(item for _, _, block in path for item in block)
    removed = vertices(sat)
    assert s <= len(removed) <= 2*s and len(sat) <= 2*s*s
    smaller = live-removed
    exposed = [e for e in edges if not set(e) <= smaller and e not in env and e not in sat]
    if rng is None:
        fillings = product([0, 1], repeat=len(exposed))
    else:
        fillings = [[rng.randrange(2) for _ in exposed] for _ in range(2)]
    count = 0
    for values in fillings:
        output = env | sat | dict(zip(exposed, values))
        guessed, retained = decode(terms, edges, output, code)
        assert guessed == removed
        assert retained == smaller or len(smaller) == 1
        old = smaller | guessed
        assert live == old and {e: b for e, b in output.items() if not set(e) <= old} == env
        count += 1
    return 1, count, len(path)


def run():
    rng = Random(948059)
    totals = [0, 0, 0]
    def add(result):
        totals[0] += result[0]
        totals[1] += result[1]
        totals[2] = max(totals[2], result[2])

    # Exhaust all initial assignments and completions for two small DNFs.
    edges = list(combinations(range(5), 2))
    for terms in ([[(e, 1)] for e in edges],
                  [[(e, 1), (f, 0)] for e, f in combinations(edges, 2) if e[1] == f[0]]):
        for group in combinations(range(5), 4):
            live = set(group)
            fixed = [e for e in edges if not set(e) <= live]
            for values in product([0, 1], repeat=len(fixed)):
                add(check(terms, edges, live, dict(zip(fixed, values)), 3))
    print("exhaustive bad paths, completions, max blocks", *totals)
    totals = [0, 0, 0]
    for s in (3, 4, 5):
        n = 9
        edges = list(combinations(range(n), 2))
        for _ in range(1500):
            terms = []
            for _ in range(14):
                vs = sorted(rng.sample(range(n), s))
                pool = list(combinations(vs, 2))
                term = rng.sample(pool, rng.randint(1, len(pool)))
                terms.append([(e, rng.randrange(2)) for e in term])
            live = set(rng.sample(range(n), rng.randint(s, n)))
            env = {e: rng.randrange(2) for e in edges if not set(e) <= live}
            add(check(terms, edges, live, env, s, rng))
    print("seeded bad paths, completions, max blocks", *totals)


if __name__ == "__main__":
    run()
