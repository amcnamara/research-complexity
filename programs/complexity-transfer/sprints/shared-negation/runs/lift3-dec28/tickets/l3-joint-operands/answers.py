"""Finite checks of the scalar projection, votes, renewal and shrinkage."""
from itertools import product


def parity(a):
    return a.bit_count() & 1


def subsets(xs):
    for mask in range(1 << len(xs)):
        yield [x for i, x in enumerate(xs) if (mask >> i) & 1]


def test_scalar():
    # F takes the low one or two bits of a three-bit vector. Test all
    # two-bit labels, all linear bits e, and all pairs of partial tables.
    size = tests = actual = wrong_unchecked = 0
    replies = set()
    for num in (2, 4):
        fibers = [list(range(i, 8, num)) for i in range(num)]
        for a, b in product(range(8), repeat=2):
            H = [parity(x & a) + 2 * parity(x & b) for x in range(8)]
            if len({H[x] for x in fibers[0]}) != len(fibers[0]):
                continue
            for z in range(8):
                bit = [parity(x & z) for x in range(8)]
                forms = [[bit[x] ^ parity(u & H[x]) for x in range(8)] for u in range(4)]
                assert any(not any(row[x] for x in fibers[0]) for row in forms)
                def data(f):
                    return [({x for x in part}, [{row[x] for x in part} for row in forms])
                            for part in subsets(f)]
                sets = [data(f) for f in fibers]
                for i, j in product(range(num), repeat=2):
                    f = fibers[i ^ j]
                    truth = {(H[x], bit[x]) for x in f}
                    for (S, A), (T, B) in product(sets[i], sets[j]):
                        vals = [{l ^ r for l in L for r in R} for L, R in zip(A, B)]
                        answer = {(beta, e) for beta in range(4) for e in (0, 1)
                                  if all(e ^ parity(u & beta) in vals[u] for u in range(4))}
                        real = {(H[x ^ y], bit[x ^ y]) for x in S for y in T}
                        # A partial table can recover extra flags, but only true ones.
                        assert real <= answer <= truth
                        assert (not S or not T) == (not answer)
                        if len(S) == len(fibers[i]) and len(T) == len(fibers[j]):
                            assert answer == truth
                            size += 1
                            for x in f:
                                if (1 ^ bit[x]) in vals[0]:
                                    wrong_unchecked += 1
                                actual += 1
                        if answer != real:
                            replies.add((len(answer), len(real)))
                        tests += 1
    print("partial pairs, exact pairs, actual hits, wrong bits without label tests",
          tests, size, actual, wrong_unchecked)
    print("strict completion sizes (reported, explicit)", sorted(replies))


def common():
    # V=(Y,z), Y has three bits. Two sender maps are restrictions of
    # invertible row changes to the first two old equations. Their
    # labels and encoded bits differ. The last bit may be unobserved
    # by their equations. The joint label resolves the remaining choices.
    tests = negative_control = 0
    for f0, f1 in product((1, 2, 3), repeat=2):
        if f0 == f1:
            continue
        for e0, e1 in product((0, 1), repeat=2):
            F = [(parity(y & f0) ^ (z & e0)) + 2 * (parity(y & f1) ^ (z & e1))
                 for z in (0, 1) for y in range(8)]
            for mix in range(4):
                H = [(x >> 2) ^ parity(mix & x) for x in range(16)]
                assert len({H[x] for x in range(16) if not F[x]}) == 4
                for req in range(8):
                    # Correct sender uses its own label evaluated on (Y,0).
                    possible = [x for x in range(16)
                                if F[x] == F[req] and H[x] == H[req]]
                    assert possible == [req]
                    wrong = [x for x in range(16)
                             if F[x] == F[req] and H[x] == (req >> 2)]
                    negative_control += wrong != possible
                    tests += 1
    print("joint label requests, mismatches reusing the receiver label", tests, negative_control)


def intervals():
    cases = block = 0
    for s in range(1, 10):
        band = 8*s
        n = 4*s+3
        N = 4*s*((n+band+1+4*s-1)//(4*s))
        Z = [(i*i >> 3) % 2 for i in range(1, N+1)]
        at = lambda i: Z[i-1] if 1 <= i <= N else 0
        for r in range(n+1):
            start = r + band + 1
            first = ((start-1)//s)*s+1
            packet = [at(i) for i in range(first, first+2*s)]
            ext = [packet[start-first+j] for j in range(s)]
            assert ext == [at(start+j) for j in range(s)]
            for inc in product((0, 1), repeat=s):
                if r+sum(inc) > n:
                    continue
                old = [at(i) for i in range(r-band+1, r+band+1)] + ext
                rank = r
                for step, jump in enumerate(inc, 1):
                    rank += jump
                    old = old[jump:] if jump else old[:-1]
                    assert old == [at(i) for i in range(rank-band+1, rank+band+s-step+1)]
                    cases += 1
                block += 1
    print("whole blocks, interval transfers", block, cases)


if __name__ == "__main__":
    test_scalar()
    common()
    intervals()
