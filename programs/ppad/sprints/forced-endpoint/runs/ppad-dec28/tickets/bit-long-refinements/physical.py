"""Gate and list replay. Run with python3 -B at the repository root."""
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import subprocess

from replay import Partition, log2

OLD = Path(__file__).resolve().parents[1] / "bit-logarithmic-helpers" / "replay.py"
PIN = "f1042abec81a545675a1af3423c3d1340807ba59"
assert OLD.read_bytes() == subprocess.check_output(
    ["git", "show", f"{PIN}:{OLD.relative_to(Path.cwd())}"])
spec = spec_from_file_location("singleton", OLD)
old = module_from_spec(spec)
spec.loader.exec_module(old)  # also checks the generator and ports


def encode(net, p, word):
    # On an odd root the leaf implementation supplies a sign followed by
    # little-endian y = (|D|-1)/2. Off-path even words can be arbitrary.
    sign, y = word[0], word[1:]
    out = [net.zero]*(p.k-1)
    for start, R, L, s, _ in p.bands:
        h = log2(R*s)
        assert not L or L == 2*R*s
        # Test y >> h == 1 in a regular band, 0 in the core.
        choice = net.one
        for j in range(h, len(y)):
            z = y[j] if j == h and L else net.xor(y[j], net.one)
            choice = net.gate(choice, z, 8)
        for j in range(p.k-1):
            bit = y[j+log2(s)] if j < log2(R) else ((start >> j) & 1, 0)
            out[j] = net.mux(choice, bit, out[j])
    return sum(x[0] << j for j, x in enumerate(out+[sign]))


