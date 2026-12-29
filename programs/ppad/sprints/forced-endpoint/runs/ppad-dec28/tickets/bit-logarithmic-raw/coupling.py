"""Exact finite checks of thinning, conditional record losses and a shared wall."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, perm


def injections(ins, outs):
    """Saturate every output, possibly leaving one input free."""
    for a in permutations(ins, len(outs)):
        yield tuple(zip(a, outs))


def trim(full, deleted_in, deleted_out, k):
    eligible = [(x, y) for x, y in full if x != deleted_in and y != deleted_out]
    assert len(eligible) in (k, k+1)
    weight = Fraction(1, comb(len(eligible), k))
    for sub in combinations(eligible, k):
        yield sub, weight


def local():
    """All matchings, fixing the two erased indices by symmetry.
    Roles are regular, start, transit, end. D is the baseline input count.
    """
    cases = checks = 0
    for d in range(2, 7):
        for pin, inc, out in ((0, 0, 0), (1, 0, 1), (0, 1, 1), (0, 1, 0)):
            ins, outs = tuple(range(d+pin+inc)), tuple(range(d+out))
            deleted_in = ins[-1] if inc else None
            deleted_out = outs[-1] if out else None
            cases += 1
            hist = Counter()
            for full in injections(ins, outs):
                checks += 1
                for sub, weight in trim(full, deleted_in, deleted_out, d-1):
                    hist[sub] += weight
            assert len(hist) == d*perm(d+pin, d-1)
            assert sum(hist.values()) == perm(len(ins), len(outs))
            assert len(set(hist.values())) == 1
    print(cases, "local laws,", checks, "untrimmed matchings")


def conditional():
    """Fix the entire control including all mates, then delete random lanes.
    By relabeling inside the active bundles only the incidence pattern matters.
    """
    tests = 0
    for width in (2, 4, 8, 16):
        d = 2*width
        for pin, inc, out in ((0, 0, 0), (1, 0, 1), (0, 1, 1), (0, 1, 0)):
            ins, outs = tuple(range(d+pin+inc)), tuple(range(d+out))
            in_del = range(width+1) if inc else [None]
            out_del = range(width+1) if out else [None]
            for shift in (0, 1, width):
                old = tuple(zip(ins[shift:]+ins[:shift], outs))
                match = dict(old)
                inverse = {v: u for u, v in old}
                losses = Counter()
                for i, j in product(in_del, out_del):
                    for kept, prob in trim(old, i, j, d-1):
                        now = dict(kept)
                        back = {v: u for u, v in kept}
                        for x in ins:
                            if x == i or match.get(x) != now.get(x):
                                losses["in", x] += prob
                        for y in outs:
                            if y == j or inverse.get(y) != back.get(y):
                                losses["out", y] += prob
                for x in ins:
                    assert losses["in", x]*width <= 3*len(in_del)*len(out_del)
                for y in outs:
                    assert losses["out", y]*width <= 3*len(in_del)*len(out_del)
                tests += 1
    print(tests, "conditional loss tests")


def chain(site):
    """Three cells in a line with a pin at 0 and an end at site 1 or 2.
    Both directions on each wall have two physical slots. A control uses
    one slot in each direction plus one along the extra path.
    """
    dirs = ((0, 1), (1, 0), (1, 2), (2, 1))
    lanes = tuple(((2*i, 2*i+1),) if a < b <= site else ((2*i,), (2*i+1,))
                  for i, (a, b) in enumerate(dirs))
    law = Counter()
    for active in product(*lanes):
        ins, outs = [[-1], [], []], [[], [], []]
        for (a, b), slots in zip(dirs, active):
            outs[a].extend(slots)
            ins[b].extend(slots)
        options = [list(injections(a, b)) for a, b in zip(ins, outs)]
        for keep in product(*active):
            for choices in product(*options):
                cuts = []
                for v, full in enumerate(choices):
                    dead_in = set(ins[v])-set(keep)-{-1}
                    dead_out = set(outs[v])-set(keep)
                    assert len(dead_in) <= 1 and len(dead_out) <= 1
                    cuts.append(list(trim(full, next(iter(dead_in), None),
                                          next(iter(dead_out), None), int(v == 1))))
                for result in product(*cuts):
                    mass = Fraction(1, 16)
                    for (_, prob), opt in zip(result, options):
                        mass *= prob/len(opt)
                    law[keep, tuple(sub for sub, _ in result)] += mass
    assert sum(law.values()) == 1 and len(law) == 64
    return law


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local()
    conditional()
    first, second = chain(1), chain(2)
    assert first == second and set(first.values()) == {Fraction(1, 64)}
    print("Identical joint law on", len(first), "shared-wall outcomes")
