# What input identification costs

**Decision for the signed circuit obligation.** Disjoint expressions can overcount physical maxima exponentially, even for the scalar support of a polygon and after allowing the formula a complete redesign. A lower bound can instead price the **distinct gates tied at one score**. The estimates below are author deductions. No independent verdict or priority claim is attached.

| Test | Finding |
|---|---|
| Identify raw inputs | The exact cost of $mk$ signed comparisons on disjoint pairs drops to $m$ on the diagonal, with all $m$ jumps still visible. |
| [Share computed maxima](saturation.md) | For the $`2^p`$ consecutive parabola vertices, $p$ physical maxima are necessary and sufficient. Every optimal circuit has at least $`2^p-1`$ occurrences on unfolding. Every signed formula has at least $`(2^p-1)^{1/4}`$ maxima, even with unit error on the specified finite prices. |
| [Limit the number of reused outputs](formula.md) | With polynomially many maxima in $p$, the polygon needs and admits order $`p/\log(2p)`$ distinct reused maximum outputs. With linear size it needs order $p$. |
| [Count at one price](ties.md) | If $L$ correlation vertices win and $`\ell=\log_2 L`$ grows, at least $`\Omega(\ell^2\log\ell/(\log\log\ell)^2)`$ distinct maxima tie. The stronger $`\Omega(\ell^2\log\ell)`$ holds under the stated downset condition. |

The last test concerns exact support on all real scores or the exact graph obtained in the scaling limit. It neither sums charges across scores nor improves the earlier whole-cube asymptotic. The polygon is a control in two real coordinates. Its many scalar pieces genuinely survive. It is not a Boolean hull, and no polygon lower bound is being transferred to correlation by analogy.

## From disjoint pairs to a common comparison

Take $`m\ge1`$ and odd $`k=2r+1`$. On real inputs put

```math
D(a,b)=2\max(a,b)-a-b=|a-b|,\qquad
F=\sum_{i=1}^{m}\sum_{j=1}^{k}(-1)^{j-1}D(a_{ij},b_{ij}).
```

