"""Counting controls on published code. All substitutions are local to this process."""
from dataclasses import replace
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
from typing import NamedTuple
import sys

TICKETS = Path(__file__).resolve().parents[1]


def load(folder, name, expected):
    path = TICKETS / folder / (name + ".py")
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"expected the pinned {path.name} from {folder}")
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


load("logic-clock", "padding", "bd2c126c0242e18b8a99ebf1ccd2f3e5565603a5568ecf637cd797e8725ee253")
root = load("logic-clock", "interface",
            "36943928560e9c75e6c071edead8798a452bdba18a9ff439b08ca3b77c991b83")
sq = load("logic-clock-square", "square",
          "25b9c984ae74b2e871efb2c3085227fa18cd92799becae43290e5dfd55d23515")


class Indexed(NamedTuple):
    source: str
    read: tuple
    write: tuple
    moves: tuple
    target: str
    index: int


def aliases(indexed):
    """One initial stay, a binary choice of identical stays, then forced halt.
    Exhaust all eight ways of choosing the three affected cell codes.
    """
    rows = root.load_rows(TICKETS / "logic-syntax" / "rows.py")
    if indexed:
        rows.Rule = Indexed
    a, b, c = [rows.Rule(p, (0,), (0,), (0,), q, *([j] if indexed else []))
               for j, (p, q) in enumerate([("i", "q"), ("q", "f"), ("q", "f")])]
    codes, run = rows.compile_rows("i", {"f"}, [a, b, c], 1, 1)
    assert len(codes) == 9
    width, C = 4, (16*4)**2
    rows.Heads = root.clock_driver(rows, 0, C, C, True)
    # Delimiter is code zero. Each tag occupies two consecutive codes for mark 0, 1.
    def repeat(tags):
        return ("".join(f"{1+2*v+int(i == len(tags)//2):04b}"
                        for i, v in enumerate(tags))+"0000")*C
    first = "0"*C + repeat([0])
    last = repeat([3]*5)
    got = []
    for variant in product((1, 2), repeat=3):
        bits = first + repeat(variant) + last
        if run(bits)[0]:
            got.append(variant)
    assert len(got) == (2 if indexed else 8)
    if indexed:
        assert got == [(1, 1, 1), (2, 2, 2)]
    encoded = {root.group(codes, [rows.Cell(tag, (0,), h) for h in (0, 1, 0)]+[None], 0, C)
               for tag in (b, c)}
    assert len(encoded) == (2 if indexed else 1)
    print("distinct indices", indexed, "encoded", len(encoded), "recognized", len(got))


def root_words():
    rows = root.load_rows(TICKETS / "logic-syntax" / "rows.py")
    rows.Rule = Indexed
    tags = [Indexed("q", (0,), (0,), (0,), "q", i) for i in range(2)]
    codes, run = rows.compile_rows("q", {"q"}, tags, 1, 1)
    b = (len(codes)-1).bit_length()
    C = (16*b)**2
    rows.Heads = root.clock_driver(rows, 0, C, C, True)
    lengths = []
    counts = []
    for t in range(4):
        m = C + C*b*(t+1)*(t+2)
        lengths.append(m)
        words = set()
        for history in product(range(2), repeat=t):
            parts = ["0"*C]
            for i, tag in enumerate([tags[h] for h in history] + ["q"]):
                cells = [rows.Cell(tag, (0,), int(j == i)) for j in range(2*i+1)]
                parts.append(root.group(codes, cells+[None], 0, C))
            w = "".join(parts)
            assert len(w) == m and run(w) == (True, 2*b*(t+1))
            off, recovered = C, []
            for i in range(t):
                recovered.append(codes[int(w[off:off+b], 2)].tag.index)
                off += C*b*(2*i+2)
            assert tuple(recovered) == history
            words.add(w)
        counts.append(len(words))
        for bad in (w[:C]+w[C+2*b:], w[:-1], w+"1"):
            assert not run(bad)[0]
    assert counts == [1, 2, 4, 8]
    print("square root", lengths, counts)
    # One real nonempty marker track with its full cycle count.
    frozen, stop = rows.compile_rows("q", {"q"}, [], 1, 1)
    b = (len(frozen)-1).bit_length()+1
    C = (16*b)**3
    rows.Heads = root.clock_driver(rows, 1, C, C, True)
    w = "0"*C + root.group(frozen, [rows.Cell("q", (0,), 1), None], 1, C)
    assert len(w) == C+4*b*C and stop(w) == (True, 2*b)
    for bad in (w[:-4*b], w[:C+b-1]+"0"+w[C+b:], w+"0"):
        assert not stop(bad)[0]
    print("cube root length at zero", len(w))


