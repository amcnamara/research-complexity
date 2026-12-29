"""Small indexed-print controls. The toy labeller tests the syntax only."""

from random import Random

from storage import line, transpose

S, T, R = 36, 256, 1
P, V = (2*S*T).bit_length(), (S*T).bit_length()
I = P+V
# The transpose has four logical outputs. Expose its first internal
# value as a final gate, independent of the separate labeller outputs.
COLUMNS = [sum((((t & line((1 << i) % 4, (1 << i)//4)[k]).bit_count()) % 2) << i
               for i in range(4)) for k in range(4) for t in range(4)]


def field(x):
    return "1"*x.bit_length()+"0"+format(x, "b")


def assemble(data):
    assert len(data) == 48 and all(0 <= v < 16 for v in data)
    gates = []
    slots = []

    def gate(tt, x=0, y=0, variable=False):
        idx = I+2+len(gates)
        assert len(tt) == 4 and max(x, y) < idx
        if variable:
            slots.append(len(gates))
        gates.append((tt, x, y))
        return idx

    def select(zero, one, bit):
        return gate("0111", gate("0100", bit, zero), gate("0001", bit, one))

    def mux(seq, address):
        for bit in address:
            seq = [select(x, y, bit) for x, y in zip(seq[::2], seq[1::2])]
        assert len(seq) == 1
        return seq[0]

    while I+2+len(gates) < 64:
        gate("0000")
    for j in range(16):
        assert gate(str(j.bit_count() % 2)*4) == 64+j
    parity = [gate("0011", 64+j, variable=True) for j in data[:16]]
    control = [0]*4
    for src, c in zip(parity, COLUMNS):
        for k in range(4):
            if c >> k & 1:
                control[k] = gate("0110", control[k], src)
    while (I+2+len(gates)) % 16:
        gate("0000")
    base = I+2+len(gates)
    for v in range(16):
        assert gate(format(v, "04b")[::-1], 3, 2) == base+v
    seq = [gate("0011", base+v, variable=True) for v in data[16:]]
    outputs = [mux(seq[b::4], [4, 5, 6]) for b in range(4)]
    value = mux(outputs, [P+2, P+3])
    gate("0011", control[0])
    width = (I+len(gates)+1).bit_length()

    def wire(v):
        return format(v, "0"+str(width)+"b")

    header = field(S)+field(T)+field(R)+"1"*I+"0"+"1"*len(gates)+"0"
    addresses = [len(header)+g*(4+2*width)+4+width-4 for g in slots]
    raw = header+"".join(tt+wire(x)+wire(y) for tt, x, y in gates)
    raw += wire(0)+wire(value)+"0"*(I+1)
    assert len(raw) == (2*sum(i.bit_length() for i in (S, T, R))+3+I+len(gates)+2
                        +len(gates)*(4+2*width)+2*width+I+1)
    return raw, addresses


def decode(raw):
    k = 0

    def take(n):
        nonlocal k
        k += n
        return raw[k-n:k]

    def unary():
        return len(take(raw.index("0", k)-k+1))-1

    assert [int(take(unary()), 2) for _ in range(3)] == [S, T, R]
    inputs, size = unary(), unary()
    assert inputs == I
    width = (I+size+1).bit_length()
    gates = [(take(4), int(take(width), 2), int(take(width), 2)) for _ in range(size)]
    hi, lo = int(take(width), 2), int(take(width), 2)
    assert hi == 0 and len(take(I+1)) == I+1 and k == len(raw)

    def evaluate(x, y):
        wires = [0, 1]+[x >> i & 1 for i in range(P)]+[y >> i & 1 for i in range(V)]
        for tt, l, r in gates:
            wires.append(int(tt[2*wires[l]+wires[r]]))
        return wires[lo], wires[-1]

    return evaluate


def check():
    rng = Random(755)
    raw, addresses = assemble([0]*48)
    for b in range(192):
        seq = [int(k == b//4) << (b % 4) for k in range(48)]
        new, positions = assemble(seq)
        assert positions == addresses
        assert [j for j, pair in enumerate(zip(raw, new)) if pair[0] != pair[1]] == [
            addresses[b//4]+3-b % 4]
    results = set()
    for _ in range(32):
        data = [rng.randrange(16) for _ in range(48)]
        content, slots = assemble(data)
        assert slots == addresses
        oracle = decode(content)
        bit = transpose(COLUMNS, sum((v.bit_count() % 2) << i
                                    for i, v in enumerate(data[:16]))) & 1
        for x in range(32):
            for y in range(4):
                expected = data[16+4*(x//4)+y] >> (x % 4) & 1
                assert oracle(x, y) == (expected, bit)
        assert oracle(0, 0)[1] == bit
        results.add(bit)
    assert results == {0, 1}
    print("192 individual index flips, 4096 gate evaluations, both internal answers,", len(raw),
          "bits per toy print")

    for j in (128, 256, 512, 1024, 2048, 4096):
        n = 1 << j
        i, g = 2*n+13, n << 48
        w = (i+g+1).bit_length()
        total = 2*(6+n+1+j*j+1)+3+i+g+2+g*(4+2*w)+2*w+i+1
        assert w <= 2*j and total <= n*j << 52
        assert total >> 68 <= n*j >> 16
    print("six worst allowed gate-count budgets")


if __name__ == "__main__":
    check()
