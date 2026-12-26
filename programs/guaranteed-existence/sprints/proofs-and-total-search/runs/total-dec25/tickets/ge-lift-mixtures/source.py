"""Recheck the pinned ordering direction and the two explicit pullbacks."""

from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path


def direction():
    path = Path(__file__).resolve().parents[1] / "ge-order" / "five.py"
    expected = "b7f1397326f655239c68b5418442c7905c1556c688b34727cde1a3f9ce78484a"
    assert sha256(path.read_bytes()).hexdigest() == expected
    spec = spec_from_file_location("five", path)
    source = module_from_spec(spec)
    spec.loader.exec_module(source)
    numerators = [
        source.SIGNED.get(source.score_type(source.arrows(mask)), 0)
        for mask in range(1 << 10)
    ]
    count = 0
    for _, anchor in source.violations():
        for value in source.faces(numerators, anchor):
            assert -24 <= value <= 24
            count += 1
    assert count == 5 * 3**6 + 20 * 3**7 == 47385
    y = [F(a, 24) for a in numerators]
    pos = sum(a for a in y if a > 0)
    neg = -sum(a for a in y if a < 0)
    assert (pos, neg, sum(y), pos + neg, max(map(abs, y))) == (62, 35, 27, 97, F(1, 2))
    print(f"{len(y)} rows, {count} refinements, signed parts {pos} and {neg}")
    return y


def audit(y):
    hit, miss = F(9, 16), F(7, 16)
    coefficients = [
        sum(
            a * (inside / hit if a > 0 else (1 - inside) / miss if a < 0 else 1)
            for a in y
        )
        for inside in (1, 0)
    ]
    assert coefficients == [F(992, 9), -80]
    assert hit * coefficients[0] + miss * coefficients[1] == 27

    def clipped_direction(inside_capped, outside):
        return sum(
            a * (inside_capped / 62 if a > 0 else outside / 35 if a < 0 else 0)
            for a in y
        )

    eps = F(1, 100)
    assert clipped_direction(hit, miss) == F(1, 8)
    margin = clipped_direction(hit - eps, miss + eps)
    assert margin == F(21, 200) and clipped_direction(F(0), F(1)) == -1
    for n in range(1, 201):
        words = 4**n
        t = F(1, 4 * words)
        h = 9 * t
        b = F(comb(n, n // 2), 2**n)
        price = h * comb(n, n // 2) ** 2
        assert price == F(9, 4) * b * b <= 1
        assert margin / price == F(7, 150) / (b * b)
        assert 9 + sum((9 - r) * t for r in (9, 3, 3, 1)) * (words // 4) == F(41, 4)
        if n >= 2:
            assert 2 * h <= 1 and -min(2 * h, h) > -2 * min(h, h)
    print(
        f"linear coefficients {coefficients[0]}, {coefficients[1]}; clipped margin {margin}"
    )
    print("price, absolute bound arithmetic and miss control through n=200 passed")


if __name__ == "__main__":
    audit(direction())
