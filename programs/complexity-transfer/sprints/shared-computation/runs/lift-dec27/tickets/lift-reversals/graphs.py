"""Replay the three physical graphs and their forced local outputs."""
from collections import Counter
from itertools import product
from pairs import values, failed


def check(kind, tree=False):
    letters = {"PQ": "d", "PU": "cd", "mixed": "abcd"}[kind]
    constants = {"PQ": "ta", "PU": "t", "mixed": ""}[kind]
    words = frozenset(values(letters))
    root = (words, words)
    nodes = []

    def node(box, action):
        nodes.append((box, action))
        return len(nodes)-1

    def query(box, bit, on_zero, on_one):
        rows, cols = box
        r = frozenset(x for x in rows if bit in x)
        c = frozenset(y for y in cols if bit in y)
        first = on_zero((rows-r, cols))
        second = on_zero((r, cols-c))
        third = on_one((r, c))
        return node(box, (first, node((r, cols), (second, third))))

    def answer(label):
        return lambda box: node(box, label)

    def rs(box):
        return query(box, "d", answer("S"), answer("R"))

    if kind == "PQ":
        top = rs(root)
    elif kind == "PU":
        top = query(root, "c", rs, answer("Q"))
    else:
        selected = frozenset(x for x in words if "a" in x)
        def exit_d(box):
            return query(box, "d", answer("U"), answer("T"))

        if not tree:
            shared = exit_d((selected, selected))

        def read_a(label):
            end = exit_d if tree else lambda _: shared
            return lambda box: query(box, "a", answer(label), end)

        def when_b_zero(box):
            return query(box, "c", rs, read_a("Q"))

        top = query(root, "b", when_b_zero, read_a("P"))

    def possible(x, y):
        return failed((x & y) | set(constants))

    assert nodes[top][0] == root
    incoming = Counter()
    labels = Counter()
    for i, ((X, Y), action) in enumerate(nodes):
        assert X and Y
        if isinstance(action, str):
            labels[action] += 1
            assert all(action in possible(x, y) for x in X for y in Y)
        else:
            assert len(action) == 2 and all(j < i for j in action)
            incoming.update(action)
            assert all(any(x in nodes[j][0][0] and y in nodes[j][0][1]
                           for j in action) for x in X for y in Y)
    assert set(incoming) == set(range(top))
    assert len(nodes) == {"PQ": 5, "PU": 13, "mixed": 53 if tree else 43}[kind]
    if kind != "mixed" or tree:
        assert all(deg == 1 for deg in incoming.values())
    if kind == "mixed":
        if not tree:
            assert [j for j, deg in incoming.items() if deg > 1] == [shared]
            assert incoming[shared] == 3
        base = Counter(P=2, Q=4, R=4, S=8, T=1, U=2)
        assert labels == (base + Counter(T=2, U=4) if tree else base)
        # Construct one forced pair of private inputs per necessary sink.
        # For R,S keep a at zero. For T,U set b at one.
        masks = dict(P=("a", "b"), Q=("ab", "c"), R=("bc", "d"),
                     S=("bcd", ""), T=("", "abd"), U=("d", "ab"))
        for lab, (zeros, ones) in masks.items():
            witnesses = []
            for A in values(zeros):
                x = A | set(ones)
                y = (set(zeros)-A) | set(ones)
                assert possible(x, y) == {lab}
                for u, v in witnesses:
                    assert lab not in possible(x, v) or lab not in possible(u, y)
                witnesses.append((x, y))
            assert len(witnesses) == base[lab]
        patterns = [{"b"}, {"c"}, {"b", "c"}]
        for dx, dy in (({"d"}, {"d"}), ({"d"}, set()), (set(), {"d"})):
            good, alt = ("T", "R") if dx and dy else ("U", "S")
            matrix = [[int(possible(x | dx | {"a"}, y | dy | {"a"}) == {good})
                       for y in patterns] for x in patterns]
            assert matrix == [[1, 0, 1], [0, 1, 1], [1, 1, 1]]
            for x, y in ((patterns[0], patterns[1]), (patterns[1], patterns[0])):
                for u, v in product((set(), {"a"}), repeat=2):
                    expected = {alt, good} if u and v else {alt}
                    assert possible(x | u | dx, y | v | dy) == expected
    print(kind, "tree" if tree else "DAG", "nodes", len(nodes),
          "sinks", dict(sorted(labels.items())),
          "excess incoming", sum(d-1 for d in incoming.values()))


if __name__ == "__main__":
    for name in ("PQ", "PU", "mixed"):
        check(name)
    check("mixed", tree=True)
