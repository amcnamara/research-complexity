"""Local checks for the logarithmic cut-rank construction.

Finite matrix and angle diagnostics require NumPy. No simulation of the
asymptotic horizon, Haar lower bound, or strip theorem is claimed.
"""
from math import comb
import numpy as np


def adj(a):
    return a.swapaxes(-1, -2).conj()


def hs(a):
    return np.sum(np.abs(a)**2, axis=(-2, -1))


def tr(a):
    return np.trace(a, axis1=-2, axis2=-1)


def spec(a, fn):
    ev, u = np.linalg.eigh(a)
    assert np.min(ev) >= -1e-10
    good = ev > 1e-11
    values = np.zeros(ev.shape, dtype=complex)
    values[good] = fn(ev[good])
    return (u*values[..., None, :]) @ adj(u)


def power(a, z):
    return spec(a, lambda x: x**z)


def entropy(a, prior):
    return tr(a @ (spec(a, np.log)-spec(prior, np.log))).real


def random_complex(rng, *shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def strip_test(rng, rank, output):
    # Singular priors possible on both the system and its reduction.
    # Only the first 'output' basis vectors of subsystem A are used.
    a, b, count = 3, 2, 5
    basis = np.linalg.qr(random_complex(rng, output*b, rank))[0]
    basis = np.pad(basis, ((0, (a-output)*b), (0, 0)))
    x = basis @ random_complex(rng, count, rank, 2)
    rho = x @ adj(x)
    rho /= tr(rho).real.mean()
    s = rho.mean(0)
    y = rho.reshape(count, a, b, a, b).trace(axis1=2, axis2=4)
    t = y.mean(0)
    drop = entropy(rho, s) - entropy(y, t)
    assert min(drop) >= -1e-9

    def recover(z, h):
        return power(s, z) @ np.kron(power(t, -z) @ h, np.eye(b))

    def analytic(z):
        return tr(power(rho, 1-z) @ recover(z, power(y, z)))

    assert np.max(np.abs(analytic(0)-tr(rho))) < 1e-9
    step = 1e-5
    deriv = (analytic(step)-analytic(-step))/(2*step)
    assert np.max(np.abs(deriv+drop)) < 1e-7
    integral = np.zeros(count)
    for k in range(-180, 181):
        u = k/40
        z = .5 + 1j*u
        right = recover(z, power(y, z))
        assert np.max(np.abs(hs(right)-tr(rho))) < 1e-9
        value = hs(power(rho, z)-right)
        assert np.max(np.abs(value-2*(tr(rho)-analytic(z).real))) < 1e-9
        integral += value*np.pi/(80*np.cosh(np.pi*u)**2)
    assert np.max(integral-drop) <= 1e-8
    return float(integral.mean()), float(drop.mean())


def instrument_test(rng):
    # Finite analogue, with a nonuniform simulator-controlled outcome g.
    # Sphere point replaced by uniform reference x in Z/3, y=x+g.
    d = k = 3
    x = random_complex(rng, k, d, 2)
    r = x @ adj(x)
    r /= tr(r).real.mean()
    s = r.mean(0)
    kraus = np.linalg.qr(random_complex(rng, k*d, d))[0].reshape(k, d, d)
    # Indexed by x,g. Relative to uniform g, scale by k.
    a = k*kraus @ r[:, None] @ adj(kraus)
    b = a.mean(0)
    shifted = np.stack([np.roll(a[:, g], g, axis=0) for g in range(k)], axis=1)
    rp = shifted.mean(1)
    sp = rp.mean(0)
    info = [entropy(r, s).mean(), entropy(a, b).mean(), entropy(rp, sp).mean()]
    assert info[0] >= info[1]-1e-10 and info[1] >= info[2]-1e-10
    assert np.max(np.abs(tr(b)-1)) > .001
    # Classical-output Stinespring dilation U=sum_i |i> K_i tensor |i>.
    u = np.zeros((k, d, k, d), complex)
    for i in range(k):
        u[i, :, i, :] = kraus[i]
    u = u.reshape(k*d*k, d)
    assert np.allclose(adj(u) @ u, np.eye(d))
    # V_z* applied to U R^z U*, restricted to outcome i and scaled by k^z.
    # Use (USU*)^bar(z) U = U S^bar(z).
    integrated = np.zeros(2)
    for h in range(-180, 181):
        t = h/40
        z = .5+1j*t
        v = power(s, z.conjugate()) @ power(r, z)
        first = k**z * power(b/k, -z.conjugate()) @ kraus @ v[:, None] @ adj(kraus)
        second = power(b, z) @ power(sp, -z) @ power(rp, z)[:, None]
        assert np.allclose(hs(second).mean(1), tr(rp))
        errs = [hs(first-power(a, z)).mean(), hs(second-power(shifted, z)).mean()]
        integrated += np.array(errs)*np.pi/(80*np.cosh(np.pi*t)**2)
    assert np.all(integrated <= -np.diff(info)+1e-8)
    return np.round(info, 6), np.round(integrated, 6)


def angle_test():
    # Integrate sine powers by recurrence and check the rank of a split
    # binary angle table for a quartic Fourier mode times its bin mass.
    b = 12
    endpoints = np.linspace(0, np.pi, 2**b+1)
    bins = [np.diff(endpoints), -np.diff(np.cos(endpoints))]
    for j in range(2, 9):
        edge = np.sin(endpoints)**(j-1)*np.cos(endpoints)
        bins.append(((j-1)*bins[j-2]-np.diff(edge))/j)
    angle = (endpoints[1:]+endpoints[:-1])/2
    ranks = []
    for j, prob in enumerate(bins):
        mat = ((prob/prob.sum())*np.cos(4*angle)).reshape(64, 64)
        r = np.linalg.matrix_rank(mat, tol=1e-12)
        assert r <= 2*(j+4)+1
        ranks.append(int(r))
    return ranks


def exponents():
    # Verify binomial estimates with integers without building the horizon.
    for n in [7000, 10000, 30000]:
        p = n**5
        for power_budget in (p, 2*p, p*p):
            b = power_budget//1000
            assert (n-2)*(b-n.bit_length()) >= n*power_budget//2000
            assert 4*(n*power_budget//20000)+2*power_budget <= n*power_budget//2000
            assert 100*b+2*n.bit_length()+100 < power_budget//2
    for n in range(6, 17):
        for degree in (1, 2, 7, 32):
            a = comb(n+degree, n-1)-comb(n+degree-2, n-1)
            assert a >= comb(n+degree-1, n-2)


if __name__ == "__main__":
    rng = np.random.default_rng(190)
    for rank, output in [(1, 3), (3, 2), (6, 3)]:
        print("strip", rank, output, "error and loss", strip_test(rng, rank, output))
    print("instrument chain", *instrument_test(rng))
    print("angle ranks", angle_test())
    exponents()
    print("exponent controls passed")
