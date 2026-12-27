"""Finite controls only: two orders, their successors and grouped paths."""
from collections import Counter
from itertools import permutations, product
from math import factorial


def edges(order):
    return set(zip(order, order[1:]))


def seven():
    for n in range(1, 6):
        d = range(n)
        le = [(x, y) for x in d for y in d if x <= y]
        # Definition 2.2 as printed, allowing z=x.
        assert not [(x, y) for x, y in le if not any(x <= z <= y for z in d)]
        strict = []
        loose = 0
        for mask in range(1 << len(le)):
            s = {a for i, a in enumerate(le) if mask >> i & 1}
            if any(sum(x == i for x, _ in s) != 1 for i in range(n-1)):
                continue
            if any(sum(y == i for _, y in s) != 1 for i in range(1, n)):
                continue
            loose += 1
            if all(x < y for x, y in s):
                strict.append(s)
        assert loose > 1 and strict == [edges(d)]
        print(f"size {n}: Eq.7 reflexive {loose}, strict {len(strict)}")


def marked():
    comparisons = 0
    shapes = Counter()
    for n in range(1, 8):
        one = tuple(range(n))
        hit = [0, 0]
        cross = [0, 0]
        for order in permutations(one):
            s = edges(order)
            r = {a: i for i, a in enumerate(order)}
            yes = (order == one, order[0] == one[0])
            for j in range(2):
                hit[j] += yes[j]
            for k in range(n-1):
                b, c = order[k:k+2]
                new = order[:k] + (c, b) + order[k+2:]
                t = edges(new)
                rr = {a: i for i, a in enumerate(new)}
                for x, y in product(one, repeat=2):
                    lt = (r[x] < r[y] and (x, y) != (b, c)) or (x, y) == (c, b)
                    adj = (((x, y) in s and x not in (b, c) and y not in (b, c))
                           or ((x, b) in s and y == c) or (x, y) == (c, b)
                           or (x == b and (c, y) in s))
                    assert lt == (rr[x] < rr[y]) and adj == ((x, y) in t)
                    comparisons += 1
                no = (new != one, new[0] != one[0])
                for j in range(2):
                    cross[j] += yes[j] and no[j]
                shapes[k == 0, k+2 == n] += 1
        all_pairs = [2 * a * (factorial(n)-a) for a in hit]
        if n == 3:
            assert cross == [2, 2] and all_pairs == [10, 16]
        if n <= 5:
            for j, test in enumerate((lambda a: a == one, lambda a: a[0] == 0)):
                assert all_pairs[j] == sum(test(a) != test(b) for a in permutations(one)
                                           for b in permutations(one))
    print(f"swapped atom pairs {comparisons}, endpoint cases {dict(shapes)}")


def segments(order, m):
    """Maximal directed segments on ranks strictly below m."""
    current, result = [], []
    for i in order:
        if i >= m:
            if current:
                result.append(tuple(current))
                current = []
        else:
            current.append(i)
    if current:
        result.append(tuple(current))
    return tuple(sorted(result))


def check_segments():
    cases = Counter()
    for n in range(1, 8):
        for order in permutations(range(n)):
            # One finite probe colour per rank.
            colour = [int(i in order[:n//2]) for i in range(n)]
            pos = {x: i for i, x in enumerate(order)}
            for m in range(n):
                prior = segments(order, m)
                l = order[pos[m]-1] if pos[m] else n
                r = order[pos[m]+1] if pos[m]+1 < n else n
                left = next((s for s in prior if s[-1] == l), ())
                right = next((s for s in prior if s[0] == r), ())
                assert bool(left) == (l < m) and bool(right) == (r < m)
                assert not left or left != right
                joint = left + (m,) + right
                assert tuple(sorted([s for s in prior if s not in (left, right)] + [joint])) == (
                    segments(order, m+1))
                cases[bool(left), bool(right)] += 1

                def key(s):
                    return tuple((colour[v], v == m-1) for v in (s[0], s[-1]))
                hist = Counter(map(key, prior))
                actual = Counter((key(a), key(b)) for a in prior for b in prior if a != b)
                for a, b in product(hist, repeat=2):
                    assert actual[a, b] == hist[a] * (hist[b] - int(a == b))
                # Distinct neighbours of m in both paths. Overlay their
                # roles, then remove each once from its ambient bin.
                base = Counter((colour[i], i < m) for i in range(n) if i != m)
                contacts = {l, r, m-1, m+1} & set(range(n))
                for v in contacts:
                    base[colour[v], v < m] -= 1
                assert +base == Counter((colour[i], i < m) for i in range(n)
                                        if i != m and i not in contacts)
    print(f"segment events {sum(cases.values())}, types {dict(cases)}")


if __name__ == "__main__":
    seven()
    marked()
    check_segments()
