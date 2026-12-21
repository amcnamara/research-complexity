"""Exact rational checks of the integer duration proof."""
from fractions import Fraction as F
from math import comb


def polynomials(T):
    # Recurrence from cos(2tx), coefficients in increasing order.
    q = [[0], [0, 1]]
    for t in range(1, T):
        a = q[t] + [0]
        b = q[t-1] + [0, 0]
        q.append([2*x-y-4*z+2*int(k == 1)
                  for k, (x, y, z) in enumerate(zip(a, b, [0]+q[t]))])
    return q


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def norm(a, u):
    result = F(0)
    for c in reversed(a):
        result = u*result+abs(c)
    return result


def log_controls(T, d):
    # Alternating binomial multiplicities of even/odd j. Repeat both lists
    # and normalize by the total on either side. Extra zeros are harmless.
    reps = 1024*T*T
    weights = [(-1)**j*comb(d+1, j)*reps for j in range(d+2)]
    n = sum(max(0, c) for c in weights)
    denom = sum(j*max(0, c) for j, c in enumerate(weights))
    pmax = F(d+1, denom)
    u = F(1, 16*T*T)
    assert sum(weights) == 0 and pmax < u and n*pmax**2 <= 1
    moments = [F(sum(c*j**k for j, c in enumerate(weights)), denom**k)
               for k in range(13*T+1)]
    assert not any(moments[:d+1]) and moments[d+1] != 0
    count = 0
    for q in polynomials(T)[1:]:
        power = [1]
        total = low = high = F(0)
        for ell in range(1, 14):
            power = mul(power, q)
            factor = F(2**ell, ell)
            total += factor*norm(power, u)
            terms = [c*moments[k] for k, c in enumerate(power)]
            low += factor*abs(sum(terms[:d+1]))
            high += factor*abs(sum(terms[d+1:]))
            assert low == 0 and total <= sum(F(1, j*2**j) for j in range(1, ell+1))
            assert high <= 2*n*total*(pmax/u)**(d+1)
            count += 1
    return count


def checks():
    q = polynomials(64)
    for t in range(1, 65):
        assert norm(q[t], F(1, 16*t*t)) <= F(3, 32)
        assert q[t][1] == t*t
        for i in range(2, t+1):
            assert q[t][i] == -4*sum((t-j)*q[j][i-1] for j in range(i-1, t))
    for j in range(1, 257):
        assert 4*(16*j**4+4*j**2) <= 9*(4*j**2-1)**2
        assert F(8*j, 4*j*j-1)-F(2, j) == F(2, j*(4*j*j-1))
    cases = sum(log_controls(T, d) for T in (1, 3, 8) for d in (4, 6, 8))
    print(f"64 rotation polynomials, 256 shot and tail weights, {cases} log comparisons")


if __name__ == "__main__":
    checks()
