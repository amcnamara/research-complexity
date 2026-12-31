"""Exact controls for clipped energy. No numerical optimization or external packages."""
from itertools import product


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in zip(*b, strict=True)] for row in a]


def traces(c):
    return sum(row[i] for i, row in enumerate(c)), sum(
        x*c[j][i] for i, row in enumerate(c) for j, x in enumerate(row))


def check_maps():
    trials = 0
    for vals in product(range(3), repeat=4):
        a = [vals[:2], vals[2:]]
        left, right = [[1, 0], [0, 1], [2, 1]], [[1, 0, 2], [1, 2, 0]]
        expanded = multiply(multiply(left, a), right)
        for w in product(range(2), repeat=9):
            y = [w[i:i+3] for i in range(0, 9, 3)]
            pull = multiply(multiply(right, y), left)
            t, u = traces(multiply(expanded, y))
            assert (t, u) == traces(multiply(a, pull))
            assert u == sum(pull[j][i]*pull[l][k]*a[i][l]*a[k][j]
                            for i, j, k, l in product(range(2), repeat=4))
            trials += 1
    return trials


def check_psd():
    # Every A has a real positive semidefinite factorization of order two.
    # Combine vector outer products on each side and test all binary weights.
    vectors = [(1, 1), (1, -1), (0, 1), (1, 2), (-1, 3)]
    families = [[v] for v in vectors] + [vectors[:2], vectors[2:], vectors]
    trials = 0
    for shift in range(len(families)):
        pairs = [(u, families[(i+shift) % len(families)])
                 for i, u in enumerate(families)]
        a = [[sum((x*z+y*t)**2 for x, y in u for z, t in v)
              for _, v in pairs] for u, _ in pairs]
        for w in product(range(2), repeat=len(a)):
            t, u = traces([[c*w[j] for j, c in enumerate(row)] for row in a])
            clipped = sum(w[i]*w[j]*min(a[i][i]*a[j][j], a[i][j]*a[j][i])
                          for i, j in product(range(len(a)), repeat=2))
            assert t*t <= 3*clipped <= 3*u
            trials += 1
    return trials


def bank(p):
    # Three digits, the k=2 case of Shigeta and Amano.
    # A directed hit compares digit two fixing one, three fixing two,
    # one fixing three, or three downwards with unequal digit one.
    labels = list(product(range(p), repeat=3))
    left = [0]*len(labels)
    right = [0]*len(labels)
    for idx, (family, u, v) in enumerate(product(range(4), range(p), range(p-1))):
        for i, (a, b, c) in enumerate(labels):
            starts = (a == u and b == v, b == u and c == v,
                      c == u and a == v, a == u and c == v+1)
            ends = (a == u and b > v, b == u and c > v,
                    c == u and a > v, a != u and c < v+1)
            left[i] |= int(starts[family]) << idx
            right[i] |= int(ends[family]) << idx
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            assert (a & b).bit_count() <= 1
            assert bool((a & b) or (left[j] & right[i])) == (i != j)
    return left, right


def check_switches(p):
    left, right = bank(p)
    width = 4*p*(p-1)
    cols = [(a | (c << width), b | (d << width))
            for a, b in zip(left, right, strict=True)
            for c, d in zip(left, right, strict=True)]

    def payload(mask, probe):
        hits = (mask & probe).bit_count()
        assert hits <= 2
        return (hits-1)*(hits-2)//2

    for i, (a, b) in enumerate(cols):
        for j, (c, d) in enumerate(cols):
            f, g = payload(a, d), payload(c, b)
            assert f*g == int(i == j)
            # Each ordered weight-two segment costs one per changed bit.
            delta = (a ^ c).bit_count()
            assert (delta + f)*(delta + g) >= 1
    return len(cols)**2


if __name__ == "__main__":
    print("trace pullbacks", check_maps())
    print("psd trials", check_psd())
    print("positive comparisons before and after addition", check_switches(3))
