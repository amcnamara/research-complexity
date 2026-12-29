# Four positions and the cost of a fixed nonlinear readout

**Candidate for the circuit obligation.** On one ordered locality-two print, every signed target on up to four free digit positions is forced by a unique endpoint. Together with the earlier full-field products this forces at least $`(3+1/330-o(1))N`$ binary gates when each digit enters through its own control mask and the resulting word feeds a fixed circuit with a sublinear number of outputs for a control-dependent decoder. The fixed circuit can have arbitrary nonlinear gates, connections and reuse. The unrestricted gain above three remains open.

## What changed

[Controls and replay](controls.md) put all the targets on the same $`M=N-o(N)`$ data bits under the same print convention as the [earlier joint tests](https://github.com/amcnamara/research-complexity/blob/9dd3039b1491e82a0b8e3670df536b68a3a0cad0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-beyond-three/products.md). Each setting leaves every data digit free. All assignments are unique instances. Both the unique and common-colour separator must therefore answer them correctly, regardless of free answers elsewhere. There is no error allowance or randomization.

The previous circuit with row ORs and column XORs interleaves all the selected bits at cost $`3M+o(N)`$ on triples and products. Four active positions can hide two actual flips there. The new signed targets distinguish those pairs as well as four actual flips. The [separate sparse circuit](https://github.com/amcnamara/research-complexity/blob/9dd3039b1491e82a0b8e3670df536b68a3a0cad0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-beyond-three/pack.md) already accommodates four positions without the large products.

[The count](count.md) rules out **all** replacements in the following class. For every digit take one physical AND-type gate with a control-only other operand, allowing either fixed polarity. Form $s$ bits in any binary circuit on these masks and constants. Allow the decoder to use those bits and every other printed control, with unlimited extra gates. For total physical cost $G$,

```math
G\ge 3M+\frac{M-135s}{330}-2s.
```

The proof charges the actual split wires and binary input slots once. No crossing surcharge, disjoint placement, affine interface or recovery of an entire selected field is assumed. The early cut uses four-input injectivity derived from the separately addressed targets. A formula analysis then forces conditional affine dependence on a surviving graph. A small subgraph with more edges than vertices contradicts one printed product.

**Necessary condition on a full separator.** At $`3N+o(N)`$ cost, every such physical factorization must send at least $`M/795-o(M)`$ bits to the decoder. The same conclusion holds with $`o(M)`$ free raw bypasses. Thus a separator at this cost must either lack this factorization or retain linear width in it. For unrestricted circuits the [previous candidate](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/projection.md) of $`3M-13`$ still applies by restriction. No strict unconditional improvement is claimed.

## First incomplete step

An arbitrary circuit may send raw digits to several gates, enable one digit using other data, change its mixing operations by the sign controls or send many intermediate bits directly into later control-dependent gates. The common four-input subcube at the start of the proof need not survive. A different circuit for each target can compress its answer to one bit. A physical separator still pays for sharing all such operations, but the proof here gives no conversion to fixed mixing with sublinear output at sublinear extra cost. Neither a proof for all such designs nor a common $`3N+o(N)`$ implementation of the enlarged family was obtained. There is no conclusion about superpolynomial growth.

## Exposure, comparison and verification

I authored the [preceding comparison](https://github.com/amcnamara/research-complexity/blob/9dd3039b1491e82a0b8e3670df536b68a3a0cad0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-beyond-three/result.md) and [joint triple analysis](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/result.md). Before fresh comparisons I expected a different aggregation could still attain three and proposed testing actual sharing beyond the particular line collision. The later restricted count builds on the [earlier cut with owners](https://github.com/amcnamara/research-complexity/blob/9dd3039b1491e82a0b8e3670df536b68a3a0cad0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-beyond-three/cut.md), which assumed recovery on much larger sets. Here the small cuts use at most four inputs. The new step treats arbitrary shared gates in the fixed circuit via blocking and conditional affinity. This is a candidate derivation with no independent verification.

I searched the local semantic and program indexes for shared masks, parity and elimination. The local graph reported stale results. I consulted the offline academic title index for gate elimination, cycle codes, disjunct matrices and superconcentrators. Its S2AG CS v2 snapshot is dated 10 November 2026 with citing years from 2020, arXiv 316 through 25 December and Crossref to arXiv from July 2026. For cycle incidence and prior two-sided citation coverage see the [earlier source comparison](https://github.com/amcnamara/research-complexity/blob/9dd3039b1491e82a0b8e3670df536b68a3a0cad0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-beyond-three/result.md#exposure-related-work-and-scope-of-the-comparison). The [Mishra and Santhanam abstract](https://eccc.weizmann.ac.il/report/2026/260/) concerns explicit functions via gate elimination. The [affine disperser bound, Theorem 4.1](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Complexity/AffineDisperser.html) does not directly apply here. Fix a projection control and that digit to obtain a constant affine cube of dimension $`M-1`$ in any completion. The revision download was unavailable on this pass. The fresh literature and citation comparison is incomplete. Priority is open.

[controls.py](controls.py) checks 1,280 scaled prints and both ambiguous pairs using pinned earlier sources. Replay from the checkout root.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-four-controls
python3 -B -Werror "$d/controls.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The equations for every large width, all graph reductions, the conditional affine argument and the cost inequalities are hand proofs. There is no new Lean verification of this count or computational verification of the unrestricted claim. Work was closed during the requested early wind-down.
