"""Cross-check local signed marks against simple matchings of distinguishable ports."""
from functools import cache
from itertools import combinations, permutations, product
from random import Random


def remove(items, picked):
    return tuple(x for x in items if x not in picked)


def decorations(ports, ok):
    # A vertex can contribute singles, one marked loop, or one bundle.
    def singles(rest):
        return tuple((x,) for x in rest)

    yield singles(ports), 1
    for group in combinations(ports, 2):
        rest = singles(remove(ports, group))
        if ok(*group):
            yield rest, -1
        yield rest+(group,), 1
    if len(ports) == 3:
        yield (ports,), 1


def signed(vertices, ok):
    @cache
    def pair(objects):
        if not objects:
            return 1
        if len(objects) % 2:
            return 0
        a = objects[0]
        total = 0
        for i, b in enumerate(objects[1:], 1):
            if len(a) != len(b):
                continue
            ways = sum(all(ok(s, t) for s, t in zip(a, p)) for p in permutations(b))
            total += ways * (0, 1, -1, 2)[len(a)] * pair(objects[1:i]+objects[i+1:])
        return total

    total = 0
    for marks in product(*(decorations(ports, ok) for ports in vertices)):
        sign = 1
        objects = ()
        for obs, wt in marks:
            sign *= wt
            objects += obs
        total += sign*pair(objects)
    return total


def literal(vertices, ok):
    owner = {p: v for v, ps in enumerate(vertices) for p in ps}

    def pair(ports, used):
        if not ports:
            return 1
        a = ports[0]
        total = 0
        for i, b in enumerate(ports[1:], 1):
            key = frozenset((owner[a], owner[b]))
            if len(key) == 2 and key not in used and ok(a, b):
                total += pair(ports[1:i]+ports[i+1:], used | {key})
        return total

    return pair(tuple(owner), set())


def test():
    rng = Random(93741)
    tests = 0
    for degrees in product(range(4), repeat=4):
        if sum(degrees) % 2:
            continue
        ports = list(range(sum(degrees)))
        vertices = [tuple(ports[sum(degrees[:i]):sum(degrees[:i+1])]) for i in range(4)]
        # Include deliberately unrestricted loop and triple possibilities.
        for denom in (1, 2, 5):
            kinds = [rng.randrange(4) for _ in ports]
            legal = {(i, j) for i in range(4) for j in range(i, 4) if rng.randrange(denom) == 0}

            def ok(a, b):
                return tuple(sorted((kinds[a], kinds[b]))) in legal

            assert signed(vertices, ok) == literal(vertices, ok)
            tests += 1
    print(tests, "degree and compatibility cases with exact matching weights")


if __name__ == "__main__":
    test()
