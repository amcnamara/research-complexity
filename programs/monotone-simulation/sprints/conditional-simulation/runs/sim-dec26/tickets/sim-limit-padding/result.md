# LIMIT handback · central layers of a fixed family

**Obstruction.** Under the [selected sparse matching lower bound](caps.md#external-inputs), neither native HALF-CLIQUE nor K3 admits one polynomial-size positive circuit correct on a superlogarithmic number of whole layers in the middle third. Even scattered layers count. This holds with or without the hypothetical ordinary size bound on that target. The logarithmic regime at an adjustable fixed degree remains open.

| Question | Decision |
|---|---|
| Why should a universal failure transfer? | Ignoring inputs preserves ordinary size. That fact alone gives no positive layer simulation on an extension or subcube. [One data edge per input and adjustable constant weight](layers.md) provide the missing restriction inside each **original** benchmark. |
| Could just one good set of layers suffice? | Under the chosen target's own polynomial ordinary-size hypothesis, one positive answer on a diverging number of central layers at every allowed length is equivalent to universal diverging bands. The [same equivalence](layers.md#consequences-with-one-size-degree) holds separately for a fixed positive fraction of log length. Neither equivalence uses sparse hardness. |
| How much can the partition method save? | At size $`N^B`$, any cover of the middle third by answers responsible for whole layers needs $`\Omega_B(N/\log N)`$ positive answers. The selector charge $`\lceil\log K\rceil`$ for $K$ intervals can therefore save at most $`\log\log N+O_B(1)`$ below $`\lceil\log N\rceil`$. No numerical upper budget is improved. |
| What about other designs? | With additional [Cslib Frontier inputs](caps.md#external-inputs), [equation (7)](caps.md#allowing-internal-nots-on-a-set-of-layers) bounds the number of central layers by $`O_B(2^q\log N)`$ even allowing $q$ NOTs per draw and pointwise success $2/3$. Its full-cube specialization recovers the published scale. A positive-cover count alone puts no constraint on redesign. |
| When does probability suffice? | [Positive draws](votes.md#positive-draws) with a common inverse-polynomial pointwise bias give exact positive answers. [Bounded mean input complements](votes.md#the-literal-criterion-on-a-single-fixed-target) at signed advantage $`\Omega(\log N/N)`$ on either whole target imply the universal logarithmic statement. Internal guards and layer averages fail the respective tests. |

All sizes are nonuniform, with binary AND and OR, charged unary NOTs including input negations, free constants and wires, and unrestricted depth and fan-out. Each claim concerns a single output. Length $N$ counts labelled unordered edge bits at triangular lengths for native HC and every bit, including ignored coordinates, at large K3 lengths. K3 uses the fixed seed conventions at $`\varepsilon=1`$. The target-specific converse implications assume ordinary size $`N^A`$ eventually, with $A$ fixed separately for that target. A family-specific assertion at unrelated lengths would need a separate argument.

## A sharper test at a prescribed degree

The full-cube estimate (5) in [the sparse calculation](caps.md) can be sharpened by using the support of the matching predicate. Take the same $`\lambda\gt0`$ as (4), measured per **side vertex**, and $`B\gt0`$. Write $d$ for the proposed common width, or the number of selected layers in the middle third. For the universal test, an ordinary exponent $`A\gt0`$ is prescribed first. For a fixed target this test does not need the ordinary hypothesis.

* At exact positive size $`N^B`$, necessarily $`d\le (2B/\lambda)\log N+O(1)`$.
* At mean positive size $`N^B`$ and pointwise signed advantage $`\gamma\ge cN^{-\beta}`$ for fixed $`c\gt0`$, $`\beta\ge0`$, necessarily $`d\le (2(B+2\beta)/\lambda)\log N+O(\log\log N)`$.

For the universal guarantee these are necessary bounds because the control below must also qualify. For the fixed targets the bounds apply to **each** such circuit or law. They rule out $`d=\lfloor C\log N\rfloor`$ at a specified degree strictly below the corresponding threshold. Equality and the optimal coefficient are undecided. In particular one degree shared across arbitrarily large $C$ is impossible, even with a different onset for each $C$. The quantifiers allowing a new degree at each fixed $C$ survive.

**Proof.** For the ignored-input test choose $`r=\min(\lfloor d/2\rfloor,\lfloor N^\delta\rfloor)`$ with $`0\lt\delta\lt\min(1,A/a)`$ as in (4). For either benchmark choose $`r=\min(\lfloor d/2\rfloor,\lfloor v/256\rfloor)`$ in its actual graph order $v$. Bounded $r$ is harmless. Let $`m=m_r`$ be the number of actual host edges. Eventually $`r\lt m\le3r`$, since with just $r$ edges and a perfect matching the predicate is AND. Below weight $r$ it is zero and at weight $m$ it is one. Only the $`m-r\le2r\le d`$ weights from $r$ through $m-1$ need to be supplied.

For a universal middle interval set $N/2-r$ ignored bits high. For an arbitrary selection within the middle third, the ignored bits themselves allow [the gap filling of (3)](layers.md#paying-for-gaps) since $m=o(N)$. For a fixed target apply [the host restriction](caps.md#putting-the-control-inside-both-targets) and (3) starting at $`\ell=r`$. Clip the restricted output $H$ to

```math
(H\land[|x|\ge r])\lor[|x|\ge m].
```

This costs $`O(m^2)`$ gates including gap filling. It gives the whole seed exactly in the deterministic case and keeps the pointwise advantage in the random case. Hence $`2^{\lambda r}\le N^B+O(m^2)`$ in the first case. This first implies $`r=O(\log N)`$, then $`m^2=o(N^B)`$. The second term in either minimum defining $r$ cannot bind eventually, proving the deterministic bound.

In the random case restrict **before** sampling, so the [sampling proof](votes.md#positive-draws) needs only $`J=O((m+1)N^{2\beta})`$ draws. Use [Batcher's sorting network](https://doi.org/10.1145/1468075.1468121) for the final threshold. Each comparator is an AND and an OR, with zero padding to the next power of two and the cutoff taken at the original count. For the size estimate, merging two sorted binary lists by recursively merging their odd and even subsequences takes $`O(J\log(J+1))`$ comparators. The two merged one-counts differ by at most two, with the odd count larger or equal for descending lists. Interleaving thus leaves at most one adjacent inversion, repaired by comparing positions two and three, four and five, and so on. Sorting by recursive halving gives the extra log factor. The resulting exact size obeys

```math
2^{\lambda r}\le O\!\left(J(N^B+m^2+\log^2(J+1))\right).
```

This is polynomial in $N$, giving $`r=O(\log N)`$ first. Substitution leaves $`O((\log N)N^{B+2\beta})`$, proving the second estimate. Every prescribed interval and all the constants used in the restriction are fixed before the input and the draws. [tails.py](tails.py) checks placement, arbitrary behavior outside the promise and clipping for 233,280 cases. The coefficient estimates are hand proofs.

## Evidence and next decision

**Use the logarithmic test.** A family-specific attempt via complete weight layers must meet the universal question at the corresponding scale. Reopen for a common polynomial degree at one positive logarithmic coefficient, or for a rule that selects answers within a layer. Any claim of an exact NOT saving from such a rule must price that selection. A fresh check could test [the selected-layer transfer](layers.md) independently of sparse hardness, particularly the one-occurrence input labels and the unused-edge range for odd native orders.

**Verification.** Three pinned Lean 4.19.0 files check ten finite lemmas, as detailed in [layers](layers.md#checks-and-provenance), [caps](caps.md#external-inputs) and [votes](votes.md#verification). The three files returned only propositional extensionality, classical choice and quotient soundness at trust zero with warnings fatal. The circuit realizations, concentration and asymptotic transfers await independent review. No new external build or full formal proof is claimed. Run the following in the ticket directory, with `mathlib_project` pointing to a built project at Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
for file in layers caps tails votes
do
    python3 -B "$file.py" || exit 1
done
dir="$PWD"
(cd "$mathlib_project" && for file in Layers Caps Votes
do
    lake env lean --trust=0 -DwarningAsError=true "$dir/$file.lean" || exit 1
done)
```

**Attribution.** [Kardeş, v1, 30 November 2026](https://arxiv.org/abs/2612.00464) supplies the target, the compatibility-graph comparison and fixed-width baseline. The graph on [p. 8](https://arxiv.org/pdf/2612.00464v1#page=8) allows repeated input labels. The [p. 12 restriction](https://arxiv.org/pdf/2612.00464v1#page=12) uses a high-weight subcube for a different target. [Fathi, v1, 23 December 2026, p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240) asks the logarithmic question. Both are treated as external preprints. The [reviewed universal ceiling](https://github.com/amcnamara/research-complexity/blob/6daf13496888901b8adc74453c460763d0e28755/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check/review.md), [margin comparison](https://github.com/amcnamara/research-complexity/blob/3556959265758eadf9f1b580efc1b26075629f50/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-margins/review.md) and linked host and literal analyses predate this work. This ticket adds the fixed-target layer transfer, the local quantitative tests and the fixed-family probability comparison. The sparse and packed inputs are pinned separately in [caps](caps.md#external-inputs).

**Coverage.** I compared the published program index, semantic results, Lean source, the offline academic index and current web and arXiv results for monotone projections, sparse matching, clique negations and middle layers. Starting revision `e93b986580eac9cc8016c5acef6bf0d7d4d42fa0`. The academic search reported S2AG CS from 10 November 2026, Crossref links from July and arXiv metadata through 25 December. Some local vectors were stale. Citation checks under the Kardeş arXiv and DOI identifiers and Fathi's version DOI had incomplete coverage. The [live OpenAlex query](https://api.openalex.org/works?filter=cites:W7242030351) gave five Kardeş citations, including the two assignment records, Thompson, Xie and Fathi. The Fathi concept returned zero. Semantic Scholar throttled the incoming query. I read the indexed Fathi page, then confirmed that the [latest Zenodo version](https://zenodo.org/api/records/25582128/versions/latest) was v1 and its PDF matched the [indexed digest](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/metrics/2026-12-25-circuits/documents.tsv). No priority finding follows. Source work was interleaved with the proof and finite checks from 09:57 UTC, without a separately measured search duration.

The initial layer argument reached main at `8ae934dd6fc30795cd5a9b55945c6c917d483e9e` and the two-range estimate at `b03f74276f81e6e1d1985d2787419d966db3a1df`. The protected investigation ran from 09:56 UTC to the completed checks at 10:31 UTC on 26 December. The proof of the scoped obstruction permits early handback. This leaves the program’s conditional upper-bound question open.
