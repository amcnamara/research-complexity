"""Small multigraph certificates, failed tests and physical bitmap addressing."""
from random import Random


def form(x, p, r, j):
    mask = 1 << (p+r-1+j)
    for i in range(p):
        if (x >> (p-1-i)) & 1:
            mask |= 1 << (p-1-i+j)
    return mask


def encode(x, p, r, seed):
    y = sum((((form(x, p, r, j) & seed).bit_count() % 2) << j) for j in range(r))
    return (x << r) | y


def constraints(a, p, r):
    return [(form(a >> r, p, r, j), (a >> j) & 1) for j in range(r)]


def solutions(rows, k, word):
    # k seed bits, assigned the len(word) least significant bits
    pivots = {}
    for mask, value in rows + [(1 << i, bit) for i, bit in enumerate(word)]:
        while mask:
            j = mask.bit_length()-1
            if j not in pivots:
                pivots[j] = mask, value
                break
            basis, rhs = pivots[j]
            mask ^= basis
            value ^= rhs
        else:
            if value:
                return 0
    return 1 << (k-len(pivots))


def choose(p, r, edges, count):
    nbits = p+2*r-1
    rows = [constraints(a, p, r) + constraints(b, p, r) for a, b in edges if a != b]
    for (a, b), eqs in zip([(a, b) for a, b in edges if a != b], rows):
        expected = 0 if a >> r == b >> r else 1 << (nbits-2*r)
        assert solutions(eqs, nbits, []) == expected
    word = []
    def total(given):
        return sum(solutions(eqs, nbits, given) for eqs in rows)
    mass = total(word)
    assert mass == sum(count)
    for i in range(nbits):
        choices = [total(word+[bit]) for bit in (0, 1)]
        assert sum(choices) == mass
        for bit in (0, 1):
            start = sum(b << j for j, b in enumerate(word+[bit]))
            assert choices[bit] == sum(count[start::1 << (i+1)])
        word.append(int(choices[1] < choices[0]))
        mass = min(choices)
    result = sum(b << j for j, b in enumerate(word))
    assert count[result] == mass
    return result, mass


def catalogue():
    rng = Random(0)
    prices, seen, fallback, marked, rejected = 0, 0, 0, 0, 0
    for p, r, log_y in [(4, 2, 5), (5, 2, 6), (5, 3, 8)]:
        size, y = 1 << (p+r), 1 << log_y
        rho = y >> (2*r)
        h = log_y - 2*r + 2
        bit = lambda tag: tag >> (p+r-h)
        assert 0 <= h < p and 1 << h == 4*rho
        # Include cycles forcing a hit, coincident messages, repeated
        # descriptions, and words accepted only for the alternate body.
        for trial in range(8):
            words = [(rng.randrange(2), rng.randrange(size), rng.randrange(size))
                     for _ in range(y)]
            forced = [(1, i, (1 << r) | j) for i in range(1 << r) for j in range(1 << r)]
            words[:len(forced)] = forced
            words[-4:] = [(0, 0, 1), (0, 0, 0), words[0], (1, 3, 3)]
            edges = [(a, b) for _, a, b in words]
            all_parents = [{encode(x, p, r, seed) for x in range(1 << p)}
                           for seed in range(1 << (p+2*r-1))]
            count = [sum(a != b and a in c and b in c for a, b in edges) for c in all_parents]
            seed, hits = choose(p, r, edges, count)
            assert 1 <= hits <= rho
            c = all_parents[seed]
            bad = {bit(u) for a, b in edges if a != b and a in c and b in c for u in (a, b)}
            d = {a for a in c if bit(a) not in bad}
            assert 0 < len(bad) <= 2*rho and len(d) >= 1 << (p-1)
            marked += len(bad)
            truth = set(words) | {(0, a, a) for a in range(size)}
            # Body 0 is generated, body 1 needs the general fallback on equality.
            for f in (0, 1):
                for a in range(size):
                    for b in range(size):
                        early_yes = not f and a == b
                        early_no = a in d and b in c and a != b
                        yes = (f, a, b) in truth
                        if early_no:
                            assert not yes
                            rejected += 1
                        elif early_yes:
                            assert yes
                        else:
                            assert f or a not in d or b not in d
                            fallback += 1
                        if not f and a in d and b in d:
                            assert yes == (a == b)
                        seen += 1
            prices += 1
    print("catalogues, marked buckets, full inputs, early NO, fallback",
          prices, marked, seen, rejected, fallback)


def layout(h, flags):
    k = h//2
    block = 1 << (h-k)
    out = []
    def write(i, path, right):
        if right:
            out.extend('R'+'u'*i+'!')
        if i == k:
            out.append('B')
            out.extend('s'*h)  # representative local seed
            out.extend(flags[path*block:(path+1)*block])
        else:
            out.append('I')
            write(i+1, path*2, False)
            write(i+1, path*2+1, True)
    write(0, 0, False)
    return out


def lookup(tape, h, value):
    steps = 0
    at = 0
    path = ''
    for direction in value[:h//2]:
        assert tape[at] == 'I'
        start = at
        at += 1
        path += direction
        i = len(path)
        if direction == '1':
            while tape[at] != 'R' or tape[at+i+1] != '!':
                at += 1
            assert tape[at+1:at+i+1] == ['u']*i
            at += i+2
        # This counts a polynomial allowance for transporting the path.
        steps += (at-start)*(i+1)**2
        assert at-start <= 10 * (1 << (h-i+1))
    assert tape[at] == 'B' and tape[at+1:at+h+1] == ['s']*h
    offset = int(value[h//2:], 2)
    return tape[at+h+1+offset], steps


def walk():
    cases = 0
    for h in range(1, 13):
        flags = list(range(1 << h))  # distinguish every bitmap position
        tape = layout(h, flags)
        assert len(tape) <= 10*(1 << h)
        for number in flags:
            got, cost = lookup(tape, h, format(number, f"0{h}b"))
            assert got == number and cost <= 200*(1 << h)
            cases += 1
    print("routed positions", cases)


if __name__ == "__main__":
    catalogue()
    walk()
