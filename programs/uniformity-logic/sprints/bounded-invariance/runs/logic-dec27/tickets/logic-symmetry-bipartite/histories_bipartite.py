"""Apply the published square tests to the new uncolored bipartite graphs."""
from hashlib import sha256
from pathlib import Path
import sys

from blocks import make, cost
from decoder import all_starts

# Girth ticket 66019b44c9dbc976bdd75996d87e24873d4d6c94. Its case generator
# also checks the four imported degree-ticket files against their digests.
sys.dont_write_bytecode = True
source = Path(__file__).resolve().parents[1] / "logic-symmetry-girth"
for name, digest in [
    ("histories_girth", "de42aa3956c56347329ea37b4a76c2b877145ef03a0b534caafa547a9d907fb7"),
    ("arms", "9bcd18bf68ec3f0750c9a0a40106bd3f7d7fd0b4ecd59cf41a27e272964df5e4"),
    ("caps", "a8c98b2fe2c9ccc826c70b9bb8ce4e829d36d3746301bdd6dd2be4e0d80f9cb4"),
]:
    assert sha256((source / (name+".py")).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(source))
from histories_girth import cases, tape_fixture, rule


def run(n):
    data = list(cases(n))
    good, h, v, _ = data[0]
    m = len(good)
    # Add a disjoint repeat to the published shifted join.
    data.append((good*2, h+[i+m for i in h], v+[i+m for i in v], True))
    alphabet = list(dict.fromkeys(a for values, *_ in data for a in values))
    q = len(alphabet)
    predicate = rule(tape_fixture(n-1)[1])

    def check(*indices):
        predicate(*(alphabet[i] for i in indices))

    total = 0
    for j, (values, right, up, answer) in enumerate(data):
        g, cells = make(q, [alphabet.index(x) for x in values], right, up, seed=195+j)
        hits = all_starts(g, q, check)
        possible = {u: c.x for c in cells for u in c.eligible}
        assert hits.items() <= possible.items()
        assert len(g) == cost(q)*len(cells)
        assert (hits == possible) == (2*len(hits) == len(g)) == answer
        total += len(g)
        print("case", j, "vertices", len(g), "true", len(hits))
    print("side", n, "alphabet", q, "graphs", len(data), "starts", total)


if __name__ == "__main__":
    run(1)
    run(2)
