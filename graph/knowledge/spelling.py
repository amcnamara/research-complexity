"""Exact token alternatives for conventional English mathematical spellings.

Only the query changes. Preserve all source text, IDs, Lean types and offsets.
FTS5 tokenizes a hyphen as a space. Quote multiword forms as a single phrase.
"""

from itertools import islice, product
import re

# Entries are complete stems with *enumerated* endings. No edit distance or suffix guessing.
FORMS = {}
CANON = {}


def register(*forms):
    key = forms[0]
    for value in forms:
        if value in CANON and CANON[value] != key:
            raise ValueError(value)
        CANON[value] = key
    FORMS[key] = tuple(dict.fromkeys(v.replace("-", " ") for v in forms))


def pair(left, right, endings):
    for ending in endings.split():
        end = "" if ending == "-" else ending
        register(left + end, right + end)


for a, b, ends in (
    ("color", "colour", "- s ed ing ings able ability less"),
    ("recolor", "recolour", "- s ed ing ings"),
    ("multicolor", "multicolour", "- ed"),
    ("bicolor", "bicolour", "- ed"),
    ("uncolor", "uncolour", "ed able ability"),
    ("neighbor", "neighbour", "- s ing hood hoods ly liness"),
    ("behavior", "behaviour", "- s al ally"),
    ("favor", "favour", "- s ed ing able"),
    ("center", "centre", "- s"),
    ("center", "centr", "ed ing"),
    ("fiber", "fibre", "- s wise"),
    ("fibered", "fibred", "-"),
    ("labeled", "labelled", "-"),
    ("labeling", "labelling", "- s"),
    ("unlabeled", "unlabelled", "-"),
    ("relabeled", "relabelled", "-"),
    ("relabeling", "relabelling", "- s"),
    ("canceled", "cancelled", "-"),
    ("canceling", "cancelling", "-"),
    ("modeling", "modelling", "-"),
    ("modeled", "modelled", "-"),
    ("traveling", "travelling", "-"),
    ("analyz", "analys", "e ed ing"),
    ("analyzer", "analyser", "- s"),
    ("analog", "analogue", "- s"),
    ("catalog", "catalogue", "- s"),
    ("orthogonaliz", "orthogonalis", "e ed ing ation"),
):
    pair(a, b, ends)

for base in (
    "random",
    "derandom",
    "optim",
    "maxim",
    "minim",
    "normal",
    "renormal",
    "linear",
    "diagonal",
    "general",
    "special",
    "character",
    "real",
    "formal",
    "factor",
    "parameter",
    "parametr",
    "symmetr",
    "local",
    "global",
    "discret",
    "regular",
    "polar",
    "stabil",
    "recogn",
    "organ",
    "standard",
    "central",
    "quant",
    "amort",
    "parallel",
    "canonical",
    "serial",
    "initial",
    "custom",
    "synchron",
    "util",
    "visual",
    "summar",
    "priorit",
    "categor",
    "decentral",
    "vector",
):
    pair(base + "iz", base + "is", "e es ed ing ation ations")

for ending in (
    "uniform",
    "uniformity",
    "uniformly",
    "constructive",
    "constructively",
    "explicit",
    "zero",
    "negative",
    "negativity",
    "empty",
    "trivial",
    "trivially",
    "linear",
    "linearity",
    "adaptive",
    "adaptively",
    "deterministic",
    "determinism",
    "commutative",
    "monotone",
    "monotonicity",
    "bipartite",
    "classical",
    "constant",
    "singular",
    "vanishing",
    "local",
    "locality",
):
    register("non" + ending, "non-" + ending)
for left, right in (
    ("sub", "exponential"),
    ("super", "polynomial"),
    ("quasi", "polynomial"),
    ("quasi", "linear"),
    ("pre", "processing"),
    ("post", "processing"),
    ("pseudo", "random"),
    ("pseudo", "randomness"),
    ("multi", "linear"),
    ("semi", "definite"),
    ("sub", "linear"),
    ("co", "np"),
):
    register(left + right, left + "-" + right)

TOKEN = re.compile(r"[^\W_]+")
# Keep phrases in an allowlist. In particular, a standalone 'non' is never discarded.
SPLIT = re.compile(
    r"(?<![^\W_])("
    + "|".join(sorted({v.split("-")[0] for v in CANON if "-" in v}))
    + r")(?:\s*[-‐‑‒−]\s*|[ \t]+)([^\W_]+)"
)


def normalize(text):
    lowered = text.casefold()

    def join(m):
        return CANON.get(m[1] + "-" + m[2], m[0])

    return TOKEN.sub(lambda m: CANON.get(m[0], m[0]), SPLIT.sub(join, lowered))


def expression(words, *, conjunction=False, phrase=False, literal=False):
    """Alternative groups use AND between concepts and OR within one spelling group."""

    def quote(t):
        return '"' + t.replace('"', '""') + '"'

    choices = [(w,) if literal else FORMS.get(w, (w,)) for w in words]

    def either(items):
        return items[0] if len(items) == 1 else "(" + " OR ".join(items) + ")"

    if phrase:
        # Phrase bonuses are bounded. All combinations still match via token groups.
        return either([quote(" ".join(p)) for p in islice(product(*choices), 32)])
    sep = " AND " if conjunction else " OR "
    return sep.join(either([quote(w) for w in forms]) for forms in choices)


def archive_expression(text, stop_words):
    words = [w for w in TOKEN.findall(normalize(text)) if w not in stop_words]
    return expression(dict.fromkeys(words)) if words else ""
