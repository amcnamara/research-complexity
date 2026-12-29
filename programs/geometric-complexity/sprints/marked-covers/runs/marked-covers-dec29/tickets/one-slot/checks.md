# Verification and comparisons

**Author candidate for the peripheral obligation.** The [theorem](proof.md) fixes a knot plat and one slot for every $k\ge5$ before the positive even $P$ is given. The source uses $O(k^3)$ strands and $O(k^6)$ signed crossings. The comparison adds exactly $P$ crossings, with no multiplication of $P$ and no other edited slot. The count is exact, with no randomness, sampling of marks or approximation. A coloring proving inequality may depend on $P$. The count itself carries no marking. This is a structural lower bound on a universal period even for one preselected test per degree. There is no hyperbolicity assumption or conclusion.

## Reproduction

From the repository root use Python 3.12 or later, Node and the repository's Lean 4.19.0. The scripts import the [earlier braid utilities](../short-witness/blocks.py), [order list](../short-witness/orders.py) and [plat operations](../short-witness/witness.py), which in turn use [the cap formulas](../connected-period/examples.py) and [literal signed tracer](../framed-period/replay.py). The Lean import is [Twist.lean](../framed-period/Twist.lean). All sibling code is pinned by the [earlier revision](https://github.com/amcnamara/research-complexity/tree/4ae31a05ef45223dfc63b176b84db26407ce3095/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets).

```sh
set -eu
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/one-slot
python3 -B "$d/five.py"
python3 -B "$d/shared.py"
python3 -B "$d/periphery.py"
python3 - <<'PY'
import os, subprocess, tempfile, pathlib
root = pathlib.Path('programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/one-slot').resolve()
prev = root.parent / 'framed-period'
lean = pathlib.Path.home() / '.elan/bin/lean'
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([lean, '--root='+str(prev), '-o', tmp+'/Twist.olean', prev/'Twist.lean'],
                   cwd='lean', check=True, stdout=subprocess.DEVNULL)
    subprocess.run([lean, root/'Paths.lean'], cwd='lean', check=True,
                   env=dict(os.environ, LEAN_PATH=tmp))
PY
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Checks and limits

[Five sheets](five.py) fixes the joining meridian and checks all $225$ possible pairs of remaining colors on each factor, then combines all closing choices. The torus cap gives one identity and eight meridional preferred longitudes. The script walks both versions of the joined diagram at every even increment from zero through sixty. All five trace fields agree, including raw products and writhe. For example, the following counts separate closure from filling.

| Increment | Closed right triples | Right longitude one | Right longitude the meridian | Joined classes |
|---|---|---|---|---|
| $0$ | $169$ | $169$ | $0$ | $169$ |
| $2$ | $37$ | $13$ | $24$ | $16$ |
| $30$ | $169$ | $145$ | $24$ | $148$ |
| $60$ | $169$ | $169$ | $0$ | $169$ |

[The common word](shared.py) constructs one signed braid per list and checks both cap pairings against the same literal crossings in each row. The checks include transitivity and inversion of the word. The raw cost precedes cancellation of adjacent inverse crossings.

| Degree | Rows | Ports of the moving summand | Raw word | Reduced word |
|---|---|---|---|---|
| $6$ | All $9$ | $296$ | $2970199$ | $234595$ |
| $7$ | All $15$ | $608$ | $15386967$ | $1094939$ |
| $10$ | Four selected, orders $3,7,8,9$ | $264$ | $3578483$ | $243363$ |

[The peripheral replay](periphery.py) reconstructs the physical tour and records a full path on every strand. It checks the pairs after correcting the slot paths, then checks the preferred longitude and actual writhe on the unnormalized diagram. It runs both $N=j$ and $N=j+r$ on every six-sheet row and three selected seven-sheet rows. The order-seven cases have meridians of order four. The second value tests a change invisible on colors even when individual paths are different.

The full joined test starts with **one** six-sheet source of $332$ strands and $469633$ crossings. It changes crossing $234742$ counted from one. Increments $60,40,24$ miss the required orders $4,3,5$ respectively. Increment $2$ misses all three. For each edit the script checks literal agreement off the insertion, a connected old table on both diagrams, an additional transitive filled table on the new diagram and failure of its cap test on the source. The first edited table is also checked by the parent tracer with local writhe corrections. An early replay assumed alternating signs even on the external top caps after joining. The joins can reverse a top pair. The final code derives every travel direction from both sets of caps. The injection of **all** old classes with their individual stabilizers uses the surjection in the proof, independently of these samples.

[Paths.lean](Paths.lean) proves the two oriented path factorizations `down` and `up` for either sign of a full-twist power, the four-strand update including both normalized paths in `inactive` and `active`, and the final writhe cancellation `preferred` for arbitrary lists of paired paths. Each `#print axioms` reports only `propext`. The formalization assumes the group laws and the specified right-hand conjugation, pairings and oriented tour form. It does not certify the topological interpretation, the expansion of routed braids, the cap table or the polynomial bound. The earlier [commutator check](../short-witness/Lift.lean) concerns labels. The lifted raw path calculation is in [the braid proof](braid.md#available-operations).

