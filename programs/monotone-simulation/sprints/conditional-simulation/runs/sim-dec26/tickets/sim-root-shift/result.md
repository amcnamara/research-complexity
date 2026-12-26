# A hard common shift would require many nearby K3 images

**ROOT · family · conditional necessary condition.** The general separation question remains open. I can eliminate the large-shift case if the same-size minimal images satisfy the packing bound below. Without that additional bound, failure of the rank forces hard laws in which almost the entire deletion is the **same set of actual positions** on both answers. They also share almost an entire minimal image. The changed portion must admit many widely separated completions in the same fixed pattern of the joint trace.

## Premises and decision

Use the [exact K3 seed and supplier](shift.md#conventions-and-precise-statement) of [ROOT at 1457328a3](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#conditional-statement). Assume ordinary K3 size $`n^A`$ at all sufficiently large lengths. Write $`L=\log_2 n`$, $m$ for the least prime at least $`L^2(\log_2 L)^3`$, and keep the given $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$. A minimal true word of the seed $h$ is an inclusion-minimal eligible image of a polynomial of degree less than $c$ on the first $k$ field points, with at least $k/2$ distinct values. The **additional** polynomial positive supplier has one ideal clipped child of span $`s=r-1`$, $`r=\Theta(L)`$. All low true and upper false tests hold universally. The deletion and head may read the address. No upper bound on displacement is assumed.

A sufficient extra condition is the following. For fixed $`P,D`$, in every sufficiently large seed, around every minimal image of size $`\ell`$, suppose that among minimal images of the same size at Hamming distance $`t\gt DL`$, at most $`2^{Pt}`$ can have pairwise distances greater than $t/4$. Then there is **one** rank of width $`O(m/L)`$ with all cuts of $`2\rho+h`$ positive at one polynomial price. It suffices to test distances through $`2\eta\ell`$ for any fixed $`0\lt\eta\lt1/2`$.

If the rank fails, take successively stronger fixed prices. This gives a sequence of lengths and common trace patterns with a minimal image of size $`\ell`$ and a packing of $N$ other minimal images of size $`\ell`$ at a common distance $t$ from it, with

```math
 L=o(t),\qquad t=o(\ell),\qquad t=o(\log_2 N),
 \qquad \text{pairwise distances greater than }t/4 .
```

See [the precise quantifiers in (11)–(12)](sphere.md). They hold inside a projection of one first restricted promise. Some alternatives can be outside the support of the final laws. The sequence uses a diagonal choice of lengths. Each sufficient condition uses fixed constants.

## What the joint test charges

| Step | Result and cost |
|---|---|
| [Two traces and the minimal word](shift.md#why-passing-to-a-minimal-support-costs-no-extra-gap) | Replay the same supplier after the common low query. A minimal true subset of the fresh terminal persists throughout that replay, so the negative terminal exceeds it by at most $s$. Add this subset on positives as a proof device. After gluing, feed the actual terminal word into that input on both sides, using positivity. Charge the original and new traces, both separate endpoints, all unary comparisons and both guard bounds. |
| [Fixing a common pattern](blocks.md) | On $`O(L)`$ blocks additive labels distinguish nonnegative count increments of total at most $r$ at polynomial cost. Positive subset tables recover the exact baseline and both signs of stable bits. The all-length ordinary restriction pays for selecting a positive circuit description using those signs, including the universal correctness test over the promise. Charge the positive evaluator too. This permits more than polynomially many common patterns. |
| [Common losses and mixed tests (5)–(10)](shift.md#fixing-the-joint-pattern-and-charging-the-wires) | For any fixed small $`\eta`$ one can fix seven words outside $`\eta m`$ positions, including at least a $`1-\eta`$ fraction of both the minimal image and the positive loss. This loss is at least $`p/(2(r+1))`$ at a dense start $p$. The sum of blockwise minimum increments exceeds the short-band span. Formula (10) also tests individual deletion events on a given pair without free conditioning. |
| [Two guards](near.md) | Two applications of the coloured comparison give directed tests of balls of radius $e$ around arbitrary centres at price $`2^{O(e+r+1)}\mathrm{poly}(m,S)`$ for ordinary seed size $S$. Hence at any fixed $`e=O(L)`$ a polynomial cover of either side suffices. |
| [From distance to packing](sphere.md#avoiding-infrequent-changes) | A polynomial list of partitions avoids infrequently hidden changes. Testing frequencies uses ordinary membership predicates. It never enumerates a potentially enormous packing. Two further charged block transfers suffice. |

At a requested polynomial price the new laws defeat **all** positive tests of the joint tuple to any prescribed inverse-polynomial directed advantage. This statement is conditional on rank failure. In the opposite direction a uniform advantage on the reduced promises yields exact separators by finite voting, followed by the charged gluing. The argument replaces laws. It gives no free conditioning of the original distributions.

## Limits and next decision

The [coordinate control](shift.md#a-genuinely-varying-coordinate-control) has a genuine address-dependent change and loses a large common set. A wire separates it. The [threshold control](sphere.md#feasibility-controls) admits rapid local packing growth with the same displacement and has a cheap positive counter. The controls concern other increasing bits. For the actual seed, a reflected quadratic gives a minimal image of the least allowed size. Neither the geometric upper bound nor such hard laws have been established there.

**Next test.** Bound the number of separated same-size completions of a common core in (11), especially at distances growing faster than $L$ but smaller than the image size by a growing factor. An exponential bound in the distance, uniform in the centre, suffices under the stated supplier. The crude count $`m^c=2^{O(k)}`$ misses this scale. An independent audit of the selector in [the block argument](blocks.md#choosing-among-more-than-polynomially-many-contexts) should check the signed inputs and the order of exponents. No further assignment has been issued.

Ordinary K3 size has not supplied the positive step. Even a successful geometric bound would still require that step here. The [previous application to the root](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/result.md#one-exponent-and-application-to-the-root) would then give $`O(n/L)`$ tree rank levels. A native HALF-CLIQUE budget is separate. This result changes no unconditional NOT bound.

## Attribution and verification

* [Kardeş v1, Section 3, Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=6) supplies the exact family. [Cavalar, Kumar and Rossman v2, Section 2](https://arxiv.org/pdf/2012.03883v2#page=8) treats the polynomial images in the monotone lower bound. [Fathi v1, (6), p. 8](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) gives the rank convention. This argument buys all cuts together. I matched the Kardeş and Fathi PDFs to the [recorded checksums](https://github.com/amcnamara/research-complexity/blob/1ab3c05579bf27d0278ff0c39805a40fb34cb174/metrics/2026-12-25-circuits/documents.tsv).
* [Artsemyeu, Hexagon 2612.06086v1, Theorem 1.6(ii), Section 5](https://hexagonmath.org/pdf/2612.06086#page=4) and [SparseWindow at 377e003c2](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L763-L810) supply the one-sided colouring. I matched the paper against the [December source audit](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/sources.md). Here the second application preserves the signs removed by the first, with different guards on the two sides. [Valiant 1986](https://doi.org/10.1137/0215037) gives the classical single-weight comparison.
* The [graph restriction](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#direct-restrictions-at-length-n), [short bands](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) and [initial large-shift argument](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md) are earlier ROOT work. [SYNTH (3)–(4)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#positive-tests-and-implications) supplies the implication from directed advantages and the two-domain gluing. The block labels, choice of one hard pattern through the charged selector, persistence of a terminal minimal image through the second trace, and the local packing implication are deductions here.
* Priority is open. I compared the public program and history indexes, semantic results, formal source, [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and current external texts for sparse bands, slice functions, positive comparisons, polynomial images and count profiles. Citation and reference checks included the Kardeş preprint and DOI form, Valiant's DOI, both identifiers for Cavalar, Kumar and Rossman, and the Fathi version DOI. The 10 November 2026 S2AG CS subset has incomplete references and citing years from 2020. Crossref links are from July 2026, with arXiv additions through 25 December. The recent Kardeş and Fathi identifiers lacked local S2AG matches. The Artsemyeu identifier belongs to Hexagon. The similarly numbered arXiv item is unrelated. No independent review of these deductions is claimed.

Run from the checkout root.

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift
for f in blocks near shift sphere
do
  python3 -B "$p/$f.py" || exit 1
done
for f in Blocks Near Shift Sphere
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/$f.lean") || exit 1
done
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

The four finite replays check positive feasibility tables, pairs of opposite colour passes, local endpoints and witness payments, frequency choices and the two easy controls. The four Lean 4.19.0 files check 20 local lemmas. Axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The selection argument, circuit bounds, asymptotic probability estimates, quantifiers and full application remain hand proofs.

Intermediate publications were `33c4c7a58ada7b8c78f9846fb5d3a37fa62c77dd` for the block transfer, `b41a6f1b9cb830ed369e139c620fa7fb5bbbfdc2` for the ball guards, `c91ade8417dd2991584868c008cfcd93d5366fbf` for fixed common losses and `f2418c9dc29178c75dc6504f73d20618bd85dae6` for the sphere test.
