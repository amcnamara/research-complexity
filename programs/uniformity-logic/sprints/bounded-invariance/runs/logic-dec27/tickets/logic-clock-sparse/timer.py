"""Finite controls for two comparator tests. Only the harness sees positions."""
from itertools import product
from random import Random


def trace(step, word, record=False):
    # The left marker is position 0, the right marker is m+1.
    tape = "<" + word + ">"
    end = len(word) + 1
    p = q = peak = high = 0
    state = ()
    seen = set()
    rows = []
    while True:
        peak = max(peak, abs(p-q))
        if max(p, q) > high:
            high = max(p, q)
            if record and min(p, q) > 0:
                rows.append((high-1, (state, p >= q, tape[min(p, q):high])))
        if state is True or state is False:
            return state, peak, rows
        if (state, p, q) in seen:
            return False, peak, rows
        seen.add((state, p, q))
        state, dp, dq = step(state, tape[p], tape[q])
        assert dp in (0, 1) and dq in (0, 1)
        p, q = min(p + dp, end), min(q + dq, end)


def clock(r):
    """After the header the first head trails. No counter of the width."""
    D = 1 << r
    fail = (False, 0, 0)

    def step(state, a, b):
        if state == ():
            return ("header", D), 1, 1
        mode, *args = state
        if mode == "header":
            if b != "0":
                return fail
            n = args[0] - 1
            t = ("header", n) if n else ("append", 0)
            return t, 1, 1
        if mode == "append":
            i, = args
            if b != ("1" if i == 0 else "0"):
                return fail
            t = ("append", i+1) if i < r else ("pair", 0, 1, 0, 0, 1)
            return t, 0, 1
        if mode == "exit":
            if b == ">":
                return True, 0, 0
            # Growth reads an old digit with zeroed destination and
            # clears the flag on the old last block. D means growth.
            return ("pair", D, 0, 0, 0, 0), 0, 0
        assert mode == "pair"
        lap, carry, i, last, maximal = args
        if a == ">" or b == ">":
            return fail
        if i == 0:
            if b != ("0" if lap == D else a):
                return fail
            return ("pair", lap, carry, 1, int(a), maximal), 1, 1
        y = int(b)
        if lap == D:
            if y or a != "1":
                return fail
        else:
            z = int(a) + carry
            if y != z % 2:
                return fail
            carry = z // 2
        maximal &= y
        if i < r:
            t = ("pair", lap, carry, i+1, last, maximal)
        elif not last:
            t = ("pair", lap, carry, 0, 0, maximal)
        elif lap == D:
            t = ("append", 0)
        else:
            lap += maximal
            t = ("exit",) if lap == D else ("pair", lap, 1, 0, 0, 1)
        return t, 1, 1

    return step


def encoding(r, h):
    D = 1 << r
    out = ["0"*D]
    for i in range(1, h+1):
        for _ in range(D):
            for k in range(D**i):
                for j in range(i):
                    out.append(str(int(j+1 == i)))
                    out.append(format((k >> (j*r)) % D, f"0{r}b")[::-1])
    return "".join(out)


def size(r, h):
    D = 1 << r
    return D + (r+1)*sum(i*D**(i+1) for i in range(1, h+1))


def timer_tests():
    for r, h in ((1, 4), (2, 2), (3, 1)):
        step = clock(r)
        word = encoding(r, h)
        n = len(word)
        peaks = {size(r, i): (r+1)*i for i in range(1, h+1)}
        assert n == size(r, h)
        tested = 0

        def test(w, good):
            ok, gap, _ = trace(step, w)
            assert ok == good
            assert gap*r <= (1+r)*(len(w)+1).bit_length()
            if ok:
                assert gap == peaks[len(w)]

        for i in range(n+1):
            test(word[:i], i in peaks)
            tested += 1
        for i in range(n):
            test(word[:i] + str(1-int(word[i])) + word[i+1:], False)
            tested += 1
        for z in range(1, 6):
            for bits in product("01", repeat=z):
                test(word+"".join(bits), False)
                tested += 1
        print("clock", r, peaks, "checks", tested)


def seam_tests():
    # Lag four while advancing the leader across any remaining bits.
    # Terminal read clips the leader. Period one is shorter than the lag.
    def slide(s, a, b):
        if s == ():
            return 1, 1, 1
        if s < 5:
            return (False if b == ">" else s+1), 0, 1
        if b == ">":
            return a == "0", 1, 1
        return 5, 1, 1

    assert trace(slide, "000001")[:2] == (True, 4)
    assert trace(slide, "100000")[:2] == (True, 4)
    assert trace(slide, "001000")[:2] == (False, 4)
    rng = Random(151)
    letters = "<01>"
    machines = [slide]
    for _ in range(140):
        table = {(s, a, b): (rng.choice([(), 2, 3, 4, 5, True, False]),
                             rng.randrange(2), rng.randrange(2))
                 for s in ((), 2, 3, 4, 5) for a in letters for b in letters}
        machines.append(lambda s, a, b, table=table: table[s, a, b])
    total = repeats = overlap = terminal = 0
    for step in machines:
        for w in ["000001", "00000"] + [
                "".join(rng.choices("01", k=rng.randrange(1, 50))) for _ in range(80)]:
            total += 1
            ok, d, rows = trace(step, w, True)
            if not ok:
                continue
            seen = {}
            for j, key in rows:
                if key in seen:
                    i = seen[key]
                    for n in (1, 3, 9):
                        w2 = w[:i] + w[i:j]*(1+n) + w[j:]
                        assert trace(step, w2)[:2] == (True, d)
                        assert len(w2) == len(w)+n*(j-i)
                    repeats += 1
                    overlap += j-i < len(key[2])
                    terminal += j == len(w)
                    break
                seen[key] = j
    assert repeats and overlap and terminal
    print("seams", total, repeats, overlap, terminal)


if __name__ == "__main__":
    timer_tests()
    seam_tests()
