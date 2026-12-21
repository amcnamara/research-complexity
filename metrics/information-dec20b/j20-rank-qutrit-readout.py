"""Finite checks of the qutrit transfer. Python 3.13 plus NumPy."""
import numpy as np

kron = np.kron
id3 = np.eye(3)
rng = np.random.default_rng(20261221)


def endpoints(h, b):
    val, u = np.linalg.eigh(h)
    assert val[-1] > val[-2] and val[0] < val[1]
    h = (2*h-(val[-1]+val[0])*np.eye(len(h)))/(val[-1]-val[0])
    v = np.stack([kron(w, w) for w in (u[:, -1], u[:, 0])], axis=1)
    assert np.allclose(v.conj().T@kron(h, np.eye(len(h)))@v, np.diag([1., -1.]))
    gap = 1-np.max(np.abs(np.linalg.eigvalsh(h)[1:-1]))
    test = kron(h, h)
    assert np.allclose(test@v, v)
    assert abs(1-np.linalg.eigvalsh(test)[-3]-gap) < 1e-10
    x = v.conj().T@kron(b, b)@v
    assert abs(x[0, 1]) > 1e-12
    return v, test, gap


def trine():
    z = np.diag([1., -1., 0.])
    x = np.zeros_like(z)
    x[0, 1] = x[1, 0] = 1
    s = np.diag([1., 1., 0.])
    f = np.stack([(s+z)/3+id3-s, (s-z/2+np.sqrt(3)*x/2)/3,
                  (s-z/2-np.sqrt(3)*x/2)/3])
    assert np.linalg.eigvalsh(f).min() >= -1e-15 and np.allclose(f.sum(axis=0), id3)
    h, b = np.sqrt(3)*(f[1]-f[2]), 3*f[0]-id3
    assert np.allclose(h, x) and np.allclose(b, z+2*(id3-s))
    v, test, gap = endpoints(h, b)
    assert abs(gap-1) < 1e-10
    scores = [0., np.sqrt(3), -np.sqrt(3)]
    effects = np.stack([kron(a, b) for a in f for b in f])
    assert np.allclose(test, np.einsum('i,ijk->jk', kron(scores, scores), effects))
    compressed = v.conj().T@effects@v
    assert any(np.linalg.norm(a@b-b@a) > .01 for a in compressed for b in compressed)
    code = kron(v, v)
    joint = np.stack([kron(a, b) for a in effects for b in effects])
    assert np.allclose(code.conj().T@joint@code, [kron(a, b) for a in compressed for b in compressed])
    target = code@np.array([1, 0, 0, 1j])/np.sqrt(2)

    def record(w):
        return np.einsum('i,aij,j->a', w.conj(), joint, w).real

    for t in [2.**(-i) for i in range(32)]:
        rival = target+t*(rng.normal(size=81)+1j*rng.normal(size=81))
        rival /= np.linalg.norm(rival)
        tv = np.linalg.norm(record(rival)-record(target), ord=1)/2
        post = code.conj().T@rival
        mass = np.linalg.norm(post)**2
        assert 1-mass <= 2*2*3*tv/gap+1e-12
        post /= np.sqrt(mass)
        loss = np.linalg.norm(record(code@post)-record(rival), ord=1)/2
        assert loss**2 <= 1-mass+1e-12


def path():
    b = np.array([[1, 1+2j, 0], [1-2j, 0, 1j], [0, -1j, -1]], complex)
    w = kron(b, b)
    hstep = 1e-6
    for mu in np.arange(-7, 8)/8:
        h = np.diag([1., mu, -1.])
        c = .5 if mu == 0 else 0.
        d = kron(h, id3)+kron(id3, h)+c*kron(h, h)
        gap1, gap2 = 2+c-2*mu-c*mu**2, -2+c-2*mu-c*mu**2
        predicted = (b[0, 1]*b[1, 2])**2*(1/gap1+1/gap2)

        def entry(t):
            _, u = np.linalg.eigh(d+t*w)
            plus, minus = u[:, -1], u[:, 0]
            plus *= abs(plus[0])/plus[0]
            minus *= abs(minus[-1])/minus[-1]
            return plus.conj()@w@minus

        numeric = (entry(hstep)-entry(-hstep))/(2*hstep)
        assert abs(numeric-predicted) < 2e-6
        endpoints(d+.001*w, w)


if __name__ == "__main__":
    trine()
    path()
    print("32 joint trine leakage checks and 15 complex two-site perturbations passed")