def charge(p, n):
    m = (8*n-1).bit_length()
    b, ell, M = p.b, log2(p.b), 1 << m
    K = (n-1).bit_length()
    assert 1 << p.k <= K and m >= ell
    S = 512*(2*m-1)*M//2
    G = (512*((m+ell-1)//ell+(m+ell-2)//ell)+1)*M//b
    terms = sources = 0
    mass = Fraction(0)

    def add(copies, length, steps):
        nonlocal mass, terms, sources
        t, a = p.price(length)
        for count, shape in steps:
            _, num, both = old.lookup(shape, len(shape)//2)
            assert both % 2 == 0
            terms += copies*count*num*t
            mass += copies*count*(both//2)*a
            sources += copies*count

    def chunks(amount):
        full, leftover = divmod(amount, b)
        yield full, b
        if leftover:
            yield 1, leftover
        yield M//b-full-bool(leftover), 0

    # Exact multiplicities before deleting contradictions. The first slab
    # has aligned input chunks. Later switches have two variable boundaries.
    general = (1, 1, 1, 1)
    for mult, h in chunks(2*n+1):
        add(mult, 2*b+h, [(h//2, (-1, -1, 1, 1)), (h % 2, (-1, 0, 1, 1)),
                          ((b-h)//2, (0, 0, 1, 1)), ((ell-1)*b//2, general)])
    add(1, 4*b, [(S-ell*M//2, general)])
    for mult, h in chunks(4*n):
        add(mult, 2*b+2*h, [(h, (1, 1)), (b-h, (1, 0))])
    assert sources == S+M
    assert terms <= (256*S+16*M)*p.price(4*b)[0]
    assert mass <= (512*S+16*M)*p.price(4*b)[1]

    net = old.Circuit()
    leaf = net.leaf([net.zero]*b, [net.zero]*b)
    node = net.count
    root = net.join(leaf, leaf)
    join = net.count-node
    assert join == 1+3*ell
    encode(net, p, root[1])
    codec = net.count-node-join
    decodes = 2*b*G-M-(M-4*n)
    gates = decodes+G*node+(G-1)*join+codec
    assert gates <= 64*b*G
    if b == 512:
        assert mass < 2112*S
    print("K, b, S, rank, terms, ceil(mass/S), gates, incidences, final encoding",
          K, b, S, G-1, terms, -(-mass//S), gates, 2*gates, codec)


def lifted(values, seed):
    return [(t, t ^ value) for j, value in enumerate(values)
            for t in [((j+seed) >> 1) & 1]]


def leaf(net, left, right):
    def decode(pair):
        return net.xor((pair[0], 0), (pair[1], 0))

    return net.leaf(list(map(decode, left)), list(map(decode, right)))


def switches(left, right):
    # Full ascending slab. Test ALL lifted bits of each source, even at
    # shared boundary sites. The internal rows need not be correct.
    b = len(left)
    rows = old.lookup((1, 1, 1, 1), 2)[0]
    for j in range(log2(b)):
        h = 1 << j
        after = right if 2*h == b else lifted([int((i+2*j) % 5 < 2) for i in range(b)], j)
        for i in range(b):
            if not i & h:
                pattern = left[i]+left[i+h]+after[i]+after[i+h]
                yield rows.get(pattern, 0)
        left = after


def evaluate(plan, code, sources, left, right, explicit):
    # Evaluate (12) after path selection. Do not model the rest of the
    # ordinary factors by fresh samples. Re-use the actual boundary lifts.
    eps = [sgn for sgn, face in [(1, left), (-1, right)] for pair in face
           for pattern in [(0, 1), (1, 0)] if pair == pattern]
    D = sum(sources)
    assert D == sum(eps)
    sign, ds, _ = plan.words[code]
    assert sign*D in ds
    value = 0
    for start, R, _, s, c in plan.bands:
        if code % (1 << (plan.k-1)) & -R != start:
            continue
        # Numbers of active ordered tuples with positive/negative sign.
        plus, minus = eps.count(1), eps.count(-1)
        pos, neg = 1, 0
        for a in range(1, s+1):
            if explicit:
                direct = sum(tuple_sign(t) for t in product(eps, repeat=a-1))
                assert direct == pos-neg
            for u in range(R):
                if not u & code:
                    value += sum((-1)**(a+1)*sign**a*e*c[u][a-1]*(pos-neg)
                                 for e in sources)
            pos, neg = pos*plus+neg*minus, pos*minus+neg*plus
    assert value == plan.den
    return D


def tuple_sign(items):
    sign = 1
    for x in items:
        sign *= x
    return sign


def cases(plan):
    b = plan.b
    tested = explicit = repeated = 0
    effects = set()
    for x, y in product(range(b+1), repeat=2):
        a, z = [int(j < x) for j in range(b)], [int(j < y) for j in range(b)]
        left, right = lifted(a, y), lifted(z, x)
        net = old.Circuit()
        parity, word = leaf(net, left, right)
        assert parity[0] == (x-y) % 2
        if not parity[0]:
            continue
        code = encode(net, plan, word)
        src = list(switches(left, right))
        effects.update(src)
        direct = min(x, y) <= 1
        assert evaluate(plan, code, src, left, right, direct) == x-y
        tested += 1
        explicit += direct
        if y % 2 == 0:
            target = [pair for pair in lifted(z[::2], x) for _ in range(2)]
            mismatches = [old.lookup((1, 1), 1)[0].get(u+v, 0)
                          for u, v in zip(left, target)]
            _, output = leaf(net, left, target)
            assert encode(net, plan, output) == code
            assert evaluate(plan, code, mismatches, left, target, direct) == x-y
            repeated += 1
    assert effects == set(range(-2, 3))
    print("odd weight pairs, direct tuples on pairs, repeated-target pairs",
          tested, explicit, repeated)


if __name__ == "__main__":
    toy = Partition(32, 4, [4, 2, 2])
    cases(toy)
    charge(toy, 32769)
    large = Partition(512, 8, [4, 2])
    for d in range(-511, 512, 2):
        net = old.Circuit()
        word = [(int(d < 0), 0)]+[((abs(d) >> j) & 1, 0) for j in range(1, 9)]
        sign, roots, _ = large.words[encode(net, large, word)]
        assert sign*d in roots
    charge(large, (1 << 255)+1)
