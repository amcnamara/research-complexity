"""Finite arithmetic and transcript controls for the joint oracle proof."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt


def costs():
    for m in range(256, 65537):
        h = m.bit_length() - 1
        root = isqrt(m-1) + 1
        assert m-h-4 >= 1  # last column has a nonempty payload
        # Use integer bit lengths to compare with the geometric collision bound.
        assert (m*h*h).bit_length() + root + h + 5 <= m//2
    for k in range(128, 1537):
        n, r = 1 << k, k**10
        length = k*k + k + 1
        h = k*k + length.bit_length() - 1 - 4
        assert (2*h**3 + h)*(h+2)*16 <= r and 32*r < n
        assert 2**(k-1) > 2*k**2
    print("column budgets", 65536-255, "row budgets", 1536-127)


def addresses():
    checked = clipped = limited = 0
    for n in range(257):
        ell = (n+1).bit_length()
        for c in [1, 2, 3, 4, 8, 16, 71, n+1, n+2, 10**8]:
            cap = min(c, n+1)
            if cap < c:
                clipped += 1
            for t in [0, n//2, n]:
                u = (t+1).bit_length()
                assert min(t+1, c*u*u) == min(t+1, cap*u*u)
            b = min(n+1, cap*ell*ell)
            assert cap <= b and min(n+1, (n+1)*ell*ell) == n+1
            for d in range(1, 6):
                hdr = 1 + sum(2*v+1 for v in (d, cap.bit_length(), max(1, n.bit_length())))
                cost = max(n+2, hdr, 2**(2**d), 2**(isqrt(b-1)+1))
                h = cost.bit_length()-1
                assert 2**d <= h and cap <= b <= h*h and b < cost
                assert cost >= 2**(isqrt(b-1)+1)
                if cost > max(n+2, hdr, 2**(2**d)):
                    limited += 1
                checked += 1
    assert clipped and limited
    print("addresses", checked, "clipping cases", clipped, "radius decisive", limited)


def biased():
    # Every full depth-two tree on three rows of two payloads each.
    rows = 3
    slots = 2
    f, b = 1, 3
    queries = list(product(range(rows), range(slots)))
    trees = trials = tested = 0
    for root, left, right in product(queries, repeat=3):
        trees += 1
        decoded = {}
        leaves = defaultdict(Counter)
        for bits in product((0, 1), repeat=rows):
            weight = f**sum(bits)*b**(rows-sum(bits))
            for payloads in product(range(slots), repeat=rows):
                trials += 1
                hits, transcript, first = set(), [], []
                i, y = root
                for step in range(2):
                    reply = bool(bits[i] and y == payloads[i])
                    if reply and i not in hits:
                        first.append(step)
                        hits.add(i)
                    transcript.append(reply)
                    i, y = right if reply else left
                key = tuple(first)
                word = tuple(transcript)
                assert decoded.setdefault(key, word) == word
                leaves[word][bits] += weight
        total = ((f+b)*slots)**rows
        assert sum(sum(c.values()) for c in leaves.values()) == total
        for a in range(rows+1):
            best = 0
            for outcomes in leaves.values():
                # At each leaf maximize separately over the subset of a rows
                # and the answer pattern. Dropping predictions cannot hurt.
                choices = []
                for indices in combinations(range(rows), a):
                    tallies = Counter()
                    for bits, count in outcomes.items():
                        tallies[tuple(bits[j] for j in indices)] += count
                    choices.append(max(tallies.values()))
                best += max(choices)
            assert best*(b*slots)**2*(f+b)**a <= total*b**a*(b*slots+f)**2
            tested += 1
    assert (2*b)**rows > (f+b)**rows  # guessing all no beats a fair-bit bound
    print("biased trees", trees, "trials", trials, "inequalities", tested)


def replay():
    """Three toy stages with a direct look ahead, a timeout and nested calls.

    Stage numbers replace lengths. The summary available at m only sees
    stages below m. Direct probes can be about any of the three stages.
    """
    def trial(m, row, active):
        def summary(j):
            if j == 0:
                return bool(row)
            return summary(j-1) ^ ((j-1) in active)

        probe = (2, row) if m == 0 else (m, int(summary(m)))
        reply = active.get(probe[0]) == probe[1]
        # Stage zero times out after its probe. The next trial returns no
        # immediately for row 0. Otherwise only the last can return no.
        negative = (m == 2 or (m == 1 and not row)) and not reply
        return (summary(m), probe, reply, negative)

    safe = changed = prefix = failures = 0
    partial = {}
    for row in range(2):
        for z in product(range(4), repeat=3):
            active, seen, past = {}, set(), []
            collision = False
            for m in range(3):
                result = trial(m, row, active)
                past.append(result)
                key = (row, m, z[:m])
                assert partial.setdefault(key, result) == result
                prefix += 1
                seen.add(result[1])
                collision |= (m, z[m]) in seen
                if result[-1] and not active:
                    active[m] = z[m]
            assert len(active) <= 1
            field = next(iter(active), -1) + 1
            assert {m: z[m] for m in range(3) if m+1 == field} == active
            stable = [trial(m, row, active) for m in range(3)] == past
            if not collision:
                assert stable
                safe += 1
            elif not stable:
                changed += 1
                if past[0] != trial(0, row, active):
                    failures += 1
    assert safe and changed and failures
    # A mark chosen as the first free word would reveal this prior probe.
    leaks = [next(y for y in range(2) if y != bit) for bit in range(2)]
    assert leaks == [1, 0]
    print("fixed-prefix trials", prefix, "safe", safe, "unsafe changes", changed,
          "including timeouts", failures)


def packing():
    """All subsets of eight rows. Only a full census fixes the ordered list."""
    groups = chunks = changes = 0
    k = 3
    for mask in range(1 << (1 << k)):
        positive = [x for x in range(1 << k) if mask >> x & 1]
        possible = {j: list(combinations(positive, j)) for j in range(9)}
        lo, hi = 0, 8
        while lo < hi:
            mid = (lo + hi + 1)//2
            if possible[mid]:
                lo = mid
            else:
                hi = mid-1
        assert possible[lo] == [tuple(positive)]
        if lo >= 2:
            assert len(possible[lo-1]) > 1
            changes += 1
        data = "".join(f"{x:03b}" for x in possible[lo][0])
        for g in range(1, 8):
            decoded = ""
            for start in range(0, k*lo, g):
                block = data[start:start+g]
                h = len(block)
                costs = [4*v-2*v.bit_count()+h+1 for v in range(1 << h)]
                assert all(x < y for x, y in zip(costs, costs[1:]))
                first = costs[int(block, 2)]
                a, b = 0, len(costs)-1
                while a < b:
                    mid = (a+b)//2
                    if first <= costs[mid]:
                        b = mid
                    else:
                        a = mid+1
                decoded += format(a, f"0{h}b")
                chunks += 1
            assert decoded == data
            groups += 1
    print("census cases", groups, "chunks", chunks, "ambiguous undercounts", changes)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("use Python with assertions enabled")
    costs()
    addresses()
    biased()
    replay()
    packing()
