"""Check the signed distance potential on all edges of tiny_graph's subset cube."""
from collections import deque
from cuts import tiny_graph


def check(space, w):
    masks, cuts, _ = tiny_graph()
    full = len(cuts)-1
    near = [min((x ^ u).bit_count() for u in space) <= w for x in cuts]
    # Retained-retained pairs have unit price zero. All other pairs cost one.
    distance = [len(masks)+1]*len(cuts)
    distance[0] = 0
    queue = deque([0])
    while queue:
        t = queue.popleft()
        for i in range(len(masks)):
            s = t ^ (1 << i)
            price = int(not (near[t] and near[s]))
            if distance[t] + price < distance[s]:
                distance[s] = distance[t] + price
                if price:
                    queue.append(s)
                else:
                    queue.appendleft(s)
    signed = {}
    for t, u in enumerate(cuts):
        value = (1-2*(t & 1)) * (distance[full ^ t]-distance[t])
        assert signed.setdefault(u, value) == value
    assert signed[0] == distance[full]
    paid = 0
    for t, u in enumerate(cuts):
        for i, h in enumerate(masks):
            s = t ^ (1 << i)
            price = int(not (near[t] and near[s]))
            assert abs(distance[t]-distance[s]) <= price
            error = signed[u ^ h] - (1-2*(i == 0))*signed[u]
            assert abs(error) <= 2*price
            paid += bool(error)
    return signed[0], paid


if __name__ == "__main__":
    local, _, outside = tiny_graph()
    for space in ((0,), (0, outside, local[4], outside ^ local[4])):
        tests = [check(space, w) for w in range(0, 10, 2)]
        assert tests[-1] == (0, 0)
        assert all(a[0] >= b[0] for a, b in zip(tests, tests[1:]))
        print("space size", len(space), "distance and directed nonzero errors", tests)
