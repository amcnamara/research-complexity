"""Literal-level implementation of the local choices on small seed instances."""
from collections import Counter, defaultdict
from itertools import product


def bits(x):
    while x:
        i = x & -x
        yield i
        x ^= i


def subsets(x):
    y = x
    while True:
        yield y
        if not y:
            break
        y = (y-1) & x


def raw(pool, choices):
    # CNF for "contains one of choices". Every losing subset contributes.
    return tuple(pool ^ v for v in subsets(pool) if not any(c & v == c for c in choices))


def label(x, pool):
    # Local binary columns, with the full pool as only nonzero dependency.
    top = 1 << (pool.bit_length()-1)
    return x.bit_count(), (pool ^ x) if x & top else x


def group(g, width, d, stats):
    coords = list(bits(g))
    pieces = [sum(coords[i:i+width]) for i in range(0, len(coords), width)]
    assert g.bit_count() > 2*d
    options = []
    for c in pieces:
        choices = defaultdict(list)
        for z in subsets(c):
            choices[label(z, g)].append(z)
        options.append({key: {i: raw(c, [v for v in vs if not i or
                                          (i > 0) == bool(v & abs(i))])
                              for i in [0] + [s*b for b in bits(c) for s in (1, -1)]}
                        for key, vs in choices.items()})
    alternatives = defaultdict(list)
    for profile in product(*(list(o) for o in options)):
        size = color = 0
        for a, b in profile:
            size += a
            color ^= b
        alternatives[size, color].append(profile)
    stats["labels"] += len(alternatives)
    stats["profiles"] += sum(map(len, alternatives.values()))
    stats["multiple"] += sum(len(vs) > 1 for vs in alternatives.values())

    answers = {}
    for y in subsets(g):
        truth = {}
        for key, ps in alternatives.items():
            out = set()
            for i in [0] + [s*b for b in coords for s in (1, -1)]:
                # OR of the ANDs of raw clauses. Choose again at each sign.
                if any(all(y & clause for c, o, a in zip(pieces, options, profile)
                           for clause in o[a][i if c & abs(i) else 0]) for profile in ps):
                    out.add(i)
                stats["requirements"] += 1
            actual = [z for z in subsets(y) if label(z, g) == key]
            assert (0 in out) == bool(actual)
            for v in coords:
                for i in (v, -v):
                    assert (i in out) == any((i > 0) == bool(z & v) for z in actual)
            if y.bit_count() <= key[0]+d:
                assert len(actual) <= 1
            if out:
                truth[key] = out
                if len(actual) > 1:
                    assert any(i in out and -i in out for i in coords)
                    stats["outside"] += 1
        answers[y] = truth
    return answers


def run(m, k, cut, width, d):
    stats = Counter()
    u = (1 << m)-1
    g = (1 << cut)-1
    left, right = (group(a, width, d, stats) for a in (g, u ^ g))
    images = {sum(1 << ((a*i+b) % m) for i in range(1, k+1))
              for a in range(1, m) for b in range(m)}
    target = [any(x & w == w for w in images) for x in range(u+1)]
    # A signed OR of four CNFs using the exact two leading bits.
    terms = []
    for a in range(4):
        literals = [(v if v & a else -v,) for v in (1, 2)]
        losses = [x for x in subsets(u ^ 3) if not target[x | a]]
        maximal = [x for x in losses if all(target[x | a | i] for i in bits((u ^ 3) ^ x))]
        terms.append(literals + [tuple(bits((u ^ 3) ^ x)) for x in maximal])
    # Include an identically false CNF that could leak through conflicting signs.
    terms.append([(1,), (-1,)])
    for y in range(u+1):
        w = y.bit_count()
        outputs = set()
        for (b, lo), (c, hi) in product(left[y & g].items(), right[y & ~g].items()):
            p = b[0]+c[0]
            if w > p+d:
                continue
            assert p <= w
            rails = lo | hi
            assert all((v in rails) != (-v in rails) for v in bits(u))
            z = sum(v for v in bits(u) if v in rails)
            assert z & y == z and z.bit_count() == p
            firing = [all(any(i in rails for i in clause) for clause in term)
                      for term in terms]
            assert not firing[-1] and any(firing) == target[z]
            if any(firing):
                assert target[y]
                outputs.add(p)
            stats["guarded"] += 1
        for rank in range(m//(d+1)+1):
            low = rank*(d+1)
            # Above the tested interval the threshold forces acceptance.
            test = w >= low+d+1 or any(low <= p <= low+d for p in outputs)
            assert test == (2*(w//(d+1)) + target[y] >= 2*rank+1)
            stats["odd"] += 1
    return stats


if __name__ == "__main__":
    print(run(7, 4, 4, 2, 1))
    print(run(11, 5, 6, 3, 2))
