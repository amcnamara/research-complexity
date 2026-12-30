"""Check paired motions on a common test family with exact integers."""
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def diff(x):
    return tuple(a-b for a, b in zip(x[::2], x[1::2]))


def outer(x, y):
    return tuple(a*b for a in x for b in y)


def subtract(x, y):
    return tuple(a-b for a, b in zip(x, y))


def main():
    words = [tuple(t for b in bits for t in (b, 1-b)) for bits in product((0, 1), repeat=3)]
    motions = [tuple(t for b in bits for t in (b, b)) for bits in product((-1, 0, 1), repeat=3)]
    T = tuple(range(-4, 5))
    m = len(words[0])
    assert len(set(map(diff, words))) == len(words)
    tests = readings = 0
    for q, side in product(words, range(2)):
        prices = tuple(2*b-1 for b in q)
        for u, v in product(motions, repeat=2):
            assert dot(prices, (u, v)[side]) == 0
            change = outer(diff(q), diff(v)) if side == 0 else outer(diff(u), diff(q))
            assert not any(change)
            assert dot(T, change) == 0
            tests += 1
        for x, y in product(words, repeat=2):
            residual = subtract(outer(x, y), outer(q, y) if side == 0 else outer(x, q))
            out = tuple(sum((-1)**(i+j)*residual[(2*a+i)*m+2*b+j]
                            for i, j in product(range(2), repeat=2))
                        for a, b in product(range(3), repeat=2))
            want = (outer(diff(subtract(x, q)), diff(y)) if side == 0
                    else outer(diff(x), diff(subtract(y, q))))
            assert out == want and (not any(out)) == ((x, y)[side] == q)
            readings += 1
    print(tests, "motions,", readings, "readings")


if __name__ == "__main__":
    main()
