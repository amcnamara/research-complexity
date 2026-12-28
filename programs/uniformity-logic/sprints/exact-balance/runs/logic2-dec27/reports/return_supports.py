"""Exact finite tests for return-supports.md. No simulated square or graph search."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod


def poly(roots):
    out = [1]
    for i in roots:
        for _ in range(2):
            tmp = [0] * (len(out)+1)
            for j, a in enumerate(out):
                tmp[j] -= i*a
                tmp[j+1] += a
            out = tmp
    return out


def separate():
    cases = 0
    for n in range(1, 11):
        for m in range(1, min(n, 5)+1):
            for subset in combinations(range(n), m):
                s = set(subset)
                a = [(3*i+2) % 7 if i in s else 0 for i in range(n)]
                moments = [sum(v * i**j for i, v in enumerate(a))
                           for j in range(2*m+1)]
                vanish = poly(s)
                assert len(vanish) == 2*m+1
                assert sum(x*y for x, y in zip(vanish, moments)) == 0
                for i in range(n):
                    assert sum(x*i**j for j, x in enumerate(vanish)) == prod(
                        (i-t)**2 for t in s)
                for i in s:
                    p = poly(s-{i})
                    assert sum(x*y for x, y in zip(p, moments)) == a[i]*prod(
                        (i-t)**2 for t in s if t != i)
                    cases += 1
    print(cases, "isolated entries with integer masses")


def sharp():
    for m in range(1, 32, 2):
        h = comb(2*m, m)
        a = [comb(2*m, i)*(i % 2) for i in range(2*m+1)]
        b = [comb(2*m, i)*(1-i % 2) for i in range(2*m+1)]
        assert max(a+b) == a[m] == h and b[m] == 0
        assert sum(x > 0 for x in a) == m
        gap = [sum((x-y)*i**j for i,(x,y) in enumerate(zip(a,b)))
               for j in range(2*m+1)]
        assert all(v == 0 for v in gap[:-1]) and gap[-1] != 0
    print("16 odd multiplicities lose separation with one fewer degree")


def mask(r):
    live = [True]*r
    hidden = [False]*r
    while True:
        parity = 0
        for i in range(r):
            if live[i]:
                parity ^= 1
                live[i] = not parity
        if not any(live):
            break
        j = r-1
        while hidden[j]:
            j -= 1
        hidden[j] = True
    assert sum(hidden) == r.bit_length()-1
    return hidden


def label(r, j, hidden, change):
    return tuple((int(i == 0), ((j >> i) & 1) if change or not h else 0)
                 for i, h in enumerate(hidden))


def masks():
    count = groups = 0
    for r in range(2, 257):
        mask(r)
    for r in range(2, 11):
        hidden = mask(r)
        m = 1 << sum(hidden)
        labels = [label(r, j, hidden, False) for j in range(1 << r)]
        assert set(Counter(labels).values()) == {m}
        assert labels == labels[:len(labels)//m]*m
        groups += len(labels)
        # Even if all high digits are revealed instead, their low digits fix
        # the same set of no more than m possible aligned positions.
        for j in range(1 << r):
            real = label(r, j, hidden, True)
            assert tuple((tag, digit if not h else 0)
                         for (tag, digit), h in zip(real, hidden)) == labels[j]
        seq = sum(labels, ())
        for u in range(1, 2*r+1):
            if m < 3:  # only test once at least 3 periods fit
                continue
            cnt = Counter(seq[i:i+u] for i in range(len(seq)-u+1))
            assert min(cnt.values()) >= 2
            count += sum(cnt.values())
    print(groups, "group labels and", count, "nonunique windows")


def repeated_bits():
    # Uniform outward bits. Count every pair of distinct, possibly overlapping
    # windows with identical contents and the squared-distance weights.
    count = 0
    for n in range(2, 11):
        for u in range(1, n):
            hits = Counter()
            for word in product((0, 1), repeat=n):
                for i,j in combinations(range(n-u+1), 2):
                    if word[i:i+u] == word[j:j+u]:
                        hits[i,j] += 1
            for i,j in combinations(range(n-u+1), 2):
                assert hits[i,j] == 1 << (n-u)
                count += 1
    print(count, "window-pair collision probabilities")


if __name__ == "__main__":
    separate()
    sharp()
    masks()
    repeated_bits()
