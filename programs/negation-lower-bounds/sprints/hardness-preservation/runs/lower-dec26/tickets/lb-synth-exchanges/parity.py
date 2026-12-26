"""A fixed family of cycle covers. Test the common cut for single switches."""
from collections import Counter
from itertools import product
from lanes import parts


def control(m):
    # Root, two three-label branches, then state j at each level 0,...,m.
    def state(i, j):
        return 7+2*i+j

    def arc(x, y):
        return 2*x, 2*y+1

    n = 7+2*(m+1)
    fixed = {arc(x, x) for x in range(1, n)}
    marks = {}
    for j in (0, 1):
        u = 1+3*j
        fixed.update((arc(0, u), arc(u+2, state(0, 0)), arc(state(m, j), 0)))
        marks[arc(u, u+1)] = marks[arc(u+1, u+2)] = (0, j)
        for i, x in product(range(m), range(2)):
            marks[arc(state(i, j), state(i+1, j ^ x))] = (i+1, x)
    assert set(Counter(marks.values()).values()) == {2}
    assert len(set(marks.values())) == 2*m+2
    assert max(Counter(z for e in fixed | set(marks) for z in e).values()) <= 3
    seen = {}
    for word in product(range(2), repeat=m+1):
        start = 1+3*word[0]
        steps = [0, start, start+1, start+2, state(0, 0)]
        bit = 0
        for i, x in enumerate(word[1:]):
            bit ^= x
            steps.append(state(i+1, bit))
        cover = {arc(x, y) for x, y in zip(steps, steps[1:]+[0])}
        cover.update(arc(x, x) for x in range(n) if x not in steps)
        assert cover <= fixed | set(marks) and len(cover) == n
        assert len({x for e in cover for x in e}) == 2*n
        labels = [marks[e] for e in cover if e in marks]
        assert set(labels) == set(enumerate(word)) and labels.count((0, word[0])) == 2
        seen[word] = cover
    edges = total = 0
    for word, A in seen.items():
        for i in range(m+1):
            if word[i]:
                continue
            other = word[:i]+(1,)+word[i+1:]
            delta = A ^ seen[other]
            # With unique covers there is one cycle in the difference.
            blocks = list(parts(delta))
            assert len(blocks) == 1
            assert set(Counter(z for e in delta for z in e).values()) == {2}
            assert (1 in blocks[0]) == (i != 0)
            if i:
                edges += 1
            total += 1
    return len(seen), total, edges


if __name__ == "__main__":
    print("covers, single switches, switches through the right root",
          tuple(map(sum, zip(*(control(m) for m in range(1, 11))))))
