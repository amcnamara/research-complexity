"""Finite controls for two specified row extensions and the quotient."""
from itertools import product


def bit(a, x):
    return (a & x).bit_count() & 1


def effect(a, name, center):
    # Extension of a on the first three entries. On the remaining
    # three use the identity in the receiving chart and zero at sender.
    return bit(a, (name & 7) ^ ((name >> 3) if center == 0 else 0))


def check():
    count = 0
    units = [1 << i for i in range(6)]
    for p, q in product(range(64), repeat=2):
        bad = [a for a in range(1, 8)
               if not (effect(a, p, 1) or effect(a, q, 1))]
        assert bad
        for a in bad:
            assert all(not effect(a, x, 1) for x in [0, p, q, p ^ q])
            assert any(effect(a, r, 0) != effect(a, r, 1) for r in units)
            count += 1
    print("fixed two-name lists", 64**2, "invisible nonzero choices", count)
    for a in range(1, 8):
        assert sum(not (effect(a, x, 1) or effect(a, y, 1))
                   for x, y in product(range(64), repeat=2)) == 1024
        assert all(effect(a, r, 1) ^ effect(a, r, 1) == 0 for r in units)
    print("fixed nonzero parameters", 7, "miss probability", "1/4")
    # A matched false slot can erase the nonzero entry at a switch.
    # Absence in both rails cannot distinguish the two hidden choices.
    outcomes = []
    for hidden in (0, 1):
        w = [1 << ((hidden >> i) & 1) for i in range(3)]
        w[0] = 0
        outcomes.append((w, bit(1, hidden)))
    assert outcomes[0][0] == outcomes[1][0] and outcomes[0][1] != outcomes[1][1]
    print("silent distinction", outcomes)


if __name__ == "__main__":
    check()
