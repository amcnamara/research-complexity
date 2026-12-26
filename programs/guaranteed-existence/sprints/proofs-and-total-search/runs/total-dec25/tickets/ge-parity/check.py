"""Exact checks of the signed residual test. No imports outside the standard library."""

from collections import Counter
from itertools import product


def apply(block, x):
    """Two consecutive three-bit rows, with the low row giving the low bit."""
    return ((block & x).bit_count() % 2) + 2 * (((block >> 3) & x).bit_count() % 2)


def contrast(x, r):
    return ((-3, 1, 1, 1) if x == 0 else (1, -1, 0, 0))[r]


def check_free_block():
    # Each possible nonzero tag difference, offset and local contrast.
    for diff, offset, x in product(range(1, 8), range(4), range(8)):
        outputs = [offset ^ apply(block, diff) for block in range(64)]
        assert Counter(outputs) == {0: 16, 1: 16, 2: 16, 3: 16}
        assert sum(contrast(x, r) for r in outputs) == 0
    print("free block: 224 cases")


def check_two_sites():
    # Evaluate D directly, then sum it separately on every valid (tag, residual).
    tags = list(product(range(8), repeat=2))
    masses, sizes = Counter(), Counter()
    input_count = flux = leaf_count = 0
    output_kinds = Counter()
    for a, c in product(range(64), repeat=2):
        images = [(apply(a, v), apply(c, u)) for u, v in tags]
        n = min(i for i in range(1, 8) if apply(c, i) == 0)
        for b, d in product(range(4), repeat=2):
            input_count += 1
            dual = 1
            valid, marked = {}, []
            for (u, v), (f, g) in zip(tags, images):
                r, s = b ^ f, d ^ g
                dual -= contrast(u, r) * contrast(v, s)
                if bool(u) != bool(r) and bool(v) != bool(s):
                    valid[u, v] = r, s
                    if u in (0, n) and v in (0, 1):
                        marked.append((u, v))
            assert len(valid) % 2 == 1
            flux += dual
            for tag, residual in valid.items():
                masses[tag, residual] += dual
                sizes[tag, residual] += 1

            # A source and sink off the distinguished path are both legal answers.
            (w,) = marked
            root = ("root",)
            edges = [(root, (w, 0)), ((w, 1), (w, 2))]
            incoming = Counter(y for _, y in edges)
            outgoing = Counter(x for x, _ in edges)
            assert outgoing[root] == 1 and incoming[root] == 0
            assert max(incoming.values()) == max(outgoing.values()) == 1
            balance = 0
            for vertex in (incoming.keys() | outgoing.keys()) - {root}:
                tag, copy = vertex
                sign = incoming[vertex] - outgoing[vertex]
                assert sign == (1, -1, 1)[copy]
                u, v = tag
                # Independent direct check of complementary support.
                assert ((u == 0) == (b != apply(a, v)))
                assert ((v == 0) == (d != apply(c, u)))
                balance += sign
                output_kinds[sign] += 1
            assert balance == 1
            leaf_count += len(valid)

    assert flux == input_count == 2**16
    assert len(masses) == len(sizes) == 100
    assert set(sizes.values()) == {2**12} and set(masses.values()) == {0}
    assert output_kinds == {1: 2 * input_count, -1: input_count}
    print(f"two sites: {input_count} inputs, {leaf_count} valid tag occurrences")
    print(f"D total {flux}, zero on all {len(masses)} valid zero-row transcripts")
    print(f"sinks {output_kinds[1]}, extra sources {output_kinds[-1]}")


if __name__ == "__main__":
    check_free_block()
    check_two_sites()
