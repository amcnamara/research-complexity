"""Numerical replays for sharp.md. The threshold comparisons use rationals."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, cosh, exp, fsum, log, log1p, prod, sqrt, tanh

counts = Counter()
TOL = 1e-9


def close(a, b):
    assert abs(a-b) < TOL, (a, b)


def phi(x):
    return log(2) if x == 1 else ((1+x)*log1p(x)+(1-x)*log1p(-x))/2


def rate(z, x):
    return z*phi(x)-phi(z*x)


def js(a, b):
    return fsum(u*log(2*u/(a+b)) for u in (a, b) if u)


def plane(t, x):
    h, low = t*(1+x), t*(1-x)
    jp = lambda y: log(2*y/(1+y))
    gamma = (jp(h)-jp(low))/(h-low)
    beta = jp(h)+gamma*low
    lam = js(1, h)+js(1, low)-beta*(h+low)+gamma*h*low
    assert beta < log(2) and gamma > 0
    close(lam+beta*(h+low)-gamma*h*low, js(1, low)+js(1, h))
    return lam, beta, gamma


def corners():
    for t, x in product((0.03, 0.5, 1, 1.5, 6), (0.02, 0.5, sqrt(0.5), 0.99)):
        lam, beta, gamma = plane(t, x)
        for i, j, p, q in product((0, 0.001, 0.5, 1, 3, 7, 29), repeat=4):
            a, b, c, d = i*p, j*p, i*q, j*q
            assert js(a, b)+js(a, c)+TOL >= lam*a+beta*(b+c)-gamma*d
            counts["supporting planes on products"] += 1


def bern(k, a, p):
    return p**a.bit_count() * (1-p)**(k-a.bit_count())


def kl(p, q):
    return fsum(y*log(y/q[a]) for a, y in p.items() if y)


def info(k, x, z, perturb):
    """Form the joint law explicitly on selectors, free bits and seed signs.
    A separate all-column term gives unequal shifts. Additional products
    supported on hits change singleton means without touching this law.
    """
    full, bits = range(2**k), [1 << j for j in range(k)]
    prior = {a: bern(k, a, z/2) for a in full}
    uniform = {w: 2.0**(-k) for w in full}
    shift = {a: (a % 4)/3 if perturb else 0 for a in full}
    mu = {a: (a+1)*prior[a] for a in full if a % 5} if perturb else prior
    total = fsum(mu.values())
    mu = {a: p/total for a, p in mu.items()}
    joint, wu, ws, selector = (Counter() for _ in range(4))
    for w, u in product(full, repeat=2):
        a, b = w & u, u & ~w
        if a not in mu:
            continue
        mass = uniform[w]*bern(k, u, z)*mu[a]/prior[a]/(1+shift[a])
        for seed in full:
            post = prod(1+x if bool(seed & bit) == bool(a & bit) else 1-x
                        for bit in bits if u & bit) / 2**k
            joint[w, u, seed] = mass*post
        joint[w, u, -1] = mass*shift[a]
    for (w, u, seed), p in joint.items():
        wu[w, u] += p
        ws[w, seed] += p
        selector[w] += p
    close(fsum(joint.values()), 1)
    mutual = fsum(p*log(p*selector[w]/(wu[w, u]*ws[w, s]))
                  for (w, u, s), p in joint.items() if p)
    if not perturb:
        close(mutual, k*rate(z, x))
        counts["conditional equalities"] += 1
        return
    t = z/(1-z)
    eps = x*x
    lam, beta, gamma = plane(t, x)
    l0 = (lam+t*beta-t*log(t))/(2+t) + log((1+t)/2)
    l1 = beta-gamma*t*(1-eps)-log(t)+log((1+t)/2)
    close((1-z/2)*l0+z*l1/2, rate(z, x))
    alpha = z/(2-z)
    predicted = price = 0
    for a in mu:
        score = (k-a.bit_count())*l0+a.bit_count()*l1
        for bit in bits:
            if not a & bit:
                continue
            # Add a nonnegative product on a specified common bit.
            def singleton(b):
                extra = (1+(b | bit) % 3)/8
                return (1-eps+shift[a]+extra)/(1+shift[a])
            mean = fsum(bern(k-a.bit_count(), b, alpha)*singleton(b) for b in full if not b & a)
            score += t*gamma*(1-mean-eps)
        predicted += mu[a]*score
        price += prior[a]*exp(score)
    assert predicted <= mutual + kl(mu, prior)-kl(selector, uniform) + TOL
    assert price <= 2**k+1+k+TOL
    if abs(z-tanh(phi(x)/x)/x) < 1e-10:
        close(l0, l1)
        close(l1, log(cosh(phi(x)/x)))
        close(t*gamma, -log1p(-eps)/(2*eps))
    counts["perturbed conditional laws"] += 1


def slices():
    for k in range(3, 65):
        for u in range(1, (k+1)//2):
            z = 2*u/k
            t = z/(1-z)
            pi = comb(k, 2*u)*comb(2*u, u)*2.0**(-k-2*u)
            for eps in (0.02, 0.5, 0.95):
                x = sqrt(eps)
                lam, beta, gamma = plane(t, x)
                base = (k-2*u)*lam/2 + 2*u*beta
                penalty = 2*gamma*u*u/(k-2*u+1)
                exact = log(pi)+base-penalty*(1-eps)
                simple = k*rate(z, x)-log((k+1)*(2*u+1))
                assert simple <= exact + TOL
                counts["fixed-size estimates"] += 1


def main():
    a = sum(Q(1, 2**i * (2*i)*(2*i-1)) for i in range(1, 5))
    assert (1+a*a+a**4/6)**28 > 8
    corners()
    for k, eps in product((2, 3, 4, 5), (0.0001, 0.25, 0.5, 0.99, 1)):
        x = sqrt(eps)
        optimal = tanh(phi(x)/x)/x
        for z in (0.23, 0.5, 0.8, optimal):
            assert rate(z, x) <= log(cosh(phi(x)/x))+TOL
            info(k, x, z, False)
            if eps < 1:
                info(k, x, z, True)
    slices()
    for key, number in counts.items():
        print(f"{key} = {number}")
    x = sqrt(0.5)
    print("row probability =", tanh(phi(x)/x)/x/2)
    print("rate in bits =", log(cosh(phi(x)/x))/log(2))


if __name__ == "__main__":
    main()
