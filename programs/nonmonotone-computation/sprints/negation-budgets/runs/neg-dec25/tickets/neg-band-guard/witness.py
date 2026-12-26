"""Finite control for witness.md. Fixed 4-by-4 cycle with two slots per row."""
from itertools import combinations, permutations, product

n, a, b, d = 36, 18, 20, 2
full, Q = (1 << n) - 1, (1 << b) - 1
bits = [1 << i for i in range(n)]
edges = [(i, (i + j) % 4) for i in range(4) for j in range(2)]
blocks = [[], []]
for h, block in enumerate(blocks):
    for symbol, slots in enumerate(product(range(3), repeat=2)):
        if 2 in slots:
            continue
        indices = {2 * (2 * h + j) + slot for j, slot in enumerate(slots)}
        right = {edges[i][1] for i in indices}
        if len(right) == 2:
            block.append((1 << (9 * h + symbol), right, indices))


def guard(word):
    if word & ~Q:
        return True
    absent = [[right for bit, right, _ in block if not word & bit] for block in blocks]
    compatible = any(not l & r for l in absent[0] for r in absent[1])
    return not (all(absent) and compatible)


# More than two omissions cannot contain a low word of weight at least a.
# Outside coordinates are interchangeable. Test one representative per orbit.
inputs = []
for k in range(d + 1):
    for missing in combinations(bits[:b], k):
        for extra in range(k + 1):
            inputs.append((Q ^ sum(missing)) | sum(bits[b:b + extra]))
assert all(a <= x.bit_count() <= b for x in inputs)
low = [x for x in inputs if not guard(x)]
assert len(low) == 2 and all(x.bit_count() == a for x in low)
assert all(not ((Q ^ x) >> 18) for x in low)  # no fillers omitted
risky = {x: sum(bit for bit in bits if guard(x | bit)) for x in low}
tests = found = 0
for z in range(1 << len(edges)):
    on = {i for i in range(len(edges)) if (z >> i) & 1}
    pairs = {edges[i] for i in on}
    perfect = any(all((i, j) in pairs for i, j in enumerate(perm))
                  for perm in permutations(range(4)))
    available = sum(bit for block in blocks for bit, _, needed in block if needed <= on)
    mandatory = Q ^ available

    def B(word):
        return (word & mandatory) == mandatory

    def A(word):
        return guard(word) and B(word)

    for x in inputs:
        delete = sum(bit for bit in bits if B(x & ~bit))
        insert = sum(bit for bit in bits if A(x | bit))
        direct = any(not (u & ~x) and B(u) for u in low)
        singleton = any(not (u & ~x) and (u | delete) == full
                        and not (risky[u] & ~insert) for u in low)
        assert direct == singleton
        repaired = A(x) or (B(x) and not guard(full ^ insert))
        assert repaired == B(x)
        if x == Q:
            assert delete & Q == available and insert == full and A(x) and B(x)
            assert direct == perfect
            found += int(direct)
        tests += 1
assert found == 31  # two disjoint matchings, each extends in 16 ways
print(f"{tests} reply tests, {len(inputs)} input representatives, "
      f"{found}/256 subgraphs with a witness at Q")
