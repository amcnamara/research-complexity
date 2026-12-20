"""CHECK of the overlap and channel steps. Exact probabilities, float root diagnostics."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb, sqrt

import numpy as np


def mass(law, prefix):
    return sum((p for w, p in law.items() if w.startswith(prefix)), F(0))


def estimate(law, word, k):
    # Marginal law at a single leaf in the conceptual tree. Dead paths never query.
    out = {F(1): F(1)}
    for i in range(len(word)):
        if list(out) == [0]:
            break
        parent = mass(law, word[:i])
        assert parent > 0
        p = mass(law, word[:i+1])/parent
        new = defaultdict(F)
        for j in range(k+1):
            prob = comb(k, j)*p**j*(1-p)**(k-j)
            if prob:
                for weight, freq in out.items():
                    new[weight*F(j, k)] += freq*prob
        out = new
    assert sum(out.values()) == 1
    assert sum(x*f for x, f in out.items()) == law.get(word, 0)
    return out


def check_paths():
    tiny = F(1, 2**50)
    full = {"000": tiny, "011": F(1, 3), "110": F(2, 3)-tiny}
    # One adjacent column starts with an impossible symbol.
    for first in "012":
        forced = {first+"00": F(3, 5), first+"11": F(2, 5)}
        for k in (2, 5, 16):
            error = risk = 0.
            for w in sorted(full.keys() | forced.keys()):
                p, q = full.get(w, F(0)), forced.get(w, F(0))
                x, y = sqrt(p), sqrt(q)
                for a, f in estimate(full, w, k).items():
                    for b, g in estimate(forced, w, k).items():
                        delta = abs(x*y - (float((p+q)/(a+b))*sqrt(a*b) if a+b else 0.))
                        loss = (x-sqrt(a))**2+(y-sqrt(b))**2
                        assert delta**2 <= float(p+q)*loss + 1e-14
                        risk += float(f*g)*loss
                        error += float(f*g)*delta
            assert risk <= 2*3/k + 1e-14  # at most two positive children per node
            assert error <= sqrt(2*risk)+1e-14
            if first == "2":
                assert error == 0
            print("forced", first, "K", k, "weighted absolute error %.8g" % error)


def tied_chain():
    # Four equiprobable constant words. Basis changes at every internal cut.
    had = np.array([[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1],
                    [1, -1, -1, 1]], dtype=object)*F(1, 2)
    rot = np.array([[3, -4, 0, 0], [4, 3, 0, 0], [0, 0, -4, 3],
                    [0, 0, 3, 4]], dtype=object)*F(1, 5)
    frames = [np.full((4, 1), F(1, 2)), had, rot, had @ rot, np.full((4, 1), F(1))]
    n = len(frames)-1
    scale, reset = F(399, 401), F(40, 401)
    law = {(): np.full((1, 1), F(1))}
    for prev, nxt in zip(frames, frames[1:]):
        ops = [[scale * nxt[i:i+1].T @ prev[i:i+1]] for i in range(4)]
        # Five symbols, default 4 is outside target support.
        ops.append([reset * np.eye(nxt.shape[1], 1, dtype=object) @ row[None, :]
                    for row in np.eye(prev.shape[1], dtype=object)])
        total = sum(k.T @ k for group in ops for k in group)
        assert np.array_equal(total, np.eye(prev.shape[1], dtype=object))
        law = {w+(i,): sum(k @ rho @ k.T for k in group)
               for w, rho in law.items() for i, group in enumerate(ops)}
    assert sum(r[0, 0] for r in law.values()) == 1
    tv = F(0)
    for w, rho in law.items():
        target = F(1, 4) if len(set(w)) == 1 and w[0] < 4 else F(0)
        assert rho[0, 0] >= scale**(2*n)*target
        tv += abs(rho[0, 0]-target)/2
    assert tv == 1-scale**(2*n)
    print(len(law), "word probabilities, exact TV", tv)


if __name__ == "__main__":
    check_paths()
    tied_chain()
