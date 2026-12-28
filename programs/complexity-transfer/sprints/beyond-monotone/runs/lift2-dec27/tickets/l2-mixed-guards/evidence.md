# GLOBAL · Mixing count thresholds with signed decision lists

**Answer for the circuit obligation.** Yes, for all $`0\lt\epsilon\lt1/4`$. Take the same four-regular family, first-core singleton charge, $`P=16v`$ ports at every sufficiently large order, two full closures and size $`s\le P^8`$ with $k$ physical NOTs, $`Q=2^k=o(P)`$. Choose a subset-count threshold or a polynomial-size signed decision list independently at each NOT-input prefix. Agreement is required only on the promised words reaching that prefix, on both signs. No gate is supplied by this description.

The [common projection proof](proof.md) gives **one wire map per matrix and interval**. This map preserves signs on the entire source cube. On the interval the whole transcript is constant. Consequently one comparison gives

```math
 H(n,d)\le s,\qquad n=\lfloor P^\epsilon\rfloor,\qquad
 d=\min\{n+1,\lfloor cv/Q\rfloor\}
```

for sufficiently small fixed $`c\gt0`$, with no loss in the price of the original gates. The tied transcript even lets the cut output alone cost at most $s-k$. The graph needs only its stated expansion, degree and charge properties here. The three premises used to get separate monotone hardness in the shallow-prefix ticket are unnecessary for this structural implication.

## The interaction

