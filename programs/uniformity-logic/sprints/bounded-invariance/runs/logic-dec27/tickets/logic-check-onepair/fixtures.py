"""Bounded adverse fixtures for the mandatory phase of the one-pair clock.

The proposed suffix is read after a verified root. Only two symbols at a
time reach the checks. The source examples move right and write ones.
No program description or general machine is an input to these tests.
"""
from collections import Counter, defaultdict
from itertools import accumulate, product


def code(symbol, state, token):
    # States 0 absent, 1 initial, 2 running, 3 halted.
    return f"1{symbol:d}{state:02b}{token:d}"


def expected(k, stop):
    """External reference indexed by time and space."""
    d = 1 + 5*k
    bits = ""
    for t in range(k):
        state = 3 if t == stop else (1 if t == 0 else 2)
        bits += "0" + "".join(code(int(i < t), state if i == t else 0, int(i == t))
                              for i in range(k))
        if state == 3:
            return bits, "accept"
    return bits + "0" + "1"*(d-1) + "11", "reset"


class MissingOrWrong(Exception):
    pass


class Tape:
    """The harness stores positions. A paired read returns just the bits."""

    def __init__(self, d, suffix):
        self.word = "1"*d + suffix
        self.t = self.p = 0
        self.l = d
        self.widths = [d]

    def bit(self, head):
        return self.word[head] if head < len(self.word) else ">"

    def paired(self):
        a, b = self.bit(self.t), self.bit(self.l)
        if ">" in (a, b):
            raise MissingOrWrong
        self.t += 1
        self.p += 1
        self.l += 1
        assert self.t == self.p and self.l-self.t == self.widths[0]
        return a, b

    def strip(self):
        if self.bit(self.t) != "0":
            raise MissingOrWrong
        self.t += 1
        self.p += 1
        self.widths.append(self.l-self.t)

    def append(self):
        if self.bit(self.l) != "1":
            raise MissingOrWrong
        self.l += 1
        self.widths.append(self.l-self.t)


def next_head(state, stop):
    if state == 0:
        return 0
    if state == 1:
        return 3 if stop == 1 else 2
    if state == 2:
        return 3 if stop == 2 else 2
    raise MissingOrWrong


def run(tape, stop):
    """No width argument, midpoint test, step count or middle symbol."""
    mode = "initial"
    while True:
        if tape.paired() != ("1" if mode == "initial" else "0", "0"):
            return "reject"
        first = True
        halted = False
        prior_head = prior_token = 0
        while tape.bit(tape.t) == "1":
            pairs = [tape.paired() for _ in range(5)]
            old, new = ("".join(col) for col in zip(*pairs))
            if mode == "reset":
                if new != "11111":
                    return "reject"
            else:
                if mode == "initial":
                    symbol, head, token = 0, (3 if stop == 0 else 1) if first else 0, int(first)
                else:
                    current = int(old[2:4], 2)
                    symbol = int(current != 0 or old[1] == "1")
                    head, token = next_head(prior_head, stop), prior_token
                    prior_head, prior_token = current, int(old[4])
                if new != code(symbol, head, token):
                    return "reject"
                halted |= head == 3
            first = False
        if first or tape.bit(tape.t) != "0":
            return "reject"
        if mode == "reset":
            tape.strip()
            tape.append()
            tape.append()
            return "reset"
        if halted:
            return "accept" if tape.bit(tape.l) == ">" else "reject"
        mode = "reset" if token else "step"


def cases(bits):
    yield bits
    for i, c in enumerate(bits):
        yield bits[:i]
        yield bits[:i] + ("1" if c == "0" else "0") + bits[i+1:]
        yield bits[:i] + bits[i+1:]
        for b in "01":
            yield bits[:i] + b + bits[i:]
    for n in (1, 2, 3):
        for extension in product("01", repeat=n):
            yield bits + "".join(extension)


def histories():
    totals = Counter()
    for k, stop in product(range(1, 6), (0, 1, 2, None)):
        d = 1 + 5*k
        bits, result = expected(k, stop)
        for supplied in set(cases(bits)):
            t = Tape(d, supplied)
            try:
                got = run(t, stop)
            except MissingOrWrong:
                got = "reject"
            want = "reject"
            if supplied == bits or (result == "reset" and supplied.startswith(bits)):
                want = result
            assert got == want, (k, stop, supplied, got, want)
            assert t.t == t.p <= t.l <= len(t.word)
            assert t.widths == [d,d-1,d,d+1][:len(t.widths)]
            if got == "reset":
                assert t.word[t.t:t.l] == "1"*(d+1)
                assert t.l == d + len(bits)
            if got == "accept":
                assert t.l == len(t.word) and t.widths == [d]
            totals[got] += 1
    print("mandatory phase", sorted(totals.items()))


def clock_lengths():
    """Count children from the guarded parents without generating a traversal."""
    first = {6: 70}
    for d in range(6, 17):
        internal, visits = 0, 1
        for middle in product((1, -1), repeat=d-6):
            if min(accumulate(middle), default=0) < 0:
                continue
            if min(accumulate(reversed(middle)), default=0) < 0:
                continue
            internal += 1
            visits += d-4 if -1 not in middle else 1+middle.index(-1)
        spent = 2*d*(66*visits+internal-1)
        assert 2**d <= spent <= 268*2**d
        first[d+1] = first[d] + spent + 1
    checks = set(range(71))
    for x in first.values():
        checks.update((x-1, x, x+1))
    for j in range(1, first[17].bit_length()):
        checks.update((2**j-3, 2**j-2, 2**j-1))
    for m in sorted(checks):
        if 0 <= m < first[17]:
            width = max((d for d, x in first.items() if x <= m), default=max(0, m-64))
            assert width <= (m+1).bit_length() <= width+10
    print("first-hit bit lengths", first)


def local_replay():
    """Check single-step replays across *all* old prefixes through length four."""
    edges = records = 0
    for m in range(5):
        end = m+1
        words = ["<"+"".join(bits)+">" for bits in product("01", repeat=m)]
        for pos in product(range(m+2), repeat=3):
            left, right = min(pos), max(pos)
            joined = defaultdict(list)
            for w in words:
                joined[w[left:right+1]].append(w)
            for interval, concrete in joined.items():
                records += 1
                seen = {(w[pos[0]], w[pos[1]], w[pos[2]], pos[0] == pos[1]) for w in concrete}
                assert len(seen) == 1
                for steps in product((0, 1), repeat=3):
                    after = tuple(min(end, p+u) for p, u in zip(pos, steps))
                    lo, hi = min(after), max(after)
                    overlap = interval[lo-left:]
                    if hi == right:
                        possible = {overlap}
                    elif hi == end:
                        possible = {overlap+">"}
                    else:
                        possible = {overlap+"0", overlap+"1"}
                    assert {w[lo:hi+1] for w in concrete} == possible
                    for prefix in {w[:right+1] for w in concrete}:
                        assert {w[lo:hi+1] for w in concrete if w.startswith(prefix)} == possible
                    edges += 1
    print("intervals, move checks", records, edges)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    histories()
    clock_lengths()
    local_replay()
