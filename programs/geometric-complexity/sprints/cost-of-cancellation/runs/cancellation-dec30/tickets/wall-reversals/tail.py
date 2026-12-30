"""Check the nested face and strict prefix penalties, including all counter bits."""
from itertools import combinations, permutations, product
from math import factorial, prod


def check(sizes, q):
    ends = [sum(sizes[:i]) for i in range(len(sizes)+1)]
    blocks = [tuple(range(a, b)) for a, b in zip(ends, ends[1:])]
    tail = tuple(range(ends[-1], ends[-1]+q))
    data = tuple(range(ends[-1]+q))
    after = [data[k:] for k in ends[1:]]
    ranges = [range(1 << size.bit_length()) for size in (*sizes, q, q)]
    counters = list(product(*ranges))
    modes = list(product((0, 1), repeat=len(sizes)+1))
    zero = {}
    tried = 0
    for x in product((0, 1), repeat=len(data)):
        u = [sum(x[i] for i in block) for block in blocks]
        v = sum(x[i] for i in tail)
        for y, *z in modes:
            for counter in counters:
                tried += 1
                c = counter[:-2]
                e, b = counter[-2:]
                H = ((y+sum(z)-1)**2 + (v-e-b)**2 + (1-y)*e + y*b
                     + sum((u[j]-z[j]-c[j])**2 + z[j]*(c[j]+sum(u[:j])) + y*u[j]
                           for j in range(len(z))))
                assert H >= 0
                if H:
                    continue
                if y:
                    assert not any(z) and not any(u) and not any(c) and e == v and b == 0
                    index = -1
                else:
                    assert sum(z) == 1 and e == 0 and b == v
                    r = z.index(1)
                    assert not any(u[:r]) and u[r] == 1
                    assert all(t == w-k for t, w, k in zip(c, u, z))
                    index = next(i for i in blocks[r] if x[i])
                assert (index, x) not in zero
                zero[index, x] = (tuple(z), e)
    assert len(zero) == 2**q + sum(k*(2**len(j)) for k, j in zip(sizes, after))

    choices = [tuple(permutations(a)) for block, a in zip(blocks, after) for _ in block]
    faces = set()
    for orders in product(*choices):
        w = {pair: 1 for block in [*blocks, tail] for pair in combinations(block, 2)}
        prices = [0]*len(sizes)
        for r in reversed(range(len(sizes))):
            prices[r] = 1 + sum(w[pair] for pair in combinations(after[r], 2))
            for i in blocks[r]:
                for h, j in enumerate(orders[i]):
                    w[i, j] = prices[r] - sum(w[min(k, j), max(k, j)] for k in orders[i][:h])
        assert len(w) == len(data)*(len(data)-1)//2 and min(w.values()) >= 1
        winners = set()
        for (i, x), (z, e) in zero.items():
            score = (sum(weight*x[a]*x[b] for (a, b), weight in w.items())
                     - sum(z[r]*prices[r]*sum(x[j] for j in after[r]) for r in range(len(z)))
                     - e*(e-1)//2)
            assert score <= 0
            if i == -1:
                assert score == 0
            else:
                chain = [x[j] for j in orders[i]]
                assert (score == 0) == (chain == sorted(chain, reverse=True))
            if score == 0:
                winners.add((i, x))
        faces.add(frozenset(winners))
    assert len(faces) == prod(factorial(len(a))**k for a, k in zip(after, sizes))
    print("blocks", sizes, "tail", q, "words", tried, "zero", len(zero), "faces", len(faces))


if __name__ == "__main__":
    check((1, 1), 2)
    check((1, 1), 3)
    check((2, 1), 2)
    check((1, 1), 4)
    check((1, 1, 1), 2)
