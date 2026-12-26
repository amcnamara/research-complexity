"""Check the six-site tables and the histogram using literal sets."""
from collections import Counter
from itertools import combinations, product


pairs = ["01", "02", "03", "12", "13", "23"]
links = [["05", "45"], ["14", "35"], ["13", "01"],
         ["24", "03"], ["15", "34"], ["02", "04"]]
triples = ["012", "013", "023", "123"]


def induced(sites, rows):
    return {label for label, row in zip(pairs, rows)
            if any(set(link) <= set(sites) for link in row)}


def interior(old):
    return {pair for pair in pairs if set(pair) <= set(old)}


def count_tests(selected):
    rows = [[link] for link in selected]
    tests = 0
    for triple in triples:
        inside = interior(triple)
        forced = set("".join(link for label, link in zip(pairs, selected)
                             if label in inside))
        tests += induced(forced, rows) == inside
    return tests


if __name__ == "__main__":
    assert len({link for row in links for link in row}) == 12
    for old, sites in zip(triples, ["035", "015", "014", "034"]):
        assert induced(sites, links) == interior(old)
    for k in range(7):
        for sites in combinations("012345", k):
            seen = induced(sites, links)
            for old, pos in [("012", 1), ("023", 0)]:
                if seen == interior(old):
                    assert set(links[1][pos]) <= set(sites)
                    assert not set(links[1][1-pos]) <= set(sites)
    counts = Counter(count_tests(row) for row in product(*links))
    assert counts == {0: 10, 1: 31, 2: 22, 3: 1}
    print("triple tests passed by each fixed choice", dict(sorted(counts.items())))
