"""Finite regression checks of the synthetic examples, independent of Lean."""
from collections import Counter
from itertools import combinations, product
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def answers(s, p):
    assert p[0] == 0 and s[0] and p[s[0]] == 0
    edges = {(u, v) for u, v in enumerate(s) if p[v] == u}
    return ({u for u, _ in edges} ^ {v for _, v in edges}) - {0}


def embeddings():
    # All two-bit proposal pairs with a valid source, including isolates.
    count = 0
    maps = list(product(range(4), repeat=4))
    for s, p in product(maps, repeat=2):
        if not (s[0] and p[0] == p[s[0]] == 0):
            continue
        count += 1
        old = answers(s, p)
        assert answers(s + s, p + p) == old
        for mask in (1, 2):
            if mask & s[0]:
                red_s = [4] * 4 + [4 + y for y in s]
                red_p = [0] * 4 + [
                    0 if (s[p[x]] ^ x) & mask else 4 + p[x] for x in range(4)
                ]
                assert answers(red_s, red_p) == {4 + u for u in old}
    assert count == 3072
    print("Two-bit valid pairs:", count)


def swaps():
    s, p = list(range(8)), list(range(8))
    s[0], p[4], s[5], p[6] = 4, 0, 6, 5
    assert answers(s, p) == {4, 5, 6}
    queries, replies = set(), []
    for order in ((0, 1, 2), (1, 0, 2), (2, 1, 0)):
        def swap(x):
            bits = f"{x:03b}"
            return int("".join(bits[i] for i in order), 2)

        q = tuple(tuple(swap(f[swap(x)]) for x in range(8)) for f in (s, p))
        queries.add(q)
        # Evaluate the same existential completion on all three tables.
        replies.append(int(any(x >= 4 for x in answers(*q))))
    assert len(queries) == 3 and replies == [1, 1, 1]
    assert s[7] == p[7] == 7 and 7 not in answers(s, p)
    print("Swap outputs:", replies, "loop: 111")


def block(z, x):
    high, low = divmod(x, 2)
    return (2 * high + (1 - high), 2 * high, low)[z]


def cover(r):
    # Check the first few covering numbers by direct incidence counts.
    words = list(product(range(3), repeat=r))
    boxes = [{z for z in words if all(a != b for a, b in zip(z, x))} for x in words]
    target = set(words)
    for size in range(1, 6):
        if any(set.union(*part) == target for part in combinations(boxes, size)):
            return size
    raise AssertionError("small cover bound")


def tagged(s, p, e):
    # Two marker coordinates suffice to exhaust the marker edge cases here.
    n = len(s)
    for i, j in combinations(range(n.bit_length() - 1), 2):
        for row in range(16):
            def label(x):
                arg = 2 * ((x >> i) & 1) + ((x >> j) & 1)
                return ((row >> arg) ^ row) & 1

            def vertex(x, y):
                return 4 * (label(x) * n + x) + y

            want = {vertex(x, 0) for x in e}
            for marker in range(4):
                new_s = [vertex(s[(u//4) % n], u & marker) for u in range(8*n)]
                new_p = [vertex(p[(u//4) % n], 0) for u in range(8*n)]
                assert answers(new_s, new_p) == want


def boxes(r):
    n = 4**r
    words = list(product(range(4), repeat=r))

    def pack(x):
        return sum(y * 4**i for i, y in enumerate(reversed(x)))

    def varying(g):
        # Each entry is the mask of output bits changed by one input flip.
        return [sum(1 << j for j in range(2*r+2)
                    if any((g[x] ^ g[x ^ (1 << j)]) & (1 << k) for x in range(4*n)))
                for k in range(2*r+2)]

    families = []
    for z in product(range(3), repeat=r):
        a = pack([int(j == 0) for j in z])
        g = [pack([block(i, u) for i, u in zip(z, x)]) for x in words]
        # High tags are (colour, phase). The predecessor payload uses phase only.
        s = [2*n + a] * (2*n) + [3*n + x for x in range(n)] * 2
        p = [0] * n + g + [0] * n + [2*n + y for y in g]
        e = answers(s, p)
        valid = {pack(x) for x in product(range(3), repeat=r)
                 if all(i != j for i, j in zip(x, z))}
        assert e == {tag*n+x for tag in (2, 3) for x in valid} - {2*n+a}
        assert len(e) == 2**(r+1)-1 and s[s[0]] in e
        assert all(mask.bit_count() <= 2 for mask in varying(s) + varying(p))
        families.append(e)
        if r == 1:
            tagged(s, p, e)
    assert all(u & v for u, v in combinations(families, 2))
    loads = Counter(x for e in families for x in e)
    assert max(loads.values()) == 2**r
    if r == 1:
        # Every Boolean function on the union, including non-coordinate ones.
        labels = sorted(loads)
        for bits in product(range(2), repeat=len(labels)):
            f = dict(zip(labels, bits))
            assert set.intersection(*[{f[x] for x in e} for e in families])
    print("Blocks, graphs, max label load:", r, len(families), max(loads.values()))


def lean():
    here = Path(__file__).resolve().parent
    root = next(d for d in here.parents if (d/"GOAL.md").is_file())
    cmd = [Path.home()/".elan/bin/lean", "--root=" + str(here),
           "--trust=0", "-DwarningAsError=true"]
    with TemporaryDirectory() as d:
        env = dict(os.environ, LEAN_PATH=d)
        for module in ("Colour", "Observations"):
            out = ["-o", Path(d)/"Colour.olean"] if module == "Colour" else []
            subprocess.run([*cmd, *out, here/f"{module}.lean"],
                           env=env, cwd=root/"lean", check=True)


if __name__ == "__main__":
    embeddings()
    swaps()
    for length in range(1, 5):
        boxes(length)
    numbers = [cover(j) for j in range(4)]
    assert numbers == [1, 2, 3, 5]
    # Pinned example in sb-dec27/sb-residues/eight.md.
    centres = ("2222", "2210", "2101", "1012", "1020", "0122", "0110", "0201")
    for omitted in product("012", repeat=4):
        assert any(all(x != z for x, z in zip(c, omitted)) for c in centres)
    assert (3 * numbers[-1] + 1) // 2 == len(centres)
    print("Covering numbers:", numbers + [len(centres)])
    if "--lean" in sys.argv:
        lean()
