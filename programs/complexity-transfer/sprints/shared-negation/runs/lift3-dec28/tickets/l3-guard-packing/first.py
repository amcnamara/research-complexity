"""A replacement for a single NOT. Both producer and its complement are reused."""
from itertools import product


def check(P, r):
    R = 1 << r
    log = (P-1).bit_length()
    size = 1 << log
    gates = []

    def gate(op, x, y=None):
        gates.append((op, x, y))
        return len(gates)-1

    def join(items):
        out = items[0]
        for term in items[1:]:
            out = gate("O", out, term)
        return out

    def merge(wires):
        if len(wires) == 1:
            return wires
        m = len(wires)//2
        hi = [gate("O", a, b) for a, b in zip(wires[:m], wires[m:])]
        lo = [gate("A", a, b) for a, b in zip(wires[:m], wires[m:])]
        return merge(hi)+merge(lo)

    def sort(wires):
        if len(wires) == 1:
            return wires
        m = len(wires)//2
        return merge(sort(wires[:m])+sort(wires[m:])[::-1])

    sorted_inputs = sort([("x", i) for i in range(P)]+["zero"]*(size-P))
    cost = size*log*(log+1)//2
    assert len(gates) == cost
    w = P//(R-1)+1
    q = ["one"]+[sorted_inputs[i*w-1] if i*w <= P else "zero" for i in range(1, R)]
    thresholds = ["one"]+[gate("O", q[i], gate("A", "g", q[i-1])) for i in range(1, R)]
    flags = ["one"]
    bits = []
    for b in reversed(range(r)):
        p = join([gate("A", f, thresholds[(2*i+1) << b]) for i, f in enumerate(flags)])
        bits.append(p)
        z = gate("N", p)
        flags = [gate("A", f, t) for f in flags for t in (z, p)]
    out = join([gate("A", f, t) for f, t in zip(flags, q)])
    assert len(gates) == cost+8*R-7 and sum(g[0] == "N" for g in gates) == r
    cases = 0
    for raw in product(range(2), repeat=P):
        for g in range(2):
            values = {("x", i): x for i, x in enumerate(raw)}
            values.update(one=1, zero=0, g=g)
            for i, (op, x, y) in enumerate(gates):
                if op == "N":
                    values[i] = 1-values[x]
                elif op == "A":
                    values[i] = values[x] & values[y]
                else:
                    values[i] = values[x] | values[y]
            assert [values[v] for v in sorted_inputs] == sorted(raw, reverse=True)+[0]*(size-P)
            assert sum(values[v] for v in flags) == 1
            t = g+sum(raw)//w
            assert values[flags[t]] and values[out] == 1-g
            assert sum(values[v] << i for i, v in enumerate(bits[::-1])) == t
            cases += 1
    return cases


def lag():
    checks = tight = 0
    for p in range(1, 201):
        for r in range(1, 8):
            R = 1 << r
            w = p//(R-1)+1
            for j in range(r+1):
                B = R >> j
                for a in range(1 << j):
                    # q on first missed save at most (a+1)B-1, q on last
                    # save at least aB-1. Test the extreme feasible endpoints.
                    high = min(p, (a+1)*B*w-1)
                    low = max(0, (a*B-1)*w)
                    if low <= high:
                        assert high-low < (B+1)*w
                        checks += 1
                        tight += high-low+1 == (B+1)*w
    return checks, tight


if __name__ == "__main__":
    print("physical", sum(check(P, r) for P in range(1, 11) for r in range(1, 5)))
    print("lag", lag())
