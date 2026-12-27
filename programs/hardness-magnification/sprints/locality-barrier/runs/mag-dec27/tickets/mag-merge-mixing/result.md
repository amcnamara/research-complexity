# Direct mixing needed for exact decision

**MERGE · Candidate hand proof.** At $`r=\lceil H\rceil`$ the answer is **no**. The optimal gate count is $`\Theta(L\log s/\log\log s)`$. A gate count of $`O(L)`$ is possible exactly when $`r\ge s^{1+\varepsilon}`$ eventually for some fixed $`\varepsilon\gt0`$. The bounds below determine the entire tradeoff in order, including the regimes below the requested test.

Let $`N=2^n`$, $`s=n^2`$, $`\ell=\log_2 s`$, $`H=s\ell`$, $`B=2^m=\Theta(s^2\ell)`$ and $`L=N/B`$. Logs are binary. Decide membership of the whole truth table in the set $Y$ computed on its address bits with at most $s$ paid De Morgan gates. Each binary AND or OR, unary NOT and constant costs one, with free wires, fan-out and output selection.

The outer circuit is a fixed DAG consisting entirely of arbitrary one-bit gates with arity $`O(B)`$. Pins carry raw table positions or earlier answers. Each gate reads raw positions from at most $r$ different prefix blocks. Earlier answers can involve any number of blocks. Charge each gate once, count all pins including repeated uses, and require exact decision on every table. There is no ordinary preprocessing, promise or local output requirement.

## Matched costs

For every $`1\le r\le B`$ put
```math
 F=\frac{\ell}{\log(1+r/s)},\qquad G=\frac{\ell}{\log(2+r/s)} .
```
The following orders hold simultaneously, with constants uniform in $r$ for the stated arity order.

| Resource | Attainable and necessary order |
|---|---|
| Number of physical gates $Q$ | $`\Theta(LF)`$ |
| Total pins among circuits with $`Q=O(LF)`$ | $`\Theta(NG)`$ |
| Maximum number of gates on a path | $`\Theta(n/\log n)`$ |

The pin lower bound already holds for raw pins under the indicated count budget. The construction counts all pins and in particular satisfies $`O(QB)`$. The depth lower bound only uses arity. If $b$ input positions are ignored, one positive gives $`2^b`$ positives. Hence $`b\le\log|Y|=O(H)`$. A circuit of arity $A$ and depth $J$ can depend on at most $`A^J`$ positions, so $`A^J\ge N-O(H)`$.

