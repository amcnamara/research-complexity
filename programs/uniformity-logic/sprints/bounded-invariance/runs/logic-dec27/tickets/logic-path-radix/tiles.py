"""A tile alphabet computed from a finite nondeterministic blank-tape machine."""
from itertools import product


class Tiles:
    def __init__(self, blank, initial, accept, letters, rules):
        # Each rule is (state, read, write, move, next). Replace accepting
        # instructions by stationary loops, including at time zero.
        self.blank, self.initial, self.accept = blank, initial, accept
        self.letters = tuple(letters)
        self.rules = [tuple(r) for r in rules if r[0] != accept]
        self.rules += [(accept, a, a, 0, accept) for a in self.letters]
        assert blank in self.letters
        assert all(a in self.letters and w in self.letters and d in (-1, 0, 1)
                   for _, a, w, d, _ in self.rules)
        # A symbol is a letter plus its complete outgoing rule, or no head.
        # A missing neighbor (None) is different from a headless symbol.
        symbols = [(a, None) for a in self.letters] + [(r[1], r) for r in self.rules]
        side = [None]+symbols
        self.tiles = tuple(t for t in product(side, symbols, side)
                           if sum(v is not None and v[1] is not None for v in t) <= 1
                           and self.inside(t))
        self.ids = {t: i for i, t in enumerate(self.tiles)}
        self.h = [tuple(j for j, u in enumerate(self.tiles) if t[1:] == u[:2])
                  for t in self.tiles]
        self.v = [tuple(j for j, u in enumerate(self.tiles)
                        if self.update(t) == self.drop(u[1])) for t in self.tiles]

    @staticmethod
    def inside(t):
        rule = t[1][1]
        return rule is None or t[1+rule[3]] is not None

    @staticmethod
    def drop(symbol):
        a, rule = symbol
        return a, None if rule is None else (rule[0],)

    @staticmethod
    def update(t):
        a, rule = t[1]
        letter = a if rule is None else rule[2]
        for j, v in enumerate(t):
            if v is not None and v[1] is not None and j+v[1][3] == 1:
                return letter, (v[1][4],)
        return letter, None

    def initial_ok(self, t):
        # At top, the boundary test makes t[0] is None exactly at column zero.
        return self.drop(t[1]) == (self.blank, (self.initial,) if t[0] is None else None)

    def final_ok(self, t):
        return t[1][1] is None or t[1][1][0] == self.accept


def stationary():
    return Tiles(0, "A", "A", [0], [])


def moving():
    # Two choices at the starting head. Rejecting and accepting loops differ.
    return Tiles(0, "start", "A", [0, 1],
                 [("start", 0, 1, 1, "return"), ("return", 0, 0, -1, "A"),
                  ("start", 0, 0, 0, "R"), ("R", 0, 0, 0, "R")])
