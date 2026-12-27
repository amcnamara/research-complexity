"""Fixed-length variant, reusing the same marker and data alignment."""

from itertools import product
from scan import Tape, Abort


def padded(word, t, exact):
    a = Tape(word)
    try:
        a.header()
        a.align("menu", t)
        # Verify the first t ones, then mark any excess over t.
        a.step(1)
        while a.cell != "R":
            a.require("1")
            a.step(1, read=True)
        a.find_anchor()
        while a.bit == "1":
            if exact:
                raise Abort
            a.step(-1, read=True)
            if a.cell == "L":
                raise Abort
            a.step(write=a.cell._replace(pending=True))
        # At slot m-1-s. Read one zero for each slot left, including this one.
        while a.cell != "L":
            a.require("0")
            a.step(-1, read=True)
        a.require(None)
        return a.delayed(), a.steps
    except Abort:
        return None, a.steps


def check(m, xy, field):
    word = "1"*m + "0" + xy + field
    s = field.find("0")
    valid = 0 <= s < m and field == "1"*s + "0"*(m-s)
    if valid:
        bit = sum(int(xy[i])*int(xy[m+(i+s) % m]) for i in range(m)) % 2
        assert len(word) == 4*m+1
    for t in range(m):
        for exact in (False, True):
            certified = valid and (t == s if exact else t <= s)
            value, steps = padded(word, t, exact)
            assert value == (bit if certified else None)
            assert steps <= 20*(len(word)+1)*(1+(s-t if certified else 0))


if __name__ == "__main__":
    for m in range(1, 5):
        for raw in product("01", repeat=2*m):
            for length in range(m+2):
                for field in product("01", repeat=length):
                    check(m, "".join(raw), "".join(field))
        print("all padded data and fields through length", m+1, "for m", m)
