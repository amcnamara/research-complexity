# Moving windows for the exact native scalar rank

**SYNTH · sim-dec26 · 26 December 2026 · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proofs.** For native HALF-CLIQUE on $`n=\binom v2`$ labelled edges with threshold $`\lceil v/2\rceil`$, intervals of $`O(n/\log n)`$ weights suffice at each position of the alternating-law test. One can keep any prescribed constant fraction of the pairs. One fixes the price exponent **before** the length and the coefficient of any putative linear lower bound. Each intermediate law serves both adjacent links.

For single weights the choice of supports matters.

* **Extracting from given supports.** Every width $`o(n/\log n)`$, even with arbitrary reweighting, can lose all but a vanishing fraction. This already happens with only two weights at each position of an invariant hard list. The native examples use the sparse matching premise.
* **Choosing fresh inputs.** Under the same premise, invariant lists with one weight per position already achieve $`\Omega_{A,J}(n/\log n)`$ pairs at any fixed polynomial price $`n^A`$ and gap $`n^{-J}`$. Neither construction settles whether single weights suffice to witness a **linear** lower bound. The existence of that lower bound is itself open.

## Evidence and prices

The target is one exact bit. Use nonuniform DAGs in the binary AND, binary OR and unary NOT basis. Charge every gate once, including input NOTs. Wires, constants and fan-out are free. Test circuits use no NOTs. A list of $`2K`$ laws alternates yes and no starting with yes. Its gap $`d_s`$ is the largest drop in expectation of any positive test of size at most $s$ across any one link, always in list order. Tests can differ between links. Invariance means averaging over permutations of the $v$ vertices. It leaves the weight distribution unchanged.

| Evidence | What the price buys |
|---|---|
| [Moving windows, (1)–(8)](windows.md) · `a2d36e031` | Keep at least $`(1-\rho)K`$ pairs for any fixed $`0\lt\rho\lt1`$. With $`\lceil c\log_2 n\rceil`$ bins the width is at most $`\lceil(n+1)/\lceil c\log_2 n\rceil\rceil`$. A polynomial number of schedules suffices. |
| [Mixtures, (9)–(12)](mixtures.md) · `97e8418c6` | For a smaller initial gap, approximate the specified marginals in summed total variation by a mixture of entire hard lists before deleting exceptional pairs. One mixing variable works throughout. |
| [Native constructions, (13)–(19)](native.md) · `e80f71380` | At $`K=\Theta_{A,J}(n/\log n)`$ and $`W=o(n/\log n)`$ the two-weight example allows order $`W+\log n`$ consecutive singleton positions. Even windows of $W$ weights on the union of its supports permit only that order. |
| [All prescribed widths, (20)–(23)](blocks.md) · `f3cdbbfa3` | A guarantee for arbitrary domains, with matching native examples up to a sufficiently small multiple of $`n/\log n`$. At that scale, unrestricted starting supports permit a worst case of order $`\log n/\log\log n`$ singleton pairs. |

For the last row, if the given laws each meet at most $D$ weights and the desired intervals contain $W$ consecutive weights, the retained number of pairs up to constant factors is

```math
\min\left\{K,\frac{\log_2(n+2)}
{\log_2\min\{D,1+(n+1)/(KW)\}}\right\}.
```

Read this as $K$ if $`D=1`$. The lower guarantee replaces the laws on their respective original supports. The upper examples even permit redesign of the order and reuse anywhere on their union. Their upper bound on length needs only price $`n^4`$ and gap at most $`n^{-2}`$ for the new lists. No ordinary size assumption is used for these rows.

### Exact quantifiers at native lengths

