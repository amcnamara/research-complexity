"""Finite controls for the certificate, sampling margins and marked copy."""
from pathlib import Path
from runpy import run_path

ticket = Path(__file__).resolve().parent
tables = run_path(str(ticket.parents[3] / "control.py"))["tables"]


def bit(word, i):
    return (word >> i) & 1


def project(word, rule, length=16):
    return sum(bit(word, rule(i)) << i for i in range(length))


def embed(i):
    # e,r1,r2,x -> e,r1,r2,D=0,x
    return (i & 1) | ((i & ~1) << 1)


def certificate():
    # e=0, or e=1 and x=1. Both auxiliary bits are free.
    domain = [i for i in range(16) if not bit(i, 3) or bit(i, 0)]
    mask = sum(1 << i for i in domain)
    pins = sum(1 << embed(i) for i in domain) | (1 << 31)
    assert mask == 0xaaff and len(domain) == 12 and 15 in domain
    reduced = [tables(4, s) for s in range(5)]
    full = [tables(5, s) for s in range(4)]
    for s in (1, 2, 3):
        tight = {w & mask for w in reduced[s]} - {w & mask for w in reduced[s-1]}
        yes = {w & pins for w in full[s]}
        collisions = violations = 0
        for key in tight:
            base = sum(bit(key, i) << embed(i) for i in domain)
            good = base | (bit(key, 15) << 31)
            bad = good ^ (1 << 31)
            # Project every full YES, testing all completions simultaneously.
            assert good in yes and bad not in yes
            assert bad ^ (1 << 31) in yes
            collisions += sum((bad & ~(1 << embed(i))) in
                              {w & ~(1 << embed(i)) for w in yes}
                              for i in domain)
            # A wrong final bit by itself cannot reject every word.
            violations += any(bit(w, 31) == bit(bad, 31) for w in full[s])
        assert len(tight) == (14, 50, 126)[s-1] and violations == len(tight)
        assert collisions == (0, 8, 130)[s-1]
        print("budget, full YES, tight, completions per NO, vulnerable pin deletions",
              s, len(full[s]), len(tight), 1 << (32-pins.bit_count()), collisions)
    # One walk for each final bit, with the term testing x=0.
    steps = (lambda i: i | ((i & 2) << 1), lambda i: i ^ 2,
             lambda i: i | ((i & 1) << 1), lambda i: i ^ 2,
             lambda i: i | 2)
    prefixes = set()
    for beta in (0, 1):
        path = [sum((beta if bit(i, 3) else bit(i, 2)) << i for i in range(16))]
        for rule in steps:
            assert all(rule(i) in domain for i in domain)
            path.append(project(path[-1], rule))
        # A lower bound of five suffices beyond the first excess.
        costs = [next((s for s, words in enumerate(reduced)
                       if any((w & mask) == (z & mask) for w in words)), 5) for z in path]
        assert all(b <= a+1 for a, b in zip(costs, costs[1:]))
        s = 3
        index = next(i for i, cost in enumerate(costs) if cost > s) - 1
        assert costs[index] == s
        key = path[index] & mask
        g = min(w for w in reduced[s] if w & mask == key)
        y = project(g, lambda i: ((i >> 2) << 1) | (i & 1), 32)
        assert bit(y, 31) == beta and y in full[s] and y ^ (1 << 31) not in full[s]
        prefixes.add(y & ((1 << 31)-1))
        print("final bit, partial costs through first excess", beta, costs[:index+2])
    assert len(prefixes) == 2


def scans():
    trials = 0
    for schedule in range(1 << 9):
        marked = [i for i in range(9) if bit(schedule, i)]
        for radius in range(1, 9):
            stops = {a+radius for a, b in zip(marked, marked[1:]+[19])
                     if b-a > radius}
            assert not set(marked) & stops
            moves = 0
            edges = {}
            head = 0
            for i in range(9):
                assert head == i
                if i in marked:
                    flag = head
                    edges[i] = []
                    while head not in stops:
                        edges[i].append(head)
                        head += 1
                        moves += 1
                        assert head <= 8+radius
                    while head != flag:
                        head -= 1
                        moves += 1
                head += 1
                moves += 1
            assert moves <= 9 + 2*len(marked)**2*radius
            for width in range(1, radius+1):
                for shift in range(width):
                    assert all(any((edge+1-shift) % width == 0 for edge in trip)
                               for trip in edges.values())
                    trials += 1
    print("schedule, radius, width and shift combinations", trials)


def margins():
    # H_2(1/64) < 1/8, raised to the 64th power.
    assert 64**64 < 2**8 * 63**63
    trials = 0
    for denominator in (9, 16, 32):
        for L in (256, 512, 1024, 2048):
            n, s = denominator*L, 1 << L
            N, z = 1 << n, s*L
            i = (z.bit_length()-1-4)//2
            q, d = 1 << i, 4*denominator
            k, b = q//(4*d), q*q
            m = k*q
            assert z < 64*b and 16*b <= z
            assert 2*i <= n-4 and n-4-i <= (d+1)*i
            assert 2*(m-d*k*(k-1)//2) >= m > 1024*n
            a = 1 << (L*L-1).bit_length()
            p = L-4*(L-1).bit_length()
            rows, groups = (b+a-1)//a, (a+p-1)//p
            gates = rows*(groups+1) + groups*(1 << p)
            gates += 4*(rows+a+n)+16*(d+1)*n*n+4
            assert gates < s
            refs = n+s+2
            assert refs.bit_length()+s*(3*refs*refs).bit_length() <= 8*z
            assert b+8*z < (16384*z)//512
            assert 16384*z+b+1 < N//16 and 8*z+1 < N//16
            count = 4*(16384*z+b+1+8*z+1)+1
            assert 2*count**2*z*z < N//1024
            assert count*m < N//1024
            trials += 1
    print("integer margins", trials)


if __name__ == "__main__":
    certificate()
    scans()
    margins()
