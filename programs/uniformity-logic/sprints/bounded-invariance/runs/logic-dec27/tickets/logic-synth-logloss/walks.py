"""Exact small matrix checks for the one-transition comparison, with integer scales."""
from random import Random

K = 512
D = 128*K


def rotation():
    # Old walk B on a four-cycle. P=(I+B)/2. Eight lazy steps have
    # counts 129,128,127,128 in a denominator of 512.
    row = [1, 0, 0, 0]
    for _ in range(8):
        row = [2*row[i]+row[i-1]+row[(i+1)%4] for i in range(4)]
    assert row == [128*n for n in (129, 128, 127, 128)]
    invol = []
    for x in range(4):
        for j in range(K):
            if j < 129:
                step, back = 0, j
            elif j < 257:
                step, back = 1, j+255
            elif j < 384:
                step, back = 2, j
            else:
                step, back = -1, j-255
            invol.append(K*((x+step) % 4)+back)
    assert all(invol[invol[i]] == i for i in range(4*K))
    return invol


def compare(f, rot):
    # Two scale factors, D for H and 4K for projection plus lazy step.
    sums = [sum(f[x*K:(x+1)*K]) for x in range(4)]
    smooth = [K*v+127*sums[i//K] for i, v in enumerate(f)]
    g = [2*sums[i]+sums[i-1]+sums[(i+1)%4] for i in range(4)]
    target = sum(v*smooth[rot[i]] for i, v in enumerate(smooth))
    # <g, B g> over K copies. D/(4K) = 32.
    old = K*32**2*sum(v*g[(i+1)%4] for i, v in enumerate(g))
    fresh_norm = D**2*sum(v*v for v in f)
    prior_norm = K*32**2*sum(v*v for v in g)
    energy = fresh_norm-target
    gain4 = 4*(old-target)+fresh_norm-prior_norm
    assert sum(g) == 4*sum(f)
    assert 0 <= energy <= 64*gain4, (energy, gain4)
    return old-target, gain4, energy


def checks():
    rot = rotation()
    rng = Random(193)
    assert compare([1]*(4*K), rot) == (0, 0, 0)
    # A function on ports constant along reversal, varying inside clouds.
    # With no diagonal shift the inequality even with zero RHS is false.
    bad = [int(j % K < 129) for j in range(4*K)]
    unshifted, shifted4, energy = compare(bad, rot)
    assert unshifted < 0 < energy < shifted4*64
    print("unshifted", unshifted, "four times shifted", shifted4, "energy", energy)
    tests = 2
    for j in (0, 1, 2, 3):
        between = [(1 if i//K == j else 0) for i in range(4*K)]
        compare(between, rot)
        tests += 1
    for _ in range(97):
        f = [rng.randint(-12, 12) for _ in rot]
        compare(f, rot)
        tests += 1
    print("walk score tests", tests, "sites", len(rot))


if __name__ == "__main__":
    checks()
