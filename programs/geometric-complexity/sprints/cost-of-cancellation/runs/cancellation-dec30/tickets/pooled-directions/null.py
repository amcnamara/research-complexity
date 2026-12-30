"""Test (43) with seven disjoint frequency balls, modulo total parity."""

from itertools import product


def sign(x, z):
    return 1-2*((x & z).bit_count() % 2)


def gated(x, y, reverse=False):
    rows = []
    for u, v in product(range(2), repeat=2):
        a, b = (v, u) if reverse else (u, v)
        rows.append(int((x & 3) == a+2*b and (y & 3) == 3-a-2*b)
                    * (-1 if reverse else 1) * (1+(x >> 2)))
    return rows


def check():
    n = 16
    allbits = (1 << n) - 1
    balls = set()
    for j in range(1, 8):
        z = sum(1 << i for i in range(n) if sign(i, j) == -1)
        ball = {min(z ^ v, z ^ v ^ allbits) for v in range(1 << n) if v.bit_count() <= 3}
        assert len(ball) == 697
        assert min(x.bit_count() for x in ball) > n//4
        assert balls.isdisjoint(ball)
        balls.update(ball)
    count = 0
    for x, y, left, right in product(range(8), range(8), (-1, 1), (-1, 1)):
        # Independently gate the i and j orientations, then apply both signs.
        f = sum(gated(x, y))
        back = sum(gated(x, y, reverse=True))
        assert (f+back)*left*right == 0
        assert f == ((x ^ y) & 3 == 3) * (1+(x >> 2))
        count += 1
    print("frequencies", len(balls), "orientation and sign checks", count)


if __name__ == "__main__":
    check()
