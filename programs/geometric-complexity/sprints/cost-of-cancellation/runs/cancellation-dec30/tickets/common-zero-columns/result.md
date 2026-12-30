# Reuse on the surviving columns of one edge

**Author candidate for numerical slack.** Even with both terms redesigned, a pair at counting cost must reuse a large independent set of coordinates on the mixed differences between a payload prefix and a free binary word. A tractable projection attains counting cost with all the outer traces and one residual lift. It loses a specific family of mixed prices. Whether the common factors can sustain the required reuse with **all** original prices is open.

[Separate statements](statement.md) · [Four tied columns](grid.md) · [Overlap](overlap.md) · [Weighted rows](payments.md) · [Tractable control](control.md) · [Conditional comparison](comparison.md)

## What is charged

Write $`D=n(n+1)/2`$. Take any real identity $`C_n+Q=R`$ for the full binary moment hull. Use one nonnegative table for the actual slacks of $R$ over all prices, with **one column per distinct sum** of a word and a point of $Q$. Width $b$ counts slots once. A lift with $b$ inequalities gives this table by LP duality, with free equations and possibly unbounded fibers. No upper bound on the size of a lift of $Q$ is assumed. A common summand, all preimages and all factors may change before the test. Tests use exact values, generic small refinements after the choice of representation, and no randomization by the representation.

Reserve linearly many free bits on the base of the one-edge join. A trace records the visible negative representatives winning at a boundary price. Delete every slot priced positively there. On the rectangle of winning words and trace members, those slots vanish individually.

1. [Equations (2)–(6)](grid.md) use four simultaneous ties. At a different price the alternating difference of their slacks gives the change in an array entry times the price step. The translate can lose at this price. Its entire deficit cancels. Thus at least $`rq\log_2 p`$ surviving slots mix category and free word on a grid of $r$ ordinary categories, $p$ references and $p+q$ free bits. All three sizes are linear in $n$. The same conclusion holds after joint deletion for a shared grid with a nonempty trace intersection.
2. [Equations (7)–(10)](overlap.md) give $`2^{\Omega(D\log D)}`$ distinct traces for polynomial $b$. At **each** original selector, take the category to be a long prefix length. At counting width, on every trace, $`\Omega(D\log D)`$ slots must each mix length and free word at $`\Omega(n)`$ selectors. In a separated family, fix one translate of a first trace. Selector refinements of a second trace price positively $`\Omega(D)`$ independent mixed readings of that first grid for each of a linear number of selectors. Those slots vanish on the corresponding refined grid of the second trace. The sum over selectors counts incidences.
3. [Equations (18)–(23)](payments.md) vary individual free pair prices while retaining all four ties. Use any signed realization of the resulting vector identities on the actual positive slots of each generic refinement. A slot pays for a selector and ordinary length if its contribution is nonzero on some difference between two arrays at the same item in that length. Average its number of paying pairs over uniform tag arrays and **any** distribution on the traces, giving $`\rho_s`$. For $t$ original selectors,

```math
 b\max_s\rho_s\ \ge\ tr(p-1)q=\Theta(n^4).
```

More strongly, if $`b=O(D\log D)`$, for every fixed $`0\lt\epsilon\lt1`$ almost every row under this distribution and a uniform selector requires $`\Omega(D\log D)`$ independent active coordinates **each** of load at least $`n^{2-\epsilon}`$. The order persists on the kernel of the visible moment map. This holds for every simultaneous reassignment, measuring loads after that choice. Even a point mass on one trace works. The high-load slots can depend on the distribution.

