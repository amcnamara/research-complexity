"""Finite checks for sparse times and the two adjacent tolerance bounds."""
from math import isqrt


def side(j, degree):
    return 3 + 18*(2*j + 3 + (j+2)**degree)


def relay(j, degree):
    # Write the delimiter, j marks and the other delimiter. On its write
    # move left, return over the marks and stay at the first delimiter.
    yield from [False]*(2*j+3)
    pos = [0]*degree
    velocity = [1]*degree
    while True:
        for i in range(degree):
            target = pos[i]+velocity[i]
            if 0 <= target <= j+1:
                pos[i] = target
                break
            velocity[i] *= -1
        else:
            yield True
            return
        yield False


def microsteps(j, degree, success):
    first, second = relay(j, degree), relay(j+1, degree)
    live = False
    t = 2
    while True:
        left, right = next(first, False), next(second)
        for micro in range(1, 19):
            t += 1
            if micro == 18:
                if right:
                    return
                if left:
                    assert not live
                    live = True
                    if not success:
                        continue
            if live:
                yield t+1  # side = accepting time plus one


def intervals():
    checked = 0
    for degree in (1, 2, 3):
        for j in range(1, 10):
            for hit in (False, True):
                actual = list(microsteps(j, degree, hit))
                assert actual == list(range(side(j, degree)+int(not hit), side(j+1, degree)))
                checked += len(actual)
    for degree in (15, 16, 31):
        for j in (1, 2, 16, 999, 2**80):
            w = side(j, degree)
            r = w//3
            assert w % 18 == 3 and r % 3 == 1 and w*w == r*r + 2*(2*r)**2
    print("accepted microstep sides across 54 interval tests", checked)


def layers(limit, count, avoid):
    # Bit i records an area in a sum of exactly a positive squares.
    squares = [i*i for i in range(1, isqrt(limit)+1) if not avoid(i)]
    mask = (1 << (limit+1))-1
    sets = [1]
    for _ in range(count):
        new = 0
        for square in squares:
            new |= sets[-1] << square
        sets.append(new & mask)
    return sets


def supports(h, table):
    # Generate from the possible sums and all isolate/residual counts
    # in (2). Combine offsets only after computing size and loss.
    c = 2*h+1
    d = h+2
    buckets = [[0]*c for _ in range(d+1)]
    for a in range(1, 2*d+2):
        for total in range(1, 2*d+3-a):
            if (total-a) % 2:
                continue
            costs = set()
            for j in range(1, total+1):
                r = total-j
                if r != 1:
                    costs.add((total+a)//2 - int(j == 1))
            delta, u = divmod((total-a)//2, c)
            assert delta in (-1, 0)
            for cost in costs:
                if cost <= d:
                    buckets[cost][u] |= table[a] >> (-delta)
    for i in range(1, d+1):
        for u in range(c):
            buckets[i][u] |= buckets[i-1][u]
    return buckets


def legendre(n):
    assert n > 0
    while n % 4 == 0:
        n //= 4
    return n % 8 != 7


def check():
    # Surrogates put missing sides much earlier than degree 15 can.
    # They test count identities, not the asymptotic bound or a machine.
    limit = 6000
    mask = (1 << (limit+1))-2
    three = sum(1 << i for i in range(1, limit+1) if legendre(i))
    assert mask != three
    cases = 0
    for avoid in (lambda i: False, lambda i: i % 18 == 3 and i >= 21,
                  lambda i: i % 18 == 3 and i >= 21 and i % 5 != 0):
        table = layers(limit+1, 201, avoid)
        first, second, third, fourth = table[1:5]
        assert (first | second | third | fourth) & mask == mask
        available = (first | second | third) & mask
        assert available & ~three == 0
        gaps = [i for i in range(1, limit+1) if (three ^ available) >> i & 1]
        assert gaps == ([883, 1555, 1891, 3427] if avoid(21) else [])
        print("ordinary three-square positives lost by deleting sides", gaps)
        for h in (5, 9, 49, 97):
            c = 2*h+1
            late = mask & ~((1 << (2*h+71))-1)
            b = supports(h, table)
            assert b[1][0] & mask == first & mask
            assert b[2][0] & mask == available
            assert b[3][0] & mask == mask
            for d in range(h+1):
                assert b[d][d] & mask == first & mask
            for u in range(c):
                expected = available if u == h-1 else mask
                assert b[h+1][u] & late == expected & late
                assert b[h+2][u] & late == late
                cases += late.bit_count()
    print("large even sizes checked at both tolerances across fixtures", cases)


if __name__ == "__main__":
    intervals()
    check()
