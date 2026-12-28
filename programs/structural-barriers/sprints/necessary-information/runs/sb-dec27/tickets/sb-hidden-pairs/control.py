"""Finite probability checks for the hidden matching comparison. Run without -O."""
from collections import defaultdict
from fractions import Fraction as R
from itertools import product
from math import comb, prod, log, sqrt
from pathlib import Path
import subprocess
import sys


def bits(n):
    return product((0, 1), repeat=n)


def bern(x, p):
    return p if x else 1-p


def weight(row, p):
    return prod(bern(x, p) for x in row)


def matchings(labels):
    if not labels:
        yield ()
        return
    i, *others = labels
    for h, j in enumerate(others):
        for rest in matchings(others[:h]+others[h+1:]):
            yield ((i, j), *rest)


def hidden(n, p):
    """Enumerate the labelled experiment before forgetting the matching."""
    joint = defaultdict(R)
    pairs = list(matchings(range(n)))
    for m in pairs:
        for flips in bits(n//2):
            f = [0]*n
            for (i, j), x in zip(m, flips):
                f[i] = f[j] = x
            joint[tuple(f), m] += weight(flips, p)/len(pairs)
    law = defaultdict(R)
    for (f, m), u in joint.items():
        law[f] += u
    for f in bits(n):
        k, r = divmod(sum(f), 2)
        if r:
            assert f not in law
            continue
        assert law[f] == (comb(n//2, k)*p**k*(1-p)**(n//2-k)
                          / comb(n, 2*k))
        ok = [m for m in pairs if all(f[i] == f[j] for i, j in m)]
        for m in pairs:
            assert joint.get((f, m), 0) == (law[f]/len(ok) if m in ok else 0)
    assert sum(law.values()) == 1
    return dict(law), joint


def marginal(joint, side):
    out = defaultdict(R)
    for pair, v in joint.items():
        out[pair[side]] += v
    return dict(out)


def given(joint, side, value):
    masses = {k[1-side]: v for k, v in joint.items() if k[side] == value}
    norm = sum(masses.values())
    assert norm > 0
    return {k: v/norm for k, v in masses.items()}


def prefix_prob(law, prefix):
    i = len(prefix)
    d = {x: v for x, v in law.items() if x[:i] == prefix}
    return sum(v for x, v in d.items() if x[i])/sum(d.values())


def couple(left, right, n):
    """Sequential maximal couplings. All vectors are length n, lexicographic."""
    states = {((), ()): R(1)}
    for _ in range(n):
        result = {}
        for (a, b), v in states.items():
            s, t = prefix_prob(left, a), prefix_prob(right, b)
            for x, y, h in [(0, 0, 1-max(s, t)), (0, 1, t-s),
                            (1, 0, s-t), (1, 1, min(s, t))]:
                if h > 0:
                    result[a+(x,), b+(y,)] = v*h
        states = result
    assert marginal(states, 0) == left
    assert marginal(states, 1) == right
    return states


def observations(law, n):
    # Two unknown fair top differences. Each gets one paid first vote.
    # Record the hint XOR the two paid replies, stripping a common uniform mask.
    return {(a, f): v*weight([x ^ y for x, y in zip(a, f)], R(3, 8))
            for f, v in law.items() for a in bits(n)}


def check_local():
    # Direct computation for every possible pair of paid votes and hint.
    # Check the uniform mask and both posterior factors for the late kernel.
    p = R(1, 4)
    back = {}
    for f, u, v, h in bits(4):
        row = {(x, y): weight([x ^ u, y ^ v], p)/4 for x, y in bits(2)
               if x ^ y ^ f == h}
        prob = sum(row.values())
        a = u ^ v ^ h
        assert prob == bern(a ^ f, R(3, 8))/4
        err = {(x ^ u, y ^ v): w/prob for (x, y), w in row.items()}
        key = a, f
        assert back.setdefault(key, err) == err
        for edge in (0, 1):
            # Conditional probability of every fresh bit and true first edge.
            joint = defaultdict(R)
            for (x, y), w in row.items():
                for reply in (0, 1):
                    joint[x, reply] += w/prob*bern(reply ^ (x, y)[edge], p)
            for x, reply in bits(2):
                ref = sum(w*bern(reply ^ (u, v)[edge] ^ z[edge], p)
                          for z, w in err.items() if x == z[0] ^ u)
                assert joint[x, reply] == ref
    return back


def selected(a):
    # Stop or repeat one edge, a fixed menu on four ladders.
    return None if not any(a) else (sum(a) % len(a), a[0] ^ a[-1])


def check_replay(n, p):
    hid, labelled = hidden(n, p)
    iid = {f: weight(f, p) for f in bits(n)}
    target = (observations(hid, n), observations(iid, n))
    first = tuple(marginal(w, 0) for w in target)
    kernels = tuple({a: given(w, 0, a) for a in z}
                    for w, z in zip(target, first))
    c = couple(*first, n)
    restored = (defaultdict(R), defaultdict(R))
    charges = R(0)
    changed_choice = R(0)
    cells = 0
    for (a, b), m in c.items():
        if selected(a) != selected(b):
            changed_choice += m
        k = couple(kernels[0][a], kernels[1][b], n)
        for (f, g), w in k.items():
            cells += 1
            charges += m*w*sum((u, x) != (v, y) for u, v, x, y in zip(a, b, f, g))
            # Generate each side's virtual sample from the opposite real one.
            for r in (0, 1):
                real, virt = ((a, f), (b, g)) if r == 0 else ((b, g), (a, f))
                rec, flip = real
                mass = (target[r][real] * (m/first[r][rec])
                        * (w/kernels[r][rec][flip]))
                assert mass == m*w
                restored[1-r][virt] += mass
    assert restored == target
    assert changed_choice > 0
    # Attach the hidden matching only now. Test every cell of the joint law.
    count = 0
    for (a, f), v in restored[0].items():
        for matching, m in given(labelled, 0, f).items():
            ref = labelled[f, matching]*weight([x ^ y for x, y in zip(a, f)], R(3, 8))
            assert m*v == ref
            count += 1
    assert charges**2 <= R(3*n, 2)
    print(f"n={n}: first pairs={len(c)}, replay cells={cells} both ways, "
          f"late cells={count}, E[U]={float(charges):.9f}, "
          f"list changes={float(changed_choice):.9f}")


def wrong_order(p):
    # Couple flips first, then copy the two error signs to both worlds.
    # The virtual first record would leak information about real flips.
    n = 2
    hid, _ = hidden(n, p)
    iid = {f: weight(f, p) for f in bits(n)}
    law = observations(iid, n)
    bad = couple(hid, iid, n)
    a = (0, 0)
    prior = given(law, 0, a)
    odd = sum(v for f, v in prior.items() if sum(f) % 2)
    conditional = defaultdict(R)
    for (f, g), v in bad.items():
        # Both records use the common paid noise parity g XOR a.
        b = tuple(x ^ y ^ z for x, y, z in zip(f, g, a))
        if sum(b) % 2:
            conditional[g] += v*weight(g, R(3, 8))
    assert 0 < odd < 1 and conditional
    assert all(sum(g) == 1 for g in conditional)
    print(f"coupling flips first: independent odd posterior {odd} changes to 1")


def counts():
    for n in (2, 4, 6, 8):
        for p in (R(1, 16), R(1, 4), R(1, 2)):
            hidden(n, p)
    for n in (2, 4, 10, 100, 1000):
        p = R(1, 4)
        d = 0.0
        overlap = R(0)
        for k in range(n//2+1):
            a = comb(n//2, k)*p**k*(1-p)**(n//2-k)
            b = comb(n, 2*k)*p**(2*k)*(1-p)**(n-2*k)
            d += float(a)*log(a/b)
            overlap += min(a, b)
        odd = (1-(1-2*p)**n)/2
        assert 1-overlap >= odd
        assert 0 < d < 1.5
        print(f"n={n}: D={d:.9f}, TV={float(1-overlap):.9f}, "
              f"sqrt(D/n)={sqrt(d/n):.9f}")


def prices():
    here = Path(__file__).resolve().parent
    root = next(p for p in here.parents if (p / "research" / "board.py").is_file())
    ref = "15b4630b3f43ce363f7a0a2f74e4962d93e08242"
    path = here.parent.relative_to(root) / "sb-shared-flip" / "control.py"
    source = subprocess.check_output(["git", "show", f"{ref}:{path}"], cwd=root)
    # Execute the pinned comparison's rational threshold assertions only.
    subprocess.run([sys.executable, "-B", "-c",
                    "__name__ = 'pinned'\n"+source.decode()+"\nthresholds()"], check=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable Python assertions")
    counts()
    assert len(check_local()) == 4
    for n in (2, 4):
        check_replay(n, R(1, 4))
    wrong_order(R(1, 4))
    sys.stdout.flush()
    prices()