For an exact signed affine and binary maximum graph, or bounded absolute error on all real inputs by the homogeneous limit, use the [split with two inequalities per gate](payments.md#cost-interpretation) with $b=2G$ for $G$ physical maxima. Take the union of occurrences of the two slots per gate. This is a claim on the split, with no inference that an original signed adjoint is nonzero.

## Why the outer complexity cannot simply be added

[Equations (11)–(14)](control.md) give a sharp $`\Theta(D\log D)`$ example for a projection. It keeps the selector times every bit, three pair sums per component, $`2^{\Theta(D\log D)}`$ distinct traces and **all** numerical slacks and ties on that display. One residual lift per selector serves every outer pattern and translate. The construction couples two count distributions, expressing the lower and upper possible product moments with two relaxed sorts and restoring singles with two more.

Hold the selector and translate fixed. Cross prefix lengths $`a-1,a`$ with free bit values zero and one. Every projected price gives alternating difference zero. The original price $`-A_a x_j`$ gives slack difference one before scaling. This test survives arbitrary choices of lifted preimages. A redesign can restore **one** product by branching, so the obstruction is to that display alone.

[Equations (15)–(17)](comparison.md) isolate the missing interaction even with **all** free pair prices restored. Given an exact pair for the selector and free moment join, attach the outer components using translated selector masses. This costs $`O(D\log D)`$ extra inequalities on each side, preserves all displayed prices, and forces high trace entropy in the constructed negative term. Projection back costs nothing. The premise supplies the residual pair. Its size is unknown. All original word columns can also be included with exact support and projected ties on the stated primary-price region. The completion may have extra ambient winners. The [earlier tied parity transport](../tied-parity-cost/transport.md) at `c2bd3aac4a38a22a45be0fc449674805487c8973` needed a fractional switch repair on neighborhoods. Here the retained selector masses give distributivity at every projected price.

**First open step.** The tests require extensive reuse but do not yet bound it from above. To beat counting it would suffice to show that any putative counting-size pair admits a comparable-size representation and a simultaneous reassignment with $`o(D\log D)`$ high-load rank on a positive fraction of the tests. A maximum load $`o(n^2/\log n)`$ would also suffice. Test the compatibility of the actual nonnegative columns across the deletions in (10) and the price patches in (18). A rank calculation repeated on separate rectangles cannot do this. No unconditional improvement in width or gate count, uniform construction for the original family or class consequence is claimed.

## Dependencies and priority

The [marked-cover closeout](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md) at `53e6597f5975bad3daa67cf1296b5623b3c50b1d`, [boundary closeout](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) at `7ad261c2f6aa6f219a92d2ea76943ee7faabacf8` and [sprint comparison](../../../../PRIOR-ART.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb` distinguish common readings, face counts and numerical factors on a sum.

* The [visible chains](../../reports/2026-12-30-100827-visible-chains.md) at `afe712a79fcef49b23a46c522943143dcc62852c` supply the layout and the trace argument, adapted here with free bits. The latter uses [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), [journal](https://doi.org/10.1007/s00454-014-9655-9). The single-grid and weighted estimates need no trace count. [Trace payments](../../reports/2026-12-30-102327-trace-payments.md) at `c38645d3e7a95d4a134fa5a82727ecb4b049e023` and [trace directions](../../reports/2026-12-30-103827-trace-directions.md) at `0e3aa4bcd6daa1762d52dabdaf95ee99537e7a60` concern negative winners. Here (10) holds even at a single translate by varying the actual words.
* [Joint rank](../all-continuations/joint.md) at `276901fd1ba97248bca4a3ee77a43f2ca5226cac` and [signed splitting](../common-corrections/split.md) at `027f53c5f155e4444072032acf9da07f05779ed7` supply the basis counting methods. The added step realizes them on mixed columns of arbitrary nonnegative products, with an extra selector index and reassignment across traces. Only the scalar corollary uses the graph split related to [Hertrich and Loho, v4, Propositions 3.3 and 4.2](https://arxiv.org/pdf/2411.03006v4#page=12), [journal](https://doi.org/10.1137/25M180130X).
* [Sorting sources](control.md#a-hull-for-two-counts-and-their-product) include [Kaibel and Pashkovich, Proposition 5 and Theorem 4](https://doi.org/10.1007/978-3-642-20807-2_23) and [Goemans, Theorem 3](https://doi.org/10.1007/s10107-014-0757-1). Compare [Ayzenberg, Definition 3.1](https://arxiv.org/pdf/1301.4459v1#page=4), [journal](https://doi.org/10.1134/S008154381406008X), for scaled stochastic blocks. The comparison here keeps the original readings, allows overlapping outputs and applies the scaling to both terms of one identity.
* Ordinary product additivity in [Tiwary, Weltge and Zenklusen, Theorem 1](https://arxiv.org/pdf/1702.01959v1#page=1), [journal](https://doi.org/10.1016/j.ipl.2017.07.011), assumes a pyramid factor. [Liu, v2, Theorem 1](https://arxiv.org/pdf/2611.33631v2#page=2) reports unbounded savings for squares. Neither theorem gives a sum of charges across overlapping restrictions of the same lifted hull.

Search covered program and historical evidence, lexical and semantic matches on common factors, residual faces, cardinality lifts, composition and products, the academic graph and primary texts. Local snapshots included S2AG CS of 10 November 2026 with CS-to-CS citing coverage from 2020, July 2026 Crossref to arXiv links and metadata through 29 December. Both citation directions were tested under available preprint and publication identifiers. The local preprint graph returned 13, 8 and zero citing matches respectively for Kaibel–Weltge, Kaibel–Pashkovich and Tiwary et al., with no outgoing matches. Ayzenberg and Liu lacked usable local graph identifiers. No published Liu edition was identified. Public supplements and outstanding source requests leave edition and citation gaps. **Priority is open.**

## Verification

From the repository root run

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/common-zero-columns
for f in grid panels weights; do python3 -B "$t/$f.py" || exit; done
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Grid.lean")
```

* [Grid](grid.py) checked 12,960 scores, 81 arrays, 432 tied rectangles and 34,992 comparisons including 13,392 losses of the translate.
* [Panels](panels.py) checked 576 ordered templates, 144 separated, 1,728 words and 729 traces. It tested 525 tail pairs, 2,835 couplings and 18,375 relaxed reverse steps. The substitution test compared 36 and 60 generators over 729 prices with 307 joint ties.
* [Weights](weights.py) checked 90,720 scores and 26,244 vector identities. The abstract splitting example tested 256 partitions with 4,096 classes.
* [Lean 4.19.0](Grid.lean) verified the scalar tag difference, vanishing, four tied corners, decoding given the spanning implication, and the incidence sum. Each axiom list contains only `propext`, `Classical.choice` and `Quot.sound`. The geometry, basis extraction, asymptotics and full lifts remain written proofs. No independent verdict is included.
