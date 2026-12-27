"""Unary macros for this construction. Expand with just x,y,F,E and equality.

The shared subterm indices here are for compilation and finite controls.
The sentence is the ordinary tree yielded by sentence(), with no abbreviations.
"""


class Terms:
    def __init__(self):
        self.nodes = []
        self.index = {}
        self.all = self.add("all")
        self.start = self.add("first")
        self.empty = self.diff(self.all, self.all)

    def add(self, op, *args):
        key = (op, *args)
        if key not in self.index:
            self.index[key] = len(self.nodes)
            self.nodes.append(key)
        return self.index[key]

    def meet(self, *xs):
        a = self.all
        for x in xs:
            a = x if a == self.all else self.add("and", a, x)
        return a

    def join(self, *xs):
        a = self.empty
        for x in xs:
            a = x if a == self.empty else self.add("or", a, x)
        return a

    def diff(self, x, y):
        return self.add("except", x, y)

    def near(self, x):
        return self.add("near", x)

    def ball(self, x):
        return self.add("ball", x)

    def every(self, x):
        return self.add("every", x)

    def some(self, x):
        return self.add("some", x)

    def one(self, x):
        return self.add("one", x)

    def neg(self, x):
        return self.diff(self.all, x)

    def none(self, x):
        return self.neg(self.some(x))

    def sub(self, x, y):
        return self.none(self.diff(x, y))

    def pieces(self, i, x):
        """Strings are emitted literally. Pairs are recursive unary calls."""
        assert x in ("x", "y")
        y = "y" if x == "x" else "x"
        op, *a = self.nodes[i]
        if op == "all":
            return (f"({x}={x})",)
        if op == "first":
            return (f"F({x})",)
        u = a[0]
        if op in ("and", "or", "except"):
            sep = {"and": " & ", "or": " | ", "except": " & !"}[op]
            return "(", (u, x), sep, (a[1], x), ")"
        if op == "near":
            return f"(exists {y}.(E({x},{y}) & ", (u, y), "))"
        if op == "ball":
            return f"(exists {y}.((({x}={y}) | E({x},{y})) & ", (u, y), "))"
        if op == "every":
            return f"(forall {y}.(!", (u, y), f" | E({x},{y})))"
        if op == "some":
            return "(exists x.", (u, "x"), ")"
        assert op == "one"
        return ("((exists x.", (u, "x"), ") & (forall x.(forall y.(!(",
                (u, "x"), " & ", (u, "y"), ") | (x=y)))))")

    def sentence(self, root):
        stack = [")", (root, "x"), "(exists x."]
        while stack:
            a = stack.pop()
            if isinstance(a, str):
                yield a
            else:
                stack.extend(reversed(self.pieces(*a)))

    def length(self, root):
        size = {}
        for i in range(root+1):
            for x in ("x", "y"):
                size[i, x] = sum(len(a) if isinstance(a, str) else size[a]
                                 for a in self.pieces(i, x))
        return len("(exists x.)")+size[root, "x"]

    def read(self, edges, start):
        """Evaluate the unary sets on one fixed graph. Vertices are 0..n-1."""
        n = len(edges)
        universe = (1 << n)-1
        assert 0 <= start < n

        def members(s):
            if s.bit_count() <= 32:
                while s:
                    bit = s & -s
                    yield bit.bit_length()-1
                    s -= bit
            else:
                for j, k in enumerate(s.to_bytes((n+7)//8, "little")):
                    while k:
                        bit = k & -k
                        yield 8*j+bit.bit_length()-1
                        k -= bit

        def near(s):
            buf = bytearray((n+7)//8)
            for i in members(s):
                for j in edges[i]:
                    buf[j >> 3] |= 1 << (j & 7)
            return int.from_bytes(buf, "little")

        def every(s):
            if s == 0:
                return universe
            ids = members(s)
            both = set(edges[next(ids)])
            for i in ids:
                both.intersection_update(edges[i])
                if not both:
                    return 0
            return sum(1 << j for j in both)

        values = []
        for op, *args in self.nodes:
            if op == "all":
                val = universe
            elif op == "first":
                val = 1 << start
            else:
                a = values[args[0]]
                if op == "and":
                    val = a & values[args[1]]
                elif op == "or":
                    val = a | values[args[1]]
                elif op == "except":
                    val = a & ~values[args[1]]
                elif op == "near":
                    val = near(a)
                elif op == "ball":
                    val = a | near(a)
                elif op == "every":
                    val = every(a)
                elif op == "some":
                    val = universe if a else 0
                else:
                    assert op == "one"
                    val = universe if a.bit_count() == 1 else 0
            values.append(val)
        return values


if __name__ == "__main__":
    m = Terms()
    # Read a satellite at a neighbor, rebinding x only inside the test on y.
    sample = m.meet(m.near(m.meet(m.near(m.start), m.all)),
                    m.one(m.start), m.some(m.start), m.neg(m.every(m.start)))
    text = "".join(m.sentence(sample))
    assert len(text) == m.length(sample)
    assert text.count("(") == text.count(")")
    assert m.read([{1}, {0, 2}, {1}], 0)[sample] == 5
    print(text)
