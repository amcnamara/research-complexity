"""Integer/rational verifier for the private four-letter converse."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

S = 10**12
D = 10**6  # scale of all weights
N = 200    # grid of reveal densities


def ln_bounds(a, b):
    assert b <= a <= 2*b
    x, y = a-b, a+b
    u, v = x, y
    lo = 0
    for k in range(16):
        lo += 2*S*u // ((2*k+1)*v)
        u *= x*x
        v *= y*y
    assert 2*S*9 < 8*33*3**33
    return lo, lo+17


NL, NH = ln_bounds(2, 1)


@lru_cache(None)
def ilog(k):
    j = k.bit_length()-1
    lo, hi = ln_bounds(k, 1 << j)
    return j*S+lo*S//NH, j*S+hi*S//NL+1


def upper_cost(a, b):
    """Bound -S log2(a/b) upwards by rounding a DOWN."""
    delta = max(a.bit_length()-16, 0)
    return ilog(b)[1] - ilog(a >> delta)[0] - delta*S


def low_h(u, v):
    return v*ilog(v)[0] - u*ilog(u)[1] - (v-u)*ilog(v-u)[1]


LL, LH = ilog(3)
LAM = (LL-S)*D


def binary_support(k, m, a, b):
    # t=k/N, c/(3k) is the weight on V inside the extension.
    c, d = 3*k-N, 3*k
    h = 1 << 14
    a0 = a*S-2*LAM
    fixed = (m*(low_h(N, d)+N*S) + 3*N*LAM)*h*h
    # p ranges over [P, P+size/2]. The first two reveal probabilities
    # range over the right triangle at X,Y with signed leg length step.
    todo = [(0, 0, 0, h)]
    steps = 0
    while todo:
        P, X, Y, step = todo.pop()
        steps += 1
        width = abs(step)
        end = P + width//2
        # Barycenters for upper bounds on both entropies by cross entropy.
        p0 = 4*P + width
        x0, y0 = 3*X+step, 3*Y+step
        z0 = 3*h-x0-y0
        v1 = upper_cost(p0, 4*h)
        v2 = upper_cost(4*h-p0, 4*h)
        u1 = upper_cost(3*c*p0+4*N*x0, 12*d*h)
        u2 = upper_cost(3*c*(4*h-p0)+4*N*y0, 12*d*h)
        u3 = upper_cost(4*N*z0, 12*d*h)
        def first(p):
            ent = (3*N-d)*(p*v1+(h-p)*v2) + c*(p*u1+(h-p)*u2)
            return m*h*ent - 3*N*2*a0*p*(h-p)
        def second(x, y):
            z = h-x-y
            ent = x*u1 + y*u2 + z*u3
            return N*m*h*ent + 3*N*b*S*(x*x+y*y+z*z-h*h//2)
        val = max(first(P), first(end))
        val += max(second(X,Y), second(X+step,Y), second(X,Y+step))
        # Bound the gap between a concave quadratic and vertex interpolation.
        val += 3*N*(max(-a0, 0) + max(-b, 0)*S)*width**2
        if val <= fixed:
            continue
        assert width > 2, (k,m,a,b,P/h,X/h,Y/h,step/h,(val-fixed)/(3*N*S*h*h*D))
        s = step//2
        for p in (P, P+width//4):
            todo.extend(((p,X,Y,s), (p,X+s,Y,s), (p,X,Y+s,s), (p,X+s,Y+s,-s)))
    return steps


def rows():
    path = Path(__file__).with_name("i20-coins-private-weights.txt")
    return [tuple(map(int, line.split())) for line in path.read_text().splitlines()]


def other_supports(k, m, a, b):
    t = F(k,N)
    u = F(1,3)/t
    M, A, B = F(m,D), F(a,D), F(b,D)
    # V has one output. Reveal mass on this output is p. Conditional
    # on missing it, the other two reveal probabilities can be equalized.
    assert 3*B*NH <= M*S
    assert 9*B*NH <= 4*M*u*S
    assert 3*B*S >= M*(ilog(N)[1] - ilog(2*(3*k-N))[0])
    # V can use all three valid outputs. Bound entropy around uniform.
    gamma = F(LH,S)-F(2,3)-F(low_h(N,3*k),3*N*S)
    ell = F(LL,S)
    lam = F(LH,S)-1
    c = F(4*S,3*NH)
    slack = ell + (A-2*lam)*F(2,3) + B/6 - M*(gamma+F(1,3))
    assert slack >= 0
    U = M*c*(1-t+t*(1-u)**2) - A+2*lam
    W = M*c*t*u*u-B
    C = M*c*t*u*(1-u)
    assert W > 0
    assert slack + (U-C*C/W)*F(2,3) >= 0, (k,float(slack),float(U-C*C/W))


def moments(data):
    assert len(set(row[0] for row in data)) == len(data)
    for k,m,a,b,e,f in data:
        assert 3*k > N and k < N and min(m,a,e) > 0
        assert (min(b,f) >= 0 if 2*k < N else max(b,f) <= 0)
    assert sum(b+f for k,m,a,b,e,f in data) == 0
    assert sum(row[1] for row in data) >= N*D
    # A has nonnegative values. For degrees at least 50, use the
    # total mass bound and z(t) <= exp(-4(t-1/3)) on [1/3,1).
    lam = F(LL,S)-1
    total = F(sum(a+e for k,m,a,b,e,f in data),2*N*D)
    assert total <= 2*lam*(F(2,3)-F(1,200))
    # Enclose the remaining integrals by monotone sums with a fixed
    # scale for powers. Round z^k down on the weighted side, up on
    # the unweighted side.
    divisions = 60
    num = divisions*N
    lhs = [0]*50
    rhs = [0]*50
    for k,m,a,b,e,f in data:
        for j in range(divisions):
            i = k*divisions+j+1
            weight = 2*divisions*a+(2*j+1)*(e-a)
            power = S
            for degree in range(1,50):
                power = power*(num-i)//(2*i)
                lhs[degree] += weight*(S-power)
    for i in range(num//3,num):
        power = S
        for degree in range(1,50):
            power = (power*(num-i)+2*i-1)//(2*i)
            rhs[degree] += S-power
    for degree in range(1,50):
        assert F(lhs[degree],2*divisions*D) <= 2*lam*rhs[degree], degree


if __name__ == "__main__":
    data = rows()
    moments(data)
    checks = 0
    for k,m,a,b,e,f in data:
        for i,x,y in ((k,a,b),(k+1,e,f)):
            other_supports(i,m,x,y)
            checks += binary_support(i,m,x,y)
    print(len(data), "density intervals and all Fourier degrees passed")
    print(checks, "binary-support cells and all endpoint tests passed")
