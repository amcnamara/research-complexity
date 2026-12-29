"""No one vertex suffices after a common valid face address is supplied."""

from itertools import product

from flip import WIDTH, audit

HEIGHT = 9
GIVEN = (3, 6, 0)
OTHER = (4, 6, 1)


def instance(bit, shifted_inlet, rotation):
    table = {(3, 0): 0, (4, 0): 1}
    if shifted_inlet:
        table[4, 1] = 1
        if bit:
            table[3, 1] = table[4, 2] = 0
    elif bit:
        table[4, 1] = 0

    core = {(4, 6): bit, (4, 7): 1-bit}
    for p in product(range(3, 6), range(5, 9)):
        table[p] = (core.get(p, 2) + rotation) % 3
    return table


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    inputs = {0: [], 1: []}
    for bit, shifted, rotation in product((0, 1), (0, 1), range(3)):
        table = instance(bit, shifted, rotation)
        _, degree, answers, _ = audit(HEIGHT, table, True)
        bottom = (4, shifted, 1) if bit else (3, 0, shifted)
        assert answers == {
            bottom: (bit, 1), GIVEN: (0, 1-2*bit), OTHER: (1, 2*bit-1)
        }
        assert degree[1] == 3*bit-1
        assert all((side ^ (sign < 0)) == bit for side, sign in answers.values())
        inputs[bit].append(table)

    sites = list(product(range(WIDTH+1), range(HEIGHT+1)))
    for p in sites:
        possible = [{table.get(p, 2) for table in inputs[b]} for b in (0, 1)]
        assert possible[0] & possible[1], p

    # Ordered first two corners of GIVEN. Their joint replies distinguish.
    replies = [{(table[3, 6], table[4, 6]) for table in inputs[b]} for b in (0, 1)]
    assert replies[0].isdisjoint(replies[1])
    print("12 promised inputs, 36 answers, one common address")
    print(len(sites), "of", len(sites), "individual probes have overlapping replies")
    print("disjoint pairs:", sorted(replies[0]), sorted(replies[1]))


if __name__ == "__main__":
    main()
