"""Structural checks of matching.md. Run with python3 -B controls.py."""
from itertools import combinations, islice, permutations, product
from math import factorial
from pathlib import Path
from runpy import run_path


class Format:
    def __init__(self, q):
        assert q > 0
        r = 1
        while factorial(r) < q:
            r += 1
        self.k, self.l = r+3, r+1
        self.scale = self.k+self.l
        self.codes = tuple(islice(permutations(range(1, r+1)), q))
        self.letters = {v: a for a, v in enumerate(self.codes)}

    def encode(self, letters, second):
        """Build the perfect matching on ranks from a normalized text."""
        n = len(letters)
        assert n and sorted(second) == list(range(n))
        m = [None]*(self.scale*n)

        def link(i, j):
            assert i != j and m[i] is None and m[j] is None
            m[i], m[j] = j, i

        for j, point in enumerate(second):
            x, y = self.k*point, self.k*n+self.l*j
            link(x, x+1)
            link(x+2, y)
            for i, offset in enumerate(self.codes[letters[point]]):
                link(x+3+i, y+offset)
        assert None not in m
        return tuple(m)

    def guard(self, m, *, suffix=True, align=True):
        """m is the mate of each rank after testing the graph axioms.
        Compute the term definitions from m, without assuming a block count.
        Return the labelled points and both interpreted successor relations.
        """
        k, l = self.k, self.l
        size = len(m)
        a = [i for i, mate in enumerate(m) if i+1 == mate]
        if not a or a[-1] + k > size:
            return None
        b = [m[x+2] for x in a]  # second starts in first-point order
        if max(b) + l > size:
            return None
        left = {x+i for x in a for i in range(k)}
        right = {x+i for x in b for i in range(l)}
        if (len(left) != len(a)*k or len(right) != len(b)*l or
                not left.isdisjoint(right) or len(left)+len(right) != size):
            return None
        if suffix and any(i+1 < size and i+1 not in right for i in right):
            return None
        letters = []
        for x, y in zip(a, b):
            if align:
                code = tuple(m[x+i] - y for i in range(3, k))
            else:
                # Deliberately defective control. Allow a different block
                # with the right offset at each position of the letter.
                code = tuple(next(j for j in range(l) if m[x+i]-j in b)
                             for i in range(3, k))
            if code not in self.letters:
                return None
            letters.append(self.letters[code])

        def jumps(starts, width):
            ranks = {z: i for i, z in enumerate(starts)}
            return {(i, ranks[z+width]) for i, z in enumerate(starts) if z+width in ranks}

        return tuple(letters), jumps(a, k), jumps(b, l)

    def on_graph(self, edges, order):
        rank = {v: i for i, v in enumerate(order)}
        mate = [None]*len(rank)
        for u, v in edges:
            if u == v or (v, u) not in edges or mate[rank[u]] is not None:
                return None
            mate[rank[u]] = rank[v]
        if None in mate:
            return None
        return self.guard(mate)


def path(seq):
    return set(zip(seq, seq[1:]))


def test_text(fmt, letters, second):
    m = fmt.encode(letters, second)
    expected = tuple(letters), path(range(len(letters))), path(second)
    assert fmt.guard(m) == expected
    edges = set(enumerate(m))
    identity = list(range(len(m)))
    for i in (0, 1):
        out = identity.copy()
        out[i], out[i+1] = out[i+1], out[i]
        got = fmt.on_graph(edges, out)
        assert got == (expected if i == 0 else None)
    return m


def perfect(size):
    """Every matching, independently of the block code, in a shared array."""
    m = [-1]*size

    def step(i):
        while i < size and m[i] >= 0:
            i += 1
        if i == size:
            yield m
            return
        for j in range(i+1, size):
            if m[j] < 0:
                m[i], m[j] = j, i
                yield from step(i+1)
                m[i] = m[j] = -1
    yield from step(0)


def all_small():
    examined, hits = 0, 0
    for q, limit in ((1, 12), (2, 16)):
        fmt = Format(q)
        for size in range(0, limit+1, 2):
            reference = {}
            n, extra = divmod(size, fmt.scale)
            if n and not extra:
                for letters in product(range(q), repeat=n):
                    for second in permutations(range(n)):
                        reference[test_text(fmt, letters, second)] = (
                            letters, path(range(n)), path(second))
                assert len(reference) == factorial(n)*q**n
            found = 0
            for m in perfect(size):
                got = fmt.guard(m)
                assert got == reference.get(tuple(m))
                examined += 1
                found += got is not None
            assert found == len(reference)
            hits += found
    return examined, hits


