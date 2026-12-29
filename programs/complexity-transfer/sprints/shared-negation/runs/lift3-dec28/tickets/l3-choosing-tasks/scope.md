# Can the installation be chosen after the decision?

**SPREAD candidate for [reuse](../../../../../../OBLIGATIONS.md).** For the direct construction the answer is **no**. One full endpoint circuit defeats all sufficiently large direct placements, even after freezing any other pieces. For arbitrary positive wire maps that circuit **admits** a good placement. I get necessary conditions for any circuit that would defeat them all and several transfers to one good placement. The unrestricted quantifier swap remains open.

## Fixed test

Keep the [shared-negation comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`, with $P=16v$, $\ell=\log_2 P$ and $L=\log_2\ell$. The ordered split Lift2 graph, all labels, requests, trees, matching, ports and first-core singleton charge are fixed. One deterministic nonuniform decision accepts the full upward closure of coherent rows and rejects the full downward closure of common two-entry tables, with zero error. Count each binary AND or OR and unary NOT once, including input complements and shared producers. Wires, inputs, constants, depth and fan-out are free. Allow all raw bypasses.

Fix a decision of size at most $P^8$ with $k\le\ell-L+O(1)$ actual NOTs and a legal topological order on them. Then choose **one** [wire product](../l3-product/product.md#result-for-a-single-product), with successes and one-failure trials on the [original residual](middle.md#experiment). For the lower direction use induced packing, full Index lifting at $2^{32784}$ and connected rational Tseitin degree, with a large fixed piece constant. The fresh tasks are disjoint in logical inputs, have successful top and individually need more than $P^8$ positive gates. The same map of constants and uncomplemented wires is used for all trials.

Starting from top, move a fresh task to a successful minimum of the actual NOT-input word, most significant bit first, and fix it there. Read the path backwards for increasing raw inputs. A pair $i\lt j$ is witnessed when two points have a drop at $j$ and their only gain before $j$ is at $i$. All earlier losses are allowed. A witness forces a positive path from that NOT output to the later input. We seek a large set of gate positions, common to every permutation, with witnesses for **all pairs of that set** in each permutation. Gains are always tested in the full gate order. Witnesses may vary with the permutation. No change of physical circuit or recounting a producer is allowed.

## What transfers

| Observation on actual labels | Retained tasks and common exceptions |
|---|---|
| [A scalar](middle.md) approximately orders labels within $B$ and has capacities stable within a factor $A$ | Keep a third and omit $2\log_2 A+2\log_2(1+B)+O(1)$ gates. All ties. Arbitrarily large jumps allowed. |
| [Overlapping local counts](equalize.md) with $r$ possible changes and $P\Delta$ interacting pairs | Keep $\Omega(P/(\ell r\Delta^3))$. Fixed parameters and bounded label diameter at equal counts suffice for bounded exceptions. All ties. |
| [Global rank, nullity and weights](rank.md) with $s$ fixed rank sublists and $r$ count classes | Keep $\Omega(P/(\ell r4^s))$. With exact dependence all orders have the same words at equal times. All ties. |
| [Degree](fibre.md) at most $d$ of the integer label on a constant fraction of independent hard donor cubes | Keep $2^{-O(d)}$ of the tasks and omit $O(d+1)$ gates. Fix one minimizing policy in advance. |
| [Block sensitivity](disjoint.md) at most $b$ of a single task's marginal at a fixed corner on fraction $\rho$ of sampled tasks and donors | Keep order $\rho/(b+1)$ of the tasks and omit at most $2\log_2((b+1)/\rho)+O(1)$ gates. The same policy works throughout. |

The growing parameter ranges and exact hypotheses are in the linked notes. In particular, if a sequence of endpoint decisions defeats **every** large installation, then for any independent hard laws and predetermined corner, almost every task must admit arbitrarily many disjoint changes of other tasks that affect its marginal. This uses the law on donors only to select the installation. There is no randomization at run time. The criterion also gives a transfer from a bound on approximate degree for the individual change tests.

## What fails

* [The permutation construction](steer.md) uses sums of three residue bits. [The full circuit](diffuse.md) detects components of the direct permission layout. For any fixed $0\lt\epsilon\le1/6$ it has a missing common matching of size $\Omega_\epsilon(\ell)$ on **every** direct placement with at least $P^{2/3+\epsilon}$ fresh tasks. The order destroying a pair works for all minimizing ties, even allowing their points to be pooled. It uses a single forced gate ordering. Neither constant can replace any of the six inserted NOT outputs on the residual in that implementation.
* [Different periods](bundles.md) give a second single decision with $\Omega(\sqrt\ell)$ missing common pairs with disjoint endpoints after even bounded regroupings of $\Omega(P/\ell)$ tasks. It permits $\lfloor\ell^{1/4}\rfloor$ pieces per bundle and up to $P^{1-\delta}$ exceptional bundles of unrestricted size for each fixed $\delta\gt0$. The first example alone can fail on bundles of eight.
* [Edge translations and repeated permissions](relabel.md) defeat these implementations in the wider product model. Changing the detectors to address differences repairs translations. Two real alternative tuple choices controlled by one permission defeat even that repair. The first unsupported inference in a universal negative answer is that logical hardness forces the detected marker changes.
* [A carry on the reviewed circuit](carry.md) gives degree $(1-o(1))m$ of the integer label and block sensitivity $\Omega(P/\ell^2)$ at every corner for every marginal on one installation. Nevertheless all orders have the same list, including every tie. High sensitivity alone cannot establish failure.

## Price and consequences

The three lower inputs and the positive guard give $\Omega(P/\ell)$ disjoint nonempty hard intervals in one run on the original product. They give $k\ge\ell-L-O(1)$ even on the residual. The two examples have $2^k=\Theta(P/\ell)$. Thus **no** unbounded lower gain is obtained by counting missing comparisons on different orders as simultaneously absent dependencies. On one order a dense word set still forces all but boundedly many positions into a witnessed complete set by [the earlier argument](../l3-common-contacts/orders.md). This remains consistent with the [joint arc comparison](../../reports/2026-12-29-083129-hour-nine.md#the-list-comparison) at `d7d4cd78431d38857c698125bb50dd51cf5ae77b`.

A restricted gain follows if the union of missing pairs on $h$ orders contains a matching of size $r$. Some one order then lacks at least $r/h$ disjoint pairs. The earlier safe-erasure inequality gives an extra $\log_2(1+r/h)-O(1)$ NOTs above $\ell-L$. Using the stronger [single-list matching result](../l3-omitted-arcs/evidence.md) at `212b39e6d88f33b26c9d0a94d87458b1cef65727` as a candidate gives instead

```math
               k\ge\ell-L+\tfrac32\log_2(1+r/h)-O(1).
```

Here each order is one execution of length $\Omega(P/\ell)$. The stronger bound reaches the midpoint for $r/h=\Omega(\ell^{1/3})$ and the rival $\ell-O(1)$ for $r/h=\Omega(\ell^{2/3})$. These conditional conclusions distinguish a small number of orders from the arbitrary intersection. The sharper [prescribed matching comparison](../l3-prescribed-loss/evidence.md) at `25a2a9f5b6e61e4f24f98fce80187b95a4efbbb6` also concerns a single permitted list. None of the new examples refutes those bounds.

At the literal eighth power the examples use the [reviewed interval decision](../l3-review-images/review.md) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` for `6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f`. The [original full upper](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` on the seven files at `adc74c64a55af2b82e0eced3c945867b1d66b938` remains intact. No later formal suffix or defect is needed.

**Extension to smaller fixed degrees.** The [newly checked first price](../l3-review-blocks/review.md) at `a042a075381153cdc05a28ab2ddb6c6ea7add351` on `0c3d11cfeba262dadb159f21d327160a1b84e977` applies to the very same one matrix with independent identity columns. There are $O(P)$ rows and $\Theta(P)$ columns. Use its exact positive output for the indicated fixed mark at interval width $w$, with the same completion by raw count of enabled columns outside that interval. Use the same ten or six actual extra inputs and leaf decoder. No additional NOT is needed. The size including all amplification is at most

```math
              P^{7/2}2^{3w/2+O(\ell/L)}+O(P^3).
```

For each fixed $\alpha\gt7/2$ let $g=\lfloor\gamma\ell\rfloor$ with $0\lt\gamma\le1/2048$ and $2304\gamma\lt\alpha-7/2$. Then both $w=96g$ and $w=1536g$ lie between $16$ and $\ell$ eventually. Both constructions cost $o(P^{\min(8,\alpha)})$ with $k=\ell-L+O_\alpha(1)$, on **all** sufficiently large orders. The direct unmodified selector at the same price also passes the good-placement test. With the indicated three lower premises this excludes any unrestricted unbounded lower improvement in this range, including on subsequences. Choose the hard task constant for the larger of the comparison degrees if necessary.

Separately, the [fixed-level candidate](../../reports/2026-12-29-084629-nested-transfer.md) at `9fbace4cc27b36a05b76b89b73d11edd3c6a6fad` would extend the same construction to every fixed $\alpha\gt3$ by taking a fixed $H$ with $3+1/(H+1)\lt\alpha$, then $3072\gamma\lt\alpha-3-1/(H+1)$. This implication is conditional on that supplier, with no new review verdict. No claim at the literal cubic cap is made.

## Overlap and prior work

The [preceding counterexample](../l3-common-contacts/limits.md) at `cf09cf0062460998e1ae02fb4aa0d9200586b08d` uses one fixed installation and permits the analyst to freeze its controls. Here the placement follows the decision. [Fresh contacts](../l3-essential-contacts/tour.md) at `8bf7743e3c4d3b26cab0b73498d4949cca46e8a1` and [certified cuts](../l3-certified-windows/plateaus.md) at `4569bdde7ae25970862d40225bc4b9f29a3c50fb` concern one route. The [prefix obstruction](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` already treats every eligible wire product for a different conclusion about the size of drops. The [order mixing proof](../l3-order-mixing/orders.md) at `d0db4d7815a63e1f604eef7afdae2467c6cf6895` supplies the independent hard laws and many orders with strict increases. The additional step here is to preserve a heavy group of donors with a common response on **all** histories of a restriction, conditional only on the other reference donors.

I compared the program and historical semantic and lexical indexes for restoration, hard tasks, placements and witnesses, the [source audit](../l3-prior/sources.md) and the original evidence above. The historical index reported staleness. Public checks included inversion complexity, negation-limited circuits, monotone queries, degree and sensitivity.

* [Fischer, Yale TR-1104, Theorems 4.1 and 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) treats chain alternations of prescribed functions and simulation size. The final bit is one throughout our measured chains.
* [Amireddy, Jayasurya and Sarma, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) turns bottom negation inputs into adaptive monotone tests. It does not require the same physical dependencies to have activations on all permutations of a chosen product.
* [Nisan and Szegedy, Theorem 1.2 and Lemma 3.8](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=3) concern relevant variables of low-degree Boolean functions and the block sensitivity bound used here. [Nisan's original comparison](https://doi.org/10.1137/0220062) and [O'Donnell, Section 9.1](https://arxiv.org/pdf/2105.10386#page=250) provide context for block sensitivity and the fourth-moment estimate. Our spectral application uses nonnegative integer marginals with bounded mean. The transfer also needs the hard sampling law, independent restriction and conditioning order.

Offline checks covered S2AG CS v2 of 10 November 2026, citing years from 2020, abstracts from 2018, Crossref links to arXiv through July and arXiv changes through 25 December. For citing and referenced S2AG records I found 1 and 23 for both the monotone-query preprint and [conference entry](https://doi.org/10.1007/978-3-030-58150-3_23), 11 and 0 for [Markov's English record](https://doi.org/10.1145/320941.320945), 4 and 0 for [Fischer's survey entry](https://doi.org/10.1007/3-540-07407-4_9), 137 and 0 for [Nisan and Szegedy](https://doi.org/10.1007/BF01263419), 64 and 0 for [Nisan's conference version](https://doi.org/10.1145/73007.73038), 71 and 0 for both the analysis preprint and [book entry](https://doi.org/10.1017/CBO9781139814782). The last records also returned seven Crossref citations. The Nisan journal record did not resolve in S2AG. I used the scanned degree paper and the Yale, query and analysis texts above. Edition equivalence and full priority are unresolved.

## Reproduction and remaining decision

Run `python3 -B` on each linked script. From `lean/` use the pinned Lean 4.19.0 at `6caaee842e94` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and package build paths on `LEAN_PATH`. Run `lean --trust=0 -j 2 -DwarningAsError=true` on each file. The ten notes give the exact finite and formal coverage. The individual checks and combined replay passed. Printed axiom lists use only subsets of `propext`, `Classical.choice` and `Quot.sound`.

| Argument | Lean | Finite checks |
|---|---|---|
| Scalar | [Middle](Middle.lean) | [middle](middle.py) |
| Permutation | [Steer](Steer.lean) | [steer](steer.py) |
| Direct decision | [Diffuse](Diffuse.lean) | [diffuse](diffuse.py) |
| Regrouping | [Bundles](Bundles.lean) | [bundles](bundles.py) |
| Translations | [Relabel](Relabel.lean) | [relabel](relabel.py) |
| Local observations | [Equalize](Equalize.lean) | [equalize](equalize.py) |
| Rank lists | [Rank](Rank.lean) | [rank](rank.py) |
| Donor classes | [Fibre](Fibre.lean) | [fibre](fibre.py) |
| Disjoint changes | [Disjoint](Disjoint.lean) | [disjoint](disjoint.py) |
| Reviewed selector | [Carry](Carry.lean) | [carry](carry.py) |

The proofs of the global constructions, asymptotic implications and restrictions are hand deductions. No independent verdict on these results is claimed. A next test is whether an escape can survive simultaneous copies with identical projected incidences and rank-neutral or rank-increasing switches. A positive transfer must allow a change of the physical product, since even choosing among all direct pieces and all bounded regroupings can fail.
