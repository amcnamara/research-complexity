"""Hour 9. Exhaust conditional laws under reordering, concentrated repeats and feedback."""
from collections import Counter, defaultdict
from itertools import product
from math import log2, isclose


def entropy(rows):
    return sum(c / len(rows) * log2(len(rows) / c) for c in Counter(rows).values())


def project(rows, indices):
    return [tuple(row[j] for j in indices) for row in rows]


def variation(rows, indices):
    freq = Counter(project(rows, indices))
    return sum(max(0, c / len(rows) - 2.0 ** -len(indices)) for c in freq.values())


def verify(keys, choose, cap, size):
    n = 8
    by_name = defaultdict(list)
    names = []
    for z in product(range(2), repeat=n):
        raw = tuple(z[i] ^ z[j] for i, j in keys)
        name = choose(raw)
        names.append(name)
        by_name[name].append(z)
    mean = 0
    records = 0
    for word, group in by_name.items():
        freq = Counter(j for i in word for j in keys[i])
        heavy = sorted(j for j in freq if freq[j] > cap)
        light = [j for j in range(n) if j not in heavy]
        cells = defaultdict(list)
        for z in group:
            cells[tuple(z[j] for j in heavy)].append(z)
        for rows in cells.values():
            records += 1
            deficits = {}
            prefix = []
            for j in light:
                before = entropy(project(rows, prefix))
                prefix.append(j)
                deficits[j] = 1 + before - entropy(project(rows, prefix))
            loss = sum(deficits.values())
            mean += len(rows) * loss / 2**n
            square = linear = 0
            for start in range(0, len(word), size):
                part = word[start:start + size]
                selected = {j for i in part for j in keys[i]} & set(light)
                tv = variation(rows, sorted(selected))
                assert tv**2 <= sum(deficits[j] for j in selected) + 1e-10
                square += len(part) * tv**2
                linear += len(part) * tv
                # Two distinct pairs always separate in at least one bank.
                for i in set(part):
                    if set(keys[i]) <= selected:
                        assert any(all(j not in keys[k] for k in set(part) - {i})
                                   for j in keys[i])
            assert linear**2 <= len(word) * square + 1e-10
            assert square <= size * cap * loss + 1e-10
    assert mean <= entropy(names) + 1e-10
    return records


def main():
    menus = [
        lambda x: tuple(range(8)),
        lambda x: tuple(sorted(range(8), key=x.__getitem__)),
        lambda x: (x[0],) * 5 + (2, 3, 6),
        lambda x: tuple(i if x[i] else 7 - i for i in range(8)),
        lambda x: (x[0] + 2*x[2], 7, 6, 5) * 2,
    ]
    records = tests = 0
    for step, offset in product((1, 3), range(4)):
        keys = [(i % 4, 4 + (step * (i % 4) + offset + i//4) % 4) for i in range(8)]
        for choose, cap, size in product(menus, (1, 2, 3, 4, 8), (1, 2)):
            records += verify(keys, choose, cap, size)
            tests += 1
    # Select the first zero if possible. Perfectly fair before selection.
    rows = list(product(range(2), repeat=8))
    assert isclose(sum(all(z) for z in rows) / len(rows), 1/256)
    assert sum(z[z.index(0) if 0 in z else 0] for z in rows) == 1
    print(tests, "experiments,", records, "conditional records, selected one rate 1/256")


if __name__ == "__main__":
    main()
