"""Small structural checks for powers.md, elementary.md, load.md and range.md."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def parity(word):
    return word.bit_count() & 1


class Field:
    """Tiny fields in polynomial coordinates for exhaustive enumeration."""

    def __init__(self, modulus):
        self.modulus = modulus
        self.w = modulus.bit_length() - 1
        self.q = 1 << self.w
        self.points = range(self.q)
        assert all(self.power(x, self.q - 1) == 1 for x in self.points if x)

    def mul(self, x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & self.q:
                x ^= self.modulus
        return z

    def power(self, x, k):
        out = 1
        for _ in range(k):
            out = self.mul(out, x)
        return out

    def eval(self, coeff, x):
        ans = 0
        for a in reversed(coeff):
            ans = self.mul(x, ans) ^ a
        return ans

    def vanishing(self, points):
        p = [1]
        for root in points:
            p = ([0] + p)
            for i in range(len(p) - 1):
                p[i] ^= self.mul(root, p[i+1])
        return p

    def split(self, coeff, points):
        if len(points) == 1:
            return [coeff[0]]
        size = len(points) // 2
        output = []
        for offset in (0, size):
            child = points[offset:offset + size]
            divisor = self.vanishing(child)
            assert divisor[-1] == 1 and len(divisor) == size + 1
            assert all(not c or i & (i - 1) == 0 for i, c in enumerate(divisor))
            rem = list(coeff)
            while len(rem) > size:
                scale = rem.pop()
                base = len(rem) - size
                for i, val in enumerate(divisor[:-1]):
                    rem[base+i] ^= self.mul(scale, val)
            output.extend(self.split(rem, child))
        return output


def evaluation():
    field = Field(0b1011)
    checked = 0
    for m in range(1, field.q + 1):
        # A small deterministic version of the two stages of evaluation.
        for word in range(1 << m):
            coeff = [(word >> i) & 1 for i in range(m)] + [0] * (field.q - m)
            values = field.split(coeff, field.points)
            assert values == [field.eval(coeff, x) for x in field.points]
            inner = [[(v >> i) & 1 for i in range(field.w)] for v in values]
            count = sum(1 - 2 * parity(b & field.eval(v, y))
                        for v in inner for b in field.points for y in field.points)
            if word:
                assert abs(count) <= (m - 1 + field.w - 1) * field.q**2
            else:
                assert count == field.q**3
            checked += 1
    print("coset evaluation and deterministic inner list", checked)


def independent(rows):
    pivots = {}
    for x in rows:
        while x:
            j = x.bit_length() - 1
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return list(pivots.values())


def space(basis):
    vectors = [0]
    for row in basis:
        vectors.extend([x ^ row for x in vectors])
    return vectors


def restrictions(basis):
    # Images of ambient subspaces of codimension at most one are the
    # full space or a hyperplane in the image.
    yield basis
    for mask in range(1, 1 << len(basis)):
        pivot = mask.bit_length() - 1
        yield [v ^ (basis[pivot] if mask >> i & 1 else 0)
               for i, v in enumerate(basis) if i != pivot]


def features(field, points, stride, length):
    return independent(
        sum(((field.power(x, stride * j) >> b) & 1) << i
            for i, x in enumerate(points))
        for j in range(length) for b in range(field.w)
    )


def tensor_check(field, points, length):
    # t=2, d=1. Enumerate all first and second restrictions. A third
    # restriction can kill the tensor precisely when the span of the
    # resulting linear forms on the third space has dimension at most 1.
    a, b, c = [features(field, points, stride, length) for stride in (1, 2, 4)]
    forms = [sum(parity(z & w) << j for j, w in enumerate(c))
             for z in range(1 << len(points))]
    bias_num = sum(forms[u & v] == 0 for u in space(a) for v in space(b))
    counts = Counter()
    for left, right in product(restrictions(a), restrictions(b)):
        rank = len(independent(forms[u & v] for u in left for v in right))
        counts[rank] += 1
    return min(counts), sum(counts.values()), (bias_num, 1 << (len(a) + len(b)))


def tensors():
    field = Field(0b1011)
    cases = 0
    biases = Counter()
    for size in (7, 8):
        for points in combinations(field.points, size):
            rank, count, bias = tensor_check(field, points, 4)
            assert rank > 1
            biases[bias] += 1
            cases += count
    rank, _, _ = tensor_check(field, tuple(field.points), 2)
    # The remaining one-dimensional span is killed by the third hyperplane.
    assert rank == 1
    print("first two restrictions, D=4", cases, "bias fractions", dict(biases))
    print("D=2 on all eight points, minimum remaining rank", rank)


def rank_drop():
    checked = 0
    tight = 0
    for size in (2, 3, 4):
        for b in range(1, size + 1):
            # Arbitrary rank-b pivot matrices reduce to diag(I_b,0).
            pivot = [1 << i if i < b else 0 for i in range(size)]
            for mat in product(range(1 << size), repeat=size):
                if len(independent(mat)) > b:
                    continue
                if len(independent(x ^ y for x, y in zip(mat, pivot))) > b:
                    continue
                h = len(independent(x >> b for x in mat[b:]))
                assert 2 * h <= b
                tight += int(2 * h == b)
                checked += 1
    print("matrix restrictions", checked, "tight", tight)


def reciprocal():
    events = 0
    # Includes the first two cyclotomic degrees and a smaller ordinary field.
    for field in (Field(0b111), Field(0b1011), Field(0b1001001)):
        m = min(field.q, 8)
        tables = []
        for a in field.points:
            vals = [field.power(a ^ x, field.q - 2) for x in range(m)]
            tables.extend(sum(parity(v & b) << i for i, v in enumerate(vals))
                          for b in field.points)
        for support in range(1, 1 << m):
            total = sum(1 - 2 * parity(x & support) for x in tables)
            assert 0 <= total <= (2 * support.bit_count() - 1) * field.q
            events += 1
    print("reciprocal parity checks", events)


def walsh(values):
    coeff = list(values)
    width = 1
    while width < len(coeff):
        for start in range(0, len(coeff), 2 * width):
            for j in range(start, start + width):
                l, r = coeff[j], coeff[j+width]
                coeff[j], coeff[j+width] = l + r, l - r
        width *= 2
    return coeff


def private():
    # Three functions with two private bits each and the same two shared
    # bits. Coefficients and which private parity is tested depend on them.
    masks = (3, 12, 48)
    functions = []
    for j, mask in enumerate(masks):
        def value(x):
            shared = x >> 6
            which = (1 + (shared + j) % 3) << (2*j)
            return (1 - 2 * parity(x & which)) * (shared - j)  # scale by 1/3 if normalized
        row = [value(x) for x in range(256)]
        assert all(sum(row[(x & ~mask) | (v << (2*j))] for v in range(4)) == 0
                   for x in range(256))
        functions.append(row)
    checked = 0
    nonzero = 0
    for length in range(1, 7):
        for tup in product(range(3), repeat=length):
            singles = [j for j in range(3) if tup.count(j) == 1]
            values = [1] * 256
            for index in tup:
                values = [a*b for a, b in zip(values, functions[index])]
            for support, c in enumerate(walsh(values)):
                if c:
                    nonzero += 1
                    assert all(support & masks[j] for j in singles)
                    assert support.bit_count() >= len(singles)
            checked += 1
    # With only shared centering the repeated common sign squares to one.
    common = [1 - 2 * parity(x & 64) for x in range(256)]
    assert sum(common) == 0 and walsh([v*v for v in common])[0] == 256
    print("shared tuples", checked, "nonzero Walsh terms", nonzero)


def short_parities():
    field = Field(0b1011)
    # Linear image of six independent field coefficients, one fixed
    # nonzero binary projection after evaluation at each address.
    rows = [sum(parity(field.mul(a, field.power(x, i)) & 1) << x for x in field.points)
            for i in range(6) for a in (1, 2, 4)]
    tables = space(independent(rows))
    for support in range(1, 256):
        if support.bit_count() <= 6:
            assert sum(1 - 2 * parity(x & support) for x in tables) == 0
    print("short parity corrector", len(tables), "tables on eight positions")


def reweight():
    # Law uniform on nonzero even words of length eight. Its nonempty
    # parity means through size seven are -1/127. Correct up to order two.
    support = [x for x in range(1, 256) if not parity(x)]
    sets = [s for s in range(256) if s.bit_count() <= 2]
    size = len(sets)
    rho = Fraction(size, 127)
    assert rho < Fraction(1, 2)

    def sign(x, s):
        return 1 - 2 * parity(x & s)

    moments = [Fraction(sum(sign(x, s) for x in support), 127) for s in range(256)]
    assert all(moments[s] == Fraction(-1, 127) for s in range(1, 255))
    # For this example G = (128 I - J)/127 with J all ones.
    coeff = {s: Fraction(127, 128) * (int(s == 0) + Fraction(1, 128 - size))
             for s in sets}
    for s in sets:
        assert sum(moments[s ^ t] * coeff[t] for t in sets) == int(s == 0)
    weights = {x: sum(coeff[s] * sign(x, s) for s in sets) for x in support}
    assert min(weights.values()) > 0
    assert max(abs(w - 1) for w in weights.values()) <= rho / (1 - rho)
    for s in sets:
        assert sum(sign(x, s) * w for x, w in weights.items()) == 127 * int(s == 0)
    print("exact reweighting", len(support), "atoms", size, "constraints",
          "relative weights", min(weights.values()), max(weights.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    evaluation()
    tensors()
    rank_drop()
    reciprocal()
    private()
    short_parities()
    reweight()
