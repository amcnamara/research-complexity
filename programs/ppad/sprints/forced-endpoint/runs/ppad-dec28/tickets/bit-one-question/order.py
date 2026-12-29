"""Finite checks of the parallel cases and two consecutive fresh changes."""
from itertools import combinations, product


def columns():
    cases = [0] * 3
    mixed = 0
    total = 0
    for d0, d1, e0, e1, q in product((0, 1), repeat=5):
        d, e = (d0, d1), (e0, e1)
        for reachable in ((0,), (1,), (0, 1)):
            total += 1
            actual = {(e if q else d)[z] for z in reachable}
            if len(actual) > 1:
                continue
            mixed += len(reachable) == 2
            changes = any(e[z] != d[z] for z in reachable)
            if d0 == d1:
                cases[0] += 1
                base = (d0, d0)
                hit = q and changes
            elif e0 == e1:
                cases[1] += 1
                base = (1 - e0, 1 - e0)
                hit = q or any(d[z] == e0 for z in reachable)
            else:
                cases[2] += 1
                assert len(reachable) == 1
                base = d
                hit = q and changes
            assert len({base[z] for z in reachable}) == 1
            assert {base[z] ^ hit for z in reachable} == actual
    print("parallel profiles, valid per case, mixed", total, cases, mixed)
    assert (total, sum(cases), mixed) == (96, 80, 16)


def up_to(cells, bound):
    for size in range(bound + 1):
        yield from map(frozenset, combinations(cells, size))


def replay(size):
    # X0, X1, Y.  Only X may be empty on the auxiliary blank.
    banks = [{(bank, i) for i in range(size)} for bank in range(3)]
    cells = sorted(set.union(*banks))
    first = second = seen = 0
    for fixed in up_to(cells, 2):
        for default in (0, 1):
            b = 1 - default
            choices = banks[b] - fixed
            assert choices
            for x in choices:
                first += 1
                assert not ({x} & fixed)
                for accepted in up_to(cells, 1):
                    marks = banks[2] - fixed - accepted
                    assert marks
                    for y in marks:
                        second += 1
                        seen += x in accepted
                        # The positive witness may have read the new X cell.
                        assert ({x, y} & fixed) == set()
                        assert ({x, y} & accepted) == ({x} & accepted)
                        assert default ^ 1 == b
                        assert default ^ 1 != (b ^ 1)
    print("first changes, replays, positive paths reading X", first, second, seen)
    assert seen > 0
    # Equality in the bound need not leave an uninspected cell.
    assert not banks[2] - set(sorted(banks[2])[:2]) - set(sorted(banks[2])[2:])


if __name__ == "__main__":
    columns()
    replay(4)
