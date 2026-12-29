"""Small gate incidences, including omissions and non-unique maxima."""
from itertools import product


def one_gate():
    k = w = 2
    # Four argument positions. Each occurs in a subset of three
    # unpaid records. The other copies can be in paid records or
    # the other list. -1 means the position was discarded.
    trials = ties = bonuses = 0
    for masks in product(range(-1, 8), repeat=2*k):
        kept = [x for x in masks if x >= 0]
        tally = [sum((x >> i) & 1 for x in kept) for i in range(3)]
        if max(tally[:2]) > w:
            continue
        b = max(tally)
        tail = sum(tally) - b
        half = sum(tally[:2])
        zero = kept.count(0)
        loss = 2*k - len(kept)
        for extra in (0, 1, 2, None):
            offered = 0 if extra is None else 1 << extra
            missed = sum(bool(x & (offered ^ 7)) for x in kept)
            assert tail <= 3*missed
            trials += 1
        for largest in range(3):
            if tally[largest] == b:
                assert half <= tail or b <= w
                assert half <= zero + loss + 2*tail
        ties += tally.count(b) > 1
        bonuses += tail == 0 and half > loss and not loss
    print(trials, "completions,", ties, "profiles with tied maxima,",
          bonuses, "where other positions are needed at zero loss")


def two_gates():
    # A candidate block uses paid indices 0 and 1. Each selected
    # gate has a large unpaid row at 2, 3, or 4. An extra read
    # can point anywhere, including to a paid child.
    outcomes = [0, 0, 0]
    for a, b in product((2, 3, 4), repeat=2):
        for i, j in product(range(6), repeat=2):  # 5 is outside
            extra = {i, j}
            if a not in extra or b not in extra:
                outcomes[0] += 1
            elif a == b:
                # Tie positions which use that same record,
                # even if neither is one of the block positions.
                assert len({a, b}) == 1
                outcomes[1] += 1
            else:
                assert extra.isdisjoint({0, 1})
                outcomes[2] += 1
    assert all(outcomes)
    print("missed maximum, shared maximum, forced fold", outcomes)


if __name__ == "__main__":
    one_gate()
    two_gates()
