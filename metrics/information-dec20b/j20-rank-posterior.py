"""Finite controls for paired posterior regression. Thresholds illustrative."""
import numpy as np

rng = np.random.default_rng(20)
counts = dict(updates=0, residuals=0, signs=0, crossing=0, exceptional=0, lists=0)


def fit(p, n, bank):
    out = []
    cost = 0.
    for t, probes in enumerate(bank):
        joint = p.reshape(2**t, -1)
        pi, mu = joint.sum(1), joint.sum(0)
        one = np.sqrt(pi)
        post = joint / one[:, None] / mu
        centered = post - one[:, None]
        tests = np.array(probes).reshape(len(probes), mu.size)
        F = (centered * mu) @ tests.T
        C = np.eye(len(probes)) + (tests*mu) @ tests.T
        A = np.linalg.solve(C, F.T).T
        g = one[:, None] + A @ tests
        cost += (((post-g)**2)*mu).sum() + (A*A).sum()
        assert abs(one @ g - 1).max() < 1.e-10
        assert (np.linalg.norm(post @ np.diag(np.sqrt(mu)), ord=2) <= 1.+1.e-10)
        out.append((one, mu, post, g))
    return out, cost


def steps(p, n, bank, B):
    data, cost = fit(p, n, bank)
    maxd = (0., None, None)
    running = np.ones(1, dtype=bool)
    nu = np.ones(1)
    bound = badmass = discrepancy = 0.
    for t in reversed(range(n)):
        one, mu, post, g = data[t]
        op, mp, pp, gp = data[t+1]
        d = mu.reshape(2, -1)/mp
        D = op.reshape(-1, 2)/one[:, None]
        z = np.einsum('ia,iaj->aij', D, gp.reshape(one.size, 2, -1))
        b = np.einsum('i,aij->aj', one, z)
        k = np.maximum(b, 0.)
        k /= k.sum(0)
        counts['signs'] += int((b < -1.e-10).sum())
        rare = np.linalg.norm(g, axis=0) > B
        clipped = np.where(rare, one[:, None], g)
        gc = clipped.reshape(one.size, 2, -1).transpose(1, 0, 2)
        H = np.sign(b[:, None, :]*gc-z)
        x = post.reshape(one.size, 2, -1).transpose(1, 0, 2)
        err = np.einsum('ia,iaj->aij', D, (pp-gp).reshape(one.size, 2, -1))
        assert np.allclose(b[:, None, :]*gc-z,
                           d[:, None, :]*(gc-x)+(b-d)[:, None, :]*gc+err)
        size = (np.linalg.norm(k[:, None, :]*gc-z, axis=1) @ mp).sum()
        bound += 2*size
        signed = ((H*(b[:, None, :]*gc-z)).sum(axis=(0, 1))) @ mp
        assert size <= signed+2*B*(np.maximum(-b, 0.) @ mp).sum()+1.e-9
        counts['residuals'] += 1

        def examine(idx, test):
            nonlocal maxd
            _, weight, target, model = data[idx]
            defect = np.linalg.norm((target-model) @ (weight*test))
            if 0 < idx < n and defect > maxd[0]:
                maxd = (defect, idx, test)

        for coord in H.transpose(1, 0, 2):
            examine(t, coord.ravel())
        for a in range(2):
            for row in H[a]:
                examine(t+1, row)
            examine(t+1, (H[a]*gc[a]).sum(0)/(2*B*one.size))
            examine(t+1, (b[a] < 0).astype(float))

        nu = (k*nu).ravel()
        running = np.tile(running, 2)
        crossing = nu > 2*mu
        counts['crossing'] += int((crossing & running).sum())
        counts['exceptional'] += int((rare & running).sum())
        stop = running & (rare | crossing | (t == 0))
        discrepancy += abs(nu[stop]-mu[stop]).sum()
        badmass += mu[rare & running].sum()
        running &= ~stop
    assert discrepancy <= bound + 1.e-8
    tv = abs(nu-p).sum()/2
    assert tv <= 1.5*bound + badmass + 1.e-8
    norm, idx, test = maxd
    if norm > 1.e-8:
        bank[idx].append(test)
        assert fit(p, n, bank)[1] <= cost - norm**2/2 + 1.e-8
        counts['updates'] += 1


for n in range(3, 7):
    for ex in range(8):
        p = rng.random(2**n)**(2+2*ex) + 1.e-8
        p /= p.sum()
        bank = [[] for _ in range(n+1)]
        for t in range(1, n):
            bank[t] = list(rng.choice([-1., 1.], size=(12, 2**(n-t))))
        for _ in range(10):
            steps(p, n, bank, 1.16 if ex % 2 else 6.)


def slot_test(n, trigger):
    # Columns for neutral, active names 1-3, stopped, ignoring final sign.
    for k in range(n+1):
        m = n-k
        s, c = trigger, 1-trigger
        groups = np.array([.25]+[c**k/4]*3+[.75*(1-c**k)])
        assert abs(groups.sum()-1) < 1.e-12
        if trigger == 1/(64*n):
            assert groups[groups > 0].min() >= 1/(256*n)-1.e-12
        classes = {}

        def enter(key, a):
            if a @ groups > 0:
                post = a/(a @ groups)
                assert np.allclose(classes.setdefault(key, post), post)
                counts['lists'] += 1

        if not m:
            enter('last', np.ones(5))
            continue
        enter('stop', np.eye(5)[-1])
        for i in range(1, 4):
            x = np.eye(5)[i]
            enter(('constant', i), np.eye(5)[0]*3.**-m + c**m*x)
            for j in range(i+1, 4):
                enter(('pair', i, j), s/2*(x+np.eye(5)[j]))
            for a in range(1, m):
                enter(('late', i), c**a*s/2*x)
        if m > 1:
            enter('other', np.eye(5)[0]*3.**-m)


for n in [8, 24, 48, 96]:
    slot_test(n, 1/64)
    slot_test(n, 1/(64*n))
print(counts)
assert all(counts.values())
