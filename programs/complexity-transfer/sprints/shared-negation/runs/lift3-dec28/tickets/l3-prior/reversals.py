"""Check sharp first-change budgets on abstract lists, without a circuit."""
from itertools import product
from collections import Counter


def steps(bits, ranks, k):
    counts = [0]*(k+1)
    keys = [2*t + b for b, t in zip(bits, ranks, strict=True)]
    for left, right in zip(keys, keys[1:]):
        if left > right:
            depth = k+1 - (left ^ right).bit_length()  # 0-based
            counts[depth] += 1
    return tuple(counts)


def greedy(bits, k, caps):
    size = 1 << k
    t = 0
    ranks = [t]
    positions = iter(i for i, n in enumerate(caps) for _ in range(n))
    for left, right in zip(bits, bits[1:]):
        if left > right:
            if t+1 < size:
                t += 1
            else:
                i = next(positions, None)
                if i is None:
                    return None
                t = size - (1 << (k-i))
        ranks.append(t)
    return ranks


def within(used, caps):
    return all(x <= y for x, y in zip(used, caps, strict=True))


def check():
    stats = Counter()
    for k in range(3):
        weights = [1 << (k-i) for i in range(k+1)]
        for n in range(1, 7):
            for bits in product(range(2), repeat=n):
                need = 1 + sum(x > y for x, y in zip(bits, bits[1:]))
                observed = set()
                for ranks in product(range(1 << k), repeat=n):
                    observed.add(steps(bits, ranks, k))
                    stats["rank assignments"] += 1
                for caps in product(range(n), repeat=k+1):
                    capacity = (1 << k) + sum(w*c for w, c in zip(weights, caps))
                    feasible = any(within(v, caps) for v in observed)
                    assert feasible == (need <= capacity)
                    seq = greedy(bits, k, caps)
                    assert feasible == (seq is not None)
                    if feasible:
                        assert within(steps(bits, seq, k), caps)
                    stats["budgets"] += 1
                stats["lists"] += 1
    # Force mixed positions at every depth on one long alternating list.
    for k in range(11):
        n = (1 << k) + sum(1 << i for i in range(k+1))
        bits = [1, 0]*(n-1)
        caps = (1,)*(k+1)
        seq = greedy(bits, k, caps)
        assert steps(bits, seq, k) == caps
        assert greedy(bits + [1, 0], k, caps) is None
    print(dict(stats), "plus 11 full-capacity mixed tests")


if __name__ == "__main__":
    check()
