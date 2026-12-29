"""Exact finite adaptive experiment. The simulator sees a monotone set of
payoff bits only. Recompute posteriors by counting possible completions."""

from fractions import Fraction as F
from functools import cache
from itertools import product


R = 8
ROUNDS = 9
LIMIT = 4
MASK = 3
# In a two-bit block a one in the first position forces edge 1.
# Otherwise the second position decides whether edge 2 is present.
VALUE = (0, 1, 2, 1)


@cache
def posterior(pattern):
    counts = [1, 0, 0, 0]
    exposed = []
    for j in range(R):
        choices = [VALUE[z] for z in range(4)
                   if all(a < 0 or a == ((z >> i) & 1)
                          for i,a in enumerate(pattern[2*j:2*j+2]))]
        hidden = sum(e for e in (1,2) if 0 in choices and e in choices)
        exposed.append(hidden ^ MASK)
        counts = [sum(counts[v ^ z] for z in choices) for v in range(4)]
    return counts, tuple(exposed)


def l1(p, q):
    return sum(abs(x-y) for x,y in zip(p,q))


def uniformize(p, cut):
    return [sum(x for i,x in enumerate(p) if i & cut == b & cut) /
            2 ** (2-cut.bit_count()) for b in range(4)]


def normalized(c):
    return [F(x, sum(c)) for x in c]


def check(watch):
    delta = 2 * F(1,2)**(LIMIT-1)
    stats = [0,0,0,0]
    levels = [F(0)]*(1+ROUNDS)
    lost = [F(0)]*(1+ROUNDS)
    payoff = [F(0),F(0)]

    def visit(state, history, sim, prev):
        depth = len(history)
        counts, visible = posterior(state)
        c = visible[watch]
        assert c | prev == c
        stats[0] += 1
        mass = F(1,2**depth)
        real = [mass*x for x in normalized(counts)]
        diff = l1(real, sim)
        levels[depth] += diff
        if any(not c & e and sum(not v & e for v in visible) < LIMIT for e in (1,2)):
            stats[1] += 1
            for i in range(depth+1, len(levels)):
                lost[i] += diff
            return
        err = l1(normalized(counts), uniformize(normalized(counts), c))
        assert err <= delta
        stats[2] += int(err > 0)
        if depth == ROUNDS:
            guess = max(range(4), key=counts.__getitem__)
            payoff[0] += real[guess]
            payoff[1] += sim[guess]
            return
        # The next query depends on the answer sequence.
        free = [j for j,x in enumerate(state) if x < 0]
        loc = free[-1 if history and history[-1] else 0]
        nxt = [state[:loc]+(v,)+state[loc+1:] for v in (0,1)]
        pcs = [posterior(q)[0] for q in nxt]
        assert all(pcs[0][z]+pcs[1][z] == counts[z] for z in range(4))
        spreads = [[F(0) for _ in range(4)] for _ in range(2)]
        for z in range(4):
            same = [v for v in range(4) if v & c == z & c]
            cc = [sum(q[v] for v in same) for q in pcs]
            x = F(cc[0],sum(cc)) if sum(cc) else F(1,2)
            stats[3] += int(x != F(1,2))
            spreads[0][z] = sim[z]*x
            spreads[1][z] = sim[z]*(1-x)
        for v in (0,1):
            cond = normalized(pcs[v])
            assert l1(cond, uniformize(cond, c)) <= delta
            visit(nxt[v], history+(v,), spreads[v], c)

    visit((-1,)*(2*R), (), [F(1,4)]*4, 0)
    for i,g in enumerate(levels):
        assert g + lost[i] <= (1+2*i)*delta
    assert abs(payoff[0]-payoff[1]) <= levels[-1] + lost[-1]
    return stats, payoff


def xor_hiding():
    # A vector with mutually exclusive single-edge outputs, over three bits.
    # Check every mixture from one to eight blocks of each synthetic type.
    tested = 0
    for lengths in product(range(1,9), repeat=3):
        p = [F(1)] + [F(0)]*7
        for i,n in enumerate(lengths):
            for _ in range(n):
                p = [(3*p[v]+p[v ^ (1 << i)])/4 for v in range(8)]
        assert l1(p, [F(1,8)]*8) <= sum(F(1,2)**n for n in lengths)
        tested += 1
    return tested


if __name__ == "__main__":
    out = [check(w) for w in range(R)]
    print("nodes, aborts, nonuniform survivals, biased transitions",
          [sum(r[0][j] for r in out) for j in range(4)])
    print("mean surviving success",
          [sum(r[1][j] for r in out)/R for j in range(2)])
    print("XOR checks", xor_hiding())
