"""Every edge of the positive count automaton, including the skip wraparound."""
from itertools import product


def live(n, g, a, prefix, rest, modulus):
    out = {}
    if not a <= prefix+rest <= a+g-1 <= n:
        raise ValueError
    for w in range(a+g):
        if prefix >= w and rest >= a-w:
            assert w % modulus not in out
            out[w % modulus] = w
    assert out[prefix % modulus] == prefix
    return out


def run():
    visits = edges = aliased = false_skip = 0
    for g in range(1, 17):
        for a in (g, 3*g, 16*g, 16*g-1):
            n = 2*(a+g-1)
            for total in range(a, a+g):
                for p, bit in product(range(total+1), (0, 1)):
                    rest = total-p-bit
                    if rest < 0:
                        continue
                    for m in (g, g+1):
                        before = live(n, g, a, p, rest+bit, m)
                        after = live(n, g, a, p+bit, rest, m)
                        assert before[(after[(p+bit) % m]-bit) % m] == p
                        for dst in after.values():
                            visits += 1
                            for step in range(1 + min(bit, dst)):
                                src = before.get((dst-step) % m)
                                if src is None:
                                    continue
                                edges += 1
                                if src+step != dst:
                                    assert m == g and bit and not step and src == dst-g
                                    aliased += 1
                                    false_skip += dst > 9*g and dst-g >= 9*g
    assert aliased and false_skip
    print("destinations", visits, "routes", edges, "wraps at g", aliased,
          "wraps through active equations", false_skip, "wraps at g+1", 0)


if __name__ == "__main__":
    run()
