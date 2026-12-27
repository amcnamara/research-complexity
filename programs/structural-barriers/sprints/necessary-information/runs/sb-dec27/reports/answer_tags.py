"""Finite checks for answer_tags.md. A row entry is (supplier mask, answer)."""

from itertools import combinations_with_replacement, product


def feasible(rows, words, suppliers, group):
    """Direct product closure, trying one common word per supplier and observer."""
    union = [0] * len(words[0])
    for y, row in enumerate(rows):
        if group >> y & 1:
            for z, (mask, _) in enumerate(row):
                union[z] |= mask
    for y, row in enumerate(rows):
        if not group >> y & 1:
            continue
        for x in range(suppliers):
            required = [(z, a) for z, (m, a) in enumerate(row)
                        if m and union[z] >> x & 1]
            if not any(all(w[z] == a for z, a in required) for w in words):
                return False
    return True


def witnesses(rows, words, suppliers):
    """Choose one provider of a conflicting requirement for each word."""
    for y, row in enumerate(rows):
        for x in range(suppliers):
            providers = []
            for word in words:
                providers.append([i for i, other in enumerate(rows)
                                  if any(m and a != word[z] and other[z][0] >> x & 1
                                         for z, (m, a) in enumerate(row))])
            for choices in product(*providers):
                yield (1 << y) | sum(1 << i for i in set(choices))


def exhaustive():
    absent = (0, 0)
    entries = [absent, *product(range(1, 4), range(2))]
    instances = groups = triples = 0
    for words in product(list(product(range(2), repeat=2)), repeat=2):
        profiles = [r for r in product(entries, repeat=2) if feasible([r], words, 2, 1)]
        for rows in combinations_with_replacement(profiles, 3):
            edges = set(witnesses(rows, words, 2))
            assert all(2 <= e.bit_count() <= 3 for e in edges)
            instances += 1
            triples += edges == {7}
            for group in range(1, 8):
                assert feasible(rows, words, 2, group) == all(
                    group & e != e for e in edges)
                groups += 1
    print(f"{instances} instances, {groups} groups, {triples} triple-only obstructions")
    # With just two suppliers, the other supplier sees all extra questions.
    assert triples == 0


def sharp(k):
    words = [tuple(int(i == j) for j in range(k)) for i in range(k)]
    rows = [tuple((1 << j, 0) for j in range(k))]
    rows.extend(tuple(((1 << k) if j == i else 0, 0) for j in range(k))
                for i in range(k))
    full = (1 << (k + 1)) - 1
    assert not feasible(rows, words, k + 1, full)
    assert all(feasible(rows, words, k + 1, full ^ (1 << i)) for i in range(k + 1))
    assert set(witnesses(rows, words, k + 1)) == {full}
    forced = [[(0, 0)] * k] + [[(1, bit) for bit in word] for word in words]
    assert feasible(forced, words, 1, full)
    print(f"K={k} minimal obstruction size {k + 1}")


if __name__ == "__main__":
    exhaustive()
    for size in (2, 4, 8):
        sharp(size)
