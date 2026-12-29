"""Finite adaptive branches with full-word masks, including malformed helpers."""
from collections import defaultdict
from random import Random
from edges import compare
from instances import Layout, ZERO, value, xor


class Exhausted(Exception):
    """No remaining class passes the chosen sufficient size tests."""


def branch(k, n, seed):
    rng = Random(seed)
    d = Layout(k, n)
    all_x = (1 << n)-1
    available = (1 << (8*n))-1
    logs = defaultdict(list)
    pairs, live, history = {}, {}, []
    used, touched = set(), set()
    full = n == 256*(2**k)**4
    limit, budget = 8*(2**k)**2, n//8
    assert 3*k*(k+1)//2 + 2 < limit < n
    heavy = early = 0

    def bit(mask, j):
        data, pool, other = mask
        if d.C < j <= d.C+3*n and (j-d.C-1) % 3 == 0:
            return data >> ((j-d.C-1)//3) & 1
        if 8*n <= j < 16*n:
            return pool >> (j-8*n) & 1
        return other >> (j-1) & 1

    def park(key):
        nonlocal available
        if key in pairs:
            return
        choices = available
        for _, pool, _ in logs[key[1]]:
            half = choices & pool
            choices = half if 2*half.bit_count() >= choices.bit_count() else choices ^ half
        assert choices.bit_count() >= 2
        lo = choices & -choices
        rest = choices ^ lo
        hi = rest & -rest
        pairs[key] = 8*n+lo.bit_length()-1, 8*n+hi.bit_length()-1
        available ^= lo | hi

    def ask(key, mask, address=None):
        nonlocal heavy
        if key is None:
            r = d.public.get(address, ZERO)
        else:
            kind, a = key
            address = d.target(kind, a)
            if len(logs[a]) == k:
                for h in range(3):
                    park((h, a))
                heavy += 1
            r = xor(pairs[key]) if key in pairs else ZERO
            touched.add(a)
            logs[a].append(mask)
        ans = value(r, lambda j: bit(mask, j))
        history.append((address, mask, ans))
        return ans

    def good():
        # Increment the count of all bad columns simultaneously as bit planes.
        planes = [0] * (n.bit_length()+1)
        for log in logs.values():
            if len(log) > k:
                continue
            cells = [all_x]
            for data, _, _ in log:
                cells = [v for c in cells for v in (c & data, c & ~data) if v]
            bad = sum(c for c in cells if c.bit_count() <= limit)
            for j, plane in enumerate(planes):
                planes[j] = plane ^ bad
                bad &= plane
                if not bad:
                    break
        return [i for i in range(n)
                if sum((p >> i & 1) << j for j, p in enumerate(planes)) <= budget]

    def select(taps, final=False):
        nonlocal early
        exclude = used | touched
        choices = [i for i in good() if i not in exclude and len(logs[i]) <= k]
        # Prefer rows with early tests, even when a completely fresh row exists.
        choices.sort(key=lambda i: -len(logs[i]))
        for i in choices:
            options = []
            for tap in taps:
                group = all_x
                for mask in logs[i]:
                    group &= mask[0] if bit(mask, tap) else ~mask[0]
                if group.bit_count() <= limit:
                    break
                options.append(group)
            if len(options) != len(taps):
                continue
            used.add(i)
            early += int(bool(logs[i]))
            for h, group in enumerate(options):
                group &= ~sum(1 << z for z in used)
                a = (group & -group).bit_length()-1
                assert a >= 0
                used.add(a)
                key = (2 if final else h, i)
                assert key not in pairs
                pair = taps[h], d.x(a)
                assert all(bit(m, pair[0]) == bit(m, pair[1]) for m in logs[i])
                if final:
                    return key, pair
                pairs[key] = pair
            return i
        raise Exhausted(len(history), final, len(choices))

    parents = d.seeds
    last = 0
    for layer in range(1, k+1):
        current = []
        for j, taps in enumerate(parents):
            i = select(taps)
            current.append(i)
            live[d.x(i)] = layer+1+2*j
        parents = [(d.x(a), d.x(b)) for a, b in zip(current, current[1:])]
        touched.clear()
        for step in range(budget):
            # Mask a known parent alone, use conflicting clock and guard bits,
            # probe every type of XOR, and force the late pool assignments.
            data = 1 << current[step % len(current)] if step % 3 == 0 else rng.getrandbits(n)
            mask = (data, rng.getrandbits(8*n), rng.getrandbits(d.m))
            if step % 11 == 10:
                side = (step + last) % 2
                target = rng.choice(list(d.public)) if step % 2 else (side, d.m)
                last = ask(None, mask, target)
            else:
                a = current[0] if step <= k+1 else (rng.randrange(n) + last) % n
                last = ask(((step + last) % 3, a), mask)

    key, pair = select([d.x(current[0])], True)
    for a in range(n):
        for h in range(3):
            park((h, a))
    assert available.bit_count() >= 2*n
    short = pairs | {key: pair}
    left, right = compare(d, live, pairs, short, False)
    for records in (left, right):
        for address, mask, answer in history:
            assert value(records.get(address, ZERO), lambda j: bit(mask, j)) == answer
    # The same pair must separate on an untaken mask that isolates the final
    # signal. This separates terminal graphs off the common branch.
    mask = (1 << current[0], 0, 0)
    assert value(xor(pairs[key]), lambda j: bit(mask, j)) == 0
    assert value(xor(pair), lambda j: bit(mask, j)) == 1
    assert len(history) == k*budget and heavy > 0
    print("k", k, "n", n, "proof scale", full, "tests", len(history),
          "heavy", heavy, "selected after early probes", early)


if __name__ == "__main__":
    for k, n in [(1, 4096), (2, 512), (3, 1024), (4, 8192)]:
        branch(k, n, 89+k)
    # Stress the sufficient size tests outside the theorem's hypotheses.
    try:
        branch(4, 4096, 93)
    except Exhausted as exhausted:
        print("reduced stress case (4,4096), tests / final step / candidates", exhausted.args)
