"""Exact tests of controller pointers and recall, independent of the learner."""
from fractions import Fraction as F
from itertools import product


def signed(h):
    # Start e2. Final functional e1*. A reward automaton accepts precisely
    # when the first action is zero. Both observation branches then share state.
    values = (0, -1, 1, 1+h)
    bits = range(2)
    actions = range(4)
    def step(a, y, z):
        return (-z[0]/4 + values[a]*z[1]/2,
                (1-2*y)*z[1] if a == 0 else F(0))

    # Prefix readout vanishes for both observations under first action 0.
    root = (F(0), F(1))
    assert all(step(0,y,root)[0] == 0 for y in bits)
    def replay(a, b, c):
        return sum(step((b,c)[y], u, step(a,y,root))[0]*(a == 0)
                   for y,u in product(bits, repeat=2))

    # Remove the third nonzero endpoint. Slope loss is h in width 2+h.
    def plan(child):
        return max((replay(a,b,c), (a,b,c))
                   for a in actions for b,c in product(child,repeat=2))

    full, tree = plan(actions)
    pruned, pointer = plan(range(3))
    shared = max(replay(a,b,b) for a,b in product(actions,repeat=2))
    assert tree == (0,3,1) and pointer == (0,2,1)
    assert full == 2+h and pruned == 2 and shared == 0
    # Compare both supports, including negative singleton directions.
    count = 0
    for x,y in product(range(-4,5), repeat=2):
        z = (F(x),F(y))
        v = [sum(step(a,u,z)[0] for u in bits) for a in actions]
        assert v == [-F(x,2) + f*y for f in values]
        wid = max(v)-min(v)
        assert wid == (2+h)*abs(y)
        assert max(v[:3])-min(v[:3]) == wid * (1-h/(2+h))
        if y == 0:
            assert max(v) == min(v[:3]) == -F(x,2)
        count += 1
    return count


def recall(k, m):
    # Give the controller arbitrary access to the whole prefix before
    # encoding. Best decoder gets one correct string per occupied label.
    n = 1 << k
    return max(len(set(code)) for code in product(range(m), repeat=n)) == min(n,m)


if __name__ == "__main__":
    directions = sum(signed(F(1, 2**b)) for b in (2, 9, 192))
    assert all(recall(k,m) for k,m in product((1,2,3), (1,2,3,4)))
    print(directions, "directional tests, 3 strict losses, 12 recall checks")