Use [the lower team's finite criterion at 01c32161b](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md#finite-statement). Let $`w_s`$ be the smallest $u$ for which **one** scalar rank $`0\le R\le u`$ has every cut of $`2R+F`$ computable at price $s$ on the whole cube. Take infinity if there is none. Round gate caps down. Fix any $`c\gt0`$ for the bin count above. The following statements are equivalent, eventually along the same chosen triangular lengths.

1. For every fixed $`A\gt0`$ there is $`\kappa_A\gt0`$ with $`w_{n^A}\ge\kappa_A n`$.
2. For every fixed $`A,J\gt0`$ there is $`\gamma_{A,J,c}\gt0`$ giving invariant alternating lists of $`\lfloor\gamma_{A,J,c} n\rfloor`$ pairs with $`d_{n^A}\lt n^{-J}`$, in nondecreasing bins with a common bin for both members of each pair.

To deduce 2 from 1 fix $`\rho=1/2`$. For $`2K\le n^d`$, target $`s\le n^A`$ and $`b=\lceil n^J\rceil`$, (7) permits any input exponent strictly above

```math
d+c(1+4/\rho)+\max\{2,A+1+d+2J,2+2d+4J\}.
\qquad (24)
```

Take $`d=2`$. This degree also covers the additional cost of at most $`2K`$ prefix gates **per cut** to read the first failure. Only now take $K$ a sufficiently small positive multiple of $n$ below the lower bound at that degree. If every retained schedule failed, (3)–(6) would build a full chain and hence a scalar rank with $`w\le K-1`$, impossible. Symmetrize and trim to a fixed shorter prefix. In reverse use $`J=2`$, reducing the coefficient to at most one if needed. At this price a rank of width at most $`K-1`$ would force a drop at least $`1/(2K-1)`$, a contradiction. This argument pays one new degree up front. It gives no preservation at an unchanged price.

### Threshold control and the ordinary size premise

Write $`T_i(t)=P_i[|x|\ge t]`$. All links satisfy $`T_i(t)\le T_{i+1}(t)+\epsilon`$ when the gap is at most $`\epsilon`$ and the price pays $`2n^2`$ for a threshold. Assume additionally ordinary size $`n^{A_0}`$ at these lengths. If the price pays $`n^{A_0+d+O(1)}`$ for each fixed width $d$ by [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), the test equal to $F$ on $`[t,t+d-1]`$, zero below and one above, gives

```math
T_{2i}(t)\le T_{2i+1}(t+d)+\epsilon
\quad(t\ge0).
\qquad (25)
```

Truncate the interval at $n$ and use zero if $`t\gt n`$. Compare [the shifted tails in the K3 drift estimate (5)](https://github.com/amcnamara/research-complexity/blob/1ab3c05579bf27d0278ff0c39805a40fb34cb174/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/drift.md#the-cost-of-a-forward-link). Here we can iterate directly starting at $`T_0(0)=1`$. The final no law has mass at least $`1-(2K-1)\epsilon`$ above or at $`Kd`$. Thus $`Kd\le n`$ whenever the gap is below $`1/(2K-1)`$. For singleton laws every forward pair must gain at least $d$ weights and no reverse step can shed weight. The overall bound works even for mixtures. With a given coefficient $`K\ge\gamma n`$, a fixed $`d\gt1/\gamma`$ rules this out at a sufficiently large degree. In statement 1 the coefficient can decrease **after** seeing the degree, so this test leaves statement 1 open.

## What transferred to RANK

1. **Prior, 11:56:59 UTC.** RANK expected weight thresholds and short clipped answers to obstruct singleton or bounded-width localization at linear length when the price paid for the clips. It flagged that conditioning a middle law can break an adjacent link. Growing widths were unresolved. The coefficient qualification in (25) matters here.
2. **Prediction, 11:59:34 UTC, before the proof.** I predicted constant-fraction retention in moving windows of order $`n/\log n`$ with a fixed change of exponent, and the separate singleton construction at order $`n/\log n`$ pairs under the sparse premise. The support bounds and the approximation by mixtures came later.
3. **Actual receiver decision, 12:03:19 UTC.** Conditional on the transfer, RANK switched to testing separate even cuts and directional covers for each prescribed schedule, with one polynomial for all of them. [RANK's published test at 83b013d98](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/slices.md#implication-for-tests-on-moving-windows) gives the adjacent equalities and telescoping bound. The publication explicitly leaves localization unverified.
4. **Supervisor's separate test.** [Retained pairs at 6782aa745](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md) runs the original prefix estimates through omitted pairs. An omitted step fills optional edges without charging a rank rise. Thus one actual surviving schedule rules out raw guards with the stated bounded-feature comparison certificates even with fresh wiring. This is additional use of (5) and (8). It supplies no owner verdict on the proof and no obstruction for general positive guards. Neither observation tests the sharper bounds (19)–(23).

For the priced implication assume ordinary size at the same lengths. At a retained rank, a promised yes needs some enabled name at most its weight, a promised no needs every enabled name at least its weight. Empty enabling is allowed on a no. [Pricing (4) at cb736ab5c](https://github.com/amcnamara/research-complexity/blob/cb736ab5cc9200e17e66eda2d403d9d80becb609/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-live/pricing.md#a-weight-is-enough) pays for ties by positive copies at each weight. [The cover model at 1473e916f](https://github.com/amcnamara/research-complexity/blob/1473e916fc734dd69f5936e64c87bceb15641e0e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#model-and-same-length-price) counts repeated conjunctions. By (8) the resulting local implications glue to **one** global scalar rank with at most the original $K$ levels. Separate polynomial circuits per schedule suffice when their exponent is uniform. The selector costs $`O(K)`$ binary gates and $`\lceil\log_2 K\rceil`$ NOTs. A growing saving would still require such cuts and guards for $`K=o(n)`$. Ordinary size alone has not supplied them. The native and K3 upper budgets are unchanged.

## Sources, verification and decision

* [Fathi, deposited version 25582128, Lemmas 7 and 12, Theorem 13](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) gives transcript score comparisons and alternating distributions for quota trees. [Theorem 55](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=37) also combines fixed-layer cuts. [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) uses independent copies with common prefixes for disjoint OR. The fixed-weight seed pair, invariant auxiliary labels and limits on reweighting here are additional deductions. The graph realization uses the [native selector](native.md#packing-and-the-first-list) and assumes [the degree-three host estimate](native.md#a-pair-with-fixed-weights). The [external matching build](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) was not repeated here.
* [Artsemyeu v1, Theorems 1.2–1.3](https://hexagonmath.org/pdf/2612.06086v1#page=2) uses signed margins at a NOT budget. The [later lower-team comparison at d780ea265](https://github.com/amcnamara/research-complexity/blob/d780ea26554ac68537ce405ca4f6ac5433af9634/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/comparison.md#a-local-test-on-many-disjoint-intervals) also conditions a two-sided pair on separate intervals at constant accuracy under an ordinary size hypothesis. Here the intermediate marginals must work on both links simultaneously at inverse-polynomial accuracy. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives a fixed saving for each fixed choice of the exponent-dependent parameters.
* **Priority open.** Searched program records by meaning and the academic graph for inversion complexity and stochastic dominance. The semantic index can lag recent commits. The November 10, 2026 S2AG CS snapshot has partial citations from 2020, Crossref links are from July 2026, and arXiv metadata includes updates through December 25. Checked references and incoming links, including live OpenAlex on December 26 for [Sheshadri](https://openalex.org/W7202160021), [Kardeş](https://openalex.org/W7242030351) and [Fathi](https://openalex.org/W7254190665). The last resolves the version DOI to the concept record. The two arXiv records showed two and five incoming links respectively, both including Fathi. Coverage of revised texts, later editions and Hexagon citations is incomplete.
* **Verification.** The [lower team's Lean replay at 1b1874539](https://github.com/amcnamara/research-complexity/blob/1b1874539e41a752ef6d15dc97dda0ff6e20d554/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/verification.md) covers the original finite rank criterion with its own sampling allowance. The four notes here specify their local checks. [Tails.lean](Tails.lean) adds (25)'s iteration and capacity bound in integer units. All 17 local axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The minimax and probability arguments, graph construction, realizations and asymptotic bounds in this ticket remain hand proofs. Independent review is open.

Replay from this directory.

```sh
set -e
for file in windows.py potentials.py markers.py blocks.py
do
    python3 -B "$file"
done
for file in Windows.lean Potentials.lean Markers.lean Blocks.lean Tails.lean
do
    ~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$file"
done
```

**Decision.** Use the schedule test with general guards. To retain a constant fraction at narrower widths throughout the tested range, an argument must assume extra structure on the original supports or be free to change them. The most useful independent checks are the quantifier order and common witness in (4)–(7) and the positive decoding after arbitrary vertex permutations in (18)–(19). A distinct next question is whether fresh singleton inputs can match the best unrestricted hard-list length on the native family beyond the current packing scale.
