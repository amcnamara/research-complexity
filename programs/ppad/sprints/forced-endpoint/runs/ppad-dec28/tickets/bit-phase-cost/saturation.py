"""Check the two-order threshold witnesses and sensitivity construction."""
from itertools import permutations, product
from math import comb


def patterns(m, d):
    for pairs in product(((1, 0), (0, 1), (0, 0)), repeat=m):
        if pairs.count((0, 0)) > d:
            continue
        # Independently test whether each nonempty stretch has a threshold.
        segments = [[]]
        for pair in pairs:
            if pair == (0, 0):
                segments.append([])
            else:
                segments[-1].append(pair[0])
        if all(sorted(s, reverse=True) == s for s in segments):
            yield tuple(v for pair in pairs for v in pair)


def wires(order):
    return [tuple(sorted((u+2, v+2))) for u, v in zip(order, order[1:])]


def slot(pairs, site, j):
    name = site+2
    if j == 0:
        return name in pairs[0] and name not in pairs[1]
    if j == len(pairs):
        return name in pairs[-1] and name not in pairs[-2]
    return name in pairs[j-1] and name in pairs[j]


def small():
    m = 3
    n = 2*m
    paths = []
    for start, p, q in product((0, 1), permutations(range(1, n+1, 2)),
                               permutations(range(2, n+1, 2))):
        order = [site for pair in (zip(q, p) if start else zip(p, q))
                 for site in pair]
        pairs = wires(order)
        position = {v: [j for j in range(n) if slot(pairs, v, j)]
                    for v in range(1, n+1)}
        assert all(position[v] == [j] for j, v in enumerate(order))
        words = []
        for d in range(m+1):
            words.append({tuple(w[position[v][0]] for v in range(1, n+1))
                          for w in patterns(m, d)})
        paths.append((order, words))
    checks = 0
    for x in product((0, 1), repeat=n):
        truth = [not any(x[i-1] and x[j-1] for i, j in zip(order, order[1:]))
                 for order, _ in paths]
        for d in range(m+1):
            reached = [x in words[d] for _, words in paths]
            for i, j in product(range(len(paths)), repeat=2):
                assert (reached[i] and reached[j]) == (
                    truth[i] and truth[j] and sum(x) >= m-d)
                checks += 1
    print("ordered path pairs, word-deficit checks:", len(paths)**2, checks)


def bank(n):
    m, t = n//2, n//4
    w = (5*n-2).bit_length()
    r = (n//64).bit_length()-1
    size = 1 << r
    a = 2*size*((n+2)//(2*size)-1)
    bank_sites = [a+2*j-2 for j in range(size)]
    chosen = {v for j, v in enumerate(bank_sites) if j.bit_count() % 2}
    occupied = set(range(1, 2*t, 2)) | chosen
    occupied.update(range(2, 2*(t-len(chosen))+1, 2))
    assert len(occupied) == m
    odd, even = set(range(1, n+1, 2)), set(range(2, n+1, 2))
    order = []
    for rows, cols in [(odd & occupied, even - occupied),
                       (odd - occupied, even & occupied)]:
        required = [v for v in bank_sites if v in cols]
        left = sorted(rows)
        right = sorted(cols-set(required))
        for i, v in enumerate(required):
            right.insert(2*i, v)
        order.extend(site for pair in zip(left, right) for site in pair)
    assert sorted(order) == list(range(1, n+1))

    def independent(pairs):
        return not any(u-2 in occupied and v-2 in occupied for u, v in pairs)

    base = wires(order)
    assert independent(base)
    locations = {v: order.index(v) for v in bank_sites}
    blocks = set()
    count = 0
    for j in range(size):
        for i in range(r):
            other = j ^ (1 << i)
            if j >= other:
                continue
            u, v = bank_sites[j], bank_sites[other]
            if (u in occupied) == (v in occupied):
                continue
            x, y = locations[u], locations[v]
            alt = order.copy()
            alt[x], alt[y] = alt[y], alt[x]
            pairs = wires(alt)
            assert not independent(pairs)
            touched = set()
            for record, (original, changed) in enumerate(zip(base, pairs)):
                if original != changed:
                    assert original[0] == changed[0]
                    assert original[1] ^ changed[1] == 1 << (i+1)
                    touched.add((record, 1, w-2-i))
            assert len(touched) == 4 and blocks.isdisjoint(touched)
            blocks.update(touched)
            count += 1
    assert count == size*r//2
    print("n, bank, sample disjoint swaps per order:", n, size, count)


def mean(m, r):
    # Exact counting by the chosen bank pattern, weighted by completions.
    size = 1 << r
    edges = size*r//2
    total = good = weighted = 0
    for word in product((0, 1), repeat=size):
        ways = comb(m-size, m//2-sum(word))
        cut = sum(word[j] != word[j ^ (1 << i)]
                  for j in range(size) for i in range(r) if (j >> i) & 1)
        total += ways
        weighted += ways*cut
        if 4*cut >= edges:
            good += ways
    assert total == comb(m, m//2)
    assert 2*(m-1)*weighted == m*edges*total
    assert 3*good >= total


if __name__ == "__main__":
    small()
    for n in (264, 528, 1032, 2064):
        bank(n)
        mean(n//2, min(4, (n//64).bit_length()-1))
