# The signed vote with a relative margin

**Candidate for the alternative obligation.** With the fixed exterior, an inverse-polynomial margin among the actual full triangles makes the printed decision **Promise-PostBPP-complete**. The same holds for every fixed margin strictly between zero and one, with or without an arbitrary supplied full triangle. The reductions are deterministic polynomial-time many-one maps preserving both promised sides. Hard images can include one publicly specified component with a triangle of each vote. Neither the total population nor a sampler is given.

Here postselection means conditioning polynomially many uniform random bits on a polynomial-time test of positive probability. That probability may be exponentially small. The class in the claim is a promise class. The **total languages** reducing into the decision are exactly PostBPP. There is also a total PP extension. We make no assertion that the bounded-error machine has a gap off promise.

| Condition on the printed instance | Consequence |
|---|---|
| Margin at least $`1/P(N)`$ for a fixed known polynomial $P$ eventually at least two | Promise-PostBPP-complete |
| Margin at least a fixed $`0\lt\gamma\lt1`$, even with the fixed pair | Same classification |
| Inverse-polynomial or fixed nonunanimous margin plus density at least $`1/576`$ | Promise-BPP-complete |
| All votes agree | Every full triangle yields the bit by its side and sign. The problem reduces to ordinary directed endpoint search. |
| All full triangles in one literal half | The half gives the bit, and the margin equals $`1/T`$ for $T$ full triangles. With the inverse-polynomial promise this forces $`T\le P(N)`$. |
| Polynomial height, including polynomial geometric scale | Deterministic polynomial time by the seam alone |
| No margin promise and binary dimensions | PP-complete, even with a fixed supplied triangle |

The comparison rows and a deterministic consequence are proved in [the boundary and cost tests](controls.md). Constant thresholds are taken as fixed rational parameters. The construction works for any fixed real threshold strictly between zero and one given suitable fixed bounds. An unspecified union over polynomials chosen separately per instance would impose no effective inverse-polynomial promise.

## Inputs and observations

Use the [oriented rectangle and exact printing convention](slots.md). The input contains $`W,H`$ in binary, a diagonal bit, and the entire bounded fan-in label circuit including the wires. Let $N$ be its length including any supplied address. No testing of the margin is required. On promised inputs a decision must work on both sides and, in the supplied version, for **each** legal full triangle. A malformed address can be rejected by inspecting its three vertices.

