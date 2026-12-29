"""Finite controls on synthetic sets, graphs and conditional records only."""

from itertools import combinations, permutations, product


def words(n):
    return product((0, 1), repeat=n)


def anchors():
    tested = failures = 0
    for s in range(2, 8):
        names = range(s)
        for table in words(s):
            zero, one = ([x for x in names if table[x] == b] for b in (0, 1))
            for a, b in product(zero, one):
                rest = [x for x in names if x not in (a, b)]
                advice = rest[:-1]
                assert len(advice) == max(0, s - 3)
                known = {a: 0, b: 1, **{x: table[x] for x in advice}}
                for u, v in permutations(names, 2):
                    if table[u] == table[v]:
                        continue
                    got = known[u] if u in known else 1 - known[v]
                    assert got == table[u]
                    if len({a, b, u, v}) == 4:
                        failures += 1
                        other = [1 - d if i in (u, v) else d for i, d in enumerate(table)]
                        assert other[a] == 0 and other[b] == 1
                        assert other[u] != table[u] and other[v] == table[u]
                    else:
                        assert u in (a, b) or v in (a, b)
                    tested += 1
    assert failures
    print("anchor configurations", tested, "ambiguous from anchors alone", failures)


def joint():
    # Two worlds, two independent inputs, two witnesses per world per input.
    # Witness names 2i and 2i+1 both have tag i.
    seen = set()
    mixed = total = 0
    for table in words(16):
        profile = tuple(table[4 * (2 * j) + 2 * j] for j in range(2))
        seen.add(profile)
        for i in range(2):
            vals = {table[4 * (2 * i + a) + 2 * i + b] for a, b in words(2)}
            assert profile[i] in vals
            mixed += len(vals) == 2
            total += 1
    assert len(seen) == 4
    print("joint world-predicate pairs", total, "mixed", mixed)


def prefixes():
    examples = rounds = 0
    for q in range(1, 5):
        for labels in combinations(words(4), q):
            alive = [()]
            for r in range(1, 5):
                candidates = [p + (b,) for p in alive for b in (0, 1)]
                assert len(candidates) <= 2 * q
                observed = {}
                passes = set(candidates)
                tags = [x[:r] for x in labels]
                for values in words(len(candidates)):
                    g = dict(zip(candidates, values))
                    profile = tuple(g.get(tag, 0) for tag in tags)
                    prior = observed.setdefault(profile, g)
                    passes = {p for p in passes if prior[p] == g[p]}
                alive = sorted(passes)
                assert set(alive) == set(tags)
                assert 2 ** len(alive) == len(observed) <= 2 ** q
                rounds += 1
            assert alive == list(labels)
            examples += 1
    print("tag families", examples, "prefix rounds", rounds)


def collisions():
    count = 0
    # All functions from eight predicates on three tags to four profiles.
    for menu in product(range(4), repeat=8):
        first = {}
        for g, p in enumerate(menu):
            if p in first:
                h = first[p]
                j = ((g ^ h) & -(g ^ h)).bit_length() - 1
                assert 0 <= j < 3 and ((g >> j) ^ (h >> j)) & 1
                count += 1
                break
            first[p] = g
    assert count == 4**8
    print("smaller three-tag menus defeated", count)


def all_matchings(plus, minus):
    for n in range(len(minus) + 1):
        for p in combinations(plus, n):
            for m in permutations(minus, n):
                yield dict(list(zip(p, m)) + list(zip(m, p)))


def signed_products():
    # Name 1 represents +0. Negative names -i represent the nonzero names i.
    plus = (1, 2, 3, 4)
    minus = (-1, -2, -3)
    dom = plus + minus
    matchings = list(all_matchings(plus, minus))
    tuples = list(product(dom, repeat=2))
    positives = [w for w in tuples if w[0] * w[1] > 0]
    negatives = [w for w in tuples if w[0] * w[1] < 0]
    assert len(positives) == len(negatives) + 1
    # H0 is zero, P0 is one. Unused names are self loops.
    rank = {w: i + 1 for i, w in enumerate(positives + negatives)}
    m = len(positives)
    cases = 0
    for a, b in product(matchings, repeat=2):
        s, p = list(range(64)), list(range(64))
        for i in range(m):
            h = m + i if i else 0
            s[h], p[i + 1] = i + 1, h
        for x, y in positives:
            if x in a:
                partner = (a[x], y)
            elif y in b:
                partner = (x, b[y])
            else:
                continue
            i, j = rank[x, y], rank[partner]
            assert i <= m < j and p[j] == j
            s[i], p[j] = j, i
        assert p[0] == 0 and s[0] and p[s[0]] == 0
        failures = {x for x in range(64) if p[s[x]] != x or (x and s[p[x]] != x)}
        expected = {rank[x, y] for x, y in tuples if x not in a and y not in b}
        assert failures == expected
        cases += 1
    print("signed graph products", cases)


