"""Check the affine translation and the order bookkeeping. Standard Python only."""
from collections import Counter
from itertools import combinations
from random import Random


def feasible(equations):
    # Low bit is the constant. Return False on the derived equation 0=1.
    pivots = {}
    for x in equations:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x == 1:
            return False
        if x:
            pivots[x.bit_length()] = x
    return True


def gadget(n, edges):
    assert Counter(v for e in edges for v in e) == {v: 4 for v in range(n)}
    nodes = []
    wires = []
    leaves = {}

    def node(op, value=0):
        nodes.append((op, value))
        return len(nodes) - 1

    def wire(a, b):
        assert a != b
        wires.append(tuple(sorted((a, b))))

    def tree(k, op, rhs=0):
        # k trivalent-tree legs. The same node can take two legs.
        chain = [node(op, rhs if i == 0 else 0) for i in range(k-2)]
        for a, b in zip(chain, chain[1:]):
            wire(a, b)
        return [chain[0], *chain, chain[-1]]

    for v in range(n):
        inc = [e for e in edges if v in e]
        odd = tree(16, "xor", 1)
        even = [tree(9, "xor") for _ in inc]
        for j, e in enumerate(inc):
            leaves[v, e] = even[j].pop()
        for t in range(16):
            pins = [node("permission", 16*v+t), odd[t]]
            pins += [even[j].pop() for j in range(4) if t >> j & 1]
            if len(pins) == 2:
                wire(*pins)
            else:
                for a, b in zip(pins, tree(len(pins), "copy"), strict=True):
                    wire(a, b)
        assert not any(even)
    for e in edges:
        wire(*(leaves[v, e] for v in e))
    assert len(nodes) == 90*n and len(wires) == len(set(wires)) == 119*n
    incident = [[] for _ in nodes]
    for i, (a, b) in enumerate(wires):
        incident[a].append(2 << i)
        incident[b].append(2 << i)
    checks, permissions = [], {}
    for (op, rhs), bits in zip(nodes, incident):
        if op == "permission":
            assert len(bits) == 1 and rhs not in permissions
            permissions[rhs] = bits[0]
        else:
            assert len(bits) == 3
            if op == "xor":
                checks.append(sum(bits) | rhs)
            else:
                a, b, c = bits
                checks.extend([a ^ b, b ^ c])
    assert set(permissions) == set(range(16*n))

    def test(z):
        return feasible(checks + [x for label, x in permissions.items()
                                  if not z >> label & 1])
    return test, set(wires)


def check_graph(n, edges):
    test, wires = gadget(n, edges)
    rng = Random(n+17)
    # Compare the compiled system to direct nonexistence of a covering Bob
    # table. Use one charge at the first vertex.
    incident = [[i for i, edge in enumerate(edges) if v in edge] for v in range(n)]
    rows = [(v == 0) + sum(2 << (2*i + (t >> j & 1)) for j, i in enumerate(inc))
            for v, inc in enumerate(incident) for t in range(16)]
    checked = 0
    for x in range(1 << len(edges)):
        z = sum(1 << (16*v + sum(((x >> i) & 1) << j for j, i in enumerate(inc)))
                for v, inc in enumerate(incident))
        assert test(z)
        checked += 1
    for _ in range(600):
        y = rng.getrandbits(2*len(edges)) * 2 + 1
        bob = sum(1 << i for i, row in enumerate(rows) if not (row & y).bit_count() % 2)
        assert not test(bob & rng.getrandbits(16*n))
        z = rng.getrandbits(16*n) & rng.getrandbits(16*n)
        assert test(z) != feasible([a for i, a in enumerate(rows) if z >> i & 1])
        checked += 2
    return wires, checked


def counts():
    edges = list(combinations(range(6), 2))
    a, p = check_graph(6, [e for e in edges if e not in {(0, 1), (2, 3), (4, 5)}])
    b, r = check_graph(6, [e for e in edges if e not in {(0, 2), (1, 3), (4, 5)}])
    assert max(Counter(i for e in a | b for i in e).values()) == 4
    print("word tests", p+r, "compiled vertices", 90*6, "union edges", len(a | b))


def orders():
    cases = jump_checks = 0
    examples = set()
    for d in (8, 20, 64):
        J = 1000*d+1
        for q in (2, 8, 1 << 32784):
            A = (4*(d+1)+2)*q**3
            # Per vertex of a d-regular skeleton.
            T = d*q**3 + q**2
            W = 3*d*q**3 + 3*q**2 + 1
            R = q*(d+1+d//2)+1
            N, M = T+1+W-2*R, 2*W-3*R
            assert N <= A and 2*M <= 3*N
            for base in (1000000, 1000001, 1987654, 2000000):
                last = None
                for j in range(-20, 21):
                    V = 10*A*base + j
                    n = V//(10*A)
                    requests = (4*N-2*M)*n
                    extra = V-N*n-requests
                    e = (2*extra) % 5
                    isolates = (extra-8*e)//5
                    assert isolates >= 0 and 5*isolates+8*e == extra
                    r = requests+4*isolates+6*e
                    assert 5*r+2*M*n+2*e == 4*V and r % 2 == 0
                    assert 73*V <= 100*r and r <= V
                    ell = r//J
                    assert ell >= J  # onsets for the two-step enlargement rule
                    enlarged = (r-(J-1)*ell)//2
                    assert (ell+1)//2 <= enlarged <= ell
                    v = ell//90
                    assert v >= 72 and 90*J*v <= V <= 125*J*v
                    examples.add(e)
                    if last is not None:
                        assert r <= last+2
                        assert v <= last//(90*J)+1
                        jump_checks += 1
                    last = r
                    cases += 1
    assert len(examples) == 5
    print("order cases", cases, "one-step bounds", jump_checks, "residues", len(examples))


if __name__ == "__main__":
    counts()
    orders()
