"""Exercise the published match function on new controls. Run from the checkout root."""
from hashlib import sha256
from itertools import permutations
from subprocess import check_output


REVISION = "fda63f108146d58972ecd70d0e871322379d5183"
PATH = ("programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/"
        "tickets/l2-realize/glue.py")
DIGEST = "940696a579165912bf90809f87106fd2652c6f59cc32f9ec03a90674b7878f88"


def pinned_match():
    source = check_output(["git", "show", f"{REVISION}:{PATH}"])
    if sha256(source).hexdigest() != DIGEST:
        raise ValueError("unexpected revision of glue.py")
    mod = {"__name__": "pinned_glue"}
    exec(compile(source, "pinned_glue.py", "exec"), mod)
    return mod["match"]


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for x, y in edges:
        assert x != y and y not in adj[x]
        adj[x].add(y)
        adj[y].add(x)
    return adj


def rooted(adj, x):
    """Induced radius-two ball by explicit neighbor sets."""
    assert x not in adj[x] and len(adj[x]) <= 3
    assert all(x in adj[y] for y in adj[x])
    vertices = {x} | adj[x] | {v for y in adj[x] for v in adj[y]}
    return {v: adj[v] & vertices for v in vertices}


def agrees(adj, x, target):
    view = rooted(adj, x)
    if len(view) != len(target):
        return False
    for perm in permutations(view.keys() - {x}):
        a = (x,) + perm
        if all({a[j] for j in nb} == view[a[i]] for i, nb in enumerate(target)):
            return True
    return False


def repeated_hosts(match):
    # The shifts have distinct ordered nonzero differences modulo 188.
    # The resulting bipartite graph has no four-cycle. The two remaining
    # vertices receive a first edge to one another and two more ports each.
    size = 188
    pairs = [(i, size + (i + delta) % size) for delta in (0, 1, 3) for i in range(size)]
    x, y = 2 * size, 2 * size + 1
    pairs.extend([(x, y), (x, x), (y, y)])
    left, right = map(list, zip(*pairs))
    adj = adjacency(y + 1, [])
    made, switches = match(adj, left, right, 5)
    assert len(made) == 567 and switches == 2
    for v, neighbors in enumerate(adj):
        view = rooted(adj, v)
        assert len(neighbors) == 3 and len(view) == 10
        assert sum(map(len, view.values())) == 18
    print(len(adj), "radius-two cubic tree balls,", switches, "switches")


def successive_classes(match):
    # Each five-vertex block has one triangle (p,q,r) and two isolates (x,y).
    # First class joins x to p and y to q. These edges create the path
    # x-p-q-y that makes the last direct join of the second class illegal.
    m = 565
    p, q, r, x, y = [list(range(j, 5 * m, 5)) for j in range(5)]
    adj = adjacency(5 * m, [*zip(p, q), *zip(q, r), *zip(r, p)])
    made, swaps = match(adj, x + y, p + q, 5)
    assert swaps == 0 and made == list(zip(x + y, p + q))
    assert len(adj[x[-1]]) == len(adj[y[-1]]) == 1 and q[-1] in adj[p[-1]]
    made, swaps = match(adj, x, y[1:-1] + y[:1] + y[-1:], 5)
    assert len(made) == m and swaps == 1
    assert y[-1] not in adj[x[-1]]
    # The following rooted graphs are written by hand, rooted at zero.
    pattern = adjacency(6, [(0, 1), (0, 2), (1, 3), (1, 4), (3, 4), (2, 5)])
    assert all(agrees(adj, v, pattern) for v in x + y)
    pattern = adjacency(6, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 4), (3, 5)])
    assert all(agrees(adj, v, pattern) for v in p + q)
    pattern = adjacency(5, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4)])
    assert all(agrees(adj, v, pattern) for v in r)
    print(len(adj), "induced balls in two successive classes,", swaps, "switch")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run the checks.")
    match = pinned_match()
    repeated_hosts(match)
    successive_classes(match)