def completions():
    # Rather than sample names, enumerate counts of occupied vertices by
    # shore and chosen colour. The other colours can be grouped together.
    cases = 0
    for q in range(2, 8):
        k = (q - 1).bit_length()
        n = k + 7
        size = 2**n
        bound = 2 ** (n - k - 3)
        for j in range(q):
            pos = sum((tag if tag < q else 0) == j for tag in range(2**k)) * 2 ** (n - k)
            neg = pos - (j == 0)
            for pairs in range(bound // 2):
                for holes_p in range(bound - 2 * pairs):
                    for holes_n in range(bound - 2 * pairs - holes_p):
                        difference = 1 - holes_p + holes_n
                        for pp, nn in product(range(pairs + 1), repeat=2):
                            # pp and nn count already paired vertices of this colour.
                            assert pairs - pp <= size - pos and pairs - nn <= size - 1 - neg
                            assert pos - pp - holes_p >= max(0, difference)
                            assert neg - nn - holes_n >= max(0, -difference)
                            h = 2 ** (n - k - 2)
                            add_p, add_n = h + 1 - holes_p, h - holes_n
                            assert 0 <= add_p <= pos - pp - holes_p
                            assert 0 <= add_n <= neg - nn - holes_n
                            assert size - pairs - holes_p - add_p == size - 1 - pairs - holes_n - add_n
                            cases += 1
    print("small matching records by colour counts", cases)

def undo():
    # The entry y costs 1 and may use any one of B leaves.
    # z costs 2 and its verification reads y already on trust.
    # Both default to 1, then all leaves default to 0.
    B = 7
    leaves = set(range(B))
    load = {"y": 1, "z": 2}
    val = {"y": 1, "z": 1, **dict.fromkeys(leaves, 0)}
    history = ["y", "z", *sorted(leaves)]
    supply = {"y": [{i: 1} for i in leaves], "z": [{"y": 1}] * B}

    def cost(a, f):
        return len(f) + sum(load.get(i, 0) for i in a & f.keys())

    def proves(x, patch):
        if x == "z":
            return patch.get("y") == val[x]
        return any(patch.get(i) == val[x] for i in leaves)

    def ready(a, f):
        assert all(f[i] == val[i] for i in a & f.keys())
        assert all(f[i] == val[i] and proves(i, f) for i in load.keys() & (f.keys() - a))

    for x in supply:
        a = set(history[:history.index(x)])
        taken = set()
        for option in supply[x]:
            ready(a, option)
            assert cost(a, option) <= load[x] and proves(x, option)
            assert not (option.keys() - a) & taken
            taken.update(option.keys() - a)

    # A root reading y used to require some leaf, so the leaves hit all
    # previous footprints. Trusting y now makes that hit disappear.
    assert all(leaves & set(option) for option in supply["y"])
    assert not leaves & {"y"}
    assert not proves("y", val)  # No way to retain *all* default values.
    cases = rejected = 0
    for obs in words(len(history)):
        original = {x: val[x] for x, use in zip(history, obs) if use}
        a, f = set(history), original.copy()
        if cost(a, f) >= B:
            continue
        ready(a, f)
        for x in reversed(history):
            prior = cost(a, f)
            a.remove(x)
            if x in load and x in f:
                options = supply[x]
                if any(f[i] != options[0][i] for i in f.keys() & options[0].keys()):
                    rejected += 1
                chosen = next(p for p in options if not (p.keys() & f.keys()) - a)
                f.update(chosen)
            ready(a, f)
            assert original.items() <= f.items()
            assert cost(a, f) <= prior < B
        cases += 1
    assert rejected
    print("admissible observation sets", cases, "first option incompatible", rejected)


if __name__ == "__main__":
    anchors()
    joint()
    prefixes()
    collisions()
    signed_products()
    completions()
    undo()
