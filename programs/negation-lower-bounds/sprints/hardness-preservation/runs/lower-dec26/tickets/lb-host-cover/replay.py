"""Exhaustive finite checks for the biased switching encoding. No dependencies."""

from collections import Counter, defaultdict
from itertools import product

M = 4
WORDS = tuple(product((0, 1), repeat=M))
# Equal mixture of independent fair live bits and a uniformly rotated pair.
# The latter has dependent coordinates. Both obey q = 1/2.
PAIR = {frozenset((i, (i + 1) % M)) for i in range(M)}
MASS = {}
for z in WORDS:
    live = frozenset(i for i in range(M) if z[i])
    MASS[live] = 1 + 4 * (live in PAIR)


def paths(formula, known, stop, level=0):
    """All paths stopped at a whole block. Use no background bits on live slots."""
    for clause in formula:
        if any(known.get(i) == sign for i, sign in clause):
            continue
        block = [(i, sign) for i, sign in clause if i not in known]
        if not block:
            yield (), 0
            return
        for vals in product((0, 1), repeat=len(block)):
            patch = {i: val for (i, _), val in zip(block, vals)}
            head = (clause, patch)
            if level + len(patch) >= stop:
                yield (head,), None
            else:
                for tail, leaf in paths(formula, known | patch, stop, level + len(patch)):
                    yield (head,) + tail, leaf
        return
    yield (), 1


def encode(x, path):
    y = list(x)
    advice, queried = [], []
    for clause, patch in path:
        counts = [0, 0]
        block = []
        for i, sign in clause:
            ordinal = counts[sign]
            counts[sign] += 1
            if i in patch:
                assert i not in queried
                queried.append(i)
                y[i] = 1 - sign
                block.append((sign, ordinal, patch[i], x[i]))
        assert block
        advice.append(tuple(block))
    return (tuple(y), tuple(advice)), tuple(queried)


def decode(formula, y, advice):
    current, old = list(y), list(y)
    result = []
    for block in advice:
        c = next(c for c in formula if all(current[i] != s for i, s in c))
        for sign, ordinal, answer, original in block:
            i = [j for j, s in c if s == sign][ordinal]
            assert i not in result
            result.append(i)
            current[i] = answer
            old[i] = original
    return tuple(old), tuple(result)


def check(formula, stop, stats):
    codes = defaultdict(set)
    for live in MASS:
        exterior = sorted(set(range(M)) - live)
        for fixed in product((0, 1), repeat=len(exterior)):
            known = dict(zip(exterior, fixed))
            paths_here = tuple(paths(formula, known, stop))
            for path, leaf in paths_here:
                if leaf is not None:
                    final = known.copy()
                    for _, patch in path:
                        final.update(patch)
                    for x in WORDS:
                        if all(x[i] == v for i, v in final.items()):
                            assert leaf == all(any(x[i] == s for i, s in c) for c in formula)
                            stats['leaf completions'] += 1
                    continue
                for x in WORDS:
                    if not all(x[i] == v for i, v in known.items()):
                        continue
                    code, js = encode(x, path)
                    assert stop <= len(js) and set(js) <= live
                    assert decode(formula, *code) == (x, js)
                    codes[code].add((live, x))
                    stats['replays'] += 1
                    stats['multi-block'] += len(path) > 1
                    stats['overshoot'] += len(js) > stop
    for (y, advice), sources in codes.items():
        x, js = decode(formula, y, advice)
        r = len(js)
        assert all(z == x and set(js) <= live for live, z in sources)
        stats['multiple masks'] += len(sources) > 1
        mass = sum(MASS[live] for live, _ in sources)
        assert mass * 2**r <= sum(MASS.values())
        plus = sum(slot[0] for block in advice for slot in block)
        for one in (1, 4):
            zero = 5 - one
            # Compare (3) after clearing denominators. P[x] has denominator 5**M.
            lhs = mass * one**sum(x) * zero**(M - sum(x))
            lhs *= 2**r * zero**plus * one**(r - plus)
            rhs = sum(MASS.values()) * one**sum(y) * zero**(M - sum(y)) * 5**r
            assert lhs <= rhs
            stats['weighted codes'] += 1


def main():
    for j in MASS:
        assert sum(w for live, w in MASS.items() if j <= live) * 2**len(j) <= 32
    clauses = [tuple((i, s) for i, s in enumerate(word) if s >= 0)
               for word in product((-1, 0, 1), repeat=3)]
    # All ordered pairs of clauses on three bits, including the empty clause.
    formulas = list(product(clauses, repeat=2))
    # All signed unit chains and an overlapping four-variable test.
    formulas += [tuple(((i, v),) for i, v in enumerate(x)) for x in WORDS]
    formulas += [(), (((0, 1), (1, 0)), ((1, 1), (2, 0), (3, 1)), ((0, 0),))]
    stats = Counter()
    for f in formulas:
        check(f, 2, stats)
    for key in ('leaf completions', 'replays', 'multi-block', 'overshoot',
                'multiple masks', 'weighted codes'):
        assert stats[key] > 0
    print('signed CNFs', len(formulas), 'live masks', len(MASS), dict(stats))


if __name__ == '__main__':
    main()
