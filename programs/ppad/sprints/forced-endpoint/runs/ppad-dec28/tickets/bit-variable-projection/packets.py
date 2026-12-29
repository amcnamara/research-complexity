"""Small simultaneous packet reads, using the fixed sorting control."""
from collections import Counter
from itertools import product
from controls import retrieve


def fetch(data, requests, block):
    high = requests[0] // block
    assert len(requests) >= block
    assert all(v // block == high for v in requests)
    # One different syntactic high part in each read.
    selected = [block * (requests[i] // block) + i for i in range(block)]
    values = [data[v] for v in selected]
    outputs = []
    for start in range(0, len(requests), block):
        outputs.extend(retrieve(values, [a % block for a in requests[start:start + block]]))
    return selected, tuple(outputs)


def control():
    tests, peak = 0, 0
    for prefixes in product(range(2), repeat=3):
        for low in product(range(2), repeat=5):
            for data in product(range(2), repeat=4):
                uses = Counter()
                old = Counter()
                for prefix, suffix in zip(prefixes, (low, low[:3], low[1:])):
                    addresses = tuple(2 * prefix + bit for bit in suffix)
                    selected, output = fetch(data, addresses, 2)
                    uses.update(selected)
                    old.update(addresses)
                    assert output == tuple(data[i] for i in addresses)
                assert max(uses.values()) <= 3
                peak = max(peak, max(old.values()))
                tests += 1
    assert peak == 12
    print("Three packets", tests, "peak old use", peak)
    # A fourth packet in that group breaks the cap even on equal bits.
    assert max(Counter(fetch([1] * 4, [0] * 5, 2)[0] * 4).values()) == 4
    # Feeding unrelated high bits to a shared block can return a wrong bit.
    a = (0, 3, 2)
    data = (0, 0, 1, 1)
    staged = [data[2 * (a[i] // 2) + i] for i in range(2)]
    assert staged[a[-1] % 2] != data[a[-1]]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    control()
