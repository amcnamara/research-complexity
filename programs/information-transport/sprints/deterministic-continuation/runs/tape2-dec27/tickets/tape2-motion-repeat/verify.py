"""Finite adverse controls for the repeated-block proof. No external packages."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
from runpy import run_path
from subprocess import check_output

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
SPRINT = HERE.parents[3]
CONTROL = SPRINT / "control.py"
PIN = "c84c83f65b2f928ee26f1b5ff192483c34b193fa"


def catalogue():
    target = f"{PIN}:{CONTROL.relative_to(ROOT)}"
    assert check_output(["git", "show", target], cwd=ROOT) == CONTROL.read_bytes()
    tables = run_path(str(CONTROL))["tables"]
    for h, k, d, c in [(1, 1, 2, 1), (1, 1, 3, 1), (1, 2, 2, 0), (2, 1, 2, 0)]:
        # H, D, paired X, z. The core only uses the low two bits of z.
        n = h + 1 + 2*k + d
        low = 1 << (n-h)
        size = 1 << n
        yes = tables(n, c+k+h)
        cores = sorted(tables(2, c) - (tables(2, c-1) if c else {0, 15}))
        choices = [sum(1 << (d+2*i+bit) for i, bit in enumerate(a))
                   for a in product(range(2), repeat=k)]
        identity = {}
        for mask, u in product(choices, cores):
            identity[mask, u] = sum(((u >> (x % 4)) & 1) << x
                                    for x in range(low) if x & mask == mask)
        accepted = defaultdict(set)
        for word in yes:
            accepted[word % (1 << (size-low))].add(word >> (size-low))
        restrictions = pairs = completions = covered = 0
        kept = branches = cuts = 0
        for (mask, u), block in identity.items():
            p = sum(block << pos for pos in range(0, size-low, low))
            ok = accepted[p]
            assert block in ok
            active = [pos for pos in range(0, low, 4) if pos & mask == mask]
            assert len(active) == 2 * (1 << (k+d-2))
            for q in ok:
                completions += 1
                # A different last half cannot have the right first half.
                assert (q ^ block) % (1 << (low//2)) or q == block
                for pos, v in product(active, cores):
                    if u != v:
                        # The free remainder of q ranges over the FULL YES catalogue.
                        restrictions += 1
                        assert (q >> pos) & 15 != v
                for pos in active:
                    assert (q >> pos) & 15 == (q >> active[0]) & 15
            protected = {q for q in ok if (q >> active[0]) & 15 == u}
            kept += len(protected)
            for sub in range(1 << k):
                selected = [i for i in range(d, d+2*k) if mask >> i & 1]
                test = sum(1 << bit for j, bit in enumerate(selected) if sub >> j & 1)
                new = sum(((u >> (x % 4)) & 1) << x
                          for x in range(low) if x & test == test)
                assert new in protected
                branches += 1
            for q, q2 in combinations(protected, 2):
                just_after = ((q ^ q2) & -(q ^ q2)).bit_length()
                assert just_after <= low//2
                unread = [pos for pos in active if pos >= max(low//2, just_after)]
                assert len(unread) == len(active)//2
                assert all((q >> pos) & 15 == (q2 >> pos) & 15 == u for pos in unread)
                cuts += 1
            for (other, v), candidate in identity.items():
                pairs += 1
                assert (candidate in ok) == ((mask, u) == (other, v))
                if mask != other:
                    new = (other & ~mask) & -(other & ~mask)
                    assert any((candidate >> x ^ candidate >> (x ^ new)) & 1
                               for x in range(low//2))
                elif v != u:
                    assert candidate >> (low-4) != u
            # The two cheap-rejection cases on mixtures of active slabs.
            for v in cores:
                if v == u:
                    continue
                # All choices of the mixture on these active addresses.
                for flags in product((0, 1), repeat=len(active)):
                    if not any(flags[len(active)//2:]):
                        continue
                    parts = [v if bit else u for bit in flags]
                    hybrid = sum(piece << pos for piece, pos in zip(parts, active))
                    assert hybrid not in ok
                    assert len(set(parts)) > 1 or (parts[0] in cores and parts[-1] != u)
                    covered += 1
        print("catalogue", (h, k, d, c), "YES", len(yes), "matching-prefix YES",
              completions, "guard tests", restrictions, "identity", pairs, "mixtures", covered,
              "protected", kept, "subset branches", branches, "first differences", cuts)


def visit_test():
    # Visits alternate donated, retained, donated, retained, donated.
    # Blank fragments may occur while the port symbol is held.
    length = 9
    parts = []
    for edges in combinations_with_replacement(range(length+1), 4):
        cuts = (0, *edges, length)
        parts.append(tuple(b - a for a, b in zip(cuts, cuts[1:])))
    tested = moved = failed_entry = 0
    for donor in parts:
        if donor[2] < 3:
            continue
        words = ["0"*count for count in donor]
        words[2] = "010" + "0"*(donor[2]-3)
        address = sum(donor[:2])
        for ref in parts:
            if sum(donor[::2]) != sum(ref[::2]):
                continue
            hybrid = "".join("0"*ref[i] if i % 2 else words[i] for i in range(5))
            assert len(hybrid) == length
            if ref[1] == donor[1]:
                assert hybrid[address:address+3] == "010"
                tested += 1
                moved += (sum(ref[:2]) != address)
            elif sum(ref[:2]) == address:
                assert hybrid[address:address+3] != "010"
                failed_entry += 1
    ref, donor = (1, 2, 3, 1, 2), (2, 1, 3, 2, 1)
    assert sum(ref[::2]) == sum(donor[::2]) == 6
    assert sum(ref[:2]) == sum(donor[:2]) == 3
    assert donor[0] + ref[1] == 4
    assert tested and moved and failed_entry
    print("aligned middle visits", tested, "different entries", moved,
          "failures with entry alone", failed_entry)


def rounded():
    checked = changed = 0
    for w in (1, 2, 3, 4):
        for total in range(8*w, 64*w):
            b = total // (8*w)
            for scale in range(1, 13):
                zs = [((i+1)*scale) % (3*b+1) for i in range(4*w)]
                if sum(zs) > total:
                    continue
                kept = total - sum(zs)
                codes = [x//b for x in zs]
                other = [q*b for q in codes]  # worst compatible rounded counts
                assert sum(codes)+len(codes) <= 20*w
                assert kept + sum(map(min, zs, other)) >= (total+1)//2
                checked += 1
                changed += (zs != other)
    print("rounded counts", checked, "nonzero loss", changed)


def sparse():
    # Enumerate every possible remainder of size five with two record colors.
    vertices = range(5)
    edges = list(combinations(vertices, 2))
    checked = 0
    for bits in range(1 << len(edges)):
        graph = {e for i, e in enumerate(edges) if bits >> i & 1}
        for colors in product((0, 1), repeat=5):
            for k in (2, 3, 4):
                if any(len({colors[v] for v in bunch}) == 1 and
                       not graph.intersection(combinations(bunch, 2))
                       for bunch in combinations(vertices, k)):
                    continue
                assert 25 <= (k-1)*len(set(colors))*(5+2*len(graph))
                checked += 1
    print("sparse remainders", checked)


def timing():
    tests = full = 0
    for order in permutations(range(4)):
        for start, x, y in product(range(4), range(16), range(16)):
            if x == y:
                continue
            # Promise-only comparator. Fetch expected bit before exposing actual.
            visited = [start]
            for i, pos in enumerate(order):
                visited.append(pos)
                if (x ^ y) >> i & 1:
                    break
            tests += 1
            full += min(visited) == 0 and max(visited) == 3
    print("promise rejects", tests, "full span before wrong letter", full)


def layouts():
    # Extract an arbitrary little-endian chunk via repeated thinning sweeps.
    gaps = 0
    for width in range(1, 10):
        for chunk in range(1 << width):
            value = (1 << width) + chunk
            live = [True]*value
            out = []
            while True:
                count = 0
                for i, bit in enumerate(live):
                    if bit:
                        count += 1
                        live[i] = not (count % 2)
                if count == 1:
                    break
                out.append(count % 2)
            assert len(out) == width and chunk == sum(x << i for i, x in enumerate(out))
            gaps += 1
    # Reduced row counts for the named dimension intervals. Include longer valid
    # inputs to check recovery on the first surplus letter and no false verdict.
    decisions = restarts = 0
    for half, parity in product(range(2), repeat=2):
        sizes = {i: 2**(i % 4+1) for i in range(6+parity, 17, 2)}
        intervals = {}
        base = 1
        for i, rows in sizes.items():
            intervals[i] = range(base, base+rows)
            base += rows
        for n, count in sizes.items():
            remaining = 1 << (n//2-half)
            for row, col, extra in product(range(count), range(count), (0, 1, 2)):
                sentinel = intervals[n][row]
                left = (1 << (n+extra)) - (1 << n) + remaining
                previous = 0
                for i in sizes:
                    probe = 1 << (i//2-half)
                    assert probe <= left and previous < sentinel
                    if probe < left:
                        target = intervals[i].stop-1
                        if sentinel <= target:
                            assert i == n and extra and probe == remaining
                            restarts += 1
                            break
                        previous = target
                        continue
                    assert i == n and not extra
                    target = intervals[i][col]
                    reached = min(sentinel, target)
                    assert previous < reached <= sentinel
                    # No departure from the sentinel on either verdict.
                    assert (reached == sentinel == target) == (row == col)
                    decisions += 1
                    break
                else:
                    raise AssertionError("missed recovery")
    print("gap decodings", gaps, "sentinel decisions", decisions, "longer recoveries", restarts)


def bounds():
    # The first crossing loses at most one less than the price of a point edit.
    points = phases = powers = 0
    for bits in range(1, 9):
        for address in range(1 << bits):
            pos = address.bit_count()
            gates = bits - 1 + int(pos < bits)
            assert gates <= bits
            neg = ((1 << bits)-1) ^ address
            for x in range(1 << bits):
                assert ((x & address) == address and not (x & neg)) == (x == address)
                points += 1
    # The notation below follows the integer definitions of crossed.md.
    for n in (4096, 8192, 16384, 32768):
        for s in (256*n*(n-1).bit_length(), n*n, 1 << (n//8)):
            k = n//32
            d = n//2 - 1 - 2*k
            c = s - (n-n//2) - k
            ell = c.bit_length()-1
            r = (ell**2-1).bit_length()
            w = 1 << r
            p = ell-4*(ell-1).bit_length()
            t = c//((w+p-1)//p+4)
            j = (t-1).bit_length()+r+4
            m = t*w
            assert p > 0 and 2*j+3 <= d
            assert (1 << (k+d-2*j-3)) >= m
            assert m*m < (1 << (n//2-1))
            phases += 1
    # Periodic pumping, including even periods not dividing the short length.
    for period in range(1, 257):
        short = 1 << 10
        seen = 0
        for n in range(11, 1100):
            if ((1 << n) - short) % period == 0:
                r = 1 + ((1 << n)-short)//period
                assert short + (r-1)*period == 1 << n
                powers += 1
                seen += 1
                if seen == 3:
                    break
        assert seen == 3
    print("point truth values", points, "placement margins", phases, "pumped lengths", powers)


if __name__ == "__main__":
    catalogue()
    visit_test()
    rounded()
    sparse()
    timing()
    layouts()
    bounds()
