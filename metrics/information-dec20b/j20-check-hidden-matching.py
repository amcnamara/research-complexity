"""Exact adverse paths for stopped likelihoods with a moving leader."""
from fractions import Fraction as F
from itertools import product

N = 3


def run(b, limits):
    cross = [[F(0) for _ in limits] for _ in range(N)]
    pre = [[F(0) for _ in limits] for _ in range(N)]
    second = [[F(0) for _ in range(N)] for _ in range(N)]
    mix2 = guess = F(0)
    leaves = later = 0

    def walk(j, count, score, full, stop, hit, weight):
        nonlocal mix2, guess, leaves, later
        if j == len(limits) or (j > 0 and max(score) < 0):
            for i in range(N):
                for k in range(N):
                    second[i][k] += weight*stop[i]*stop[k]
                if hit[i] >= 0:
                    cross[i][hit[i]] += weight*full[i]
            mix2 += weight*(sum(stop)/N-1)**2
            guess += weight*max(stop)/N
            leaves += 1
            return
        a, c, d = sorted(range(N), key=lambda i: (score[i], -count[i], i), reverse=True)
        batch = [(a,c,d), (a,a,c), (a,d), (c,c)][j]
        planned = [count[i]+batch.count(i) for i in range(N)]
        next_hit = list(hit)
        for i in range(N):
            if hit[i] < 0 and planned[i] > limits[j]:
                next_hit[i] = j
                pre[i][j] += weight*stop[i]
            if hit[i] >= 0 and i in batch and planned[i] <= limits[j]:
                later += 1  # stopped even if the next cap becomes permissive
        for tosses in product((-1,1), repeat=len(batch)):
            new_s, new_f, new_z = list(score), list(full), list(stop)
            for i, toss in zip(batch, tosses):
                new_s[i] += toss
                new_f[i] *= 1+b*toss
                if next_hit[i] < 0:
                    new_z[i] *= 1+b*toss
            walk(j+1, planned, new_s, new_f, new_z, next_hit, weight/2**len(batch))
    walk(0, [0]*N, [0]*N, [F(1)]*N, [F(1)]*N, [-1]*N, F(1))
    assert cross == pre and later > 0
    assert all(second[i][k] == 1 for i in range(N) for k in range(N) if i != k)
    assert all(second[i][i] <= (1+b*b)**limits[-1] for i in range(N))
    tr = sum(second[i][i] for i in range(N))
    assert mix2 == (tr-N)/N**2 and guess**2 <= tr/N**2
    # Invalid lookahead: activate only on a favorable current result.
    assert (1+(1+b))/2 > 1
    return leaves, later


if __name__ == "__main__":
    for b in (F(1, 1000), F(1, 2), F(999, 1000)):
        for limits in ((1, 2, 4, 6), (1, 1, 5, 7)):
            print(b, limits, run(b, limits))
