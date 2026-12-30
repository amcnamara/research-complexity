"""Finite test of the common endpoint-face readout in result.md."""
from itertools import product


def partitions(n, prefix=(0,)):
    if len(prefix) == n:
        yield prefix
        return
    for block in range(max(prefix)+2):
        yield from partitions(n, prefix+(block,))


def check():
    choices = tests = tight = 0
    for n in range(3, 8):
        for blocks in partitions(n):
            q = max(blocks)+1
            m = n-q-1
            if m < 1:
                continue
            anchors = [blocks.index(i) for i in range(q)]
            remaining = [i for i in range(n) if i not in anchors]
            for switch in remaining:
                choices += 1
                endpoint, base = set(), set()
                for word in product((0, 1), repeat=n):
                    a = tuple(word[i] for i in anchors)
                    z = word[switch]-a[blocks[switch]]
                    data = tuple(word[i]-a[blocks[i]] for i in remaining if i != switch)
                    penalty = (q+1)*z*(z-1)//2 + z*sum(a) + sum(u*(u-z) for u in data)
                    expected_end = all(word[i] == a[b] for i, b in enumerate(blocks))
                    expected_base = not any(a) and word[switch] == 1
                    assert penalty >= 0
                    assert (penalty == 0) == (expected_end or expected_base)
                    tests += 1
                    if penalty != 0:
                        continue
                    tight += 1
                    if expected_end:
                        assert 1-z == 1 and not any(data)
                        endpoint.add(a)
                    else:
                        assert 1-z == 0 and all(u in (0, 1) for u in data)
                        base.add(data)
                assert len(endpoint) == 2**q and len(base) == 2**m
    return choices, tests, tight


if __name__ == "__main__":
    assert __debug__
    print("group and switch choices, evaluations, ties", check())
