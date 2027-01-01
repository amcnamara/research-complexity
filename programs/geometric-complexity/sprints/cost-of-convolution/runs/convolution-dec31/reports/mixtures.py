"""Exact small fixtures for the stated price mixtures. No search over lifts."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]


def subsets(s, r):
    return [frozenset(t) for t in combinations(sorted(s), r)]


def test():
    # Scale U = L = 1 in the slot check, dividing every K, U, L by L.
    # The body in the article uses unscaled L above the target losses.
    cases = [Q(5, 4), Q(2), Q(5)]
    nanchor = nmix = nword = nslot = nopposite = 0
    switches = set()
    for r in range(1, 6):
        ground = frozenset(range(3*r))
        anchors = subsets(ground, r) if r <= 3 else [frozenset(range(r))]
        d = 2*r + comb(r, 2)
        for A in anchors:
            nanchor += 1
            left = ground - A
            bs = subsets(left, r)
            S = frozenset(sorted(left)[:r])
            assert len({B & S for B in bs}) == 2**r
            pin = min(A)
            words = [w for h in range(2*r + 1) for w in subsets(left, h)]
            for B in bs:
                for Y in words:
                    word = Y | {pin}
                    t0, t1 = len(A & word), len(B & word)
                    assert t0 == 1 and t1 == len(B & Y)
                    loss = (t1 - 1)*(t1 - 2)//2
                    assert loss >= 0 and (loss == 0) == (t1 in (1, 2))
                    if B.isdisjoint(Y):
                        assert loss == 1
                    nword += 1
            # One segment has opposite strict preferences on each pair.
            for B, C in combinations(bs, 2):
                i, j = min(B-C), min(C-B)
                assert i not in A and j not in A
                assert (i in B) - (j in B) == 1
                assert (i in C) - (j in C) == -1
                nopposite += 1

            def coefficients(mask):
                return ([int(i in mask) for i in sorted(ground)] +
                        [-int(i in mask) for i in sorted(ground)] +
                        [int(i in mask and j in mask) for i, j in combinations(sorted(ground), 2)])

            cols = coefficients(A)
            upper = [1]*(3*r) + [0]*(3*r) + [1]*comb(3*r, 2)
            for B in bs:
                drop = [a-b for a, b in zip(cols, coefficients(B), strict=True)]
                assert drop.count(1) == d
                assert all(z == 0 or (z == 1) == (c == hi)
                           for z, c, hi in zip(drop, cols, upper, strict=True))
                for K in cases:
                    end = (K-1)/(2*K)
                    for t in {end, min(end, Q(1, d)), min(end, Q(1, 2*d))}:
                        gain = -1 + t*d
                        switches.add((gain > 0) - (gain < 0))
                        nmix += 1
    for K, h in product(cases, (0, 1)):
        end = (K-1)/(2*K)
        for t, z in product((Q(0), end/2, end), (0, 1-2*h)):
            # h is the old index. z is the change to its continuous location.
            selected = int(h == 0)
            bound = t*z*selected
            assert bound == max(0, t*z)
            for i, u in product(range(4), (0, 1)):
                j = i-h
                gain = K*(2*t*z*j-j*j) + u*(t*z-j)
                assert gain <= bound
                if u == 0:
                    assert gain <= 0
                if i == h and u == selected:
                    assert gain == bound
                nslot += 1
    assert switches == {-1, 0, 1}
    # At the anchor the mixed term disappears. Past half the old P point
    # loses to its neighbor on an increasing-index slot.
    assert Q(0)*(0-1)*(0-2) == 0
    assert 2*Q(3, 4)-1 > 0
    print('anchors, pinned words, mixture checks, P/T comparisons, opposed pairs',
          nanchor, nword, nmix, nslot, nopposite)
    print('second-section gain signs', sorted(switches))


def balanced():
    # Use u_A with weight 3/4 plus the uniform dummy barycenter at 1/4.
    # The signed perturbation uses one unit out of 12r.
    masks = entries = comparisons = 0
    for r in range(2, 6):
        ground = frozenset(range(3*r))
        A = frozenset(range(r))
        p, spare = 0, r
        U = ground - A - {spare}
        pins = {0, 1}
        D = {a: A - {a} | {spare} for a in A}
        L = {i: A - {p} | {i} for i in U}
        base = [A] + list(D.values()) + list(L.values())
        assert len(set(base)) == len(base) == 3*r
        bs = subsets(U, r)
        assert len({B & frozenset(sorted(U)[:r-1]) for B in bs}) == 2**(r-1)
        words = [pins | Y for m in range(2*r) for Y in subsets(U, m)]
        assert all(len(Y & C) in (1, 2) for C in base for Y in words)
        for B in bs:
            delta = [(1, B), (r-1, A), (r, D[p])]
            delta += [(-1, D[a]) for a in A] + [(-1, L[i]) for i in B]
            weights = {C: 1 for C in base}
            weights[A] += 9*r
            for w, C in delta:
                weights[C] = weights.get(C, 0) + w
            assert min(weights.values()) == 0 and sum(weights.values()) == 12*r
            assert weights[A] >= 9*r and weights[B] == 1
            assert sum(w for w, C in delta) == 0
            for i in ground:
                assert sum(w for w, C in delta if i in C) == 0
            for i, j in combinations(U, 2):
                assert sum(w for w, C in delta if i in C and j in C) == int(i in B and j in B)
            def count(C):
                return 2*len(A-C) + comb(r, 2) - comb(len(A & C), 2)
            assert sum(w*count(C) for w, C in delta) == -comb(r, 2)
            assert sum(w*count(C) for C, w in weights.items()) == (3*r-1)*(r+1)-comb(r, 2)
            for word in words:
                observed = sum(w*(len(C & word)-1)*(len(C & word)-2)
                               for C, w in weights.items())
                t = len(B & word)
                assert observed == (t-1)*(t-2)
                entries += 1
            masks += 1
        for B, C in combinations(bs, 2):
            edges_b = set(combinations(sorted(B), 2))
            edges_c = set(combinations(sorted(C), 2))
            assert edges_b-edges_c and edges_c-edges_b
            comparisons += 1
    print('balanced masks, anchored entries, strict pair-order conflicts',
          masks, entries, comparisons)


def lean():
    # Each proof used from another ticket is read at its published revision.
    parents = {
        "PortBuckets": "31e6f84c55f6f7cfd5fabf987014f16ff606865a:"
            "programs/geometric-complexity/sprints/cancellation-boundary/"
            "runs/cancellation-boundary-dec29/tickets/face-transfer/Buckets.lean",
        "ExitRows": "00eb0698031175440f45d71683aa99e186926eb5:"
            "programs/geometric-complexity/sprints/cost-of-convolution/"
            "runs/convolution-dec31/tickets/cv-translate/ExitRows.lean",
    }
    cmd = [str(Path.home()/'.elan/bin/lean'), '-j2', '--trust=0', '-DwarningAsError=true']
    with TemporaryDirectory(dir=HERE) as temp:
        paths = [temp] + [str(p) for p in (ROOT.parent/'math/.lake/packages').glob('*/.lake/build/lib/lean')]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(paths))
        for module, source in parents.items():
            path = Path(temp)/(module+'.lean')
            path.write_bytes(subprocess.check_output(['git', 'show', source], cwd=ROOT))
            subprocess.run(cmd + ['--root='+temp, '-o', str(path.with_suffix('.olean')), str(path)],
                           cwd=ROOT/'lean', env=env, check=True)
        subprocess.run(cmd + [str(HERE/'Mixtures.lean')], cwd=ROOT/'lean', env=env, check=True)


if __name__ == '__main__':
    test()
    balanced()
    if '--lean' in sys.argv[1:]:
        lean()
