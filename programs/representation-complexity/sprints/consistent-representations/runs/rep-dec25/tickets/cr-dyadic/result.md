# A heavy parity cell forces a dyadic hierarchy of list sizes

DEPEND · `cr-dyadic` · `reuse` · 26 December 2026 UTC. Candidate hand proof. This extends [the four-block calculation](../cr-four-marks/result.md) at `01be47024a5912f939d1b63b8f93ce74fcd00561`. I worked on that result and its two-block predecessor. Independent review of the hierarchy and literature priority remain open.

## Decision

**Yes, at every fixed dyadic threshold.** Partition fair signs into $m$ disjoint blocks of $n$ signs. Let $P$ be uniform within each cell of block parities, with any profile that may vary with $n$. Fix $`m\gt s\ge1`$ and whole-word TV tolerance $`\epsilon\gt0`$. For any fixed $`\gamma\gt0`$ the [list bound (3)](hierarchy.md#claim-and-scope) at `9d3de83aae8d2f62f1bb0470bd47c16c378b38b0` gives

```math
 \max_c P(c)\ge 2^{-s}+\epsilon+\gamma
 \quad\Longrightarrow\quad
 K\ge c_{m,s,\gamma}\,n^{(m-s+1)/2},
 \qquad c_{m,s,\gamma}\gt0.
```

One global list is chosen before drawing the word. Each of the $K$ labels selects a normalized exponential of an arbitrary real quadratic on all $`mn`$ visible signs, or a limit of such laws. Fields, strengths, graphs and all cross interactions may change with the label. No auxiliary sites, observations or free shared seed. This prices the list and its fixed addresses. It gives no running time, learning, parameter precision or minimum entropy claim.

**First new case.** With six independent half tilts the all-positive cell has probability $`(3/4)^6=729/4096\gt 1/8+1/100`$. At TV $`1/100`$ [inequality (9)](hierarchy.md#six-half-tilts) gives $`K_{\min}=\Theta(n^2)`$, or $`2\log_2 n+O(1)`$ fixed address bits. This matches the starting prediction. For the upper bound I used the supervisor's [three-block pairing](../../reports/2026-12-26-060558-three.md) at `2074e0753552c4a63dc9e6a80fa44363ed196a09` twice, each at half the tolerance. Every label contains both choices. The converse allows every visible quadratic to mix all six blocks.

## Why repeated differences do not lower the exponent

Write $`p=2^s`$ and $`h=p/2`$. The proof clips the desired atoms and charges the full comparison mass divided by $`p-1`$. It also needs versions ignoring $j$ outside cells and dividing by $`\ell=p-1-j`$. The family of tests bounds the cost in fractional atoms of trimming up to $`p-1`$ cells, leaving none with more than a $`1/p`$ share.

When two parts are multiplied, each trimmed cell matches at most one trimmed cell in the other part to hit the target. The rival prediction was that repeated differences could concentrate the negative contributions on ignored cells, already for seven matches. For a set of $k$ matches the [surviving-pair count (1)](matched.md#counting-with-multiplicities) at `707eaa06435924dec1fa0acb4b74986282e55070` is at least $`2\ell\max(0,k-h)`$ **ordered pairs**. Apply this to every level set of the contributions. The two cross products from each unordered pair pay at least twice its smaller contribution. The resulting [product factor](matched.md#unequal-masses-and-fractional-contributions) is $h$, sharp already on a subgroup of $h$ matching cells.

Pairing words with the same parity vector cancels all interactions crossing their disagreement set. In the resulting recurrence, raising the previous square-root scale to the power $`s-1`$ absorbs exactly the factor $h$. This accounts for the loss of $`(s-1)/2`$ in the exponent compared with the majority test.

## Sharpness and boundary

Uniform mixtures over affine subspaces of dimension $`s-1`$ use $`O(n^{(m-s+1)/2})`$ labels by the supervisor's [overlap construction](../../reports/2026-12-26-060558-overlap.md) at `2198493fab89bbff9470f241f13eb6dc98616256`. One such subspace meets the heavy-cell premise for small fixed error. A claim of a universally larger exponent would fail.

Even the equality $`\max_c P(c)=2^{-s}+\epsilon`$ can have smaller cost. Start uniform on an affine subspace of dimension $s$ and transfer mass $`\epsilon`$ to one cell. More generally, [the exact-error bound (10)](boundary.md) at `2175ae04a7ec2e3400d5d4f5dd4463a6f412f637` gives $`O((n\log(2n))^{(m-s)/2})`$ labels whenever the profile is within the tolerance of the convex hull of uniform laws on affine subspaces of dimension $s$. In applying this test, one extra count tuple can create slack. The supervisor previously used this repair [at five blocks](../../reports/2026-12-26-063558-five.md#when-profile-error-alone-exhausts-the-tolerance) at `e20f87f90376bc59c0a7a210569d02b23d0deff0`. The extension allows multiple deficient cells and arbitrary changing witnesses. It leaves a logarithmic factor in the two-block example at TV $`1/16`$.

## Provenance and verification scope

[Huczynska, Rakhmonov and Yip, v1, Theorem 1.5, (1.2)](https://arxiv.org/pdf/2609.07855v1#page=3) already maximize the mixed additive-triple count used in (1). I recorded the compression argument before locating this paper. Credit the rearrangement to them. Their theorem permits two copies of the matched set and a third set of a different size. [Samotij and Sudakov, Theorem 1.5](https://arxiv.org/pdf/1507.03764#page=4) treats the minimum for a single repeated set. The mixed form is useful here because ignored cells are chosen separately. The application here passes from that count to a bound on unequal weights, then to the quadratic list cost.

The [previous comparison](../cr-four-marks/result.md#provenance-and-next-decision) records the replica and mixture antecedents. In particular [Chayes, Machta and Redner, equation (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) give the doubled energy and [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) treats exact family inclusion. The [independent review of the majority bound](../cr-pairing/review.md) at `25c4fde753344fcd173c3b4d536c6317efa3e761` covers the earlier half test and its two-block application. It confers no verdict on this extension.

I searched program and historical records, scholarly titles, citations and public sources for parity mixtures, repeated differences, binary compression, additive triples and majorization. The local index had metadata for [arXiv:2609.07855](https://arxiv.org/abs/2609.07855v1), no resolved S2AG corpus ID and no Crossref citation matches. The later [ternary spectrum comparison, page 3](https://arxiv.org/pdf/2611.37848#page=3) also cites this binary result. Some semantic vectors were stale. Local snapshots included S2AG CS dated 10 November 2026, Crossref-to-arXiv of July 2026 and arXiv metadata through 25 December. Priority for the representation theorem remains open.

## Replay

* Run `python3 -B -W error dyadic_check.py` in this directory. [The exact replay](dyadic_check.py) at `243dcebd54984e3af50548d5a668c1909c1c71e4` used Python 3.14.0 and the standard library. The set tests verified 6,813,960 combinations of a set and an exclusion budget by excluding its most frequent differences. For $`s=3`$ they include 937,657 sets containing zero of sizes five through seven in dimension five and 658 basis cases for sizes five through eight. The latter cover all ambient dimensions for (1) at this threshold. Translate one point to zero, choose a basis from the remaining points, map it to the standard basis and enumerate the rest inside its span. Extra differences outside the span have zero multiplicity.
* The script checks 15,600 weighted budgets, 117,249 scale cases, 75 combinations of score and threshold on six blocks, 1,395 corresponding cuts and 652,545 cap breakpoints. It computes the finite-penalty three-block laws for lengths one through three and tests 27 boundary repairs. I also replayed [the earlier four-block checks](../cr-four-marks/quarter_check.py), [the supervisor's overlap checks](../../reports/overlap_checks.py) and [five-block checks](../../reports/five_marks.py) at the revisions linked above. These are finite checks.
* [Dyadic.lean](Dyadic.lean) at `57137543dd1bb1123eb8de79228dae5a199d6359` checks the intersection count after the rearrangement comparison, the finite level-set argument by successive subtraction, the two-product estimate and (2) given induced counts for every subset. Run `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/Dyadic.lean` in the Mathlib environment. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed. All four printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The rearrangement itself, passage from parity to the finite relation, trimming and factorization, full induction, TV argument and upper constructions remain hand proofs.

**Next decision.** Independently check (1)–(8), especially repeated differences, the unchanged ignored set within each squared test, and the two cuts retaining the original size. The wider `reuse` obligation is open. One next test would take three blocks and equal mass on the four cells $`000,001,010,100`$. Each has mass one quarter, but no affine plane contains them all since their binary sum is nonzero. Every convex combination of uniform plane laws therefore puts at least a quarter outside this set. Does an unrestricted list of order $`\sqrt n`$ suffice at TV $`1/100`$? Neither (3) nor (10) answers this.
