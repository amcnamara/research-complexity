"""Packed truth tables of the finite positive feedback circuits."""
from itertools import product


class Net:
    def __init__(self, m, r):
        self.m, self.r, self.gates = m, r, 0
        self.rows = (1 << m)*(m+r+1)
        self.all = (1 << self.rows)-1
        self.x = [self.col(lambda x, u, i=i: (x >> i) & 1) for i in range(m)]
        self.u = [self.all]+[self.col(lambda x, u, j=j: u >= j) for j in range(1, m+r+1)]

    def col(self, pred):
        # Low bit corresponds to the first data-address pair.
        return int.from_bytes(pack(pred, self.m, self.r), "little")

    def either(self, a, b):
        self.gates += 1
        return a | b

    def both(self, a, b):
        self.gates += 1
        return a & b

    def unary(self, bits, upto):
        q = [self.all]+[0]*upto
        for x in bits:
            q = [self.all]+[self.either(q[j], self.both(x, q[j-1])) for j in range(1, upto+1)]
        return q

    def truth(self, x, op):
        return (self.either if op == "or" else self.both)(x[0], x[1])

    def query(self, x, u, op, port, s, solo):
        # At every needed true low step at most one position is lost.
        # At an unused port the entire word may be lost instead.
        m = self.m
        i, cut = 2+port, max(1, m//2-port)
        enabled = self.truth(x, op) if solo or op == "and" else x[port]
        y = [self.both(z, enabled) for z in x]
        y[i] = self.both(y[i], u[cut])
        # On an enabled port the address is 2u+|x|-m+loss, clipped.
        # The count includes one fewer copy of threshold cut, and the
        # omitted copy is ORed with x[i]. All increments are 0,1,2.
        bits = x+u[1:]+u[1:]
        bits[m+cut-1] = self.either(u[cut], x[i])
        raw = self.unary(bits, 2*m+s)
        a = [self.all]+[self.both(enabled, raw[m+j]) for j in range(1, m+s+1)]
        return y, a

    def clip(self, x, u, b, span):
        q = self.unary(x+u[1:], self.m+span+1)
        return self.either(q[-1], self.both(q[self.m], b))

    def expand(self, x, u, op, spans, depth, direct=False):
        r = self.r
        children = []
        if depth:
            for port, s in enumerate(spans):
                y, a = self.query(x, u, op, port, s, len(spans) == 1)
                if direct:
                    b = self.clip(y, a, self.truth(y, op), s)
                else:
                    v = [self.all]*(r-s)+a
                    b = self.expand(y, v, op, spans, depth-1)
                children.append(b)
        local = (self.truth(children, op) if len(children) == 2 else
                 children[0] if children else 0)
        return self.clip(x, u, local, r)


def pack(pred, m, r):
    block = bits = 0
    for x in range(1 << m):
        for u in range(m+r+1):
            block |= int(bool(pred(x, u))) << bits
            bits += 1
            if bits == 8:
                yield block
                block = bits = 0
    if bits:
        yield block


def gates():
    cases = total = dense = largest = jumps = 0
    for m, r, op in product([7, 10, 12], [2, 3, 4], ["or", "and"]):
        for spans in [[0], [r-1], [0, 1], [r-2, r-1]]:
            net = Net(m, r)
            d = r//(r-max(spans))+1
            y, a = net.query(net.x, net.u, op, 0, spans[0], len(spans) == 1)
            # Check increments across every unary row, including clipping.
            valid = net.all ^ net.u[-1]
            for j in range(1, len(a)):
                assert not (a[j] & ~(a[j] >> 1) & valid)
                if j > 2:
                    assert not ((a[j] >> 1) & ~a[j-2] & valid)
                if j >= 2:
                    jumps += ((a[j] >> 1) & ~a[j-1] & valid).bit_count()
            target = net.clip(net.x, net.u, net.truth(net.x, op), r)
            direct = net.expand(net.x, net.u, op, spans, 1, direct=True)
            assert target == direct
            net.gates = 0
            actual = net.expand(net.x, net.u, op, spans, d)
            largest = max(largest, net.gates)
            high = net.col(lambda x, u: x.bit_count() >= 2+r+(d-1)+2*len(spans))
            assert not ((actual ^ target) & high)
            # These particular easy functions also work on lighter inputs.
            assert actual == target
            dense += high.bit_count()
            total += net.rows
            cases += 1
    print("DAGs, rows, dense rows, jumps on port zero, largest", cases, total, dense, jumps, largest)


def controls():
    # All addresses in the two controls are unary. Raw data are passed
    # through or projected onto the first two positions.
    need_sparse = need_reject = too_early = exact = 0
    for m in range(5, 10):
        for r in range(2, min(m, 5)):
            for s in range(r):
                g = r-s
                d = r//g+1
                for x in range(1 << m):
                    h, w = (x & 3) == 3, x.bit_count()
                    # Address equals u on a yes, (u-g)+ on a no,
                    # both clipped to m+s. Data unchanged.
                    u = m-w if h else m+r-w
                    stop = None
                    for i in range(d+1):
                        if w+u > m+r:
                            stop = i
                            break
                        a = min(m+s, max(0, u if h else u-g))
                        u = a+g
                    if h:
                        assert stop == d or (stop is None and w <= s)
                        too_early += (stop == d)
                    else:
                        assert stop is None
                    if s < 2:
                        continue
                    # Constant address m and only the two relevant
                    # positions retained. All live repetitions stall.
                    z = (x & 3).bit_count()
                    assert z+m <= m+s
                    assert z+m+g <= m+r
                    actual = (m+g >= m-2+g) and (z+m >= m and h)
                    assert actual == h
                    if w >= m-1:
                        need_sparse += h
                        need_reject += not h
                    exact += 1
    print("sparse terminal, dense yes, dense no, first overflow at d", exact, need_sparse, need_reject, too_early)


def witnesses():
    # Vary both loss sets. Construct ONE low subset including a fixed
    # witness, then inspect every possible selected child on that subset.
    hits = excluded = both = 0
    m = 6
    for k, p, b in product(range(1, 4), range(1, m+1), range(2)):
        if p < k + 2*(b+1):
            continue
        for losses in product(range(1 << m), repeat=2):
            low = (1 << k)-1
            for lost in losses:
                for i in range(b+1):
                    if lost:
                        low |= lost & -lost
                        lost &= lost-1
            assert low.bit_count() <= p
            while low.bit_count() < p:
                low |= (low+1) & ~low
            assert low & ((1 << k)-1) == (1 << k)-1
            chosen = 0
            for lost in losses:
                if (low & lost).bit_count() <= b:
                    assert lost & ~low == 0
                    chosen += 1
                    hits += 1
                else:
                    excluded += 1
            both += chosen == 2
    print("subset placements, excluded, two simultaneous", hits, excluded, both)


if __name__ == "__main__":
    witnesses()
    controls()
    gates()
