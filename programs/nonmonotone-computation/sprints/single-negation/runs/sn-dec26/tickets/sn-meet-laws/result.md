# Covers for every law can still lose a fixed power

**SEPARATION · [Extract](../../../../../../OBLIGATIONS.md) · candidate.** The fixed-polynomial implication remains open. Under the [sparse matching premise of the fixed-loss review](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#where-the-exponent-comes-from), I get a fixed $`\rho\gt1`$ for which the following holds. For every fixed $`a\gt1`$ there are infinitely many lengths $m$ with a total nonconstant increasing bit $f$, a supplied one-NOT circuit of size $s$, and a cover budget $P$ such that

```math
\begin{aligned}
s+P&\le m^a,\qquad P=(1+o(1))s,\qquad
S_0(f)\ge m^{a\rho-o(1)},\\[0pt]
\forall\mu\quad&\exists C_\mu\ge f,\qquad
|C_\mu|\le P,\qquad
\Pr\left[C_\mu\left(\bigcap_{i=1}^{896}X_i\right)=0\right]
\ge 1-P^{-1/2}.
\end{aligned}
```

The law may be **any** law on rejects, including any law on maximal rejects. The $`X_i`$ are independent with that law. Each cover is positive. The source and all positive comparisons count binary AND and OR and every unary NOT once, including literal complements, with free inputs, wires, constants and sharing. Depth and redesign are unrestricted.

This gives $`S_0(f)/(s+P)\ge m^{a(\rho-1)-o(1)}`$ even at $`\epsilon=1/2`$. In particular no fixed polynomial in $m$ can multiply $`s+P`$ linearly and suffice for all sources. More generally $`O(m^b(s+P)^z)`$ fails for every fixed $b$ and $`z\lt\rho`$. Take $`a(\rho-z)\gt b`$. This leaves larger fixed powers available. The reviewed nearly quadratic exponent for ordinary deletion has **not** been established here under the extra law condition.

## Where the loss comes from

* [Prefix steps (1)–(6)](prefix.md) use unequal splits of the weight clips. A lower clip handles intersections that fall below the split. Otherwise a Hamming ball around a fixed reject suffices for half the mass. Counting shared restrictions bounds the cost of adding a short upper interval. This makes the lower clip expensive enough to pay for the ball at a step with a provable power loss. At the original budget $P=K$ the cover costs no more than the supplied source.
* [Removing heavy balls (7)–(10)](coupling.md#removing-heavy-balls) gives the stronger display above. Use the larger fixed $J$ there, $`\rho=(3/2)^{1/J}`$, $`P=K+\lceil K^{9/10}\rceil`$ and choose the padding length with this new $P$. Then $`s+P=(2+o(1))K`$. Two independent samples already suffice. Yet at this same price some law on maximal rejects makes **every** positive cover accept a single draw with probability tending to one.
* [Coupled laws (11)–(12)](coupling.md#an-exact-limit-for-each-fixed-conflict-graph) give a different answer. Under rejecting joins on conflicts and independence within each packing, the optimal minimum marginal acceptance tends on each fixed graph to an inclusion probability for random unions of disjoint cliques. It stays bounded away from zero at bounded degree. On a complete conflict between two groups of 32 copies the limit is between $`0.03547`$ and $`0.03548`$.
* [The packing cost (13)–(15)](packing.md) tests the [parent extraction](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/extraction.md#a-quantitative-implication-for-every-raw-circuit). For any simultaneous coupling on the two-verifier pattern, with $N$ public inputs and $`P\ge N`$, there are individual covers within budget for which the minimum yes probability $`\Lambda`$ of **any** marked private packing surviving with at most 31 omissions satisfies $`B\Lambda\le N(N+1)`$, where $B$ is separator size. The parent's necessary comparison therefore holds on these controls before assuming an intermediate-budget circuit. Slot-dependent laws are allowed. The individual covers need not be jointly realizable as cuts of a common circuit.

**Next decision.** A proof using these patterns would need information beyond the marginal price and the cover property of each cut. One concrete test is whether the small-survival choices can coexist as restrictions of one nested family of even and odd thresholds with a single paid gate budget. An affirmative structural simulation must account for the full circuit, including the guards. The present obstruction gives no such simulation.

## Quantifier checks

A **single** cover working for every law computes $f$ exactly by point masses and monotonicity. With separate covers and one draw, the [greedy bound](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/laws.md#what-exact-hardness-buys) costs at most $`\lceil(m+1)/\epsilon\rceil(P+1)`$. With separate covers and independent meets, the point-mass argument cannot assemble a common circuit at that cost.

The hypothesis also passes through positive substitutions. Suppose $`h=f\circ R`$ with a positive circuit of total cost $t$ computing the coordinates of $R$. For each rejecting $x$ of $h$, choose a maximal rejection $`y(x)\ge R(x)`$ of $f$. Push the given law forward by $y$ and pull its cover back by $R$. Since $`R(\bigcap_i x_i)\le\bigcap_i y(x_i)`$, this costs at most $`P+t`$ with the same rejection probability. In particular a free restriction to one tag tests the original hypothesis. The [uniform tag example](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/laws.md#a-fixed-law-counterexample) alone cannot certify it.

The source term matters. For even $m$ allow any table on weight $`m/2`$, clipped to zero below and one above. For any rejecting law, if no top-layer reject has mass over half, the threshold at $`m/2`$ rejects at least half the pair meets. Indeed a meet at that weight requires the same top word twice. Otherwise use the clause excluding all subwords of the heavy reject. These covers cost $`O(m^2)`$. There are $`2^{\binom{m}{m/2}}`$ such functions versus at most $`2^{O((r+1)\log(m+r+2))}`$ ordinary circuits of size at most $r$, by recording each gate and its predecessors. Thus some tables need exponential size even with unrestricted NOTs. This cheap-cover comparison alone says nothing about an affordable source.

## Evidence and priority

* [Fathi v1, Lemma 29 and Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) use weight bisection and three positive cuts. I read the indexed text corresponding to the [PDF manifest](https://github.com/amcnamara/research-complexity/blob/9f5c64745ac45eeb9dc2031bb00307cb5daa2ed9/metrics/2026-12-25-circuits/documents.tsv) when the live PDF was unavailable. The fixed-loss review compares logarithms. Here the prefix increment also has an upper bound, so the **actual** prior cost pays for the law-dependent clauses. The [shared interval estimate](https://github.com/amcnamara/research-complexity/blob/f65a639bdca7329e36db65864ec498546f1fff43/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/bands.md#positive-circuits-for-intervals) already counts subsets. I used only that elementary size idea and the reviewed [degree-three matching input](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L107). I checked its statement and did not rebuild the external library.
* [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give interval simulation and fixed savings from a logarithmic allowance. [Cslib's adjacent transfer](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.lean#L18-L28) permits a decrease at the attached controls. Neither comparison supplies this increasing one-NOT conclusion with covers. [Shearer's measure as given by Temmel, (8)–(9)](https://arxiv.org/pdf/1105.1683#page=5) supplies the independent-set case of the lower coupling.
* I searched the program, history and paper indexes for rejection laws, independent intersections, shared weight intervals and dependent sampling, and checked primary statements. The local history vectors were stale. The academic graph included S2AG CS dated November 10, 2026, July Crossref links, arXiv metadata through December 25 and selected updates. I checked available citations and references for Kardeş, Fathi, the matching preprint and STOC identifiers and both Temmel identifiers. Gaps include no Fathi identifier match and no resolved S2AG citations for Temmel or Kardeş. Priority and independent review are open.

## Replay

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Meet.lean" &&
 "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Packing.lean")
```

[Meet.lean](Meet.lean) proves the meet and path radii and the endpoint update from the child count inequalities. [Packing.lean](Packing.lean) proves the deletion and weighted product bound for antichains with integer weights and the two-group omission test. Lean 4.19.0 reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. Probability, asymptotic selection, the graph application and circuit costs remain hand proofs or cited inputs.

[checks.py](checks.py) tests 197 monotone tables, 2,765 intervals, 1,821 splits, 747 projected antichains, 2,715 laws with 25,610 ordered pairs, and 32,768 inclusion probabilities on 1,024 graphs. It verifies the bracket in (12) by rational arithmetic. These checks concern finite instances.
