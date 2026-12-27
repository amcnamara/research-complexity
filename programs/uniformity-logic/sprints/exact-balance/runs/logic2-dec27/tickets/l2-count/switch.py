"""Replay the published REALIZE switch with length four and numbered ports."""
from hashlib import sha256
from pathlib import Path
from random import Random
from runpy import run_path

from profiles import via_words
from walks import edge, record

other = Path(__file__).resolve().parent.parent / "l2-realize" / "glue.py"
assert sha256(other.read_bytes()).hexdigest() == (
    "940696a579165912bf90809f87106fd2652c6f59cc32f9ec03a90674b7878f88"
), "Use l2-realize/glue.py at fda63f108146d58972ecd70d0e871322379d5183"
methods = run_path(str(other))
match = methods["match"]
distances = methods["distances"]


def loop():
    # Every left port 1 asks for a right port 2. Force a last self-pair.
    n = 300
    adj = [set() for _ in range(n)]
    pairs, switches = match(adj, list(range(n)), [*range(1, n-1), 0, n-1], 4)
    assert switches == 1
    outgoing = dict(pairs)
    incoming = {y: x for x, y in pairs}
    g = [[outgoing[i], incoming[i]] for i in range(n)]
    assert all(set(row) == adj[i] for i, row in enumerate(g))
    words, flags, _ = record(g, 4, set())
    assert len({via_words(w, f) for w, f in zip(words, flags)}) == 1
    assert all(len(distances(adj, i, 2)) == 5 for i in range(n))
    assert flags == record(g, 4, {edge(x, y) for x, y in pairs})[1]
    return switches


def squares(rng):
    # Every third port asks for another third port with the same record.
    n = 600
    g = [[4*(i//4)+(i+1) % 4, 4*(i//4)+(i-1) % 4] for i in range(n)]
    adj = list(map(set, g))
    support = {edge(i, nb[0]) for i, nb in enumerate(g)}
    vertices = list(range(n))
    rng.shuffle(vertices)
    pairs, switches = match(adj, vertices[:n//2], vertices[n//2:], 4)
    for x, y in pairs:
        assert y not in distances(adj, x, 3, (x, y))
        g[x].append(y)
        g[y].append(x)
    words, flags, _ = record(g, 4, support)
    assert all(w == words[0] for w in words) and all(f == flags[0] for f in flags)
    assert flags == record(g, 4, support | {edge(x, y) for x, y in pairs})[1]
    profiles = {via_words(w, f) for w, f in zip(words, flags)}
    assert len(profiles) == 1
    return switches, profiles.pop()


if __name__ == "__main__":
    print("directed port class, final self-pair, switches", loop())
    trials = [squares(Random(i)) for i in range(4)]
    assert len({p for _, p in trials}) == 1
    print("four symmetric port trials on 150 squares, switches", [s for s, _ in trials])
