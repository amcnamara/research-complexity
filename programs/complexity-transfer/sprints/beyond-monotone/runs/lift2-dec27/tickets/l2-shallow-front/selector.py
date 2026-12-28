"""Check disjoint address decoding with arbitrary damaged address responses."""
from itertools import product


def verify():
    # Length seven, eight words of distance four.
    labels = [tuple((i & j).bit_count() % 2 for j in range(1, 8)) for i in range(8)]
    patterns = [tuple(None if i == t else x for i, x in enumerate(label))
                for t, label in enumerate(labels)]
    assert all(any(x is not None and y is not None and x != y
                   for x, y in zip(p, q)) for p in patterns for q in patterns if p != q)
    indices = (1 << 10) - 1
    cases = 0
    for t, wanted in enumerate(patterns):
        for damaged, data, competitor in product(range(indices + 1), (0, 1), (0, 1)):
            # Give intact high groups different missing indices.
            masks = [(damaged if x is None else (indices ^ (1 << i)) if x else 0)
                     for i, x in enumerate(wanted)]
            address = tuple(bool(m) for m in masks)
            sources = []
            for a, pattern in enumerate(patterns):
                acc = (indices ^ (1 << 8) if data else 0) if t == a else (
                    indices if competitor else 0)
                for i, x in enumerate(pattern):
                    if x == 0 and address[i]:
                        acc = 0
                    if x == 1:
                        acc &= masks[i]
                if acc:
                    sources.append(a)
            assert sources == ([t] if data else [])
            cases += 1
    print("selector responses", cases)


if __name__ == "__main__":
    verify()
