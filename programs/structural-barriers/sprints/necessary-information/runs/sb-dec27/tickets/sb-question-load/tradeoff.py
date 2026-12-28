"""Fixed-scale charge and geometric budget arithmetic, using integers."""
from math import comb, isqrt


def one_size():
    for h in range(4, 1025, 2):
        assert 3*h*h <= 48*comb(h//2, 2)
        assert 2 <= h-1
        # Contribution at one or two groups and missed-pair threshold 1/2.
        assert 4*(h-1) <= 8*h
    return 511


def several_sizes():
    g0 = 1024
    trials = 0
    for s in range(2, 41):
        sizes = [g0 * 16**j for j in range(s + 1)]
        n = [isqrt(g**11) for g in sizes]
        T = 2**(2*s) * n[s]
        h = 2 * (isqrt(isqrt(T)) // 2)
        base = h**4
        assert T <= 2*base <= 2*T
        block = [0]
        unrestricted = [0]
        for j in range(1, s+1):
            g = sizes[j]
            assert n[j]**2 == g**11
            assert 2*(g*g + 12*g**5) <= n[j]  # eta = 1/2
            copies = T // (2**j * n[j])
            assert T <= 2**(j+1)*n[j]*copies <= 2*T
            assert 2*copies*g**6 >= T*isqrt(g0)*2**j
            base += copies * (n[j] + g*g)
            block.append(4*copies*g**6)
            unrestricted.append(4*copies*g**4)
        assert base <= 3*T
        for t in range(1, s+1):
            C = 64*isqrt(g0)*2**t
            assert sum(block[:t+1]) <= 8*T*isqrt(g0)*2**t
            assert 2*(base + sum(block[:t+1])) <= C*T
            assert sum(unrestricted[t+1:])*g0*isqrt(g0)*127*2**(7*t) <= 4*T
            # Same choice of C in the two lower bounds when scale j exists.
            for A, cap in [(8192, 3), (32768, 16)]:
                j = 1
                while isqrt(g0)*2**j < A*C:
                    j += 1
                if j <= s:
                    assert isqrt(g0)*2**j >= 1024*(cap+5)*C
                    assert sizes[j]**2 * g0**2 < (2*A*C)**8
                    trials += 1
    return trials


if __name__ == "__main__":
    print("charge sizes", one_size(), "lower bound choices", several_sizes())
