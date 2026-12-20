"""Exact repeated-letter obstruction and mask accounting. No sampling."""
from fractions import Fraction as F
from itertools import product

rare = [F(1, 2**n) for n in (20, 80, 144, 512)]
p = [1-sum(rare), *rare]
q = {(u, w, w): pu*pw for u, pu in enumerate(p) for w, pw in enumerate(p)}
P = {(i, i, i): mass for i, mass in enumerate(p)}
C = sum(prob**2 / q[x] for x, prob in P.items())
assert C == 5 and sum(prob**3 / q[x]**2 for x, prob in P.items()) > 2**512

# Unit floor, zero iterate. The last letter is determined under Q.
# Directions on the last letter may pick out a rare state entirely.
B = 8
for i, mass in enumerate(p):
    x = (i, i, i)
    prefix = sum(v for y, v in q.items() if y[:2] == (i, i))
    assert prefix == mass**2 == q[x]
    d = mass / prefix
    J = mass                 # j is the indicator of i on an original
    z_square = P[x]**2/q[x]  # unweighted projected gradient
    assert z_square == d*J == 1
    pairing_square = z_square * mass
    weighted_target_square = mass * d
    assert pairing_square == J * weighted_target_square
    if i:
        assert z_square >= 2**20 * J
        assert prefix/q[x] <= B**2 < p[i]/q[x]

# Hostile schedules of events on the first split. Choose each test by
# indexing into an order that changes when a second visit occurs.
masks = {}
for i in range(1, 5):
    masks[i] = {x for x in q if x[1:] == (i, i) and p[x[0]] > B**2*q[x]}
    assert sum(q[x] for x in masks[i]) == p[i]

schedules = 0
for choices in product(range(4), repeat=5):
    seen = set()
    keys = [1, 2, 3, 4]
    cost = naive = 0
    for j in choices:
        i = keys[j]
        event = masks[i]
        cost += sum(P[x]**2/q[x] for x in event-seen if x in P)
        naive += sum(P[x]**2/q[x] for x in event if x in P)
        if event <= seen:
            keys.reverse()
        else:
            keys.append(keys.pop(j))
        seen.update(event)
    assert naive == 5 and cost <= 4
    assert sum(P.get(x, 0) for x in seen)**2 <= C*sum(q[x] for x in seen)
    schedules += 1
print(schedules, "adaptive schedules and 5 exact weighted directions through 2^-512")
