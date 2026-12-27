"""Additional checks for the linear-time variant. All arithmetic is integral."""

from itertools import product
from math import isqrt

from checks import exponent, lg, slower


def packing():
    count = outside_old_width = 0
    for g in (lg, slower, int):
        seen = set()
        for i, k in product(range(1, 512), range(129)):
            length = i.bit_length() + 1
            a = exponent(g, length)
            c = length * isqrt(g(length))
            h = max(a, k + c)
            b = h // 2
            outside_old_width += k > b
            q = 4 * (2**h + k * 2**b + i) + 1
            assert q not in seen and q % 4 == 1
            seen.add(q)
            actual = (q // 4).bit_length() - 1
            assert actual == h
            assert divmod(q // 4 - 2**actual, 2**(actual // 2)) == (k, i)
            assert 4 * 2**(k+c) < q < 8 * (2**a + 2**(k+c))
            count += 1
    assert outside_old_width
    print("linear addresses, exceeding old k limit", count, outside_old_width)


def loss_bounds():
    # Worst-case envelope. At every L,k take all 2^L codes at the
    # *minimum* allowed height k + 2BL, even if no slot is realizable.
    count = 0
    for B in [1, 2, 3, 4, 5, 8, 11, 16, 32, 64]:
        cutoff = lg(8*B)
        K = 2*B*(cutoff+8) + 7
        # contribution[k] includes all long slots with horizon index k
        contribution = [0] * (K+1)
        for length in range(cutoff, K//(2*B)+1):
            for k in range(K-2*B*length+1):
                h = k+2*B*length
                contribution[k] += (2**length) * 2**((K-h)//B)
        drop = 0
        for z in reversed(range(K+1)):
            drop += contribution[z]
            assert 2 * drop <= 2**((K-z)//B)
            count += 1
    print("long-slot loss envelopes", count)


def profiles():
    # A synthetic table of two short and five long slots. A drop demands
    # some other changed answer within query range, with all raw probes safe.
    # The horizon indices are k, and heights h include the delay.
    B, K, cutoff = 1, 46, 3
    slots = [(2, 12), (2, 30), (3, 2), (3, 4), (3, 15), (4, 24), (5, 33)]
    heights = [k + (length if length < cutoff else 2*B*length)
               for length, k in slots]
    assert all(h <= K for h in heights)

    def score(state):
        return sum(2**((K-h)//B) for x, h in zip(state[2:], heights[2:]) if x)

    def check(a, b):
        changed = [h for x, y, h in zip(a, b, heights) if x != y]
        if not changed:
            return False
        z = min(changed)
        # This condition only checks k >= z. The actual charged inequality
        # is stricter, so the test admits some extra adversarial transitions.
        if any(x and not y and k < z for x, y, (_, k) in zip(a, b, slots)):
            return False
        assert all(x <= y for x, y, h in zip(a, b, heights) if h == z)
        if a[:2] == b[:2]:
            assert score(b) > score(a)
        return True

    states = list(product((0, 1), repeat=len(slots)))
    allowed = equal = drops = 0
    for a, b in product(states, repeat=2):
        if check(a, b):
            allowed += 1
            if a[:2] == b[:2]:
                equal += 1
                drops += any(x > y for x, y in zip(a, b))
    assert drops
    # The short table can return. A long slot can drop on the excursion.
    a = (0, 0, 0, 0, 1, 0, 0)
    b = (1, 0, 0, 0, 0, 0, 0)
    c = (0, 0, 1, 0, 0, 0, 0)
    assert check(a, b) and check(b, c) and check(a, c)
    assert score(b) < score(a) < score(c)
    print("permitted ordered pairs, equal short profiles, with drops", allowed, equal, drops)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run these checks")
    packing()
    loss_bounds()
    profiles()