SECOND_STAY = 5
old_history = sq.history


def indexed_history(heads, first):
    """Track the raw index on a whole row before projecting to the tape effect."""
    class CheckIndex:
        tag = None

        def project(self, pair):
            old, new = pair
            if self.tag is None:
                self.tag = new.tag
            sq.require(new.tag == self.tag, "mixed indices")
            if new.end:
                self.tag = None
            return tuple(replace(block, tag=sq.STAY) if block.tag == SECOND_STAY else block
                         for block in (old, new))

        def pair(self):
            return self.project(heads.pair())

        def eof(self):
            return heads.eof()

    reader = CheckIndex()
    return old_history(reader, reader.project(first))


def accepts(w):
    try:
        sq.verify(sq.Heads(w))
        return True
    except sq.Reject:
        return False


def set_tag(w, pos, tag):
    return w[:pos+3] + f"{tag:03b}" + w[pos+6:]


def square_words():
    sq.history = indexed_history
    counts = []
    for t in range(4):
        h = sq.height(t)
        cols = h*h
        phase = sq.prefix(h)
        words = set()
        for moves in product((sq.STAY, SECOND_STAY, sq.RIGHT, sq.LEFT), repeat=t):
            # Independent direct path test.
            pos, legal = 0, True
            for step in moves:
                pos += int(step == sq.RIGHT) - int(step == sq.LEFT)
                legal &= 0 <= pos < cols
            w = phase + sq.trace(h, moves)
            assert len(w) == sq.size(t)
            assert accepts(w) == legal
            if legal:
                recovered = tuple(sq.decode(w[i:i+sq.B]).tag
                                  for i in range(len(phase), len(w)-cols*sq.B, cols*sq.B))
                assert recovered == moves
                words.add(w)
        counts.append(len(words))
    assert counts == [1, 3, 10, 35]
    print("squared logarithm", [sq.size(t) for t in range(4)], counts)
    one = sq.prefix(1) + sq.trace(1, ())
    for i in range(len(one)):
        assert not accepts(one[:i]+str(1-int(one[i]))+one[i+1:])
        assert not accepts(one[:i])
    p1, p2 = sq.prefix(1), sq.prefix(2)
    word = p2+sq.trace(2, (sq.STAY,))
    bad = [
        # Two equal-effect tags in the same row, a true change of the whole tag is legal.
        set_tag(word, len(p2)+sq.B, SECOND_STAY),
        set_tag(word, sq.D, SECOND_STAY),  # history before first lap
        set_tag(word, len(p1), sq.STAY),   # growth marked as history
        set_tag(word, len(p2), sq.TIMER), # history marked as growth
        p1[:-sq.B]+p2[len(p1):]+sq.trace(2, (sq.STAY,)),
        p1+sq.phase(1)+p2[len(p1):]+sq.trace(2, (sq.STAY,)),
        p2+sq.trace(2, ()),  # too many levels
        p1+sq.trace(1, (sq.STAY,)),  # overflow
        word+"0", word[:-1],
    ]
    # Selected timer digit, unselected digit, unused timer mark, inserted flag.
    for i in [sq.D+8, len(p1)+sq.B+8, sq.D+2, len(p1)+sq.B+1]:
        bad.append(word[:i]+str(1-int(word[i]))+word[i+1:])
    assert all(not accepts(w) for w in bad)
    print("square mutations", len(bad), "and all prefixes and flips at zero", len(one))


if __name__ == "__main__":
    assert __debug__
    aliases(False)
    aliases(True)
    root_words()
    square_words()
