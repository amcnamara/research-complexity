"""Exhaust a tiny control for path linearization. No circuit compilation."""
from itertools import combinations


def tiny_tree(induced):
    # The complete ternary tree of height two.
    n = 13
    edges = [(i, (i-1)//3) for i in range(1, n)]
    adj = [0]*n
    for i, j in edges:
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    # Induced matching of two crossing edges suffices for this control.
    pairs = [(i, j) for i, j in combinations(range(len(edges)), 2)
             if all(u != v and (not induced or not (adj[u] >> v & 1))
                    for u in edges[i] for v in edges[j])]
    best = [0] * (1 << n)
    for cut in range(1, 1 << n):
        cross = [((cut >> i) ^ (cut >> j)) & 1 for i, j in edges]
        cost = 2 if any(cross[i] and cross[j] for i, j in pairs) else int(any(cross))
        # Minimum over orders of the worst prefix test, truncated at two.
        best[cut] = max(cost, min(best[cut ^ (1 << i)]
                                  for i in range(n) if cut >> i & 1))
    return best[-1]


if __name__ == "__main__":
    result = tiny_tree(False), tiny_tree(True)
    if result != (2, 1):
        raise AssertionError(result)
    print("minimum worst matching and induced matching, capped at two", result)
