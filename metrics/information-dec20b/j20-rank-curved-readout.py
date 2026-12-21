"""Two oblique exposed subspaces with arbitrary multiplicities. Python + NumPy."""
import numpy as np

rng = np.random.default_rng(541)
kron = np.kron
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])


def dagger(a):
    return a.conj().T


def rand(m, n):
    return rng.normal(size=(m, n))+1j*rng.normal(size=(m, n))


def unit(n):
    return np.linalg.qr(rand(n, n))[0]


def eq(x, y):
    assert np.linalg.norm(x-y) < 1e-8


def run(a, b, values):
    # The POVM consists of small positive multiples of the two dual diagonal
    # blocks and an identity remainder. The minimum of either block exposes
    # a point irrespective of how many times its kernel occurs.
    assert len(values) == min(a, b)
    d = a+b
    u = unit(d)
    c = np.zeros((a, b))
    np.fill_diagonal(c, values)
    e = u[:, :a]@unit(a)
    f = u@np.vstack((c, np.sqrt(np.eye(b)-c.T@c)))@unit(b)
    dual = np.linalg.inv(np.hstack((e, f)))
    g = dagger(dual[:a])@dual[:a]
    h = dagger(dual[a:])@dual[a:]
    scale = .8 / np.linalg.norm(g+h, 2)
    effects = [scale*g, scale*h, np.eye(d)-scale*(g+h)]
    assert min(np.linalg.eigvalsh(t).min() for t in effects) > -1e-10
    cert = kron(g, h)+kron(h, g)
    ee, ff = kron(e, e), kron(f, f)
    synth = np.hstack((ee, ff))
    eq(cert@synth, 0)
    assert np.linalg.eigvalsh(cert)[a*a+b*b] > 1e-6
    j = dagger(ee)@ff
    left, sig, right = np.linalg.svd(j)
    r = sig[0]
    eq(r, max(values)**2)

    # The two environmental embeddings have cross Gram j/r.
    m = a*a + b*b
    p = np.eye(m)[:, :a*a]
    comp = np.eye(b*b)-dagger(j)@j/r**2
    w, v = np.linalg.eigh(comp)
    w[w < 1e-12] = 0
    q = np.vstack((j/r, (v*np.sqrt(w))@dagger(v)))
    eq(p@left[:, 0], q@dagger(right)[:, 0])
    lines = np.array([[1, r], [0, np.sqrt(1-r*r)]])
    image = np.hstack((kron(lines[:, :1], p), kron(lines[:, 1:], q)))
    eq(dagger(image)@image, dagger(synth)@synth)
    section = np.column_stack((ee@left[:, 0], ff@dagger(right)[:, 0]))@np.linalg.inv(lines)
    eq(dagger(section)@section, np.eye(2))
    iso = image@np.linalg.pinv(synth)
    eq(iso@section, kron(np.eye(2), (p@left[:, :1])))

    # Measurement with a 3-dimensional entangled reference, unnormalized.
    psi = synth@rand(m, 3)
    for test in (X, Z):
        w = lines.T@test@lines
        beta = w[0, 1]/r
        scores = np.array([beta+(w[0, 0]-beta)/scale,
                           beta+(w[1, 1]-beta)/scale, beta])
        physical = sum(s*kron(a0, b0) for s, a0 in zip(scores, effects) for b0 in effects)
        logical = dagger(iso)@kron(test, np.eye(m))@iso
        eq(dagger(synth)@(physical-logical)@synth, 0)
        eq(dagger(psi)@physical@psi, dagger(psi)@logical@psi)
        eq(dagger(section)@physical@section, test)
        assert (1+scores/(1+np.max(abs(scores)))).min() > 0


if __name__ == "__main__":
    n = 0
    for a in (1, 2, 3):
        for b in (1, 2, 3):
            for values in ([.6]*min(a, b), np.linspace(.9, .05, min(a, b)),
                           [.8]+[0.]*(min(a, b)-1)):
                run(a, b, values)
                n += 1
    print(n, "POVMs, two scores each with reference, all passed")
