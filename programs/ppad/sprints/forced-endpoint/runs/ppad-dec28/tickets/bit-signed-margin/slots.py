"""Finite gate and triangle audit for the signed-margin construction."""

from collections import Counter
from itertools import product


class Gates:
    def __init__(self, inputs):
        self.inputs = inputs
        self.ops = []
        self.wires = list(range(2, 2+inputs))

    def add(self, op, x, y):
        i = self.inputs+2+len(self.ops)
        assert 0 <= x < i and 0 <= y < i
        self.ops.append((op, x, y))
        return i

    def equal(self, bits, value):
        t = 1
        for j, x in enumerate(bits):
            # Table entry i is bit i, with i = 2*first + second.
            t = self.add(8 if (value >> j) & 1 else 4, t, x)
        return t

    def below(self, bits, value):
        t = 0
        for j, x in enumerate(bits):
            t = self.add(13 if (value >> j) & 1 else 4, t, x)
        return t

    def test(self, word, outputs):
        v = [0, 1] + [(word >> j) & 1 for j in range(self.inputs)]
        for op, x, y in self.ops:
            v.append((op >> (2*v[x]+v[y])) & 1)
        return tuple(v[i] for i in outputs)

    def check_bits(self, outputs):
        i, g = self.inputs, len(self.ops)
        w = (i+g+1).bit_length()
        encoded = "1"*i+"0"+"1"*g+"0"
        for op, x, y in self.ops:
            encoded += f"{op:04b}"[::-1] + f"{x:0{w}b}{y:0{w}b}"
        for x in outputs:
            encoded += f"{x:0{w}b}"
        assert len(encoded) == i+g+2+g*(4+2*w)+2*w


def circuit(n, h, outcomes):
    M = 1 << (n+h)
    W = 72*M
    p, q = (2*W).bit_length(), W.bit_length()
    assert q == n+h+7 and p == q+1
    gate = Gates(p+q)
    x, y = gate.wires[:p], gate.wires[p:]
    # One two-output source circuit, synthesized only for these tiny controls.
    keep, vote = 0, 0
    for j, z in enumerate(outcomes):
        if z is not None:
            hit = gate.equal(y[2:2+n], j)
            keep = gate.add(14, keep, hit)
            if z:
                vote = gate.add(14, vote, hit)
    f = len(gate.ops)
    seam = gate.equal(x, W)
    u = gate.equal(x+y, W+2+(2 << p))
    v = gate.equal(x+y, W+3+(3 << p))
    live = gate.below(y, 4*M)
    active = gate.add(8, gate.add(8, seam, y[1]), gate.add(8, live, keep))
    hi = gate.add(1, gate.add(14, u, v), active)
    lo = gate.add(14, gate.add(8, active, gate.add(6, vote, y[0])), v)
    assert len(gate.ops) == f+3*p+3*q+8
    gate.check_bits((hi, lo))

    def value(a, b):
        high, low = gate.test(a+(b << p), (hi, lo))
        return 2 if high else low

    return W, value


def audit(n, h, outcomes, exhaustive=False):
    W, value = circuit(n, h, outcomes)
    C = 1 << h
    M = C << n
    expected = {(W+2, 2): 0, (W+3, 3): 1}
    for i in range(M):
        z = outcomes[i % len(outcomes)]
        if z is not None:
            expected[W, 4*i+2] = z
            expected[W, 4*i+3] = 1-z
    # Sample every height affected by the prefix test, and padded rows.
    for x in range(W-1, W+5):
        for y in set(range(4*M+4)) | {W//2, W-1, W}:
            assert value(x, y) == expected.get((x, y), 2)
    if exhaustive:
        for x in range(2*W+1):
            for y in range(W+1):
                assert value(x, y) == expected.get((x, y), 2)
    expected[W-1, 0], expected[W, 0] = 0, 1
    # In the larger cases enumerate all cells incident to a non-2 vertex.
    cells = {(x-i, y-j) for x, y in expected for i, j in product((0, 1), repeat=2)
             if 0 <= x-i < 2*W and 0 <= y-j < W}
    if exhaustive:
        cells = product(range(2*W), range(W))
    full = {}
    for x, y in cells:
        a, b, c, d = [expected.get(xy, 2) for xy in
                      ((x, y), (x+1, y), (x+1, y+1), (x, y+1))]
        for t, tri in enumerate(((a, b, c), (a, c, d))):
            if len(set(tri)) == 3:
                sign = 1 if (tri[1]-tri[0]) % 3 == 1 else -1
                full[x, y, t] = ((x >= W) ^ (sign < 0), sign)
    assert full[W-1, 0, 0] == (False, 1)
    assert full[W+2, 2, 0] == (False, -1)
    assert full[W+2, 2, 1] == (True, 1)
    a, b = outcomes.count(1), outcomes.count(0)
    votes = Counter(v for v, _ in full.values())
    assert votes[1] == 2*C*a+1 and votes[0] == 2*C*b+2
    assert sum(t for _, t in full.values()) == 1
    d = sum(t for (x, _, _), (_, t) in full.items() if x >= W)
    assert d == C*(a-b) and (votes[1] > votes[0]) == (d > 0)
    S = W//2
    assert {(x//S, y//S) for x, y, _ in full} == {(1, 0), (2, 0)}
    if C >= 2 and a != b:
        assert d != 0 and 1-d != 0
    return len(full)


if __name__ == "__main__":
    cases = faces = 0
    for n in (0, 1, 2):
        for outcomes in product((None, 0, 1), repeat=1 << n):
            for h in (0, 1, 3):
                faces += audit(n, h, outcomes, n == 0 and h == 1)
                cases += 1
    print("Slot tables checked", cases, "full triangles", faces)