Each pair costs one maximum. The cost $mk$ is optimal under arbitrary affine and maximum redesign. On the independent open sign regions the gradient differences span all $mk$ independent pair directions. Each can be varied alone and has a nonzero jump. The [gradient span argument](ties.md#which-gates-actually-remain) allows only one new dimension per physical maximum.

Identify all $k$ pairs in row $i$ with the same pair $`(a_i,b_i)`$. The result is $`\sum_i |a_i-b_i|`$ because the net coefficient is one. Use a single earlier maximum per row and feed its value into every signed occurrence. For $`a_i\gt b_i`$ all copies choose the first slot, for $`a_i\lt b_i`$ all choose the second, and at equality they all tie. Thus $`3^{mk}`$ possible ternary records on independent inputs restrict to exactly $`3^m`$. Each of the $m$ physical comparisons still contributes a nonzero scalar jump. At a tie the projected expression has one interval of slopes in that row. Its support polytope is a product of segments, with both endpoints and all their convex combinations maximizing in each tied row. The same gradient test gives the exact minimum $m$. These claims also hold for any fixed finite absolute error on all real prices by scaling away constants. There is no robustness assertion about tie locations of approximate graphs.

**Boolean comparison, a separate readout.** On bits $D$ is exclusive OR. Take AND of the $mk$ exclusive OR values. Its accepted words form an antichain of $`2^{mk}`$ vertices. The red-corner invariant $`\beta`$ of [Björner, Goresky and MacPherson, equation (3.1)](https://www.math.ias.edu/~goresky/pdf/BooleanPAMQ.pdf#page=7) equals this count. Indeed the order complex consists of isolated points. The union of facets through a cube vertex contains every cube vertex except its opposite, so each accepted point contributes once in relative degree zero. On the diagonal the function on the $2m$ retained bits is the AND of only $m$ exclusive ORs, with $`\beta=2^m`$. This is consistent with [Theorem 1.1(3) and Section 2.1](https://www.math.ias.edu/~goresky/pdf/BooleanPAMQ.pdf#page=2). The product uses disjoint input blocks and their AND/OR gates have fan-out one. Reusing a computed Boolean value loses that premise. This calculation does not identify a Betti number with a scalar maximum count.

## Attribution and search coverage

* The [2024 Boolean article](https://doi.org/10.4310/PAMQ.2024.V20.N3.A1) and [arXiv v2](https://arxiv.org/abs/2205.14424v2) give the disjoint model. The diagonal example is elementary. The earlier [grid comparison](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/result.md) at `b37d31479d0fbc27503e867c00a34bcfa20c00ab` explicitly prices independent copies and tests a matching product. Identifying their coordinates is a different experiment.
* [Grigoriev and Podolskii](formula.md#scope-and-comparison) already separate unsigned tropical formulas and circuits by roots. The polynomial signed-formula bound here uses a clipped affine dependence on one removed subtree. [Montúfar, Ren and Zhang, v2, Theorems 3.6 and 3.12](https://arxiv.org/pdf/2104.08135v2#page=11) bound regions by maxout architecture. [Journal edition](https://doi.org/10.1137/21M1413699). Counting all possible pieces alone gives no number of paths in a circuit achieving equality. The [prior polygon](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891` supplies the reflection idea. Here the polygon itself is the target, with a changed endpoint, a finite equality test and a separate cost for reusing its intermediate values.
* The [finite-grid Hilbert minimum](https://arxiv.org/pdf/2405.10277v1#page=22), [RANDOM 2024](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2024.41), implies the exact dimension-only threshold. [Moran and Rashtchian](https://arxiv.org/abs/1511.08245) connect shattering and Hilbert functions. [The single-price proof](ties.md#extra-cost-from-short-projections) credits the earlier ordered prefixes and supplies the short-clique and extension counts. These proofs need no conjectural compilation result, chosen lift or external proof premise.
* The local program, cumulative, semantic paper and academic searches used input identification, disjoint formulas, tropical roots, piecewise linear formulas, maxout regions, Hilbert functions and Boolean shattering. The cache used arXiv 316 with changes through 29 December 2026, S2AG CS v2 of 10 November 2026 (CS endpoints, citing years from 2020), and July 2026 Crossref links. The search included public primary texts and later editions. In the filtered S2AG graph the tropical preprint resolved to a conference record with no incoming or outgoing links. The journal DOI had five incoming and no outgoing links. The Boolean identifiers did not resolve there. The maxout and Hilbert preprints returned 48 and five incoming and 40 and 41 outgoing links respectively. Their publication DOIs did not resolve there. These are coverage checks, not totals for the literature.
* The shared queue indexed the 35-page tropical v3 text. On 30 December 2026 OpenAlex supplied eight incoming records for that journal DOI and zero for the Boolean DOI. Both outgoing refreshes were incomplete. At drafting the Hilbert v1 text and journal lookup were still queued, as were the maxout and shattering texts. The later [sparse-mask lead](https://arxiv.org/abs/2612.41170) was queued for its architecture comparison. Its abstract concerns fixed masks and depth. No claim relies on that lead. Priority remains open.

## Verification and next decision

The pinned Lean 4.19.0 checks use `--trust=0`. The five [clipping and budget](Clipping.lean) lemmas, [chord](Paths.lean) and [clique count](Capacity.lean) report `propext`, `Classical.choice` and `Quot.sound`. The three path lemmas in `Paths.lean` report only `propext` and `Quot.sound`. In particular the no-omission property is an input to the formal path bound. Its derivation from record parity, the formula cut and geometric applications are hand proofs.

[Exact circuit tests](checks.py) covered 480 diagonal cases, 32 layouts counted with parameters for $`1\le p\le8`$, 6,120 chords and 4,400 prices including 2,104 ties, plus 7,532 block calculations. [Basis tests](basis.py) covered all 273 nonempty word families through three bits, 26 layers and every rank threshold for four through seven bits, the seven-bit parity test and all 167 nonempty four-bit downsets with 890 nonempty extension sets. These are author checks.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/identified-inputs
python3 -B "$d/checks.py"
python3 -B "$d/basis.py"
for f in Clipping Paths Capacity
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Retire any lossless transfer of a disjoint formula price to signed graphs. Test whether every tied family of $L$ correlation words has a coordinate projection, with fixed bit flips, containing a downset of size $`L^c`$ for an absolute $`c\gt0`$. A positive answer would remove the iterated logarithm loss in the one-price theorem. The seven-bit test rules out reading those witnesses directly from a greedy basis. A separate argument would still have to bound repeated charges to the same gates across different prices.
