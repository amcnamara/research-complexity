"""Realize the address-restricted simulation on a refutation with reuse."""
from itertools import product


# Each clause is a tuple of signed, one-based literals.
# A derived line names its positive and negative premise, then the pivot.
proof = [((1, 2), None), ((-1, 2), None), ((2,), (0, 1, 1)),
         ((-2, 3), None), ((-2, -3), None), ((3,), (2, 3, 2)),
         ((-3,), (2, 4, 2)), ((), (5, 6, 3))]


def check(addresses, width):
    entries = {}
    nodes = 0
    expected = 0
    for line, (clause, rule) in enumerate(proof):
        scope = sorted(abs(x) for x in clause)
        project = lambda a: tuple(a[i-1] for i in scope)
        patterns = {project(a) for a in addresses}
        if rule is None:
            expected += len(patterns)
        else:
            pos, neg, pivot = rule
            assert pivot in proof[pos][0] and -pivot in proof[neg][0]
            combined = (set(proof[pos][0]) - {pivot}) | (set(proof[neg][0]) - {-pivot})
            assert combined == set(clause)
            expected += 2*len({(project(a), a[pivot-1]) for a in addresses}) - len(patterns)
        for key in patterns:
            entry = entries[line, key] = {}
            if not rule:
                nodes += 1
                continue
            choices = {a[pivot-1] for a in addresses if project(a) == key}
            nodes += len(choices) - 1
            for address in choices:
                nodes += 1
                for bit, child in enumerate((pos, neg)):
                    restricted = dict(zip(scope, key))
                    restricted[pivot] = address
                    subkey = tuple(restricted[j] for j in sorted(abs(x) for x in proof[child][0]))
                    assert (child, subkey) in entries
                    entry[address, bit] = child, subkey
    assert nodes == expected
    for a in addresses:
        for b in product((0, 1), repeat=3*width):
            read = lambda i: b[width*(i-1)+a[i-1]]
            node = (len(proof)-1, ())
            while True:
                clause, rule = proof[node[0]]
                assert all(read(abs(x)) == (x < 0) for x in clause)
                if not rule:
                    break
                i = rule[2]
                node = entries[node][a[i-1], read(i)]
    return len(addresses) * (1 << (3 * width)), nodes


if __name__ == "__main__":
    table = list(product(range(2), repeat=3))
    rows = [check([a for i, a in enumerate(table) if (mask >> i) & 1], 2)
            for mask in range(1, 1 << len(table))]
    assert rows[-1][1] > check([table[0], table[-1]], 2)[1]
    print(len(rows), "nonempty address sets,", sum(n for n, _ in rows), "input pairs")