The sign of a full triangle is positive for a cyclic order of $`012`$ counterclockwise and negative otherwise. Its vote is one for a positive right or negative left triangle, zero for the other two cases. Let $`V_i`$ count votes for $i$, $`T=V_1+V_0`$, and $d$ be the sum of signs on the right. The exterior has total charge one. The oriented edge cancellation in [equation (2)](slots.md#board-and-sign) gives

```math
 V_1-V_0=2d-1,\qquad
 [d\gt0]=[V_1\gt V_0],\qquad
 \mu=\frac{|V_1-V_0|}{T}.
```

Thus $T$ is odd and positive. We allow arbitrary interior cancellation subject only to $`\mu`$ meeting the chosen lower bound. In particular the denominator includes both triangles of every neutral pair.

## A conditional count test

Use the circuit formulation of [Hayakawa, v1, Section 2.2](https://arxiv.org/pdf/2612.31234v1#page=7). A circuit on uniform random words returns a keep flag and an answer bit. On promised inputs at least one word is kept. Conditional acceptance must be at least $`2/3`$ on yes inputs and at most $`1/3`$ on no inputs. For a fixed input, equivalently, one of the two counts of kept words is at least twice the other and is positive. This two-output circuit problem is complete directly from the definition. Fix the input of any uniform polynomial-time randomized test, pad to its polynomial coin bound, and unroll the deterministic test of the coins. A polynomial number of tape cells updated by bounded local rules for polynomial time suffices, with halted computations frozen. This prints the gates and their indices in polynomial time. Ignoring unused coins multiplies both counts by the same factor.

**Amplify by agreement.** Suppose the larger and smaller counts are $`A\gt B\ge0`$. For an integer $`p\ge1`$ suppose

```math
 A+B\le p(A-B).
```

Take $r$ independent words. Keep a tuple exactly when every word is kept and all answer bits agree. The new counts in the same order are $`A^r,B^r`$. In particular the new event remains possible even when $`B=0`$. For all $`i\ge0`$,

```math
 (p+2i)B^i\le pA^i.
```

At zero this is equality. For the induction step use $`(p+2)B\le pA`$ and $`2iB\le2iA`$, add, multiply by $`B^i`$ and apply the preceding bound. At $`i=p`$ this gives $`3B^p\le A^p`$. With $`r=pt`$ it gives $`2^t B^{pt}\le A^{pt}`$. This amplifies a relative margin without dividing by the unknown smaller count. For a source with $f$ gates on $n$ bits the new list has $`rn`$ input bits and at most $`rf+3(r-1)`$ gates. Compare each later answer with the first, accumulating equality and all keep flags. Output the first answer. This charges for every repeated computation.

## Containment

Let $`u=\ell(2W)`$ and $`v=\ell(H)`$ be coordinate widths. Use $`u+v+1`$ random bits for the cell and triangle index. Keep exactly in-range full faces and report their votes. Every actual triangle has exactly one encoding. With $g$ printed gates, a constant number of label evaluations, coordinate increments, equality and range tests, the diagonal test and the three-label truth table need $`O(g+u+v)`$ bounded fan-in gates. Shared input wires are allowed. These operations are uniform and polynomial time on the printed list.

The event has probability $`T/2^{u+v+1}`$, possibly exponentially small, and its bias in favor of the correct bit is $`\mu/2`$ above one half. Take a polynomial-time computable integer upper bound $`p\ge\max(1,P(N))`$ or a constant $p$ with $`1/p\le\gamma`$. The condition of the amplification calculation holds. Using $p$ copies gives conditional success at least $`3/4`$. There is no enumeration, estimate of $T$, or expected polynomial waiting time asserted here. A supplied witness can be ignored.

If a total language maps into the promise, composition has the required bounded error on **all** inputs to that language. This gives the PostBPP upper inclusion for total reductions.

## Hardness with a fixed pair

Start with the complete two-output circuit. Its promised gap gives $`A+B\le3(A-B)`$ for the ordered counts above. Apply agreement to $`3t`$ words for an integer $`t\ge3`$. Denote the resulting **one** and **zero** counts by $`a,b`$ in that order. For $`C=2^t`$ we have

```math
 D=\max(a,b)\ge1,\qquad D\ge C m,\qquad m=\min(a,b).
```

Use [the placement](slots.md#placement) with replication $C$. The votes are $`2Ca+1`$ and $`2Cb+2`$. The right sum $`C(a-b)`$ is positive exactly in the yes case. The three fixed votes come from a bottom left sink and a neutral pair on the right. The two triangles of that pair are each valid on **every** image and have opposite votes. Supply the first one, at cell $`(W+2,2)`$, whenever an address is required. It is a wrong vote on every yes image. Supplying the second one instead gives a wrong vote on every no image. Both occupied boxes of the older [seam problem](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) have nonzero charges at radius zero, and the entire construction uses one diagonal direction.

Let $E$ count votes against the answer. Since $`E\le2Cm+2`$ and $`T=2C(D+m)+3`$,

```math
 C E\le 2C^2 m+2C\le 4CD\le 2T,\qquad
 \mu=1-\frac{2E}{T}\ge 1-\frac4C . \qquad (3)
```

For a fixed threshold less than one take a sufficiently large constant $t$. For $`1/P(N)`$ with $`P(N)\ge2`$, $`t=3`$ already suffices. Any finitely many exceptional lengths can be avoided by a fixed extra number of copies. These choices give a uniform deterministic reduction with the claimed promises. This proves hardness, including the reverse inclusion for total languages by fixing inputs of a PostBPP test.

**Cost in printed bits.** If the original circuit has $n$ inputs and $f$ gates, the two coordinate widths are $`3tn+t+8`$ and $`3tn+t+7`$. Using [the gate count](slots.md#printing-the-labeller), the number of gates is at most

```math
 3tf+3(3t-1)+3(3tn+t+8)+3(3tn+t+7)+8.
```

The header, all gates, all indices and the optional witness together take $`N=O(t s\log(ts+2))`$ bits where $`s=n+f+2`$. The exponential number of slots is addressed by the coordinates. The circuit computes one selected tuple's two outputs and tests the address. No enumeration occurs in the reduction.

**Very high margins.** In this particular encoding, completeness persists for $`\mu\ge1-2^{-N^\alpha}`$ for each fixed rational $`0\lt\alpha\lt1`$. The upper test needs only constant amplification for sufficiently large $N$. For hardness choose an integer $k$ with $`k\gt\alpha(k+1)`$ and take $`t=s^k`$, increasing it by a fixed constant for small inputs. Then $`N^\alpha=O((ts\log(ts+2))^\alpha)=o(t)`$ as $s$ grows. Choose the constant so $`t-2\ge N^\alpha`$ throughout, possible since even for fixed $s$ the right-hand side grows sublinearly in $t$. Equivalently, the estimate is uniform for $`t\ge s^k`$ because $`s\le t^{1/k}`$. Apply (3). The same argument covers $`1-1/N^c`$ for fixed $`c\gt0`$.

At the opposite extreme $`\mu\ge1-2^{-N}`$ forces unanimity for the stated format. There are at most $`4WH\lt 2^N`$ faces by the dimension header alone, and any dissent gives deficit at least $`2/T`$. These observations leave intermediate rates open. The fixed and inverse-polynomial claims above do not need this encoding-sensitive refinement.

## Why the supplied witness can be removed

The two promise problems with and without a supplied full face reduce to each other. To remove a supplied address from the input, one can use the upper test followed by the hardness construction without an address. This avoids any dependence on whether deleting the address shortens the length in the margin promise. Conversely run the upper test as a **circuit on free coin bits**, then the hardness construction with the public address. This is a deterministic transformation of descriptions. It never requests a triangle from the initial board.

The direct insertion argument for [boundary-only promises](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md) does not suffice. Inserting a neutral pair while fixing the signed difference can replace $`\mu`$ by $`\mu T/(T+2)`$. The new instance may fail a tight margin promise. The preceding maps pay for the pair after amplification. Likewise, for any deterministic polynomial-time extractor required to handle every supplied face, one can use exactly the public face on the hard images. A result using the distribution of uniformly sampled full faces would have a different quantifier.

## Comparisons, evidence and limits

I previously worked on signed mass and freely chosen mixed completions and read Section 4 of the signed correspondence paper. Before opening the two assigned geometry proofs for this comparison I recorded a prediction of postselection completeness by retaining pairs on the seam, with a fixed neutral component as an adverse test.

* [Relative boundary](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#when-every-answer-works) supplies the vote identity and the exact unanimity criterion. [Succinct seam](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md) supplies the strict-majority comparison. The change is a keep flag that removes both faces at a discarded slot, followed by an explicit allowance for the three fixed votes. Net signed differences alone cannot verify this promise.
* [Friedl, Ivanyos, Santha and Verhoeven, v1, 24 May 2005, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1#page=5) give the signed flow framework ([journal version](https://doi.org/10.1007/s00224-008-9121-2)). [Kontogiannis, Panageas, Pollatos and Yan, v3, 26 October 2026, Section 4, Theorem 4.2](https://arxiv.org/pdf/2609.23879v3#page=19) and [Lemma 4.5](https://arxiv.org/pdf/2609.23879v3#page=28) are prior for the broad signed endpoint correspondence. Neither the general correspondence nor a change in the representation of a witness certifies a relative fraction of actual votes. The [withdrawn analytic degree claim](https://arxiv.org/abs/2307.08724) supplies no premise.
* [Hayakawa, v1, 18 December 2026, Proposition 1](https://arxiv.org/pdf/2612.31234v1#page=2) has two ground states per retained word in a spin construction. [Section 2.2 and Lemma 2](https://arxiv.org/pdf/2612.31234v1#page=7) give the circuit formulation and amplification by majority conditioned on all copies selecting. We condition also on agreement to obtain exact powers. Our target is a signed geometric vote with exterior bias and an actual neutral pair. The use of postselection as a class and the general interpretation of normalization as conditioning are prior.

Searches covered the programs index, local history and academic graph using postselection, relative gaps, signed counts, BPPpath and Sperner terminology. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) reported S2AG computer science of 10 November 2026 with citing years from 2020, July 2026 Crossref links and arXiv through 25 December 2026. The local history index reported staleness. Some broad full-text searches did not complete. Metadata, citation checks and current external searches supplemented them. Local citations and references were empty or unavailable for the recent postselection and signed-correspondence preprints and for the signed flow under its preprint and journal identifiers. Older path-counting records had partial coverage. We use the precise circuit definition above and make no edition equivalence assumption. Priority for the geometric restrictions remains open.

Run from the root with Lean 4.19.0 and the built sibling Mathlib tree.

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/check.sh
```

* [The slot audit](slots.md#verification-and-comparison) checks gate counts, selected label and face instances and the exact arithmetic on a list of slots.
* [Amplify.lean](Amplify.lean) proves the count inequality for agreement, exponential ratio amplification, the fixed overhead bound, the unit difference under literal agreement, and the numerical estimates for the dense strip. Across both Lean files the nine printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`.
* [margin.py](margin.py) counts retained tuples on all 81 ternary tables with four words, checks 2,400 amplified comparisons, and enumerates 80 boards with the same-seam tests. It also checks illustrative rare and dense cases, literal agreement, signed unanimity and padding. These are finite controls. The geometry, uniform reductions, complexity arguments, quantitative printing estimates and oracle bound are hand proofs. Independent review remains open.

A distinct next test is the cost of describing a *distribution* on valid faces guaranteed to approximate the uniform vote within a fraction of the margin. Supplying one arbitrary face does not supply that distribution. No conversion of general endpoint search to a sampler and no lower bound on unrestricted polynomial time follows here.
