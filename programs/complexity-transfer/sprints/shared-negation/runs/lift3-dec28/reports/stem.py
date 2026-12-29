"""Small exact controls for the shared path in the physical core."""
from itertools import combinations, product


def powers(n):
    for length in range(n + 1):
        yield from combinations(range(n), length)


def trial(interior, arms):
    # Edges run down one path, then from its fork to each anchor.
    # Unit-tree leaf sums are a small proxy for the disjoint direct tasks.
    fork = interior + 1
    anchors = tuple(range(fork + 1, fork + arms + 1))
    vertices = len(anchors) + fork + 1
    edges = [(i, i + 1) for i in range(fork)] + [(fork, a) for a in anchors]
    around = [[j for j, e in enumerate(edges) if v in e] for v in range(vertices)]
    neighborhoods = [set(b) for b in powers(vertices) if len(b) < interior + 1]
    cases = 0
    for allowed in product((0, 1), repeat=arms):
        # Each anchor may carry one iff its local task succeeds. Zero always works.
        good = []
        responses = []
        for word in product((0, 1), repeat=len(edges)):
            failed = set()
            for v, incident in enumerate(around):
                seen = {word[e] for e in incident}
                if v == 0:
                    correct = seen == {1}
                elif v in anchors:
                    correct = seen == {0} or allowed[anchors.index(v)]
                else:
                    correct = len(seen) == 1
                if not correct:
                    failed.add(v)
            good.append(failed)
            if not failed:
                responses.append({v for i, e in enumerate(edges) if word[i] for v in e})
        assert (set() in good) == all(allowed)
        for b in neighborhoods:
            # Here every non-source star space is linear, so a response at
            # the source satisfies the global lists, with support inside b.
            assert any(b.isdisjoint(fail) for fail in good)
            if 0 in b:
                assert not any(supp <= b for supp in responses)
            cases += 1
    return cases


def residual_readout():
    # A toy total affine task with two different parity constraints sharing a bit.
    # Each leaf coefficient is independently allowed or disabled.
    count = 0
    for p in product((0, 1), repeat=4):
        odd = set()
        for z in product((0, 1), repeat=4):
            if all(a <= b for a, b in zip(z, p)) and z[0] == z[2] and z[1] == z[3]:
                odd.add(z[0] ^ z[1])
        assert 0 in odd
        assert (1 in odd) == bool((p[0] and p[2]) or (p[1] and p[3]))
        count += 1
    return count


def offsets():
    count = 0
    for v in range(3, 40):
        for used in range(1, v):
            for extra in (0, 1, 2, 7, 15):
                lo = v + extra * used
                hi = lo + 15 * (v - used)
                for lower in (v + 15 * used, 16 * v - 15 * used):
                    if lower >= v + 15 * used and lower <= 16 * v - 15 * used:
                        assert lo <= lower <= hi
                        count += 1
    return count


if __name__ == "__main__":
    print("local region checks", sum(trial(i, k) for i in range(1, 6) for k in range(1, 4)))
    print("permission words", residual_readout(), "padding endpoints", offsets())
