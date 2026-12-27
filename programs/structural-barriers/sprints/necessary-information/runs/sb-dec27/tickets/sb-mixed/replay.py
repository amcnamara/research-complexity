"""Exact small cases for the mixed-error chain. No simulation or random seeds."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

U = frozenset(range(4))
SUBSETS = [frozenset(a) for k in range(5) for a in combinations(sorted(U), k)]
PAIRS = [a for a in SUBSETS if len(a) == 2]


def filters():
    """Enumerate bucket colors only on sets consulted by the protocol."""
    colors = range(8)
    outcomes = Counter()
    for a, b, c in product(colors, repeat=3):
        bits = (1 << a) | (1 << b)
        assert (bits >> a) & 1 and (bits >> b) & 1
        outcomes[(bits >> c) & 1] += 1
    collision = F(outcomes[1], 8**3)
    assert collision == 1 - F(7, 8)**2 < F(1, 4)
    return collision


def exchange(table, i):
    changed = list(table)
    changed[0], changed[i] = changed[i], changed[0]
    return tuple(changed)


def protocols():
    collision = filters()
    inputs = 0
    worst = [F(0)]*3
    rect_mass = []
    relabelled = 0
    for R in SUBSETS:
        rect_mass.append(F(sum(len(R) for S in PAIRS if R <= S), 2*len(PAIRS)))
    assert max(rect_mass) == F(1, 4)
    tables = list(product((0, 1), repeat=4))
    for S in PAIRS:
        # At prefix lengths 0 and 1 the selected union is respectively U and S.
        # Count matches for a single draw and then all independent failures.
        for selected in (U, S):
            D = len(selected)
            for V in tables:
                match = sum(all(T[j] == V[j] for j in selected) for T in tables)
                assert F(match, len(tables)) == F(1, 2**D)
                failure = (1-F(match, len(tables)))**(2**(D+2)-1)
                assert failure < F(1, 8)
        a, b = sorted(S)
        for A, B in product([R for R in SUBSETS if not R & S], repeat=2):
            marks = {A | {a}: a, B | {b}: b}
            assert len(marks) == 2
            for G in SUBSETS:
                marked = G in marks
                choices = S & G
                for V in tables:
                    # The exact label and the full-set report do not use i.
                    label = V[marks[G]] if marked else 0
                    candidate = V[next(iter(choices))] if len(choices) == 1 else 0
                    # First-cut column renaming uses only (G,V,i). Second-cut
                    # row renaming uses (S,marks,G,V) and no reader position.
                    row = next(iter(choices)) if len(choices) == 1 else 0
                    second = exchange(V, row)
                    assert exchange(second, row) == V
                    for i in U:
                        first = exchange(V, i)
                        assert exchange(first, i) == V
                        legal = i in S and i in G
                        hard = int(marked)*V[i] if legal else None
                        easy1 = int(marked)*first[0] if legal else None
                        easy2 = int(marked)*second[0] if legal else None
                        assert hard == easy1 == easy2
                        relabelled += 1
                    for i in choices:
                        inputs += 1
                        answer = V[i] if marked else 0
                        assert label == answer
                        hit_rate = F(1) if marked else collision
                        for j, on_hit in enumerate((V[i], label, candidate)):
                            # The middle test uses the exact label directly.
                            err = F(label != answer) if j == 1 else (
                                hit_rate*(on_hit != answer) + (1-hit_rate)*(answer != 0))
                            worst[j] = max(worst[j], err)
    assert relabelled == 98304
    print('entries per cut, including undefined', relabelled)
    assert inputs == 24576 and worst == [collision, 0, collision]
    print("triples", inputs, "maximal rectangle mass", max(rect_mass),
          "worst errors", *worst)


def best_messages(lists):
    """Compare the best selector for each S, and for each S plus both original sets."""
    weights = Counter()
    informed = blind = fresh = both = rare_hits = 0
    for S in PAIRS:
        slots = sorted(S)
        totals = [0, 0]
        degree = {(m, i): sum(L[frozenset((i, z))] == i for z in U-S)
                  for m, L in enumerate(lists) for i in S}
        rare_both = 0
        for zs in product(U-S, repeat=2):
            marks = [frozenset((i, z)) for i, z in zip(slots, zs)]
            hits = [[L[g] == i for i, g in zip(slots, marks)] for L in lists]
            for m in (0, 1):
                totals[m] += sum(hits[m])
            selected = int(sum(hits[1]) > sum(hits[0]))
            informed += sum(hits[selected])
            weights[selected, S] += 1
            rare = 0
            for i, correct in zip(slots, hits[selected]):
                count = degree[selected, i]
                fresh += count  # two possible replacements
                both += 4-(2-count)**2  # four fresh arrays, at least one hit
                if count <= 1:
                    rare += correct
            rare_hits += rare
            rare_both += (rare == 2)
        assert rare_both <= 2  # (5) with two rare positions and two messages
        blind += max(totals)
    assert informed >= blind
    assert informed <= rare_hits + F(2*both, 4)
    return weights, F(informed, 48), F(blind, 48), F(fresh, 96), F(both, 192)


def charge(lists, weights, any_hit):
    # Two independent fresh singleton backgrounds. Fix the message and
    # second singleton v, then sum over the first singleton z.
    joint_hit = light_hits = heavy_hits = 0
    positive = tight = 0
    for m, L in enumerate(lists):
        for v in U:
            mu = {S: weights[m, S] for S in PAIRS if v not in S}

            def avoid(G):
                return sum(w for S, w in mu.items() if S.isdisjoint(G))

            budget = sum(avoid(G) for G in PAIRS)
            assert budget == sum(mu.values())
            assert sum(avoid({z}) for z in U) == 2*budget
            charge_used = 0
            for z in U:
                W = avoid({z})
                for i in U-{z}:
                    G = frozenset((i, z))
                    h = sum(w for S, w in mu.items() if i in S and z not in S)
                    assert W == h + avoid(G)
                    hit = L[G] == i
                    joint_hit += h*(hit or L[frozenset((i, v))] == i) if i != v else 0
                    if hit and 2*h <= W:
                        assert h <= avoid(G)
                        charge_used += h
                    elif hit:
                        heavy_hits += h
            light_hits += charge_used
            assert charge_used <= budget
            positive += budget > 0
            tight += 0 < budget == charge_used
    assert F(joint_hit, 192) == any_hit
    assert light_hits + heavy_hits <= joint_hit
    return positive, tight


def stress():
    # A singleton list on each of six possible pairs. These are arbitrary
    # functions, including ones that need not arise from a chain.
    policies = [dict(zip(PAIRS, values))
                for values in product(*(sorted(G) for G in PAIRS))]
    tested = positive = tight = 0
    peak = advantage = loss = F(0)
    for lists in product(policies, repeat=2):
        weights, aware, blind, fresh, any_hit = best_messages(lists)
        pop, sat = charge(lists, weights, any_hit)
        tested += 1
        positive += pop
        tight += sat
        peak = max(peak, aware)
        advantage = max(advantage, aware-blind)
        loss = max(loss, aware-fresh)
    assert tested == 4096 and advantage > 0 and loss > 0 and tight > 0
    print("list pairs", tested, "optimal original hit rate", peak,
          "largest selection advantage", advantage, "largest fresh loss", loss)
    print("nonzero conditioned weights", positive, "tight charges", tight)


def constants():
    # At n >= 128 the two menu exceptions have exponents at most -k and -k/2.
    # Bound each using only k >= 32. Check the coefficient of n in each line.
    def exponents(n):
        return F(n, 64)+1-F(n, 32), F(n, 64)+1+F(1-n, 32)

    x, y = exponents(128)
    assert x <= -1 and y <= -F(1, 2)
    xn, yn = exponents(129)
    assert xn-x == yn-y == -F(1, 64)
    ceiling = F(3, 32) + F(1, 2**32) + F(2, 2**16) + F(576, 2**14)
    assert ceiling < F(1, 5)
    print("upper bound in contradiction", ceiling)


if __name__ == "__main__":
    protocols()
    stress()
    constants()