## What changes relative to earlier work

* [The earlier linear family](../connected-period/short.md) tests prime support through the shifted parameter of a two-strand torus knot. [The quadratic construction](../short-witness/proof.md) supplies a direct edit for a specified failing period and [its list](../short-witness/uniform.md) precomputes a source with adaptive slot selection. Neither gives this quantifier order with the whole exponent and a single edit site. The row separation in [the common braid](braid.md) allows different products, orders and residues on the same ports. The [paired path identity](paths.md) dispenses with the shortened reversed mirrors. In degree five we reuse the [archived torus cap table](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/unmarked-icosahedral-fillings.md#L27-L39), extending the [six-plat calculation](../framed-period/sharp.md) to all even exponents.
* [Kanev, v1, Main Lemma 2.1, p. 16](https://arxiv.org/pdf/math/0509154v1#page=16) gives conjugation of an inverse pair by the other entries while preserving them. The new use of a pair between the moving letters makes the left product one on every inactive projection and the right product one on the active projection. The earlier commutator construction can therefore supply the other half of the normalized path on just that projection.
* [Kuperberg and Samperton, v1, Lemma 4.6 and Theorem 4.7](https://arxiv.org/pdf/1907.05981v1#page=9), [journal version](https://doi.org/10.2140/agt.2021.21.1479), treat eventual orbit control and product tuples at fixed group and class. [Roberts and Venkatesh, v1, Lemma 4.1](https://arxiv.org/pdf/1401.7379v1#page=9) and [Samperton, v3, Theorem 1.1(2)](https://arxiv.org/pdf/1709.03182v3#page=2) require sufficiently large multiplicities. These statements do not give the simultaneous polynomial bounds here as the group varies. The present proof chooses special tuples and does not estimate arbitrary orbit diameters.
* [Eisermann, v1, Corollary 2.6 and Theorem 3.1](https://arxiv.org/pdf/0707.3895v1#page=6) gives the connected sum and Wirtinger longitude formulas. [Al Fran and Tuffley, v1, Theorem 2.1(2)](https://arxiv.org/pdf/1810.07853v1#page=4) gives the torus peripheral pair up to basing. The archive's [phase argument](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/longitude-phase-gates.md#L9-L35) controls fixed-group shifts and [the abelianized construction](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/abelian-longitude-programming.md#L1-L19) works modulo commutators in the centralizer. Our special coloring has longitude one in the full target. No general realization claim for other longitudes follows.

**Priority remains open.** On 29 December 2026 the program and historical searches used simultaneous Hurwitz actions, inverse pairs, controlled conjugation, one fixed slot, cover counts and preferred longitude. I checked the primary preprint statements above and searched publicly for effective Conway–Parker bounds, braid lengths, periods under twisting and knot coloring polynomials. Local citation and reference queries used both preprint and journal identifiers where available, including [Roberts and Venkatesh](https://doi.org/10.2140/ant.2015.9.511), [Samperton](https://doi.org/10.1090/conm/747/15045), [Eisermann](https://doi.org/10.2140/pjm.2007.231.305) and [Al Fran and Tuffley](https://doi.org/10.1142/S0218216519500354). The local snapshots were arXiv 316 with updates through 29 December, Crossref to arXiv from July 2026 and S2AG CS v2 from 10 November 2026, covering CS-to-CS links from 2020. Reference coverage is sparse in topology. OpenAlex provided incoming links and some Semantic Scholar requests were rate limited. I found Kanev under the preprint identifier and did not exhaust journal-version differences, later corrections or alternate formulations.

A distinct remaining size question is whether a single fixed slot can retain the linear strand and quadratic crossing bounds of the period-dependent construction. This would require a further saving over the separate sets of auxiliary pairs for the rows here.
