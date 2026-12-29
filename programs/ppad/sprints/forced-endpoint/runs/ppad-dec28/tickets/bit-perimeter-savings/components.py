"""All components in the perimeter pairing example, including reversed copies."""
from collections import Counter
from itertools import combinations


def check(m, tiles):
    assert m >= 6 and m % 2 == 0 and tiles >= 2
    # The first port of X is the exterior entrance in boundary order.
    ports = {"X": {0: 1, 1: -1, 2: -1}, "Y": {1: 1, 2: 1},
             "A": {3: -1}, "B": {3: 1}}
    present, edges = set(), []
    copies = {box: [s for n in range(1, len(ps)+1) for s in combinations(ps, n)]
              for box, ps in ports.items()}

    def join(a, b, sign):
        edges.append((a, b) if sign == 1 else (b, a))

    source = "source"
    for box, tags in copies.items():
        for tag in tags:
            rev = 1 if len(tag) % 2 else -1
            for port, sign in ports[box].items():
                v = (box, tag, port)
                present.add(v)
                if tag == (port,):
                    if port == 0:
                        join(source, v, 1)
                    elif sign == -1:
                        join(v, ("Y" if box == "X" else "B", tag, port), 1)
                elif port in tag:
                    partner = tuple(i for i in tag if i != port)
                    join((box, partner, port), v, rev*sign)

    # Every participating block sees one direction only. No local rank pair.
    block = {}
    for y in range(1, m-1):
        for x in range(1, m-1, 2):
            for u in range(tiles):
                for j, z in ((x, -1), (x+1, 1)):
                    assert block.setdefault((j, y), z) == z
                for tag in copies["X"]:
                    a = ("X", tag, (x, y, u))
                    b = ("X", tag, (x+1, y, u))
                    present.update((a, b))
                    join(a, b, 1 if len(tag) % 2 else -1)

    assert Counter(v for edge in edges for v in edge) == Counter(present | {source})
    assert (source, ("X", (0,), 0)) in edges
    correct = set()
    for v in present:
        box, tag, _ = v
        vote = (box in ("Y", "B")) ^ (ports[box][tag[0]] < 0)
        flip = box == "X" and tag[0] == 0
        assert vote ^ flip
        if flip:
            correct.add(v)
    k = (m-2)**2*tiles//2
    assert len(present) == 14*k+29
    assert len(correct) == 8*k+12
    assert len(block) == (m-2)**2
    print(m, tiles, k, len(present), len(correct), len(correct)-1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("blocks/side, tiles/block side, pairs, answers, flips, detached flips")
    for size in ((6, 2), (8, 4), (16, 8), (32, 16)):
        check(*size)
