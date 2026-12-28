"""Local tests for the preorder proof. All probabilities here are exact."""
from fractions import Fraction
from itertools import combinations, product


def edge_test():
    cases = violations = 0
    for size in range(1, 18):
        for anchor, x in product(range(size), repeat=2):
            y = (x + 1) % size
            cases += 1
            assert (y <= anchor) - (x <= anchor) == (y == 0) - (x == anchor)
            assert y * (y <= anchor) == (x + 1) * (x < anchor)
        # Drop immediacy, keeping strict increase. Try to skip the anchor.
        for x, anchor, y in combinations(range(size), 3):
            assert y * (y <= anchor) != (x + 1) * (x < anchor)
            violations += 1
    return cases, violations


def hidden_rank():
    # Compare a fixed block against a later named probe. The block's names
    # and local order are the same at either start. This tests only ranks.
    starts, length, probe = (4, 11), 3, 9
    expected = Fraction(sum(starts), 2)
    assert expected == Fraction(15, 2)
    assert all(list(range(x, x + length))[-1] < 17 for x in starts)
    for answer in (False, True):
        left = [x for x in starts if (probe < x) == answer]
        assert len(left) == 1 and left[0] != expected
        a = left[0]
        assert sum(x < a for x in range(17)) == a
    return expected, starts


def clipped_test():
    # width is the right delimiter. J is the clipping position.
    cases = weak = crossings = 0
    for J in range(3, 10):
        for width in range(J, J + 5):
            for x, right, signal in product(range(width + 1), (False, True), (0, 1)):
                p = min(x, J) if right else J - min(x, J)
                relay = signal and x == (width if right else 0)
                y = x + (1 if right else -1) * (signal - int(relay))
                new_right = right != bool(relay)
                assert 0 <= y <= width
                p1 = min(y, J) if new_right else J - min(y, J)
                cost = p1 - p + (J + 1) * relay
                assert cost <= signal
                cases += 1
                weak += cost < signal
                crossings += x >= J and y == J - 1
    return cases, weak, crossings


def exact_clock():
    cases = ticks = 0
    for g, d in product(range(1, 9), range(2, 5)):
        end = g + 1
        base = end + 1
        pos = [0] * d
        right = [True] * d
        final_relays = []
        for t in range(base**d):
            digits = [x if f else end - x for x, f in zip(pos, right)]
            assert sum(v * base**i for i, v in enumerate(digits)) == t
            for i in range(d):
                if pos[i] == (end if right[i] else 0):
                    right[i] = not right[i]
                else:
                    pos[i] += 1 if right[i] else -1
                    break
            else:
                final_relays.append(t + 1)
            ticks += 1
        assert final_relays == [base**d]
        assert all(x == (0 if f else end) for x, f in zip(pos, right))
        cases += 1
    return cases, ticks


def decision_test():
    # A scaled column mass of 2 is compulsory and 0 is quiet. A row
    # puts two half-units on separate times or one whole unit on one time.
    # We impose no sampling of all rows together.
    total = admitted = split_without_order = split_without_force = 0
    for r in range(1, 7):
        support = [(a, b) for a in range(r) for b in range(a, r)]
        for q in range(min(r, 3) + 1):
            for rows in product(support, repeat=q):
                total += 1
                columns = [0] * r
                for a, b in rows:
                    columns[a] += 1
                    columns[b] += 1
                if max(columns) > 2:
                    continue
                inc = all(x[0] < y[0] for x, y in zip(rows, rows[1:]))
                forced = 1 not in columns
                split = any(a != b for a, b in rows)
                if inc and forced:
                    assert not split
                    admitted += 1
                split_without_order += split and forced and not inc
                split_without_force += split and inc and not forced
    assert split_without_order and split_without_force
    return total, admitted, split_without_order, split_without_force


if __name__ == "__main__":
    print("successor checks, skipped-anchor failures", edge_test())
    print("hidden rank mean, refined values", hidden_rank())
    print("clipped steps, strict inequalities, returns into prefix", clipped_test())
    print("clock configurations, total ticks", exact_clock())
    print("matrices, pass, split without order, split without force", decision_test())
