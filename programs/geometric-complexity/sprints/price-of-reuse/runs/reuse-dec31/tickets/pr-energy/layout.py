"""Check sign codes for one layout and a triangular path of true word gaps."""
from itertools import product


def code(data, register):
    # Least significant register bit first.
    pivot, partner = register[-1], register[-2]
    return tuple(pivot * (2*a + sign*partner) < 0 for a in data for sign in (-1, 1)) + tuple(
        pivot*b < 0 for b in register[:-1])


def read(endpoint, pivot):
    earlier = tuple(-pivot if bit else pivot for bit in endpoint[-2:])
    data = tuple(pivot * (1-int(a)-int(b)) for a, b in zip(endpoint[:6:2], endpoint[1:6:2]))
    return data, earlier + (pivot,)


def controls():
    pairs = 0
    for data in product((-1, 0, 1), repeat=3):
        for reg in product((-1, 1), repeat=3):
            minimum = code(data, reg)
            assert read(minimum, reg[-1]) == (data, reg)
            sizes = [abs(2*a + sign*reg[-2]) for a in data for sign in (-1, 1)]
            sizes.extend([2, 4])
            for x in product((0, 1), repeat=8):
                cost = sum(v for v, a, b in zip(sizes, minimum, x) if a != b)
                assert (cost == 0) == (x == minimum)
                dx, rx = read(x, reg[-1])
                assert dx == data and rx == reg or cost >= 1
                pairs += 1
    return pairs


def triangular(t, m):
    steps = list(product(range(t), range(m)))

    def price(i, j):
        h, p = steps[j]
        # Singleton mask and data. All registers except h match.
        total = 0
        for k, (g, q) in enumerate(steps[:i+1]):
            z, y = int(h == g), int(q < p)
            total = total*19 + (z-y)*(z-y+1)//2
            if q == m-1 and k != i:
                total = total*19 + z*z
        return total

    for i in range(t*m):
        assert price(i, i) == 1
        for j in range(i+1, t*m):
            assert price(i, j) == 0
    return len(steps)


if __name__ == "__main__":
    print("signed codes and endpoints", controls())
    print("triangular diagonals", triangular(4, 7))
