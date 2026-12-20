"""Finite diagnostics for the one-sided positive-filter obstruction."""
from itertools import product
from math import log2, e
import numpy as np


def check(n=2, m=2, k=2):
    M = 1 << m
    p = 2.0 ** -n
    letters = list(product(range(M), repeat=n))
    seeds = list(product(range(1, M), repeat=n))
    bits = list(product([-1, 1], repeat=n))
    states = np.array(list(product(letters, seeds, bits)))
    x, s, b = states.transpose(1, 0, 2)
    side = len(states)
    mean_cos = np.cos((2*np.pi/M)*(x[:, None] - x)).mean(2)
    f = 1 - mean_cos/2
    A = np.sqrt(f)
    odd = np.array([i.bit_count() % 2 for i in range(M)])
    signs = 1 - 2*odd[x[:, None] & s]
    matches = (signs == b).mean(2)
    event = (matches == 1).astype(float)
    Z = 1+6*p+2*p*p
    psi = A*(1+event+event.T)
    assert abs(np.mean(psi**2)-Z) < 1e-12
    assert np.max(abs(A.mean(1)-A.mean())) < 1e-12
    # Check the mixture over one distinguished coordinate.
    mix = sum(1 - np.cos((2*np.pi/M)*(x[:, None, i]-x[:, i]))/2
              for i in range(n))/n
    assert np.max(abs(mix-f)) < 1e-12
    rng = np.random.default_rng(20)
    V, _ = np.linalg.qr(rng.standard_normal((side, 25)) +
                        1j*rng.standard_normal((side, 25)))
    H = (V*np.linspace(.2, 1, V.shape[1])) @ V.conj().T
    assert np.max(abs(H.imag)) > .001
    d = np.mean(A*(A-H@A)).real
    loss = 1 - np.mean(abs(H@psi)**2)/Z
    assert d <= 2*Z*loss + 8*p
    T = matches**k * (matches < 31/32)
    h = (31/32)**k
    a = A.mean()
    z = (np.mean(T*(H@event))).real
    # Integrated identity for the linear term from the first event.
    assert abs(np.mean(T*(H@(A*event))) - a*np.mean(T*(H@event))) < 1e-12
    assert np.mean(T*(H@(A*event.T))).real >= -h*np.sqrt(2*d*p)
    measured = abs(H@psi)**2 + loss*Z*f
    assert abs(np.mean(measured)-Z) < 1e-12
    delta = np.mean(T/A*(measured-psi**2))
    tv = np.mean(abs(measured-psi**2))/(2*Z)
    assert 2*a*z-h*(4*d+2*np.sqrt(2*d*p)+6*p) <= delta <= 2*h*Z*tv
    # Exact average trace identity for the random partitions.
    trace = spec = 0.
    for seed in seeds:
        sig = 1-2*odd[x & seed]
        for mask in product([0, 1], repeat=n):
            v = np.prod(sig**mask, axis=1)
            term = np.sum(abs(v @ V)**2*np.linspace(.2, 1, V.shape[1]))/side
            trace += term / len(seeds)
            weight = 0
            for indices in product(range(n), repeat=k):
                used = {i for i in indices}
                if all(not mask[i] or i in used for i in range(n)):
                    weight += 2.**-len(used) / n**k
            spec += term*weight / len(seeds)
    assert abs(p*spec - np.mean(matches**k*(H@event)).real) < 1e-12
    # For a given support, averaging over the possible characters is
    # the scaled projector on the corresponding zero-mean factors.
    reduced = V.reshape(len(letters), -1, V.shape[1]).mean(1)
    for i in range(n):
        U = reduced.reshape(M, M, -1)
        cov = np.mean(abs(U.mean(1-i) - reduced.mean(0))**2, axis=0)
        sample = np.mean([abs((1-2*odd[x[:, i] & a]) @ V / side)**2
                          for a in range(1, M)], axis=0)
        assert np.max(abs(sample - cov/(M-1))) < 1e-12
    print(f"side={side} trace={trace:.9f} loss={loss:.9f} TV={tv:.9f}")


def constants():
    def entropy(t):
        return -t*log2(t)-(1-t)*log2(1-t)
    assert entropy(1/8) < .55 and entropy(1/32) < .21
    for m in range(1, 1025):
        assert log2(4096*e*m)+m < 32*m
    m, n = 48, 2**80
    M = 1 << m
    k = n//(256*M*m)
    assert (1+3)-(m-1)/8 < 0
    assert k*log2(32/31) > 10000
    print(f"log2 M={m} log2 n={int(log2(n))} k={k} -log2 h={k*log2(32/31):.1f}")


if __name__ == "__main__":
    check()
    constants()
