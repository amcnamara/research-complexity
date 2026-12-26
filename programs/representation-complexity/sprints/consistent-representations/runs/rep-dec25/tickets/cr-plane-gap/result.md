# Plane distance decides whether a sublinear list can work

DEPEND · `cr-plane-gap` · [reuse](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC. Candidate hand proof with finite checks and partial Lean coverage. Independent verification and priority remain open.

## Decision

**Yes.** For three disjoint blocks of $n$ signs each, let $p$ be the eight masses of the negative-count parity cells. Make the target uniform on words within each cell. Let $`d_1`$ be TV distance from $p$ to the convex hull of the fourteen uniform affine planes in $`\mathbb F_2^3`$. At any fixed whole-word tolerance $`0\lt\epsilon\lt1`$,

* $`d_1\le\epsilon`$ admits $`O(\sqrt{n\log(2n)})`$ labels, or $`O(\sqrt n)`$ with fixed positive slack.
* $`d_1\ge\epsilon+\gamma`$ for fixed $`\gamma\gt0`$ forces $`\Omega(n)`$ labels.

The bounds allow one global list with arbitrary fixed label probabilities. Each label selects a normalized exponential of a real quadratic on **all** visible signs, or a limit. Fields, graph and strengths can change with the label, including all cross interactions. There are no auxiliary sites, observations or free shared seed. Charge every label once. The constructions use finite coefficients. Sampling time, parameter precision and learning are separate questions.

The [reverse comparison (1)](reverse.md#statement) at `f9cc1edf0c59fd66aee17930e449b961a819b5f2` directly answers the assigned inequality. With $`b_n=2^{-n}\binom n{\lfloor n/2\rfloor}`$, any plane $H$ containing $z$, and $`\rho_T=\max_{i\in H\setminus\{z\}}p_i`$,

```math
 2(p(H)-2p_z)-1-4\epsilon\le32K\rho_T b_n^3\sqrt{3n-1}.
```

At $`\epsilon=1/100`$ the proposed strict gap makes the left side greater than $`2\gamma`$. The cap $`p_i\le1/4`$ then supplies a matching linear upper bound by grouping into pairs. The lower bound works without the cap or the within-plane assumptions.

For fixed $p$, [the full criterion (9)](distance.md#the-criterion) at `689e88837547c08250495e63837303d9700b1515` gives the exponent of $K$ even at equality. Use the first passing row.

| TV test on the profile | Exponent of $n$ |
|---|---|
| Within $`\epsilon`$ of uniform | 0 |
| Within $`\epsilon`$ of plane mixtures | $`1/2`$ |
| Within $`\epsilon`$ of mixtures of pairs, equivalently $`\max_i p_i\le1/2+\epsilon`$ | 1 |
| Otherwise | $`3/2`$ |

Equivalently take half the smallest feasible codimension. This distinguishes the four rates with one common error budget. A single distance $`d_1`$ by itself gives the middle transition. The finite lower estimates hold for varying profiles, but the fixed-profile exponent rule uses fixed gaps to all preceding rows.

## A swap changes the power

The [supervisor's calculation](../../reports/2026-12-26-070558-planes.md#the-largest-gap-and-its-witness) at `a054637fda21dee90c37630e3d1e8b8c4787d0d3` showed distance $`1/20`$ for the first profile below. I predicted the same threshold against arbitrary visible quadratic lists. A sublinear list exploiting interactions outside the plane construction would have falsified that prediction. The two profiles use binary cell order and differ only by swapping the entries at `011` and `100`.

| Profile | Distance to plane mixtures | Minimum labels at TV $`1/100`$ |
|---|---|---|
| $`(0,2,2,2,1,1,1,1)/10`$ | $`1/20`$ | $`\Theta(n)`$ |
| $`(0,2,2,1,2,1,1,1)/10`$ | 0 | $`\Theta(\sqrt n)`$ |

They have the same support, multiset of masses and distance $`9/40`$ from uniform. Both pass the cell cap and all tests $`2p_i\le p(V)`$ for planes $V$ containing $i$. Even with the zero cell in the plane, the two other companion cells each have mass at least one tenth. For the first profile take $H$ to be the first four cells with $`z=000`$. The reverse comparison gives $`K\ge1/(40b_n^3\sqrt{3n-1})`$. For the second, mix the planes of odd parity on rows `011`, `101`, `110` and `111` with weights $`(1,1,1,2)/5`$ respectively. A parity vector of Hamming weight one belongs to two of the first three and to the last. A vector of weight two belongs to two of the first three only. The weight-three vector belongs only to the last. This gives the second profile exactly.

In all **280 placements** of the multiset, test whether the three heavy cells sum in the binary vector space to the zero-mass cell. If so those four cells form a plane, giving the first case. Otherwise they form an affine basis, giving the second by affine relabeling of the equations. There are eight choices of zero-mass cell and seven planes through it, hence 56 linear cases and 224 square-root cases. This uses relabeling only for the incidence calculation and the choice of count equations.

The [dependence control](distance.md#achievability-and-dependence-of-the-equations) on the same three blocks fixes all three displayed parity equations to even. Rows `110`, `011` and `101` cost order $n$. Replacing `101` by `111` costs order $`n^{3/2}`$. The first list uses two independent count equations, the second three. All lower bounds allow arbitrary redesign.

## What closes the gap

[The simplex result](../cr-simplex/result.md) at `77dfa8d7162dc0c30661dc85a6c04cb8dccb935a` could separate one desired cell from the other three on a plane. The missing direction has three positive cells. Write $`T=H\setminus\{z\}`$. In one component, $`A_T`$ clips each atom of $T$ at $t$ and $F$ denotes full masses. The new test is

```math
 2A_T-F_G-2F_z\le4t\binom n{\lfloor n/2\rfloor}^{3}\sqrt{3n-1}.
```

[Squaring with all three differences](reverse.md#squaring-with-the-excess-inside-the-three-cells) preserves the full negative charges. For a fixed disagreement set, doubling the quadratic cancels all interactions crossing that set. When the two labels differ, the product is invariant under translation by that difference at the level of cell masses. The [reviewed quarter test](../cr-thresholds/review.md) at `da940943257207aec5d2839e593d6920dd0b27ca` may therefore ignore the paired cell and charge exactly one representative per comparison pair. When the two labels agree, [the product argument](reverse.md#bounding-the-test-on-a-product) uses quarter balance on one side and half balance on the other. Only one factor pays the still unknown bound. If a cell exceeds half, trimming it requires a fresh test on the remainder.

[The polytope argument](distance.md#which-nonnegative-tests-are-needed) then covers every nonnegative score with average at most one on each plane. Applying the scores to the **same word overlap** gives a single dominating plane mixture after rescaling. This yields

```math
 d_1\le\epsilon+24K(\max_i p_i)b_n^3\sqrt{3n-1}.
```

The [cutwise obstruction for strict thresholds](../cr-clipping/result.md) at `499b4c7c01a23efe920cc08283def77f3d4a9c78` does not alter these estimates. The argument clips exponential weights while retaining all outside mass and even the charge on the positive cells in $`F_G`$. It assumes no sparsity of outside threshold hits. The general strict-event question remains open in that return.

## Attribution and scope

* [Montúfar, Kybernetika 49 (2013), Lemma 4, page 28](https://www.kybernetika.cz/content/2013/1/23/paper.pdf#page=6) and [the arXiv version](https://arxiv.org/pdf/1008.0204v4#page=6) give covering bounds on exact inclusion of exponential families. Here a fixed positive approximation budget is allowed on one sequence of targets. An exact support cover cannot charge the overlap lost by an approximate mixture.
* [Montúfar and Morton, v5, Theorem 3.7](https://arxiv.org/pdf/1206.0387v5#page=12) count strong modes for mixtures with product components. Visible quadratics can put many modes in one count layer. Also the two seven-cell profiles above have no strong modes. Each positive word has at least two distinct one-sign neighbors of at least half its probability because at most one of the three adjacent cells is empty.
* The doubled Ising energy is established algebra. See [Chayes, Machta and Redner, equation (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) and [the historical agreement split](../../../../../../../../metrics/information-dec20/i20-mix-positive.md#two-independent-copies-and-their-agreement-mask) at `5fc541532cb50f44fc8da04dab026bef7dd4bf18`. The contribution under test is the joint use of unequal parity masks, the reverse comparison and the dominating plane mixture.

I compared the program and cumulative indexes, scholarly titles and public papers on parity, Ising mixtures, strong modes and exponential-family coverings. The local snapshot included S2AG CS of 10 November 2026, Crossref-to-arXiv of July 2026 and arXiv metadata through 25 December. Some semantic vectors were stale. Reference and citing searches included arXiv `1008.0204` and local corpus entry `17217467`, `1206.0387` and [its DOI](https://doi.org/10.1137/140957081), and `cond-mat/9806312` and [its DOI](https://doi.org/10.1023/B:JOSS.0000026726.43558.80). The December 23 OpenAlex return on the covering paper lists seven citing records. The other local title match gave a different citation trace. S2AG did not resolve several identifiers and some reference lists were empty. This comparison is incomplete and leaves priority open.

## Verification and replay

From this directory use Python 3.14.0 and the standard library.

```sh
python3 -B -W error geometry.py
python3 -B -W error cuts.py
python3 -B -W error lists.py
```

* [geometry.py](geometry.py) solves 108,545 candidate bases with no complementary equations and checks the complementary case separately. It recovers 186 vertices including zero, the all-ones vector and eight other dominated vertices. It checks the extremal repair, both rank controls and every placement above. The vertex and original witness checks were first published at `6403cdf8fe37b41d5856243c5b7096fa23b89d06`. The placement check accompanies this handback.
* [cuts.py](cuts.py) at `c9a41f8b6b822721bbc30dc4eb2115943cfe0c62` checks 250 arbitrary products with 150 half-balanced and 100 dominant right sides, including 79 partial trims. It tests 100 finite quadratic scores or maximizing limits through nine sites, including empty blocks. The replay covers 21,640 masks, of which 4,294 have identically zero product, and 10,360 signed expansions. It checks cut factorization directly, both representative charges and the exact nonzero-difference counts through length 200.
* [lists.py](lists.py) at the same revision computes 15 finite lists at lengths one through five for the witness and both rank controls. It sums the normalized exponential laws exactly using count multiplicities, with no discarded tuples in these small examples. Every TV is at most $`1/512`$. These scripts are finite diagnostics. The asymptotic arguments are hand proofs.

[PlaneGap.lean](PlaneGap.lean) at `6403cdf8fe37b41d5856243c5b7096fa23b89d06` passed with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. In the pinned Mathlib environment run

```sh
lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/cr-plane-gap/PlaneGap.lean
```

All eight printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. They verify the fractional row sum given the retained bound, the trimmed dominant-cell arithmetic, representative charge, explicit signed-square identity, its bound given the four aggregate mask estimates, scale contradiction, seven-cell score conversion and final overlap inequality given domination. The balance and trimming input, cell and mask interpretation, exponential factorization, counting, induction, vertex classification, separation and constructions have no end-to-end formal check here.

**Next decision.** Independently check (2)–(8) in [the reverse proof](reverse.md) and (10)–(11) in [the distance proof](distance.md), including the earlier within-plane premise. I worked on that predecessor and the dyadic bounds. This determines the exponent for three fixed blocks growing together. It leaves the general [reuse question](../../../../../../OBLIGATIONS.md) open. A distinct structural test would ask whether mixtures of uniform affine planes of dimension two still characterize access to lists of length $`o(n^{3/2})`$ on **four** equal blocks at fixed error and fixed distance gaps. The three-block classification of nonnegative scores is the first input that would have to change.
