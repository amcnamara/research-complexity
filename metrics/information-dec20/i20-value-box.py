"""Exact positive-part comparisons and dispersed path checks."""
from itertools import product


def compare(q, other, weights):
    # Paths have two sites, requesting one of two symbols at each.
    paths = list(product((0, 1), repeat=2))[:len(weights)]
    rows = list(product(range(q), repeat=4))
    total = sum(weights)

    def excess(out):
        hist = [0]*(total+1)
        for row in rows:
            score = 0
            for j, ((a, b), w) in enumerate(zip(paths, weights)):
                if (row[a] != out[2*j]) == other and (row[2+b] != out[2*j+1]) == other:
                    score += w
            hist[score] += 1
        return [sum(h*max(0, v-t) for v, h in enumerate(hist)) for t in range(total+1)]

    base = excess([0]*(2*len(paths)))
    checks = strict = 0
    for out in product(range(q), repeat=2*len(paths)):
        candidate = excess(out)
        assert all(x <= y for x, y in zip(candidate, base))
        strict += sum(x < y for x, y in zip(candidate, base))
        checks += len(base)
    print("alphabet, comparisons, strict", q, checks, strict)


def columns(l):
    N = 1 << (l-1).bit_length()
    block = N//4
    chosen = list(range(block))
    chosen.extend(range(block, block+N//8))
    chosen.extend(range(2*block, 2*block+N//8))
    extra = sorted(set(range(N)) - set(chosen))
    return chosen + extra[:l-len(chosen)]


def dispersed():
    tests = 0
    for l in range(5, 65):
        cols = columns(l)
        N = 1 << (l-1).bit_length()
        assert len(set(cols)) == l
        for diff in range(1, N):
            assert sum((diff & a).bit_count() % 2 for a in cols) >= N//8
        if l > 14:
            continue
        rows = [sum((((i & c).bit_count()) % 2) << j for j, c in enumerate(cols))
                for i in range(l)]
        for subset in range(1, 1 << l):
            r = subset.bit_count()
            both, either = (1 << l)-1, 0
            for i, row in enumerate(rows):
                if (subset >> i) & 1:
                    both &= row
                    either |= row
            fixed = l-(either ^ both).bit_count()
            assert fixed*r <= N
            first_cost = 2*l-fixed
            second_cost = l+r if r > 1 else l
            assert first_cost+second_cost >= 3*l+r-N//r-1
            tests += 1
    print("subsets and distance lengths", tests, 60)


if __name__ == "__main__":
    compare(2, False, (1, 2, 3, 5))
    compare(3, True, (1, 2, 4))
    dispersed()
