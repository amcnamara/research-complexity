"""Small checks of the changed selector and paired rank-zero inputs."""
from itertools import combinations


def select(b, w, r, z, limit):
    # Compare all thresholds using only r and z in unary.
    def test(a):
        return any(z >= j and r >= max(0, a - w*j) for j in range(limit+1))

    nodes = [(True, 0, b)]
    word = []
    while len(nodes) < b:
        hit = [on and test(w*((lo+hi)//2)) for on, lo, hi in nodes]
        bit = any(hit)
        word.append(bit)
        next_nodes = []
        for on, lo, hi in nodes:
            mid = (lo+hi)//2
            next_nodes.extend(((on and not bit, lo, mid), (on and bit, mid, hi)))
        nodes = next_nodes
    leaves = [lo for on, lo, _ in nodes if on]
    index = sum(int(bit) << i for i, bit in enumerate(reversed(word)))
    assert leaves == [index] == [r//w + z]
    for j in range(w+1):
        assert test(w*index+j) == (r >= w*(index-z)+j)
    return index


def arithmetic():
    boundaries = calls = 0
    for e in range(20, 250):
        for v in (2**e - 1, 2**e, 2**e + 1, 3*2**(e-1)):
            b = 1 << ((16*v-1).bit_length()-16)
            for w, divisor in ((4, 16), (5, 4)):
                assert 9*v//10000 + w*(b//divisor-1) < w*b
                boundaries += 1
    for b in (16, 32, 64):
        for w, divisor in ((4, 16), (5, 4)):
            limit = b//divisor - 1
            for r in range(w*(b-limit)):
                for z in range(limit+1):
                    assert select(b, w, r, z, limit) == r//w + z
                    calls += 1
    print("integer endpoints, selector evaluations:", boundaries, calls)


def pairs():
    # K5, one vertex per group, one crossed edge edited at the unobserved
    # endpoint. Every original edge bit is read at its smaller endpoint.
    edges = list(combinations(range(5), 2))
    cases = 0
    for raw in range(1 << len(edges)):
        p = {e: [(raw >> i) & 1]*2 for i, e in enumerate(edges)}
        def report(rows):
            return sum(rows[e][0] << i for i, e in enumerate(edges))
        for e in edges:
            p[e][1] ^= 1
            assert report(p) == raw
            assert [d for d in edges if p[d][0] != p[d][1]] == [e]
            # The unique nonzero slope is on e. Route offset demands to
            # vertex zero, which carries the singleton charge.
            u, v = e
            charges = [1, 0, 0, 0, 0]
            need = charges.copy()
            need[u] ^= p[e][0]
            need[v] ^= p[e][1]
            for i in range(5):
                value = sum((need[y] if x == 0 else 0) ^ (p[d][int(y == i)] if d == e else 0)
                            for d in edges for x, y in [d] if i in d)
                assert value % 2 == charges[i]
            p[e][1] ^= 1
            cases += 1
    print("paired singleton rows with a common report and opposite signs:", cases)


if __name__ == "__main__":
    arithmetic()
    pairs()
