# Independent checks of labelled two-ball counts

These checks concern the [histogram theorem](https://github.com/amcnamara/research-complexity/blob/0381922cb432341e29612cd2660d0d0dbd85cc6a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/count.md) and its five-step consequence. They distinguish agreement of the set of attainable histograms from agreement of every coefficient.

## Two ways to form a table

Run `python3 -B programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-peel/labelled.py` from the checkout root. [The script](labelled.py) uses only the Python standard library and imports no parent code.

1. Iterate subsets of unordered pairs on the labels, checking the degree cap. At each root take both layers by neighbour unions, induce all edges and retain ambient degrees. Try every binary colouring. Keep a separate counter for every prescribed assignment and another for all the objects.
2. Sort the degrees and iterate perfect matchings on distinguishable ports, including loops and parallel edges. Detect those defects directly for this test. For each simple adjacency list verify that the number of matchings is exactly the product of the vertex degree factorials. Use one set of local port orders per such adjacency list to reconstruct the balls. Supply true endpoint identities only for forming the full list of cyclic return tags. Identify endpoints of two short routes by testing the validity and reduction of one followed by the inverse of the other. Test all possible intervening steps for adjacency. The endpoint labels index the reconstructed vertices after these comparisons, with a distinctness assertion.

Both routes take the minimum encoding over permutations fixing the root and sort the multiset of root letters. For each letter, five rounds of set propagation test return to the root. I compared their sum with the number of positive diagonal entries obtained by five adjacency multiplications from each original vertex.

**Multiplicity in the second route.** Let $`m_i`$ be the numbers of vertices of each degree, $`d_v`$ the individual degrees and $`n_a`$ the colour counts on the sorted slots. I used the following weights per matching and slot colouring.

```math
\frac{n!}{\prod_i m_i!\,\prod_v d_v!},
\qquad
\frac{\prod_a n_a!}{\prod_i m_i!\,\prod_v d_v!}.
```

The second applies to any prescribed assignment with those counts. Indeed for fixed labelled vertices the orders consistent with sorted degrees number $`\prod_i m_i!`$. In the reverse direction the slots receive labels freely, or from the specified colour classes. This checks a different ordering convention from the parent's block orders. All weights were exact fractions. In particular division by a graph automorphism count is unnecessary in this test.

## Outcomes

| Size | Pairings on sorted degree lists | Nonsimple | Labelled two-colour objects | Distinct histograms |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 2 | 1 | 2 | 2 |
| 2 | 24 | 22 | 8 | 6 |
| 3 | 162 | 150 | 64 | 20 |
| 4 | 12,795 | 11,254 | 1,024 | 90 |
| 5 | 171,780 | 150,455 | 24,576 | 384 |

All free and prescribed tables agreed coefficient by coefficient. The extra examples were two disjoint triangles, two overlapping pentagons, a tetrahedron with isolates, a triangle with isolates, a triangle with a two-edge tail and an isolate, a pentagon with a leaf and finally two otherwise identical two-balls whose boundary degrees differ. The pentagon tests an edge between rim vertices. Their successful vertex counts were respectively $`6,6,4,3,4,5,0,0`$ in script order.

At size six, separate direct enumeration on the single-colour alphabet gave 12,068 graphs and the polynomial

```math
4706+140z^3+1470z^4+3672z^5+2080z^6.
```

There is also a short check of the middle term. A closed walk of length five in a simple graph contains an odd cycle of length three or five. A pentagon supplies at least five successes. A triangle supplies its three vertices and every immediate neighbour by taking a detour to the triangle. With exactly three successes the triangle is a component, and the remaining three vertices must be triangle-free. There are $`\binom{6}{3}(2^3-1)=140`$ possibilities. This gives 140 for each prescribed colouring and 8,960 for two freely assigned colours. At size zero the empty object occurs once. At sizes two and four the middle coefficient vanishes.

**Matching recurrence.** For each population of up to eight ports in three classes I compared the recurrence in the pinned count with literal perfect matchings of named ports for all 64 symmetric Boolean compatibility matrices, including diagonal permissions. All 10,560 population and matrix pairs agreed. The test includes odd populations, within-class pairing, no allowed pairs and an empty matching.

## Pinned component checks

```sh
set -eo pipefail
rev=0381922cb432341e29612cd2660d0d0dbd85cc6a
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four
python3 -B - "$rev" "$src" <<'PY'
import subprocess,sys,tempfile
from pathlib import Path
rev,src=sys.argv[1:]
with tempfile.TemporaryDirectory() as d:
    for f in ('peel.py','powers.py','patches.py'):
        Path(d,f).write_bytes(subprocess.check_output(['git','show',rev+':'+src+'/'+f]))
    for f in ('peel.py','powers.py'):
        subprocess.run([sys.executable,'-B',f],cwd=d,check=True)
PY
git show 89212843e0a9841a2b66a3abf2ad777ecc45bd9f:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/Sieve.lean | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin)
```

The parent's `peel.py` exercised 2,624 subsets on rings of sizes one through five and 229 additional selections. The maxima were 48 added tags, 40 tags in a conflict component and two nonempty rounds. The script uses actual edge identities and tests chosen representatives and pivots. The parent's `powers.py` passed eight rational inversions, including excess marks. The separate earlier `RootSieve.recover` declaration passed under Lean 4.19.0 with `propext` and `Quot.sound`. Its list inversion applies coefficient by coefficient on a fixed enumeration of distinct coordinates.

**Limits.** These are checks of components of the proof. Direct defect exclusion in the independent enumeration checks the value required after inversion. It does not test the entire cancellation on arbitrary multigraphs. The finite tests neither generate the general space of bounded block decorations nor execute the entire polynomial counting procedure. Their small-instance running times give no evidence for its asymptotic exponent.
