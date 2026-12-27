"""Checks for the independent deadline review. No inputs beyond tiny examples
are materialized. All budget and probability comparisons use integers.
"""
from collections import Counter, defaultdict
from itertools import combinations, product


def ledger():
    cases = caps = 0
    for n in (*range(64, 193), 255, 256, 257, 511, 512, 513, 1024, 2049):
        N = 1 << n
        P = 1 << (n.bit_length()-1)
        a, b = (1 << 21)*n**3, N//(64*n)
        thresholds = {a, a+1, b-1, b}
        for S in (a, b, 1 << ((a*b).bit_length()//2)):
            for unit in (1, 64*n*n, (1 << 25)*n):
                for j in ((S//unit).bit_length()-1, (S//unit).bit_length()):
                    thresholds.update((unit << j)+e for e in (-1, 0, 1))
        for S in sorted(thresholds):
            if not a <= S <= b:
                continue
            caps += int(S in (a, b))
            s = (S-1).bit_length()
            r = S//(64*n*n)
            q = r.bit_length()-1
            K = r*q
            h = P*(K//2)
            w = S//((1 << 25)*n)
            budget = 9*n*n*(q+r) + 4*n*(1 << q) + 4*r*n*n + 4*r*n + 4*n
            assert (1 << q) <= r and q <= n and 3*q >= s
            assert budget <= 34*r*n*n <= S
            assert K*P <= N and 2*P > n
            assert h*(2304*n) >= S*s and h*128*n <= S*s
            assert S <= (1 << 26)*n*w and w >= 1
            assert S*(2*s+4) + s+1 <= 3*S*s
            # Worst integer deadline permitted in the contradiction.
            L = N*S//((1 << 46)*n*n*s)
            assert L+N <= N*N
            marks = N//h
            visits = 1 + L//w + marks
            record = 32*n*visits + 2*w*marks
            assert record * (256*s) < N
            assert h*n*128*s + 2*h*P <= K*P*n*128*s
            assert 8*S*s + h <= 128*s*(S//8)
            assert 8*S*s <= N//2
            assert 2*(S//8) <= S//4 and S//4 + 3 < S - S//8 - 1
            cases += 1
    print("ledger cases", cases, "exact endpoints", caps)


def multiply(x, y, modulus):
    """Multiply in the polynomial basis and reduce after convolution."""
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        y >>= 1
    while z.bit_length() >= modulus.bit_length():
        z ^= modulus << (z.bit_length()-modulus.bit_length())
    return z


def direct(coeff, z, modulus):
    y = 0
    for a in reversed(coeff):
        y = multiply(y, z, modulus) ^ a
    return y


def blocked(coeff, z, modulus, q):
    """Implement the fixed linear maps as XORs from subset libraries."""
    n = modulus.bit_length()-1
    assert len(coeff) % q == 0
    power = [1]
    for _ in range(q):
        power.append(multiply(power[-1], z, modulus))
    library = []
    for i in range(n):
        row = [0]
        for y in power[:-1]:
            row += [v ^ ((y >> i) & 1) for v in row]
        library.append(row)
    value = 0
    for j in range(len(coeff)-q, -1, -q):
        value = multiply(value, power[-1], modulus)
        for i in range(n):
            columns = [multiply(1 << i, c, modulus) for c in coeff[j:j+q]]
            for t in range(n):
                mask = sum(((a >> t) & 1) << u for u, a in enumerate(columns))
                value ^= library[i][mask] << t
    return value


def fields():
    checks = projections = collisions = 0
    for modulus in (0b1011, 0b1101, 0b100101, 0b101001):
        n = modulus.bit_length()-1
        N = 1 << n
        P = 1 << (n.bit_length()-1)
        for a in range(1, N):
            assert len({multiply(a, x, modulus) for x in range(N)}) == N
        # Vary every coefficient direction independently, then mix them.
        q = 2 if n == 3 else 3
        K = q * (1 << q)
        for t in range(n*K+1):
            coeff = [0]*K
            if t < n*K:
                coeff[t//n] = 1 << (t % n)
            else:
                coeff = [(7*i+5) % N for i in range(K)]
            for row in range(N//P):
                b = blocked(coeff, row, modulus, q)
                assert b == direct(coeff, row, modulus)
                checks += 1
        if n != 3:
            continue
        for k in (2, 3):
            words = []
            for coeff in product(range(N), repeat=k):
                word = tuple((direct(coeff, i//P, modulus) >> (i % P)) & 1
                             for i in range(N))
                words.append(word)
            collisions += len(words) - len(set(words))
            for size in range(N+1):
                for positions in combinations(range(N), size):
                    if len({i//P for i in positions}) > k:
                        continue
                    cnt = Counter(tuple(w[i] for i in positions) for w in words)
                    assert len(cnt) == 1 << size and set(cnt.values()) == {len(words) >> size}
                    projections += 1
    assert collisions
    print("block evaluations", checks, "row projections", projections,
          "seed occurrences beyond distinct tables", collisions)


def trace(z, omega, L=15, initial=False):
    """Fixed-length toy. On mismatch, pass with probability 1/3. State
    numbers below name a finite transition sequence, ending at state 15.
    """
    tape, head, i = [0]*4, 0, 0
    states = []

    def save(q):
        states.append((q, head, i, z[i] if i < 8 else None, tuple(tape)))

    if not initial:
        save(0)
        head = max(0, head-1)  # left clamp with held input
        for j in range(4):
            save(1+j)
            tape[head] = z[i]
            head += int(j < 3)
            i += 1
        for j in range(3):
            save(5+j)
            head -= 1          # keep the next input symbol
        for j in range(4):
            save(8+j)
            if z[i] != tape[head] and not omega[j]:
                return None    # nonaccepting sink
            tape[head] = z[i]
            i += 1
            head += int(j < 3)
        for j in range(3):
            save(12+j)
            head -= 1          # work on the endmarker
    if len(states) > L:
        return None
    while len(states) < L+9:
        save(15)
        i = min(8, i+1)
    assert states[-1][2] == 8
    return states


def windows(states, w, shift, cap):
    """Group all visits in one tile until its cap, including stays.
    Store only the boundary data, never the intervening work cells.
    """
    parts = defaultdict(list)
    used = Counter()
    for t, (before, after) in enumerate(zip(states, states[1:])):
        tile = (before[1]+shift)//w
        parts[tile, used[tile]//cap].append(t)
        used[tile] += after[2]-before[2]
    for (tile, chunk), steps in parts.items():
        positions = tuple(states[t][2] for t in steps if states[t][2] < states[t+1][2])
        if not positions:
            continue
        visits = []
        start = steps[0]
        for t, u in zip(steps, steps[1:]+[None]):
            if u != t+1:
                visits.append((start, t+1, states[start][:4], states[t+1][:4]))
                start = u
        first = max(tile*w-shift, 0)
        last = (tile+1)*w-shift
        pre = states[steps[0]][4][first:last] if chunk else None
        post = states[steps[-1]+1][4][first:last] if len(positions) == cap else None
        key = (shift, tuple(visits), pre, post)
        assert positions == tuple(i for _, _, a, b in visits for i in range(a[2], b[2]))
        yield key, positions


def timed():
    words = list(product((0, 1), repeat=8))
    counts = Counter()
    mixed = changes = multi = 0
    mask_sum = adaptive = 0
    for omega in product((0, 1), repeat=4):
        weight = 2**(4-sum(omega))  # denominator 81
        accepted = {}
        for z in words:
            states = trace(z, omega)
            assert trace(z, omega, 14) is None
            assert (trace(z, omega, 16) is None) == (states is None)
            if states is not None:
                accepted[z] = states
                counts[z] += weight
        assert trace(words[0], omega, 0, initial=True)[-1][2] == 8
        for w, cap in ((2, 2), (2, 3), (3, 5), (4, 8)):
            for shift in range(w):
                projections = defaultdict(set)
                cover = {}
                for z, states in accepted.items():
                    cover[z] = list(windows(states, w, shift, cap))
                    for key, positions in cover[z]:
                        projections[key].add(tuple(z[j] for j in positions))
                for z, records in cover.items():
                    assert sorted(j for _, pos in records for j in pos) == list(range(8))
                    for picks in product(*(projections[k] for k, _ in records)):
                        y = [None]*8
                        changed = 0
                        for (_, pos), val in zip(records, picks):
                            changed += int(val != tuple(z[j] for j in pos))
                            for j, bit in zip(pos, val):
                                y[j] = bit
                        assert tuple(y) in accepted
                        mixed += 1
                        changes += int(changed > 0)
                        multi += int(changed > 1)
        # Four fixed masks. A mask overwrites one bit in the second copy.
        # Its choice can depend on the shared transition table.
        x = (0,)*8
        bad = [int(x[:j]+(1,)+x[j+1:] in accepted) for j in range(4, 8)]
        assert bad == list(omega)
        mask_sum += weight * sum(bad)
        adaptive += weight * max(bad)
    for z in words:
        differences = sum(a != b for a, b in zip(z[:4], z[4:]))
        assert counts[z] == 3**(4-differences)
    assert adaptive == 65 and mask_sum == 108 and multi
    print("timed mixtures", mixed, "changed", changes, "multiple windows", multi)
    print("NO and accepted under a fair overwrite, denominator 162:",
          "fixed 27, adaptive", adaptive, "sum over masks", mask_sum)


def deadline_control():
    # A deterministic three-bit machine uses a left tile for the first
    # bit and a right tile for the other two. A one at either end needs
    # an extra stay in that tile. Middle zero is fixed across the donors.
    def run(a, b):
        left, right = 1+a, 2+b
        return (1, 0, "right"), left, left+right
    u, v = run(1, 0), run(0, 1)
    mixed = run(1, 1)
    assert u[0] == v[0] and u[1] != v[1]
    assert u[2] == v[2] == 4 < mixed[2] == 5
    print("untimed splice misses inclusive deadline", u[2], v[2], mixed[2])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    ledger()
    fields()
    timed()
    deadline_control()
