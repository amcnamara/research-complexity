"""Check the transcript accounting with small, public lists and no decision machine."""
from collections import defaultdict
from itertools import combinations


def check(words, parts):
    height = (len(words)-1).bit_length()
    paths = {}
    replies = set()

    def branch(candidate, turn, answers, path):
        assert candidate
        if turn == len(parts):
            assert len(candidate) == 1
            paths[path] = (answers, True)
            return
        part = parts[turn]
        blocks = defaultdict(list)
        for x in candidate:
            blocks[x & part].append(x)
        order = sorted(blocks, key=lambda y: (-len(blocks[y]), y))
        order_map = {}
        for r, y in enumerate(order, 1):
            bits = format(r, "b")
            msg = "1" + "0" * (len(bits)-1) + bits
            assert r * len(blocks[y]) <= len(candidate)
            assert len(msg) == 2*r.bit_length()
            order_map[y] = msg
            replies.add(r)
            branch(blocks[y], turn+1, answers+(y,), path+msg)
        if len(order) < 1 << part.bit_count():
            paths[path+"0"] = (answers, False)
        tables[answers] = order_map

    tables = {}
    branch(words, 0, (), "")
    leaves = sorted(paths)
    assert not any(b.startswith(a) for a, b in zip(leaves, leaves[1:]))
    longest = max(map(len, leaves))
    assert longest <= 2*height+2*len(parts)
    for x in range(16):
        answers, path = (), ""
        for part in parts:
            y = x & part
            path += tables[answers].get(y, "0")
            if y not in tables[answers]:
                break
            answers += (y,)
        assert paths[path] == (answers, x in words)
    return len(leaves), longest == 2*height+2*len(parts), max(replies)


if __name__ == "__main__":
    n = leaves = equality = largest = 0
    for blocks in ((3, 12), (6, 9), (1, 2, 4, 8), (7, 8)):
        for size in range(1, 6):
            for targets in combinations(range(16), size):
                a, b, c = check(targets, blocks)
                n += 1
                leaves += a
                equality += b
                largest = max(largest, c)
    print("protocols", n, "inputs", 16*n, "leaves", leaves,
          "tight costs", equality, "largest rank", largest)