The [earliest-rule test](channels.md#why-fixing-the-first-attainable-rule-can-fail) can exhaust a direct OR group. That example is a producer on one placement. It gives no obstruction for every map or saving for a complete separator. The [new channels](channels.md#turning-surviving-positions-into-optional-coefficients) use balanced restrictions and random binary columns instead. Each useful channel has a particular surviving port that changes a coefficient's availability by itself. Private reserves can stay fixed. The probability calculation for these ports and the calculation for the short trees use different exposure orders of the same draws.

A signed list is a depth-three description. After switching, avoid all sites probed on the reference paths of the shallow tests. No positive or negative word in the window then changes a reached list answer. The remaining sites match the late threshold memberships and permit slack at the early thresholds. A single random order of external pads keeps the number of list specializations polynomial. It also allows the forward and reverse waiting-time estimates without a charge for each list node. No switched wire, later dummy activation or fresh copy is needed after the reference is chosen.

## Quantitative extension

There is room for growing description depth. Keep the polynomial total size bound over prefixes and let the non-threshold descriptions have depth $`h\le\eta\log P/\log\log P`$, with fixed $`\eta\gt0`$. The result still holds when

```math
 2\epsilon+3\eta\lt1/2.
```

Indeed $`W=O(\log P)`$ still suffices after specializing all pad settings. The per-gate tail in (1) and union bound are unchanged, since there are polynomially many gates in total. Now (2) gives $`B\le P^{\eta+o(1)}`$, so $`rB\le P^{\eta+o(1)}`$. For $`2\epsilon+\eta\lt\gamma\lt1/2-2\eta`$ each path cell in each class supplies at least $`P^{\gamma-2\epsilon-o(1)}`$ candidates. With probability tending to one, all such classes have $`P^{\gamma-2\epsilon-\eta-o(1)}`$ or more usable sites. This beats $kW$. The tail argument in [the channel lemma](channels.md) requires the mean to grow polynomially, as it does here. The guest size is at most $`P^{\gamma+2\eta+o(1)}`$. Choose $`\gamma+2\eta\lt\lambda\lt1-\gamma-2\eta`$ for the tile construction. Safety still costs at most $`P2^{-r}`$ in failure probability, and the pad price (6) is unchanged. This is a sufficient range, with no optimality claim.

## Assumptions, prior art and limits

* The [common-cut conditional exit proof](https://github.com/amcnamara/research-complexity/blob/9a8c4ba9d6068d3a6d93e9da072637ac276f52c0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-common-cut/prefix.md) allows unrelated subset thresholds and some arbitrary exceptions. Charging every list as exceptional would require its number to satisfy a power bound below the square root in (11) there. Here even all nodes may use lists. This result does not subsume its general score and exception hypotheses.
* Credit [sn-weight-redesign, (23)](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-weight-redesign/signed.md) for balanced switching and term recovery, and [its layer argument](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-weight-redesign/layers.md) for composition of successive restrictions. [Carmosino, Hoover, Impagliazzo, Kabanets and Kolokolova, ICALP 2021, Definition 9 and Lemmas 10 and 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol198-icalp2021/LIPIcs.ICALP.2021.44/LIPIcs.ICALP.2021.44.pdf#page=5) use a one-star-per-block restriction with unrestricted fixed bits. The exact number of fixed ones in (3) here comes from the balanced version. Neither earlier restriction gives the dispersed, single-port changes on its own.
* [The shallow-prefix result](https://github.com/amcnamara/research-complexity/blob/24b928064313c9f8e30e5e94afe55a916f64afd0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shallow-front/proof.md) keeps a common prefix on positives of hard blocks. Its tilted law permits several survivors per group. See [the requested comparison](balanced.md) for the distinct single-survivor version and its sharper bound on that earlier question. Here both signs require agreement on the same data substitution, the auxiliary tree is needed down to its last level, and activating one variable at several unrelated ports would spoil the subset-count estimate.
* [Amireddy, Jayasurya and Sarma, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) pass from negations to monotone decision queries. [Lovett, Wu and Zhang, v2, Theorem 1.1](https://arxiv.org/pdf/1909.10658v2#page=2) give approximation of width-bounded lists by shorter lists. The present test is exact on a chosen window, allows long terms, and can interleave threshold tests at arbitrary nodes. [Sheshadri, v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) and [Nunley, v1, section 11](https://hexagonmath.org/pdf/2612.04373v1#page=18) give related transcript comparisons. The one-cut cost follows directly as in the earlier ticket.
* Program and historical searches used balanced switching, signed term recovery, binary span permissions and mixed decision lists. The historical index flagged staleness. Paper vectors led to the decision-list compression comparison. Title and both-direction citation checks included DOI `10.4230/LIPIcs.ICALP.2021.44` and the linked arXiv `1909.10658` and DOI `10.1145/3357713.3384241`. The former showed 24 references and three citations in S2AG, the latter five citations and no indexed references there. The academic snapshot reports S2AG CS v2 2026-11-10 with CS-to-CS citing years from 2020, abstracts from 2018, arXiv changes through 2026-12-25 and Crossref-to-arXiv 2026-07. Coverage is partial, and priority remains open.

For arbitrary deep producers the first missing premise is a simultaneous bound on the sites that must be avoided to keep their reached values at the chosen reference, or an alternative way to pay for the discrepancies. A polynomial binary circuit may have no short decision path under (2). One concrete next test is whether a reached producer with a single count threshold **inside** a shallow description admits a common choice of the few support memberships to match and the sites to avoid. This changes the node hypothesis. The present result alone gives neither an unrestricted negation lower bound nor a separator with growing savings.

## Reproduction

From the root use the pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
t=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-mixed-guards
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Mixed.lean")
python3 -B "$t/checks.py"
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

[Mixed.lean](Mixed.lean) checks the pivot from the coset condition, injective site selection outside all probes, exact tree replay, score displacement and induction through a mixture of prefix-dependent comparisons and tree tests. In `tolerated` take zero slack on sparse supports. Printed axioms for `pivot` are empty, for `replay` are `propext` and `Quot.sound`, and for the remaining three are `propext`, `Classical.choice` and `Quot.sound`. The witness distribution, probability tails, affine routing and the conversion from a physical circuit are hand proofs.

[checks.py](checks.py) verifies all 1,296 histories of two triple stages and the failure of final uniformity for fixed partitions. By exact enumeration aggregated by column span, unsafe probabilities in dimensions four and six are $`45/256`$ and $`27349/262144`$. Conditional on survival the respective usable probabilities are $`21/128`$ and $`9765/65536`$. It checks the direct OR group through size six. Finally it enumerates every order of eight pads on a small synthetic mixture of two count tests and two signed lists. The centered early threshold with the three-hit margin excludes every middle index. With thresholds shifted to exercise the two directions, all 332,640 protected window words agree with the reference. Excluded indices show 90,720 mismatches in those two cases. These are finite tests of the components. They do not simulate an asymptotic expander or an entire separator.
