"""Binomial residues and a balanced deterministic menu map."""
from math import comb
from itertools import product

cases = 0
for n in range(1,201):
    k = 1 << (64*n-1).bit_length()
    q = 1 << (((k.bit_length()-1)+2)//3)
    assert k <= q**3 < 8*k and q**3 % k == 0
    for N in {n, (n+1)//2}:
        mass = [0]*q
        for i in range(N+1):
            mass[i % q] += comb(N,i)
        norm = 1 << N
        gap = sum(abs(q*x-norm) for x in mass)
        assert gap**2 * (N+1) <= (2*q*norm)**2 * (q-1)**2
        cases += 1

for bits in range(6,16):
    k = 1 << bits
    q = 1 << ((bits+2)//3)
    counts = [0]*k
    for x,y,z in product(range(q),repeat=3):
        counts[(x+q*y+q*q*z)%k] += 1
    assert set(counts) == {q**3//k}

print("exact residue distances", cases, "balanced menu maps", 10)
