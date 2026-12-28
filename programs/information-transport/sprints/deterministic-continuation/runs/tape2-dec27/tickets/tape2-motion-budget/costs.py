"""Scale and crossing checks for transfer.md and comparison.md."""
from itertools import product
from math import isqrt


def schedules():
    rows = 0
    for denom, exponent in product((9, 11, 16, 37), (192, 384, 768)):
        n = denom * exponent
        B = 1 << (n-1)
        Z = exponent << exponent
        Q = 1 << ((Z.bit_length()-1)//2-8)
        k = Q**2
        l = 1 << (n-1).bit_length()
        t = isqrt(k//n)
        H = Q*(Q//t)
        r = (32*Z+H-1)//H
        assert H % Q == 0 and 32*Z <= r*H <= 33*Z
        assert (Q << 1) > n and k*(1 << 16) <= Z < k*(1 << 18)
        for g, cap, K in [(1, 33*Z, k*l), (Q, (33*Z+Q-1)//Q, k)]:
            assert B % K == K % k == k % g == 0
            assert cap*(g+n) <= (1 << 26)*K
            assert K**7*n**6 < B  # sample polynomial, not an asymptotic proof
            assert K*B*n < B**2
            assert r*H <= cap*g
            for p in (1, 16, 1024):
                assert k % p == 0
                assert (B//K)*(4*(K//k)*(k//p)+2*(K//p)) == 6*(B//p)
                assert (B//k)*k**2 + (B//K)*k*K == 2*B*k
                rows += 1
        # binom(a,R) >= (a/R)^R. Lower-bound log by whole bits.
        a, R = B//4, 33*Z
        lower = R*((a//R).bit_length()-1)
        assert lower > 8*Z + Z*n
    print("parameter, block and packing cases", rows)


def views():
    # A crossing carries the next bit in state. Each probe in the common
    # buffer must distinguish the words even though all crossing counts agree.
    runs = signatures = 0
    for k, gap in product(range(1, 9), (2, 5, 11)):
        right = k+gap
        cuts = range(k, right+1)
        right_views = {edge: {} for edge in cuts}
        counts = {edge: set() for edge in cuts}
        for word in product((0, 1), repeat=k):
            head, moves, tape = right, 0, list(word)+[None]*(gap+k)
            entries = {cut: [] for cut in cuts}

            def go(target, bit):
                nonlocal head, moves
                while head != target:
                    u = head + (1 if head < target else -1)
                    if u in cuts and u > head:
                        entries[u].append(bit)
                    head, moves = u, moves+1

            for x in range(k):
                go(x, None)
                carry, tape[x] = tape[x], None
                go(right+x, carry)
                tape[head] = carry
            assert tuple(tape[right:]) == word
            for edge in cuts:
                message = tuple(entries[edge])
                assert message == word and message not in right_views[edge]
                right_views[edge][message] = tuple(tape[right:])
                counts[edge].add(len(message))
                signatures += 1
            assert sum(map(len, entries.values())) == k*(gap+1) <= moves
            runs += 1
        assert all(len(right_views[e]) == 2**k and counts[e] == {k} for e in cuts)
    print("right-side copies and edge records", runs, signatures)


def alternatives():
    tests = 0
    for a, C, K, B, P, T in product((1, 3), (1, 7), (3, 9), (7, 100), range(40), range(60)):
        fee = C*K*B
        max_return = C*K*(B+P)+T
        for J in (2*a*fee, a*max_return, a*max_return+1):
            if 2*a*fee <= J <= a*max_return:
                assert J <= 2*a*(C*K*P+T)
                tests += 1
                if 2*a*C*K*(B+P) <= J:
                    assert J <= 2*a*T
    print("finite absorption tests", tests)


if __name__ == "__main__":
    schedules()
    views()
    alternatives()
