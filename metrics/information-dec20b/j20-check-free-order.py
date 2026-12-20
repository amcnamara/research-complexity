"""Adversarial slot and selector tests. The slot constants are scaled down."""
from math import comb
from random import Random
import numpy as np


def check_order(order, H, M, L, t, bound):
    q = (t+1)**2
    R = H*q
    assert sorted(order) == list(range(H*M*L))
    seen = set()
    split = [0, 0]
    first = {}
    last = {}
    for i, u in enumerate(order):
        for v in (u-1, u+1):
            if 0 <= v < len(order):
                split[min(u, v)%2] += -1 if v in seen else 1
        if sum(split) > bound:
            assert 2*max(split) > bound
            return "check"
        seen.add(u)
        first.setdefault(u//L, i)
        last[u//L] = i

    slots = [[] for _ in range(H)]
    end = -1
    dropped = 0
    for j in sorted(last, key=last.get):
        g = j//M
        if len(slots[g]) == R:
            continue
        if first[j] > end:
            slots[g].append(j)
            end = last[j]
        else:
            dropped += 1
    assert dropped <= bound*H*R
    assert all(len(row) == R for row in slots)
    runs = []
    while slots:
        g = min(range(len(slots)), key=lambda i: last[slots[i][q-1]])
        row = slots.pop(g)[:q]
        slots = [[j for j in left if first[j] > last[row[-1]]] for left in slots]
        seqs = {}
        for j in row:
            for sign in (-1, 1):
                seqs[j, sign] = max([seqs[i, sign] for i in row if
                                     last[i] < last[j] and sign*i < sign*j] + [[]],
                                    key=len) + [j]
        run = max(seqs.values(), key=len)[:t+1]
        assert len(run) == t+1
        runs.append(run)
    active = {j for run in runs for j in run}
    induced = [u//L for u in order if u//L in active]
    assert induced == [j for run in runs for j in run for _ in range(L)]
    for run in runs:
        for length in range(1, t+2):
            suffix = set(sorted(run)[-length:])
            pos = [i for i, j in enumerate(induced) if j in suffix]
            assert max(pos)-min(pos)+1 == len(pos)
    return dropped


def slots():
    H, L, t, jump = 4, 5, 3, 8
    R = H*(t+1)**2
    M = H*R*(jump+1)  # tighter than needed in the theorem
    n = M*H*L
    rng = Random(2312)
    counts = []
    for r in range(1, 5):
        chunks = [list(range(i*n//r, (i+1)*n//r)) for i in range(r)]
        for i in range(2**r):
            parts = [c[::-1] if (i >> j)&1 else c for j, c in enumerate(chunks)]
            rng.shuffle(parts)
            result = check_order([u for row in zip(*parts) for u in row], H, M, L, t, jump)
            assert result != "check"
            counts.append(result)
    assert check_order(rng.sample(range(n), n), H, M, L, t, jump) == "check"
    return len(counts), max(counts)


def weights():
    cases = 0
    for b in (1, 5, 13, 19):
        for n in (2, 3, 5, 7):
            p = 2.0**(-b)
            target = np.array([comb(n, i)*p**i*(1-p)**(n-i) for i in range(n+1)])
            sq_affinity = np.array([0.75**i for i in range(n+1)])
            optimum = target @ sq_affinity
            assert abs(optimum - (1-p/4)**n) < 1e-14
            for mass in (target*sq_affinity/optimum, np.eye(n+1)[0],
                         np.eye(n+1)[-1], target[::-1]):
                val = np.sqrt(target*mass*sq_affinity).sum()**2
                assert val <= optimum + 1e-14
                if np.allclose(mass, target*sq_affinity/optimum, rtol=0, atol=0):
                    assert abs(val-optimum) < 1e-14
                cases += 1
    return cases


if __name__ == "__main__":
    print("interleavings and maximum discarded slots", slots())
    print("changed and zero control masses", weights())
