"""Exact gate-price arithmetic and small evaluations using Boolean wire columns."""
from itertools import combinations
from math import isqrt
from random import Random


def ceildiv(a, b):
    return (a+b-1)//b


def budgets():
    tested = first = odd = 0
    assert [L for L in range(1, 61) if L > 10*(L-1).bit_length()] == [1]
    for L in sorted(set(range(61, 513)) |
                    {2**i+j for i in range(9, 14) for j in (-1, 0, 1)}):
        H = (L-1).bit_length()
        w = 1 << (3*H)
        lo, top = 1 << L, 2 << L
        delta = L-10*H
        u = L-6*H
        if delta <= 0:
            assert 65 <= L <= 70  # D cannot be positive at this jump.
            continue
        assert 3*H <= L and L**3 <= w < 8*L**3
        assert (64*L)**2 <= lo and 2000*L**5 <= lo
        candidates = {lo, lo+1, top-1, top-2}
        for z in (lo, (lo+top)//2, top-1):
            bucket = z*delta//w
            ell = (z*delta).bit_length()-1
            for boundary in (bucket*w, (bucket+1)*w, 1 << ell, 2 << ell):
                candidates.update(ceildiv(boundary, delta)+j for j in (-1, 0, 1))
        for S in sorted(candidates):
            if not lo <= S < top:
                continue
            M = S*delta//w
            D = w*M
            ell = D.bit_length()-1
            m, r = 1 << ell, 1 << (2*(ell//2))
            b = D-m
            assert b % w == m % w == 0 and L <= ell <= L+H
            assert 0 <= b < m and r in (m, m//2)
            J = ceildiv(w, u)
            assert J*M*L**2 <= S*(L**2-4*H*L+1)
            assert 3*J*(1 << u)*L**3 <= 3*S
            assert (ell+1)*M*L <= 2*S
            # The largest n uses an exact integer square root. No 2^n allocation.
            for n in ((b+r*m-1).bit_length(), isqrt(S)):
                assert n**2 <= S and n >= (b+r*m-1).bit_length()
                aux = 32*n+1000*L**4
                assert aux*L <= S
                assert J*(M+3*(1 << u))+(ell+1)*M+aux < S
                tested += 1
                first += (L == 61)
                odd += ell % 2
    print('budget checks', tested, 'at first field length', first, 'odd log m', odd)


def mul(x, y, modulus):
    a = 0
    while y:
        if y & 1:
            a ^= x
        y >>= 1
        x <<= 1
        if x.bit_length() == modulus.bit_length():
            x ^= modulus
    return a


class Gates:
    def __init__(self, n, supplied):
        self.cost = 0
        self.mask = (1 << (1 << n))-1
        # Bit i of a wire is the result at physical address i.
        self.inputs = [self.mask//((1 << (1 << j))+1) << (1 << j) for j in range(n)]
        if supplied:
            self.zero, self.one = 0, self.mask
        else:
            self.zero = self.and_(self.inputs[0], self.inv(self.inputs[0]))
            self.one = self.inv(self.zero)

    def inv(self, x):
        self.cost += 1
        return self.mask ^ x

    def and_(self, a, b):
        self.cost += 1
        return a & b

    def or_(self, a, b):
        self.cost += 1
        return a | b

    def xor(self, a, b):
        return self.and_(self.or_(a, b), self.inv(self.and_(a, b)))

    def mux(self, flag, a, b):
        return self.or_(self.and_(flag, a), self.and_(self.inv(flag), b))

    def match(self, controls, index, enable):
        for j, (direct, complement) in enumerate(controls):
            enable = self.and_(enable, direct if index >> j & 1 else complement)
        return enable

    def pairs(self, wires):
        return [(x, self.inv(x)) for x in wires]

    def field_product(self, a, y, modulus):
        t = len(a)
        coeff = [self.zero]*(2*t-1)
        for i in range(t):
            for j in range(t):
                coeff[i+j] = self.xor(coeff[i+j], self.and_(a[i], y[j]))
        out = coeff[:t]
        for j in range(t, 2*t-1):
            power = 1 << j
            while power.bit_length() > t:
                power ^= modulus << (power.bit_length()-1-t)
            for i in range(t):
                if power >> i & 1:
                    out[i] = self.xor(out[i], coeff[j])
        return out

    def evaluate(self, t, ell, modulus, U, X, b, low, u):
        m, w = 1 << ell, 1 << low
        n = len(self.inputs)
        assert b % w == 0 and (b == 0 or n > ell+2*t)
        bits = self.inputs
        suffix = self.one
        for x in bits[ell+2*t:]:
            suffix = self.and_(suffix, x)
        first = self.one
        for x in bits[ell:]:
            first = self.and_(first, self.inv(x))
        y, v = bits[:t], bits[t:2*t]
        s, a = bits[ell:ell+t], bits[ell+t:ell+2*t]
        p = self.field_product(a, y, modulus)
        routed = [self.xor(self.xor(x, j), k) for x, j, k in zip(v, s, p)]
        if ell > 2*t:
            routed = [self.mux(bits[2*t], x, j) for x, j in zip(v, routed)]
        z = y+routed+bits[2*t:ell]
        columns = self.pairs([self.mux(suffix, z[i], bits[i]) for i in range(low)])
        hot = [self.match(columns, i, self.one) for i in range(w)]
        banks = []
        for data, length, wires, enable in ((U, m, z, suffix), (X, b, bits, first)):
            row_bits = self.pairs(wires[low:ell])
            for i in range(length//w):
                banks.append((data >> (i*w), self.match(row_bits, i, enable)))
        result = self.zero
        for j in range(0, w, u):
            size = min(u, w-j)
            subsets = [self.zero]
            for x in hot[j:j+size]:
                subsets += [self.or_(p, x) for p in subsets]
            indicator = {}
            for row, wire in banks:
                p = row >> j & ((1 << size)-1)
                if p:
                    indicator[p] = self.or_(indicator[p], wire) if p in indicator else wire
            for p, wire in indicator.items():
                result = self.or_(result, self.and_(wire, subsets[p]))
        return result


def evaluations():
    rng = Random(119)
    tests = addresses = selections = 0
    for t, modulus in ((1, 3), (2, 7), (3, 11), (3, 13), (4, 19), (4, 25)):
        q = 1 << t
        r = q*q
        lines = []
        for a in range(q):
            for z in range(q):
                lines.append(sum(1 << ((z ^ mul(a, y, modulus))*q+y) for y in range(q)))
        assert all((x & y).bit_count() <= 1 for x, y in combinations(lines, 2))
        if q <= 8:
            for group in combinations(lines, q//2):
                union = 0
                for line in group:
                    union |= line
                assert 4*union.bit_count() >= q*q
                selections += 1
        for ell in (2*t, 2*t+1):
            m = 1 << ell
            U = rng.getrandbits(m)
            slots = 0
            for j in range(r):
                a, s = divmod(j, q)
                image = [(v ^ s ^ mul(a, y, modulus))*q+y
                         for v in range(q) for y in range(q)] + list(range(r, m))
                assert all(image[image[i]] == i for i in range(m))
                slot = sum(((U >> pos) & 1) << i for i, pos in enumerate(image))
                slots |= slot << (j*m)
            for low in sorted({1, min(ell, 3), min(ell, 4)}):
                w = 1 << low
                for b in sorted({0, w, m-w}):
                    if b >= m:
                        continue
                    for n in range(ell+2*t+int(b > 0), ell+2*t+2):
                        X = rng.getrandbits(b)
                        target = X | (slots << ((1 << n)-r*m))
                        for u in sorted({1, min(w, 3)}):
                            cost = []
                            for supplied in (True, False):
                                g = Gates(n, supplied)
                                assert g.evaluate(t, ell, modulus, U, X, b, low, u) == target
                                aux = (3*int(not supplied) + 9*t*t + 8*t + 3*n
                                       + 11*ell + low*w)
                                rows = (m+b)//w
                                assert g.cost <= (aux + (ell+1)*rows
                                                  + ceildiv(w, u)*(rows+3*(1 << u)))
                                cost.append(g.cost)
                                tests += 1
                                addresses += 1 << n
                            assert cost[1] == cost[0]+3
    print('circuits', tests, 'addresses', addresses, 'distinct line selections', selections)


if __name__ == '__main__':
    budgets()
    evaluations()
