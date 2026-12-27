"""Finite arithmetic, transcript and length checks. No decision procedures."""


def length(d, k):
    power = 1 << max((k-1).bit_length(), len(d)+1)
    z = int("1"+d, 2)
    m = power + z
    assert k <= m < 2*power <= 4*(k + (1 << (len(d)+1)))
    return m


def decode(m):
    power = 1 << (m.bit_length()-1)
    assert m > power
    return bin(m-power)[3:]


def lengths():
    seen = {}
    count = 0
    for z in range(1, 2048):
        desc = bin(z)[3:]
        for k in (1, 2, 3, 7, 10, 32, 127, 1024):
            m = length(desc, k)
            assert seen.setdefault(m, desc) == desc == decode(m)
            s = (1 << k)-1
            assert int(bin(s)[2:].zfill(m), 2) == s
            count += 1
    return count


def transcripts(depth):
    # Complete binary trees with a truth bit at every internal node,
    # indexed from 1 in heap order. Zero answers need no certificate.
    count = 1 << ((1 << depth)-1)
    for tree in range(count):
        prefix = 1
        for _ in range(depth):
            prefix = 2*prefix + ((tree >> (prefix-1)) & 1)
        actual = prefix - (1 << depth)
        feasible = []
        for bits in range(1 << depth):
            node = 1
            for j in reversed(range(depth)):
                answer = (bits >> j) & 1
                if answer and not (tree >> (node-1)) & 1:
                    break
                node = 2*node + answer
            else:
                feasible.append(bits)
        assert max(feasible) == actual
        assert min(b ^ ((1 << depth)-1) for b in feasible) == (1 << depth)-1-actual
    return count


def search(words):
    # A universal length fixes the index, hence also the suffix.
    for mask in range(1 << (1 << words)):
        accepted = [j for j in range(1 << words) if mask >> j & 1]
        lo, hi = 0, (1 << words)-1
        if not accepted:
            continue
        steps = 0
        while lo < hi:
            mid = (lo+hi)//2
            if any(v <= mid for v in accepted):
                hi = mid
            else:
                lo = mid+1
            steps += 1
        assert steps <= words and lo == accepted[0]
    return 1 << (1 << words)


def blocks():
    checked = 0
    for d in (3, 11, 100, 777):
        for n in (32, 1024, 65536):
            log_p = d*(2*n+1)
            # Upper bounds obtained by allowing every positive index
            # the smallest possible space exponent, including earlier bits.
            indices = [log_p//(3 + (1 << e)) for e in range(1, log_p.bit_length())]
            pairs = sum(indices)
            full = sum(h*(h+1)//2 for h in indices)
            assert pairs <= log_p and full <= log_p**2
            if n >= 1024:
                assert full+1+n+log_p < n**4 < (1 << n)
                assert pairs < (3*n)*(n+1)//2
                assert pairs+(n+1).bit_length()+log_p < (1 << n)
                checked += 1
    return checked


if __name__ == "__main__":
    print(lengths(), "length trials", transcripts(4), "response trees")
    print(search(4), "language slices", blocks(), "successful paired stage budgets")