def malformed():
    tests = 0
    fmt = Format(1)
    for size in range(5):
        universe = tuple(product(range(size), repeat=2))
        for mask in range(1 << (size*size)):
            edges = {e for i, e in enumerate(universe) if mask >> i & 1}
            assert fmt.on_graph(edges, range(size)) is None
            tests += 1
    # Sizes large enough to pass before corruption.
    for q in (1, 2, 3):
        fmt = Format(q)
        m = fmt.encode((q-1, 0), (1, 0))
        edges, order = set(enumerate(m)), range(len(m))
        for pair in product(order, repeat=2):
            assert fmt.on_graph(edges ^ {pair}, order) is None
            tests += 1
        for i, j in combinations(order, 2):
            assert fmt.on_graph(edges ^ {(i, j), (j, i)}, order) is None
            tests += 1
    return tests


def negative_controls():
    fmt = Format(1)
    m = list(fmt.encode((0, 0), (0, 1)))
    for i, j in ((3, 7), (2, 6)):
        u, v = m[i], m[j]
        m[i], m[j], m[u], m[v] = v, u, j, i
        if i == 3:
            assert fmt.guard(m) is None and fmt.guard(m, align=False) is not None
        else:
            assert fmt.guard(m) == ((0, 0), {(0, 1)}, {(1, 0)})
    one = fmt.encode((0,), (0,))
    broken = one + tuple(v+len(one) for v in one)
    assert fmt.guard(broken) is None
    assert fmt.guard(broken, suffix=False) == ((0, 0), set(), set())


def sample_and_count():
    tests = 0
    for q, n in ((1, 4), (2, 4), (3, 3), (7, 2)):
        fmt = Format(q)
        for second in permutations(range(n)):
            for letters in product(range(q), repeat=n):
                test_text(fmt, letters, second)
                tests += 1
    counts = []
    for q in (1, 2):
        fmt = Format(q)
        e = fmt.scale//2
        edges = {(v, v ^ 1) for v in range(2*e)}
        hits = sum(fmt.on_graph(edges, order) is not None
                   for order in permutations(range(2*e)))
        assert hits == q * (2**e) * factorial(e)
        counts.append((q, hits, factorial(2*e)))
    return tests, counts


def streams():
    # Frozen fixture at 9aca64aad798, using the action table at 891693dccf1a.
    root = Path(__file__).resolve().parent.parent
    s = run_path(str(root/"logic-synth-text"/"streams.py"))
    stop, zero, move = s["STOP"], s["zero"], s["OUT"]
    h0 = s["ref"]["binary"]([s["code"](stop, zero, (1, 1)), s["END"]])
    cases = [(0, h0, {"start": (stop,)}),
             (2, s["history"](0, (move, move), lambda _: move), {})]
    # All F/R symbol codes. This test leaves DFA checks in the old driver.
    fmt = Format(2 << s["B"])
    sizes = []
    for t, word, params in cases:
        data = s["events"](word, t)
        order = s["canonical"](data)
        letters = [2*v + (tag == "R") for tag, v in data]
        m = test_text(fmt, letters, order)
        recovered, p, q = fmt.guard(m)
        trace = [("FR"[v % 2], v//2) for v in recovered]
        assert p == path(range(len(data))) and q == path(order)
        assert s["regular"](trace, zero, **params) and s["matches"](trace, order)
        if t == 2:
            assert not s["matches"](trace, order, 3)
        assert len(m) == 2*fmt.scale*(t+1)*(t+2)
        sizes.append((t, len(data), len(m)))
    return len(fmt.codes), sizes


if __name__ == "__main__":
    negative_controls()
    print("Both weakened guards admit their adverse examples")
    print("Malformed or undersized graphs", malformed())
    print("Text samples and fixed matching counts", sample_and_count())
    print("Unannotated stream alphabet and sizes", streams())
    print("Perfect matchings checked and passing", all_small())
