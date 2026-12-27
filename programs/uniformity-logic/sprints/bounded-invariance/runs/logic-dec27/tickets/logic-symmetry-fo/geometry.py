"""Controls for the three-name grid. All orders are given explicitly."""

from itertools import permutations, product
import re

from grid import Grid


def block(bits):
    # Construct the E-visit order, independently of the formula generator.
    body = []
    for j, flag in enumerate(bits):
        p = 3 * j + 3
        triple = [p, p+2, p+1] if flag else [p+2, p+1, p]
        body[:0] = triple
    return [0, 1] + body + [2]


def model(words, wraps=None):
    """Rows of cell words, with boundary bits supplied here. Numeric rank is
    column major. wraps lists the target row for each nonfinal row end."""
    rows, cols = len(words), len(words[0])
    k = 3 * (4 + len(words[0][0])) + 3
    paths = []
    edges = set()
    for i, row in enumerate(words):
        assert len(row) == cols
        seq = []
        for j, word in enumerate(row):
            bits = [j == 0, j+1 == cols, i == 0, i+1 == rows] + list(word)
            base = (j * rows + i) * k
            seq.extend(base + u for u in block(bits))
        assert len(seq) == cols*k
        paths.append(seq)
        edges.update(zip(seq, seq[1:]))
    if wraps is None:
        wraps = range(1, rows)
    for i, j in enumerate(wraps):
        edges.add((paths[i][-1], paths[j][0]))
    return k*rows*cols, edges


def swap(edges, i=0, j=1):
    def flip(x):
        return j if x == i else i if x == j else x
    return {(flip(a), flip(b)) for a, b in edges}


def check_text(sentence):
    """Parse the emitted syntax. Check scopes and recover term endpoints.
    Every quantifier introducing a composition must bind the third name."""
    text = sentence.text()
    tokens = iter(re.findall(r"exists|and|or|not|[xyzE(),<=]", text))
    assert re.sub(r"exists|and|or|not|[xyzE(),<=]|\s", "", text) == ""

    def take(*items):
        for item in items:
            assert next(tokens) == item

    def parse(term, i, j):
        if term.op == "edge":
            take("E", "(", i, ",", j, ")")
        elif term.op in ("diag", "lt", "all"):
            take("(", i, "<" if term.op == "lt" else "=",
                 i if term.op == "all" else j, ")")
        elif term.op == "rev":
            parse(term.args[0], j, i)
        elif term.op == "comp":
            take("(", "exists")
            z = next(tokens)
            assert {i, j, z} == set("xyz")
            take("(")
            parse(term.args[0], i, z)
            take("and")
            parse(term.args[1], z, j)
            take(")", ")")
        else:
            take("(")
            parse(term.args[0], i, j)
            take("or" if term.op == "union" else "and")
            if term.op == "diff":
                take("not")
            parse(term.args[1], i, j)
            take(")")

    take("(")
    for number, (_, positive, term) in enumerate(sentence.rules):
        if number:
            take("and")
        if not positive:
            take("not")
        take("(", "exists", "x", "(", "exists", "y")
        parse(term, "x", "y")
        take(")", ")")
    take(")")
    assert next(tokens, None) is None
    return len(text)


def check():
    for b in range(1, 10):
        for bits in product((0, 1), repeat=b):
            seq = block(bits)
            assert sorted(seq) == list(range(3*b+3)) and seq[-1] == 2
            assert [i for i, j in zip(seq, seq[1:]) if j == i+1] == [0]

    grid = Grid(4)
    assert grid.violations(0, [])
    cases = 0
    for rows in range(1, 6):
        for cols in (1, 2, 3):
            area = [[[] for _ in range(cols)] for _ in range(rows)]
            n, edges = model(area)
            assert not grid.violations(n, edges)
            assert grid.violations(n, swap(edges))
            for perm in permutations(range(1, rows)):
                n, test = model(area, perm)
                failed = grid.violations(n, test)
                # Every nonidentity bijection of wraps passes all OTHER rules.
                assert failed == (set() if sorted(perm) == list(perm) else {"wrap"})
                cases += 1

    n, edges = model([[[]]])
    for i in range(n):
        for j in range(n):
            assert grid.violations(n, edges ^ {(i, j)})

    # Check malformed comparisons, and confirm the two descriptions of a swap.
    order = {(i, j) for i in range(n) for j in range(i+1, n)}
    assert not grid.violations(n, edges, order)
    assert grid.violations(n, edges, swap(order)) == grid.violations(n, swap(edges))
    assert "irreflexive" in grid.violations(n, edges, order | {(2, 2)})
    assert "comparable" in grid.violations(n, edges, order - {(0, 1)})
    cycle = (order - {(0, 2)}) | {(2, 0)}
    assert "transitive" in grid.violations(n, edges, cycle)

    # A separate directed cycle, one extra isolated element and a partial block.
    assert grid.violations(2*n, edges | {(n+i, n+(i+1) % n) for i in range(n)})
    assert grid.violations(n+1, edges)
    assert grid.violations(n-1, {(a,b) for a,b in edges if max(a,b) < n-1})
    print(f"1022 block words, {cases} wrap permutations, {n*n} single edge toggles")
    print(f"Grid(4) text checked, {check_text(grid)} characters")


if __name__ == "__main__":
    check()
