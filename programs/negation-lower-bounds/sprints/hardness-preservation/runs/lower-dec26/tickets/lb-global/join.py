"""Positive sum comparisons and a signed readout. See sum.md for the model."""
from itertools import product
from sweep import DAG


def bits(k, n):
    return [(k >> i) & 1 for i in reversed(range(n))]


def pairs(k, n):
    return [(b, 1-b) for b in bits(k, n)]


def tree(values, maj):
    # Pivot zero is the large ballot. Subsequent pivots are in heap order.
    a = list(values)
    for i in reversed(range(len(a)//2)):
        a[i] = maj(a[i], a[2*i+1], a[2*i+2])
    return a[0]


class Join(DAG):
    def __init__(self, t, u, v, signed):
        self.t, self.u, self.v = t, u, v
        self.q, self.h = (t*u+v).bit_length(), v.bit_length()
        data = t*(2*u+1) + 2*v+1
        super().__init__(data + (0 if signed else 2*self.q+1))
        self.head = [1] + self.inputs[:2*v+1]
        self.calls = 0
        self.rank = []
        self.answers = []
        for start in range(2*v+1, data, 2*u+1):
            row = self.inputs[start:start+2*u+1]
            self.rank.extend(row[1::2])
            self.answers.append(row[::2])
        self.order, self.moves = self.sort()
        if signed:
            prefix = []
            for i in range(self.q):
                addr = prefix + [(1, 0)] + [(0, 1)]*(self.q-i-1)
                b = self.cut(addr, 1)
                prefix.append((b, self.gate("~", b)))
            self.out = self.cut(prefix, 0)
        else:
            addr = list(zip(self.inputs[data:-1:2], self.inputs[data+1:-1:2],
                            strict=True))
            self.out = self.cut(addr, self.inputs[-1])
        assert self.count("~") == (self.q if signed else 0)
        assert self.calls == (self.h+1)*((self.q+1) if signed else 1)

    def either(self, a, b):
        return self.gate("|", a, b)

    def both(self, a, b):
        return self.gate("&", a, b)

    def maj(self, a, b, c):
        return self.either(self.both(a, b), self.both(self.either(a, b), c))

    def sort(self):
        # Bitonic network, padded with zeros.
        n = len(self.rank)
        if not n:
            return [], []
        m = 1 << (n-1).bit_length()
        row = self.rank + [0]*(m-n)
        moves = []
        for depth in range(1, m.bit_length()):
            for split in reversed(range(depth)):
                for i in range(m):
                    j = i ^ (1 << split)
                    if j <= i:
                        continue
                    a, b = row[i], row[j]
                    k, l = (j, i) if i & (1 << depth) else (i, j)
                    row[k], row[l] = self.either(a, b), self.both(a, b)
                    moves.append((i, j, a, b, k, l))
        return row, moves

    def unsort(self, negative):
        neg = negative + [1]*(len(self.order)-len(negative))
        for i, j, a, b, k, l in reversed(self.moves):
            neg[i], neg[j] = (self.either(neg[k], self.both(y, neg[l]))
                              for y in (b, a))
        return neg[:len(self.rank)]

    def xor(self, x, y):
        return tuple(self.either(self.both(x[0], y[j]), self.both(x[1], y[1-j]))
                     for j in (1, 0))

    def diff(self, addr, guess):
        # Signed difference addr - guess on two extra bits. Pairs give both signs.
        z = [(0, 1)]*(self.q+2)
        x = z[:len(z)-len(addr)] + addr
        y = z[:len(z)-len(guess)] + guess
        carry = (1, 0)
        out = []
        for a, b in reversed(list(zip(x, y, strict=True))):
            b = b[::-1]
            out.append(self.xor(self.xor(a, b), carry))
            carry = tuple(self.maj(a[i], b[i], carry[i]) for i in (0, 1))
        return out[::-1]

    def flags(self, word, maximum):
        # Share all prefixes of 0,...,maximum.
        level = [1]
        for shift, (a, na) in zip(reversed(range(len(word))), word, strict=True):
            level = [self.both(level[i//2], a if i % 2 else na)
                     for i in range((maximum >> shift)+1)]
        return level

    def query(self, word, even):
        # Toy implementation of the hidden ballot comparator, using its cuts
        # as unary data. The combining logic sees only the output of each call.
        self.calls += 1
        r = 0
        for i, flag in enumerate(self.flags(word, self.v)):
            threshold = self.head[2*i + (0 if even else 1)]
            r = self.either(r, self.both(threshold, flag))
        return r

    def tail(self, addr, word):
        offset = self.diff(addr, word)
        flags = self.flags(offset, len(self.rank))
        gt = ge = less = offset[0][0]
        ge = self.either(ge, flags[0])
        neg = []
        for i, wire in enumerate(self.order[:len(self.rank)]):
            gt = self.either(gt, self.both(flags[i], wire))
            ge = self.either(ge, self.both(flags[i+1], wire))
            less = self.either(less, flags[i])
            neg.append(less)
        return gt, ge, neg

    def cut(self, addr, even):
        prefix = []
        for k in range(self.h):
            mid = prefix + [(1, 0)] + [(0, 1)]*(self.h-1-k)
            first = self.query(mid, True)
            second = self.tail(addr, mid)[0]
            prefix.append((first, second))
        gt, ge, neg = self.tail(addr, prefix)
        original = self.unsort(neg)
        answers = [self.query(prefix, False)]
        for i, odd in enumerate(self.answers):
            choice = odd[-1]
            for j, wire in enumerate(odd[:-1]):
                choice = self.either(choice, self.both(wire, original[i*self.u+j]))
            answers.append(choice)
        result = self.either(gt, self.both(ge, self.either(even, tree(answers, self.maj))))
        for a, b in reversed(prefix):
            result = self.maj(a, b, result)
        return result


def rows(c):
    for ranks in product(range(c.v+1), *([range(c.u+1)]*c.t)):
        for values in product((0, 1), repeat=c.t+1):
            data = []
            for i, (r, y) in enumerate(zip(ranks, values, strict=True)):
                keys = range(1, 2*c.v+2) if i == 0 else range(1, 2*c.u+2)
                data.extend(int(2*r+y >= j) for j in keys)
            f = tree(values, lambda a, b, d: int(a+b+d >= 2))
            yield data, sum(ranks), f


def packed(c, signed):
    # Run the binary gates on all rows, in parallel bit lanes.
    arrays = list(rows(c))
    mask = (1 << len(arrays))-1

    def column(seq):
        return int("".join(map(str, seq)), 2)

    inputs = [column(z) for z in zip(*(x for x, _, _ in arrays), strict=True)]
    count = 0
    for k in range(1 if signed else 2 << c.q):
        vals = [0, mask, *inputs]
        if not signed:
            vals += [b*mask for pair in pairs(k//2, c.q) for b in pair]
            vals.append(mask*(1-k%2))
        j = 0
        for op, a, b in c.gates:
            if op == "~":
                assert signed
                assert vals[a] == column(bits(r, c.q)[j] for _, r, _ in arrays)
                j += 1
                vals.append(vals[a] ^ mask)
            else:
                vals.append(vals[a] & vals[b] if op == "&" else vals[a] | vals[b])
        assert vals[c.out] == column(f if signed else int(2*r+f >= k)
                                     for _, r, f in arrays)
        count += len(arrays)
    return count


if __name__ == "__main__":
    checks = [0, 0]
    for t, u, v in [(2, u, v) for u in range(4) for v in range(6)] + [(6, 1, 1)]:
        for signed in (False, True):
            c = Join(t, u, v, signed)
            checks[signed] += packed(c, signed)
            if t == 6:
                print("signed", signed, "total gates", len(c.gates),
                      "head calls", c.calls, "NOTs", c.count("~"))
    print("positive probes", checks[0], "signed rows", checks[1])
