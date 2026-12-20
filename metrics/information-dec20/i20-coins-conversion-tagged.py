"""Rational controls for the tagged ternary conversion example."""
from fractions import Fraction as F
from itertools import product

letters = range(3)


def verify(p):
    half = F(1, 2)
    side = half-p
    for x in letters:
        row = {("reveal", x): half, ("blank", None): p}
        row.update({("other", w): side/2 for w in letters if w != x})
        assert sum(row.values()) == 1
        for flags in product((0, 1), repeat=3):
            def answer(tag, y):
                if tag == "reveal":
                    return int(flags[y] == 0) if sum(flags) in (1, 2) else int(sum(flags) == 3)
                return int(sum(flags) >= 2)
            assert sum(m*answer(*y) for y, m in row.items()) == F(sum(flags)-flags[x], 2)
        for z in letters:
            fallback = half*F(z != x, 2) + p/3 + side*F(z != x, 2)
            if z != x:
                assert fallback == (1-p/3)/2
        for u in letters:
            if u == x:
                continue
            assert (p+half*side)/(p+half) == half
            assert p+half*side+side/2 == half
            posterior = {w: sum(F(1, 4) for h in letters if h != w and h != u)
                         for w in letters}
            assert posterior[u] == half and sum(posterior.values()) == 1
            for w in letters:
                if w != x and w != u:
                    assert set(letters)-{w, u} == {x}


if __name__ == "__main__":
    for i in range(33):
        verify(F(i, 64))
    print("33 probabilities, 792 event checks, 198 auxiliary cases")