**Lower bound.** [Sampling and crossing (1)–(6)](lower.md) count raw pins $W$ and incidences $I$ between gates and distinct blocks directly read. The [supervisor's pair argument](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md#if-each-gate-touches-few-raw-blocks) gives $`I\ge(1/2-o(1))LH`$. The additional constraint is
```math
 \frac{W}{N}\log\!\left(\frac{2I}{\kappa LH}\right)
 \ge(1/4-\kappa-o(1))\ell,\qquad
 \frac{1}{\log\ell}\le\kappa\le\frac18.
```
Sample gates meeting two blocks that no gate reads together. A suffix survives if all direct readers of its copies in both blocks were sampled. Too few pins leave many such suffixes. A charged lookup puts the same high-entropy word on the surviving positions of the two blocks. Equal sampled answers on two diagonals then accept their ordered crosses, by induction even with arbitrary reuse. The resulting count violates the size of $Y$.

Using $`W\le O(QB)`$ and $`I\le Qr`$ gives the gate bound. For the pin refinement take $`Q=O(LF)`$ and $`\kappa=1/8`$. Then $`I/(LH)=O((r/s)/\log(1+r/s))=O(1+r/s)`$, so the logarithm on the left is $`O(\log(2+r/s))`$. This gives $`W=\Omega(NG)`$. In particular even allowing a larger number of pins on some gates cannot avoid the aggregate constraint as long as each gate still reads at most $B$ raw blocks.

**Upper bound.** [Routing and charging (7)–(9)](upper.md) keep the [supervisor's representative, exact change list, Hall matching and common completion](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md). With buckets of size at most $r$, route only $`O(rF)`$ parity digits per assigned word. The digits separate live local words and use fixed short parts of every candidate. A validity gate per block handles absent words. A short assignment tag per bucket avoids forwarding the whole change list into each digit. Separately chosen bin counts and bucket sizes save pins even for $`r\ll s`$. The proof works for any nonempty catalogue of at most $`2^{\lceil2H\rceil}`$ tables. There is no efficient implementation assumed for its arbitrary functions.

| Direct block limit | Gate count | Pins at this gate order |
|---|---|---|
| $`1\le r\le s`$ | $`\Theta(LH/r)`$ | $`\Theta(N\ell)`$ |
| $`r=\lceil H\rceil`$ | $`\Theta(L\ell/\log\ell)`$ | $`\Theta(N\ell/\log\ell)`$ |
| $`r\ge s^{1+\varepsilon}`$ for fixed $`\varepsilon\gt0`$ | $`\Theta_\varepsilon(L)`$ | $`\Theta_\varepsilon(N)`$ |

## Why the requested output matters

The circuit only needs a single decision bit. It can abandon the recovery of local words on inputs rejected by the list or validity tests. Even the bucket labels encode **selected** restrictions.

If instead the answers, together with $`o(N)`$ fixed raw observations, must determine the full local projection tuple on every table, the gate count rises to at least $`(1-o(1))LH`$ for every $r$. Indeed all but $`o(L)`$ blocks have at least half their suffixes unobserved. Use [the payload estimate (2)](lower.md#a-shared-word-on-any-large-set-of-suffixes) there with $`\alpha=1/\ell`$. Each word belongs to the local projection since it has a positive diagonal extension. Vary those words independently, leaving every observed raw bit zero. The full tables can be negative, yet the tuple must separate $`2^{(1-o(1))LH}`$ possibilities. The [projection tree](https://github.com/amcnamara/research-complexity/blob/17cd902514466798689f3623a3d6b2ea475cf952/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/decision.md#smaller-oracle-interface) attains the leading count by spending $`H+O(s)`$ bits per block and a lower-order total at joins. Compare the [supervisor's stronger hybrid result](https://github.com/amcnamara/research-complexity/blob/e51036c7313338191ccf580de48195489f2ee0e5/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-082444-hour-05.md#what-reuse-costs-for-a-full-projection) with restrictions on ordinary reuse.

## Comparisons and verification

* I checked both arguments at [the supervisor's decision revision](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md) and reran [the linked finite control](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.py). It checked 57 routes, 4,096 inputs and 2,187 transcript assignments. The full-word endpoint and the incidence bound survive the stated model. The [hour-five lookup](https://github.com/amcnamara/research-complexity/blob/e51036c7313338191ccf580de48195489f2ee0e5/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-082444-hour-05.md#make-most-individual-changes-invisible) supplies the support calculation with an adjusted density. The [ORACLE incidence proof](https://github.com/amcnamara/research-complexity/blob/bc19100059a6b24fb5176e7b0ce732dbb5e0c7b1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-incidence/incidence.md#a-probability-bound-for-any-fixed-difference) supplies the even-bin estimate. Its [independent review](https://github.com/amcnamara/research-complexity/blob/a77fab2752678eaed3272ccf2134feeaa545c504/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-projection/review.md) concerns a different upper construction which permits ordinary binary gates and requires local lists.
* [McKay, Murray and Williams, STOC 2019, Lemma 3.1 and its proof](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=6) give a uniform construction with interval descriptions and merge oracles. [Chen et al., arXiv v1, Definition 62 and Proposition 63](https://arxiv.org/pdf/1911.08297v1#page=51) account for quantity, fan-in and path nesting, including an exact MCSP entry. Neither statement fixes the direct raw block incidence in this decision-only model. [Earlier ORACLE reconciliation](https://github.com/amcnamara/research-complexity/blob/5d54a8a140d5f40e424f7547664c03a3d246dfdb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle/comparison.md#which-published-parameters-apply) separates these conventions. See also the [journal record](https://doi.org/10.1145/3538391).
* [Golovnev, Gur and Shinkar, arXiv v3, p. 3](https://arxiv.org/pdf/2108.05970v3#page=3) discuss sampling vertices to capture whole hyperedges in static data structures. The [CSLib static cell-sampling theorem](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/CellProbe/StaticLocalPRG.lean#L968) assumes a static scheme and surjectivity on small projections. Here the sampled vertices are gates, the hyperedges combine raw neighborhoods, and the restricted communication bound uses positive crosses. No static data structure theorem is assumed.
* I searched program history, local and public lexical and semantic matches, and sampled references and citations under the arXiv and publication identifiers. The local S2AG CS snapshot of 10 November 2026 has partial citation coverage. The arXiv 316 metadata includes updates through 25 December. Crossref links are from July 2026. Some local vectors were stale and the [SOSA](https://doi.org/10.1137/1.9781611977585.ch26) and [ITCS](https://doi.org/10.4230/LIPIcs.ITCS.2020.70) citation identifiers did not resolve locally. I used the cited primary versions and did not collate all editions. **Priority remains open.**

[Cross.lean](Cross.lean) and [Routing.lean](Routing.lean) check the restricted transcript and completion logic with Lean 4.19.0. [sample.py](sample.py) and [routing.py](routing.py) give finite tests, including an adverse joint gate, a finite lookup shortfall and false positives without the live-word check. Both proof files above give commands, exact coverage and axioms. The sampling, catalogue, existence, asymptotic and circuit resource arguments remain hand proofs. This is a candidate for independent review.

**Boundary.** A cheap preprocessor mixing raw blocks before the counted gates would invalidate the neighborhood argument. The next distinct test is to charge a bounded amount of such ordinary mixing while retaining only the decision output. The present bound makes no claim about unrestricted ordinary decision complexity or the magnification premise.
