"""Lift the pinned three-name directed compiler to two undirected paths.

The common edge patterns define the roles. The source equality and full
relation are both relativized. No parameter for the traversal direction
or the time bound occurs in the generated sentence.
"""

from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-symmetry-next"))
from direct import ALL, E, EMPTY, I, S, NextSentence, compile_machine, dom, ran, union
from grid import Sentence, Term


def undirected(order):
    """Interpret a supplied list as adjacency, with no closing edge."""
    return {(a, b) for a, b in zip(order, order[1:])} | {
        (b, a) for a, b in zip(order, order[1:])}


def roles(k):
    common = E & S
    incident = dom(common)
    alone = I - incident
    if k == 4:
        # Representative 2. Position 3 has no triangle of this type.
        root = alone & dom((E @ common) & S)
        maps = (root @ S @ incident, root @ E @ incident, root, root @ E @ alone)
        return root, maps, (2, 0, 1, 3)
    if k == 3:
        # Representative 0. Only for source paths with no two consecutive
        # shared forward steps. Reject if the outgoing role is ambiguous.
        q = alone @ (E & (S @ common))
        fork = dom(q & (q @ (ALL - I)))
        contested = dom(common @ ran(q))
        one = q - (fork @ q @ contested)
        return alone, (alone, one, one @ common), (0, 2, 1)
    raise ValueError("block size must be 3 or 4")


class Lift(NextSentence):
    def __init__(self, k, source=None):
        super().__init__()
        self.k = k
        self.root, self.maps, self.word = roles(k)
        root, maps = self.root, self.maps
        self.require("nonempty", root)
        seen = EMPTY
        for p in maps:
            self.same("total", dom(p), root)
            self.subset("function", ~p @ p, I)
            self.subset("injection", p @ ~p, I)
            self.subset("disjoint", seen & ran(p), EMPTY)
            seen = seen | ran(p)
        self.subset("cover", I, seen)

        def reconstruct(name, rel, order):
            links = maps[order[-1]] @ rel @ ~maps[order[0]]
            cross = ~maps[order[-1]] @ links @ maps[order[0]]
            internal = union(~maps[i] @ maps[j] for i, j in zip(order, order[1:]))
            whole = internal | cross
            self.same(name, rel, whole | ~whole)
            return links

        self.graph = reconstruct("graph edges", E, range(k))
        self.traversal = reconstruct("auxiliary edges", S, self.word)
        self.guard_count = len(self.rules)
        if source is None:
            return
        substitution = {I: root, ALL: root @ ALL @ root,
                        E: self.graph, S: self.traversal}

        @cache
        def translate(term):
            if not term.args:
                return substitution[term]
            return Term(term.op, tuple(translate(p) for p in term.args))

        self.rules.extend(("source " + why, sign, translate(term))
                          for why, sign, term in source.rules)
        translate.cache_clear()

    def violations(self, count, edges, traversal):
        """Only evaluate supplied structures. Edges are ordered pairs."""
        if sorted(traversal) != list(range(count)):
            raise ValueError("invalid auxiliary traversal")
        return Sentence.violations(self, count, edges, undirected(traversal))

    def characters(self):
        """Exact unshared size under the pinned text printer. No large string."""
        @cache
        def size(term):
            if term.op in ("edge", "lt"):
                return len("E(x,y)")
            if term.op in ("diag", "all"):
                return len("(x = y)")
            if term.op == "rev":
                return size(term.args[0])
            join = {"comp": "(exists z ( and ))", "union": "( or )",
                    "inter": "( and )", "diff": "( and not )"}
            return len(join[term.op]) + sum(map(size, term.args))
        return (2 + (len(self.rules)-1)*len(" and\n")
                + sum(len("(exists x (exists y ))") + size(term)
                      + (0 if sign else len("not ")) for _, sign, term in self.rules))


def compile_undirected(machine, k=3):
    source = compile_machine(machine)
    return Lift(k, source), k*source.width
