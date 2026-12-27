"""Finite adverse tests for the switch, parser, and parity interpolation."""
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path
from subprocess import check_output

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
CONTROL = HERE.parents[3] / "control.py"
PIN = "c84c83f65b2f928ee26f1b5ff192483c34b193fa"


def truth(n, evaluate):
    return sum(int(evaluate(i)) << i for i in range(1 << n))


def gates():
    assert CONTROL.read_bytes() == check_output(
        ["git", "show", f"{PIN}:{CONTROL.relative_to(ROOT)}"], cwd=ROOT)
    tables = run_path(str(CONTROL))["tables"]
    trials = positive = extended = 0
    for low in (1, 2):
        n = low + 3
        prec = [tables(low, size) for size in range(5)]
        assert len(prec[-1]) == 1 << (1 << low)
        probes = []
        for g in range(1, (1 << (1 << low))-1):
            cost = next(i for i, pool in enumerate(prec) if g in pool)
            for x, y in ((1, 2), (2, 1)):
                for opcode, price in (("aux", 3), ("switch", 5), ("match", 1)):
                    def evaluate(i):
                        if not (g >> (i >> 3)) & 1:
                            return False
                        if opcode == "aux":
                            return not i & 4 or bool(i & y)
                        sel = y if opcode == "switch" and i & 4 else x
                        return bool(i & sel)
                    probes.append((truth(n, evaluate), cost + price))
        for budget in range(6):
            pool = tables(n, budget)
            for table, predicted in probes:
                assert (table in pool) == (predicted <= budget)
                trials += 1
                positive += table in pool
            if n == 5:
                for x, y in ((1, 2), (2, 1)):
                    high = truth(5, lambda a: (a >> 3 == 3 and bool(a & y)
                                   or a >> 3 != 3 and bool(a & x)) and bool(a & 4))
                    common = truth(5, lambda a: a & 20 == 20
                                   and bool(a & (y if a & 8 else x)))
                    assert high not in pool and common not in pool
                    extended += 2
    print("Catalogue checks", trials, "YES", positive, "extended exclusions", extended)


