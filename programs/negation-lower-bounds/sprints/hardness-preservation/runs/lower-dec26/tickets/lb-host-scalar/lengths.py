"""Threshold addresses, ambient lengths and integer NOT readout controls."""
from math import isqrt


def prime(n):
    while True:
        if n > 1 and all(n % i for i in range(2, isqrt(n)+1)):
            return n
        n += 1


def address(z, a, bits):
    # Compare z with a fixed nonnegative address using only positive z.
    y = True
    for i in range(bits):
        x = bool(z & (1 << i))
        y = x and y if a & (1 << i) else x or y
    return y


def controls():
    cases = 0
    for q in range(6):
        cap = 2**q-1
        flags = [[address(z, cap-i, q) for z in range(cap+1)] for i in range(cap+1)]
        for u in range(cap+1):
            for r in range(u+1):
                for h in [0, 1]:
                    for z in range(cap+1):
                        for e in [0, 1]:
                            score = 2*r+h
                            got = any(flags[i][z] and (score >= 2*i+1 or e and score >= 2*i)
                                      for i in range(u+1))
                            assert got == (score >= 2*(cap-z)+1-e)
                            cases += 1
    print('address cases', cases)


def lengths():
    for ell in range(5, 12):
        log_n = 1 << ell
        n = 1 << log_n
        m = prime(log_n**2 * ell**3)
        w = isqrt(n//8)
        edges = w*(w-1)//2
        j = (edges//m).bit_length()-1
        t = 2*((1 << j)-1)
        assert (1 << j)*m <= edges < (1 << (j+1))*m
        assert edges//2 <= t*m <= 2*edges <= n//8
        assert n-t*m-edges >= 0
        base = log_n-ell
        # Use the integer part of sqrt(m) to illustrate the scale.
        # No choice of approximation constant or seed degree is inferred.
        k = isqrt(m)
        trial = m//(k*log_n)
        target = m//log_n
        slots = ((1 << base)-1)//t
        assert n//log_n == 1 << base
        for u in [0, trial, target, slots, slots+1]:
            q = (t*u).bit_length()
            assert 1 << q >= t*u+1 and (q == 0 or (1 << (q-1)) < t*u+1)
            assert (q <= base) == (u <= slots)
        print('L m j B floor(m/kL) floor(m/L) capacity',
              log_n, m, j, base, trial, target, slots)


if __name__ == '__main__':
    controls()
    lengths()
