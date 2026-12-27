"""Finite controls for selecting exterior tests. The label is visible."""
from itertools import product


def check(tags, classes, blocks, width):
    # Binary blocks, one extra marker word. The marker holds both fields.
    words = range(1 << width)
    markers = list(product(range(tags), range(classes)))
    data = list(product(words, repeat=blocks))
    # Every local word is in the projection. All completions have equal blocks.
    yes = {(marker, (word,) * blocks) for marker in markers for word in words}

    def outside(row, p):
        return row[:p] + row[p + 1:]

    live = [{(m, outside(x, p)) for m, x in yes} for p in range(blocks)]

    def response(i, m, x, p):
        long = m == (i, p % classes)
        enabled = not long or (m, outside(x, p)) in live[p]
        return x[p] + 1 if enabled else 0

    switched = set()
    tests = 0
    for m in markers:
        image = set()
        for i in range(tags):
            for p in range(blocks):
                assert sum(z == (i, p % classes) for z in markers) == 1
                labels = {}
                for x in data:
                    key = outside(x, p), response(i, m, x, p)
                    answer = (m, x) in yes
                    assert labels.setdefault(key, answer) == answer
                    tests += 1
        for x in data:
            tag = m[0]
            answer = tuple(response(tag, m, x, p) for p in range(blocks))
            image.add(answer)
            switched.add((tag, answer))
            assert (0 not in answer and
                    (m, tuple(v - 1 for v in answer)) in yes) == ((m, x) in yes)
        # A filling fixes the whole marker. Count data outside rare blocks.
        hits = sum(p % classes == m[1] for p in range(blocks))
        normal = 1 << ((blocks - hits) * width)
        assert normal <= len(image) <= normal + blocks * len(words)**2
        print("tags, classes, marker, regular bound, image",
              tags, classes, m, normal, len(image))
    if classes == 1:
        assert len(switched) <= tags * (1 + blocks * len(words)**2)
        assert len(switched) < len(data)
    print("fixed-exterior tests", tests)


if __name__ == "__main__":
    check(4, 1, 6, 2)
    check(2, 2, 6, 2)
    check(2, 4, 8, 1)
