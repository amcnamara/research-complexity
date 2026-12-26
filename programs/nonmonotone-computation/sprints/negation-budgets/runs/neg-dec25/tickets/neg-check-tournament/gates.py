"""Rebuild the three circuits and compare with the designated parent on all rows.

Run at the repository root, with assertions enabled. Input bits truth-table order
follows combinations(1..n, 2). Larger labels beat smaller labels on input one.
"""
from ast import literal_eval
from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from itertools import combinations
from math import comb
from pathlib import Path
import runpy
import subprocess as sp
from tempfile import TemporaryDirectory

PIN = "3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5"
PATH = ("programs/nonmonotone-computation/sprints/negation-budgets/runs/"
        "neg-dec25/tickets/neg-share-proof/replay.py")


def parent():
    # Import without running controls on the other claims.
    src = sp.check_output(["git", "show", PIN + ":" + PATH])
    assert sha256(src).hexdigest() == "aec23789c0d68092ce76c54b8daf81b9ef54d4f3e528a47937c31d97429ecafa"
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "replay.py"
        path.write_bytes(src)
        return runpy.run_path(str(path))["Circuit"]


class Builder:
    """Separate backward demand pass. No implicit Boolean simplification."""

    def __init__(self, n, all_rows):
        self.n = n
        self.ops = {}
        self.inputs = {}
        self.values = {}
        self.neg = {}
        self.full = (1 << (1 << comb(n, 2))) - 1 if all_rows else 0
        for digit, (i, j) in enumerate(combinations(range(1, n+1), 2)):
            self.inputs[i, j] = -digit-1
            if all_rows:
                width = 1 << digit
                ones = (1 << width)-1
                while ones.bit_length() < (1 << comb(n, 2)) // 2:
                    ones |= ones << (2*width)
                    width *= 2
                self.values[-digit-1] = ones << (1 << digit)

    def add(self, op, *wires):
        assert all(w is not None for w in wires)
        assert len(wires) == (1 if op == "not" else 2)
        v = len(self.ops)
        self.ops[v] = (op, wires)
        if self.full:
            a = self.values[wires[0]]
            b = self.values[wires[-1]]
            self.values[v] = {"and": a & b, "or": a | b, "not": self.full ^ a}[op]
        return v

    def invert(self, a):
        if a not in self.neg:
            self.neg[a] = self.add("not", a)
        return self.neg[a]

    def combine(self, op, wires):
        # None stands for the identity of this operation only.
        w = None
        for x in wires:
            if x is not None:
                w = x if w is None else self.add(op, w, x)
        return w

    def build(self):
        n, edge = self.n, self.inputs
        labels = range(1, n+1)
        def meet(*args):
            return self.combine("and", args)
        def join(args):
            return self.combine("or", args)
        col, row, v, u = {}, {}, {}, {}
        for h in labels:
            col[h] = None
            for k in range(1, h):
                v[k, h] = meet(col[h], self.invert(edge[k, h]))
                col[h] = meet(col[h], edge[k, h])
        for j in labels:
            row[j] = None
            for h in range(j+1, n+1):
                u[j, h] = meet(row[j], edge[j, h])
                row[j] = meet(row[j], self.invert(edge[j, h]))
        J = {}
        suffix = None
        for j in reversed(labels):
            J[j] = meet(col[j], suffix)
            if j > 1:
                suffix = meet(self.invert(col[j]), suffix)
        hit = {(j, h): meet(J[j], wire) for (j, h), wire in u.items()}
        flags = {(j,): meet(col[j], row[j]) for j in labels}
        for (j, h), signal in hit.items():
            for k in range(1, h):
                if k != j:
                    flags[j, h, k] = meet(signal, v[k, h])
        H = {h: join(hit[j, h] for j in range(1, h)) for h in labels}
        D = {k: join(meet(H[h], v[k, h]) for h in range(k+1, n+1)) for k in labels}
        code = [join(field[i] for i in labels if i & (1 << d))
                for field in (J, H, D) for d in range(n.bit_length())]
        assert None not in flags.values()
        # The highest digit of D is identically zero when n is a power of two.
        assert all(w is not None or i == len(code)-1 and n & (n-1) == 0
                   for i, w in enumerate(code))
        return flags, code

    def charge(self, outputs):
        mult = Counter(w for w in outputs if w is not None)
        live, tree, literal, inner = 0, 0, 0, 0
        for v in reversed(self.ops):
            if mult[v]:
                op, wires = self.ops[v]
                live += 1
                tree += mult[v]
                literal += op == "not" and wires[0] < 0
                inner += op == "not" and wires[0] >= 0
                for w in wires:
                    mult[w] += mult[v]
        assert all(mult[x] for x in self.inputs.values())
        return live, tree, literal, inner


def star(n, j):
    return n-2+n-j


def cycle(n, j, h, k):
    columns = comb(n, 2)-comb(j, 2)
    selected = max(0, j-2) + columns + max(0, n-j-1) + int(1 < j < n)
    return selected + 2*(h-j-1) + k + 2


def check(n, ref=None):
    b = Builder(n, ref is not None)
    flags, code = b.build()
    assert len(flags) == n+2*comb(n, 3)
    binary, one = b.charge(code), b.charge(flags.values())
    assert one[1] == sum(star(n, *w) if len(w)==1 else cycle(n, *w) for w in flags)
    pairs = comb(n,2)
    encoding = sum(max(0,sum(1 for i in field if (i >> digit) & 1)-1)
                   for field in (range(1,n+1), range(2,n+1), range(1,n))
                   for digit in range(n.bit_length()))
    before = 3*pairs + 5*comb(n-1,2) + comb(n-2,2) + 3*(n-2)
    assert binary[0] == before+encoding
    assert one[0] == 6*pairs - 5 + 2*comb(n,3)
    assert one[2:] == binary[2:] == (pairs, n-2)
    if ref is not None:
        c = ref(n)
        log = StringIO()
        with redirect_stdout(log):
            theirs = c.build(3)
        assert c.price(theirs.values())[:4] == one
        assert literal_eval(log.getvalue().split(" OR ", 1)[1])[:4] == binary
        union = 0
        def beats(i, j):
            if i > j:
                return b.values[b.inputs[j, i]]
            return b.full ^ b.values[b.inputs[i, j]]
        for w, v in flags.items():
            mask = b.values[v]
            assert mask == c.value[theirs[w]] and mask and not union & mask
            union |= mask
            if len(w) == 1:
                edges = [(w[0], i) for i in range(1,n+1) if i != w[0]]
            else:
                j, h, k = w
                edges = [(h, j), (j, k), (k, h)]
            for i, j in edges:
                assert mask & beats(i, j) == mask
            for index, wire in enumerate(code):
                field, digit = divmod(index, n.bit_length())
                bit = field < len(w) and w[field] & (1 << digit)
                word = 0 if wire is None else b.values[wire]
                assert word & mask == (mask if bit else 0)
        assert union == b.full
    print(n, binary[0], one[0], one[1], one[2], one[3], b.full.bit_length())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    baseline = parent()
    print("n binary one-hot unfolded one-hot-literal-NOT one-hot-internal-NOT all-rows")
    for size in range(3, 7):
        check(size, baseline)
    for size in (7, 8, 15, 16, 31, 32, 64):
        check(size)
