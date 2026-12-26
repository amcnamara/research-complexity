"""Exact arithmetic on small dyadic examples. Run with python3 -B dyadic.py."""
from itertools import product
from math import comb
from random import Random


def alloc(a, length):
    if length == 1:
        yield (a,)
        return
    for first in range(a+1):
        for suffix in alloc(a-first, length-1):
            yield (first,)+suffix


def walk(d):
    return sum(comb(d, j)*abs(d-2*j) for j in range(d+1))


def profiles(k, d):
    # An entry of 0, 1 or 2 counts active terms in two nested-set tests.
    # The final slack index is always off in the forward direction.
    leaves = 2**d
    l = k*(leaves-1)
    h = [[0]*l for _ in range(leaves)]
    time = []
    for depth in range(d):
        width = leaves >> depth
        for left in range(0, leaves, width):
            mid = left + width//2
            right = left + width
            for t in range(left, right):
                h[t][len(time)] = 1 if t < mid else -1
            time.append((left, mid, right))
            time.extend([(left, mid, right)]*(k-1))
    # Coordinates within each node have equal Haar values.
    for row in h:
        for i in range(0, l, k):
            row[i:i+k] = [row[i]]*k
    signs = list(product((-1, 1), repeat=k))
    laws = []
    for sig in signs:
        pos = []
        neg = []
        for t in range(leaves):
            p, n = [], []
            for i, (a, b, c) in enumerate(time):
                u, v = int(t >= a) + int(t >= c), 2*int(t >= b)
                if sig[i % k] < 0:
                    u, v = v, u
                p.append(u)
                n.append(v)
                assert u-v == sig[i % k]*h[t][i]
            pos.append(p+[0])
            neg.append(n+[0])
        for row in (pos, neg):
            for f in (row, [[2-v for v in a] for a in reversed(row)]):
                for cut in (1, 2):
                    sets = [{i for i, a in enumerate(col) if a >= cut} for col in f]
                    assert all(a <= b for a, b in zip(sets, sets[1:]))
        laws.append((pos, neg))
    return h, signs, laws


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def check(k, d, data, m, size, counts, clips=11):
    h, signs, laws = data
    leaves = 2**d
    length = k*(leaves-1)
    marked = sum(counts)
    assert len(counts) == length+1 and marked <= size and length <= m
    # Ideal probabilities in units of 1/(2m). Compare discrepancies
    # after multiplication by 2*m*size to stay in the integers.
    target = [1]*length + [2*m-length]
    x = [marked*p-2*m*a for p, a in zip(target, counts)]
    assert sum(x) == 0
    vec = [[dot(x[i:length:k], row[i::k]) for i in range(k)] for row in h]
    base = 4*m*(size-marked)
    value = total = projected = 0
    for t in range(leaves):
        cost = 0
        for j, (sig, (p, n)) in enumerate(zip(signs, laws)):
            signed = dot(sig, vec[t])
            cost += abs(signed)
            assert dot(p[t], x)-dot(n[t], x) == signed
            for u in (p[t], n[t]):
                # Include every actual probability in the effective
                # continuation on the two comparison controls.
                yes = dot(u, target)*size
                no = (size-marked)*dot(u, target) + 2*m*dot(u, counts)
                delta = yes-no
                assert delta == dot(x, u) == -dot(x, [2-v for v in u])
                a = 1+(j+3*t)%11
                b = 1+(7*j+t)%11
                paired = a*max(0, base+clips*delta)+b*max(0, base-clips*delta)
                assert paired >= base+clips*abs(delta)
                total += abs(delta)
                value += paired
        projected += cost
        assert 3*cost**2 >= len(signs)**2 * sum(v*v for v in vec[t])
    assert total >= projected
    assert value >= 2*leaves*len(signs)*base + clips*projected
    if size <= m and 2*marked >= size:
        assert all(2*abs(v) >= size for v in x[:-1])
        for i in range(k):
            assert 2*sum(abs(v[i]) for v in vec) >= size*walk(d)
        assert 12*projected**2 >= len(signs)**2*k*size**2*walk(d)**2
    assert (value == 0) == (size == marked and not any(x))


def main():
    cases = ties = 0
    for k, d, m in [(1, 1, 1), (1, 2, 5), (2, 1, 4), (1, 3, 8), (2, 2, 7)]:
        data = profiles(k, d)
        l = k*(2**d-1)
        for size in range(1, m+1):
            for counts in alloc(size, l+2):
                check(k, d, data, m, size, counts[:-1])
                cases += 1
        check(k, d, data, m, 2*m, [1]*l + [2*m-l])
        ties += 1
    print("small populations at all denominators up to m, exact ties at 2m:", cases, ties)
    rng = Random(1181)
    larger = 0
    for k, d in [(1, 8), (2, 5), (3, 4), (4, 3)]:
        l = k*(2**d-1)
        data = profiles(k, d)
        for j in range(32):
            m = l+1+j
            size = rng.randint(1, m)
            counts = [0]*(l+1)
            for _ in range(rng.randint((size+1)//2, size)):
                i = rng.randrange(l+1) if j % 2 else rng.randrange(3)
                counts[i] += 1
            check(k, d, data, m, size, counts)
            larger += 1
    print("larger and concentrated populations:", larger)


if __name__ == "__main__":
    main()