# Scaled format. The page pair is four bits, independent of the full schedule.
def geometry(n):
    k = 1 if n < 16 else 2
    return 1 << (n//2), k, n//2 - 1 - 2*k


def expand(n, mask, p, core, switch):
    length, k, d = geometry(n)
    row = ((b"0" * (4*((1 << p)-1))) + core) * (1 << (d-p-2))

    def block(sel):
        half = b"".join(row if i & sel == sel else b"0" * len(row)
                        for i in range(1 << (2*k)))
        return half + half

    old = block(mask)
    last = block(mask ^ (3 << (2*k-2))) if switch else old
    assert len(last) == length
    return old * ((1 << n)//length - 1) + last


def parse(word):
    """Inspect marker only when encountered. Return a lossless fallback."""
    pos = word.find(b"1")
    if pos <= 0:
        return None, word, "initial"
    q = 1 << (pos.bit_length()+2)
    first = b"0" * pos + word[pos:q]
    if len(first) != q:
        return None, first, "first short"
    cursor, count = q, 1
    while word[cursor:cursor+1]:
        cur = word[cursor:cursor+q]
        cursor += len(cur)
        if len(cur) != q:
            return None, first*count + cur, "partial"
        if not word[cursor:cursor+1]:
            break
        if cur != first:
            return None, first*count + cur + word[cursor:], "mismatch"
        count += 1
    else:
        return None, first, "single"

    # From this point work from the stored chunks and the true marker only.
    size = q * (count+1)
    backup = first * count + cur
    n = size.bit_length()-1
    if n not in range(12, 18) or size != 1 << n:
        return None, backup, "length"
    length, k, d = geometry(n)
    if q not in (length, 2*length):
        return None, backup, "period"
    sel = pos >> d
    if sel >= 1 << (2*k) or any(sel >> (2*i) & 3 not in (1, 2) for i in range(k)):
        return None, backup, "selector"
    offset = (pos % (1 << d)) // 4
    p = (offset+1).bit_length()-1
    if offset+1 != 1 << p or p+2 > d:
        return None, backup, "pad"
    start = (sel << d) + 4*offset
    core = first[start:start+4]
    if len(set(core)) != 2:
        return None, backup, "core"

    def bit(i, changed):
        field = i >> d
        needed = sel ^ (3 << (2*k-2)) if changed else sel
        if field & needed != needed or (i >> 2) & ((1 << p)-1) != (1 << p)-1:
            return 48
        return core[i % 4]

    if any(first[i] != bit(i, False) for i in range(q)):
        return None, backup, "first block"
    matches = [sw for sw in (False, True)
               if all(cur[i] == bit(i, sw and i >= q-length) for i in range(q))]
    assert len(matches) <= 1
    if matches:
        return (n, sel, p, core, matches[0]), backup, q//length
    return None, backup, "last block"


def layout():
    words = {}
    for n in range(12, 18):
        length, k, d = geometry(n)
        for choices in product((1, 2), repeat=k):
            sel = sum(b << (2*i) for i, b in enumerate(choices))
            for p, value, sw in product(range(d-1), range(1, 15), (False, True)):
                key = n, sel, p, f"{value:04b}".encode(), sw
                word = expand(*key)
                assert word not in words
                words[word] = key

    stats = Counter()

    def test(word):
        got, recovered, phase = parse(word)
        assert recovered == word and got == words.get(word)
        stats[phase] += 1

    for word, key in words.items():
        test(word)
        if key[3] not in (b"0001", b"1010"):
            continue
        n, sel, p, core, sw = key
        length = geometry(n)[0]
        i = word.index(b"1")
        q = 1 << (i.bit_length()+2)
        assert q*q <= 4*len(word) and length//8 <= i < length//2
        for j in (0, 1, i-1, i, i+1, q-1, q+i, len(word)//2+i,
                  len(word)-q, len(word)-length+i, len(word)-1):
            test(word[:j] + bytes([word[j] ^ 1]) + word[j+1:])
        for stop in (i, i+1, q, q+3, 2*q, len(word)//2, len(word)-1):
            test(word[:stop])
        test(word + b"1")
        test(word + word[:q])
        test(word + word)
    for n in (0, 7, 4096):
        test(b"0"*n)
        test(b"1"*n)
    assert stats[1] and stats[2] and stats["mismatch"] and stats["partial"]
    print("Structured words", len(words), "total parser trials", sum(stats.values()),
          "accepted by period", stats[1], stats[2], "recoveries on mismatch", stats["mismatch"])

def span(columns):
    s = {0}
    for col in columns:
        s |= {v ^ col for v in s}
    return s


def image(columns, pattern):
    v = 0
    for j, col in enumerate(columns):
        if pattern >> j & 1:
            v ^= col
    return v


def intervals(cols, width, b):
    # Each group records the span that preceded it. The interval pattern
    # library used in this finite test consists of all words of weight <= b.
    groups, prior, seen, marked = [], {0}, {0}, 0
    for i, col in enumerate(cols):
        if i % width == 0 or (col not in seen and marked == b):
            if i:
                groups.append((start, i, prior))
            prior, start, marked = seen.copy(), i, 0
        if col not in seen:
            marked += 1
            seen |= {v ^ col for v in seen}
    groups.append((start, len(cols), prior))
    assert seen == span(cols)
    q = len(seen).bit_length()-1
    assert len(groups) <= q//b + len(cols)//width
    return groups, seen


def parity_case(cols, width, b, rng=None):
    groups, targets = intervals(cols, width, b)
    if rng is not None:
        targets = rng.sample(sorted(targets), min(len(targets), 8))
    choices = []
    for start, end, prior in groups:
        masks = [a for a in range(1 << (end-start)) if a.bit_count() <= b]
        choices.append([(a << start, image(cols[start:end], a)) for a in masks])
    for target in targets:
        rem, pattern = target, 0
        for (start, end, prior), pairs in zip(reversed(groups), reversed(choices)):
            mask, val = next((m,v) for m, v in pairs if (rem ^ v) in prior)
            rem ^= val
            pattern |= mask
        assert rem == 0 and image(cols, pattern) == target
    return len(targets)


def parities():
    trials = sum(parity_case(cols, width, b)
                 for cols in product(range(8), repeat=4)
                 for width in (2, 4) for b in (1, 2))
    rng = Random(23)
    reps = 0
    for _ in range(360):
        cols = [rng.randrange(256) for _ in range(24)]
        for j in range(2, len(cols), 3):
            cols[j] = cols[j-2] ^ cols[j-1]
        reps += parity_case(cols, 6, rng.randrange(1, 4), rng)
    print("Parity targets on four columns", trials, "on 24 columns", reps)


def ceilings(a, b):
    return (a+b-1)//b


def margins():
    tests = 0
    for ell, inv in product((512, 1024, 2048, 4096, 8192, 16384), (9, 16)):
        n = (ell+1)*inv  # mu = 1/inv
        S = 1 << (n//inv)
        h, k = (n+1)//2, n//32
        c = S-h-k
        assert c.bit_length()-1 == ell
        J = (ell-1).bit_length()
        r = (ell*ell-1).bit_length()
        w = 1 << r
        t = c//(ceilings(w, ell-4*J)+4)
        a = (t-1).bit_length()
        m = t*w
        j = a+r+4
        M = 1 << j
        p = j+2
        assert 16*m <= M < 32*m and j+1+p <= n-h-1-2*k
        g = ceilings(w, ell-2*J)
        paid_u = t*(g+3) + 2*w + 2*a + r + g*(1 << (ell-2*J)) + 1
        b, width = ell-20*J, 1 << (4*J)
        rows = M//width
        assert M % width == 0
        count = 4 * (1 << b) * (b+1) * (width+1)
        # The finite list failure bound follows after taking logs.
        assert (count >> b) > (b+1).bit_length() + b*(width+1)
        bank = count * (width*(width+1)//2) * width + 1
        decoders = 2*width + 2*rows + j
        q = 3*S*J//2 + 1
        paid_v = bank + decoders + q//b + 3*rows
        # Test the crossover of this particular sufficient estimate.
        # At ell=512 the rank coefficient 1.5 still overspends.
        fits = paid_u + paid_v + 4 <= c-p-3
        assert fits == (ell >= 1024)
        assert paid_u + paid_v - q//b + (S*J+1)//b + 4 <= c-p-3
        # A conservative bit bound for the output-cone catalogue.
        bits = (S+1)*(S+j+3).bit_length() + 4*S + 4*S.bit_length()
        assert bits - m < 6*S*J
        tests += 1
    print("Integer checks", tests, "rank factor 1 fits all, 1.5 exceeds at both ell=512 points")


if __name__ == "__main__":
    assert __debug__
    gates()
    layout()
    parities()
    margins()
