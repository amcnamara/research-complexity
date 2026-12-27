# Strict improvement on polynomial support

**Yes.** With polynomial support and polynomial maximum joint size, the universal strict improvement in this ticket is equivalent to polynomial exact elimination of the last NOT. This holds for **arbitrary real probabilities**, without a bound on their common denominator or a quantitative success margin. This is a candidate equivalence for [reuse](../../../../../../OBLIGATIONS.md). Neither universal simulation is assumed to exist.

## Statement

Consider one increasing bit $`f(v)=H(v,\neg G(v))`$ on the full $N$-cube. Count the $B$ binary AND and OR gates of positive $H,G$ jointly, plus one shared NOT. At each pivot $`H(v,0)=0,H(v,1)=1`$, test any pair of raw positions by replacing only those bits with the indicators of zero in the corresponding signals of a common positive vector. Success means the supplied guard agrees before and after the replacement. Count every binary producer in the vector once, allowing arbitrary redesign, unrestricted nonuniform DAGs, free inputs, constants, wires, sharing and fan-out.

The hypothesis is one law per source, independent of the input and pair, for every sufficiently long source. Both the number of distinct vectors and the maximum size of a draw must be bounded by a fixed polynomial in $`N+B+1`$. Require success strictly above

```math
b_N=\frac12+\frac{\lfloor N^2/4\rfloor}{N(N-1)}
```

at each individual pivot and pair. Count all raw inputs including data and controls. The conclusion is a positive circuit for the exact answer on the original cube, of size bounded by one fixed polynomial in the original size and length. Conversely broadcasting that answer is a perfect one-atom law.

## What removes the margin requirement

The [counted-input result](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/deletion.md#predicting-on-the-original-input) subtracts a small additive term from the gain in its expectation bound. Even two cheap atoms can have a smaller gain. The assignment suggested excluding rare marks by sampling projections, preserving the slack in the count, then using a weighted threshold per block and amplification. This proof uses one projection per signed pair, thresholds on individual pairs, and a final AND.

1. **One common block.** Above any fixed seed word and for a fixed vector, classify the two signs at each position by their true marking probabilities. Independently sample the parent projections once per signed pair. Across the partners of a position, the realized minority marks rarely exceed the number of partners with appreciable weight. Enough preferred marks are missing across the opposite part to cover those minority marks. [Equations (1)–(6)](block.md) show that the realized total coverage across both signs divided by $`2\binom N2`$ is at most $`b_N`$ **exactly**, except with probability at most $`2tN^2e^{-\ell/256}`$ for any one of the $t$ atoms to violate the bound. This is a simultaneous statement about a fixed support, and $`\ell`$ is the label length.
2. **Test each pair.** Compute the [weighted positive OR test (9)](decision.md#an-and-of-pair-tests) using all atoms at each sampled positive projection. A low guard pivot passes every such cut on every block. At a high guard pivot the weighted negative coverage strictly exceeds $`b_N`$ on every pair. Thus on a good block some positive cut must fail. The error probability controls whether a block is good. The sign comparison itself has no additive loss.
3. **Return one positive wire.** [The weighted cut](threshold.md) uses $`O(t^2\log^3(2t))`$ binary gates with no real arithmetic in the circuit. Choose $`\ell`$ logarithmic to make the block error at most one quarter. The AND of $`n+1`$ independent blocks can be fixed correct simultaneously on all pivots of an $n$-input seed. Substitute that bit for all uses of the NOT output. [Equation (12)](decision.md#joint-cost-and-fixing-the-blocks) gives the full price, including every copy of every vector. The lifted length and source size are polynomial in the seed parameters.

## Controls

| Conditions at strict success | Result |
|---|---|
| Polynomial support and polynomial maximum, arbitrary real masses | Equivalent to exact polynomial deletion by the argument above. |
| Polynomial support and polynomial mean only | [Always possible](controls.md#polynomial-support-with-only-a-mean-budget) with at most $`N(N-1)+1`$ atoms by a rare exact vector. Truncation leaves an inverse-margin price. |
| Polynomial maximum, unrestricted support | [Always possible](controls.md#maximum-cost-with-unrestricted-support) by shared minterm and clause corrections. |
| Exact equality allowed at $`b_N`$ | Compressed balanced partitions are unconditional at polynomial maximum and polynomial support. |

The last two success constructions do not separate circuit classes. In [the family (16)](controls.md#exponential-support-is-necessary-for-this-correction-rule), even an arbitrary reweighting of the partition vectors with polynomially many minterm and clause corrections per draw needs exponential support to improve strictly. Broadcasting a different positive circuit solves the same instances cheaply.

**First missing decision.** Construct the required laws at both polynomial bounds for every source, or obstruct all such laws under arbitrary redesign. A narrower test is whether a strict improvement can use polynomially many draws combining several partitions inside a single vector while preserving individual moves. A union of polynomially many individual minterm corrections is already covered by (18).


## Checks

Replay from the repository root using Python 3.10 or later and the pinned Lean 4.19.0 toolchain.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-real-support
python3 -B "$d/controls.py"
python3 -B "$d/vote.py"
(
  cd lean || exit 1
  for file in Ceiling Vote
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
```

* [Ceiling.lean](Ceiling.lean) checks (5) from the realized count premises, the Boolean pair charge, and the aggregate balanced and skew bounds from the summed inequalities. [Vote.lean](Vote.lean) checks switching the two finite sums, the contradiction giving rejection in (10), and combination over blocks. Use entries $`w_j U_{ej}`$ and $`w_j W_{ej}`$, credit $`2Qb_Nw_j`$ and cut $`b_N`$. The ordered sum laws are explicit premises valid over the reals. All printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`.
* [vote.py](vote.py) checks simultaneous balanced equality at lengths 3–14, three exact weight choices around the cut for three inputs, and 1,536 carry comparisons with large integer weights. Among 750,141 cases of three rows with at most five covered signed pairs each at length three, no table passes all strict cuts on both signs. The cases include exact ties and irrational perturbations of size $`\sqrt2/(6\cdot2^{160})`$. These are algebraic checks of the vote given the ceiling, independent of the asymptotic sampling hypotheses.
* [controls.py](controls.py) checks critical word counts and partition hazards in (16)–(18) for $`r=3,\ldots,64`$. It also checks 21,440 orientation cases at lengths 24, 32, 40 and 48, using one critical word of each sign per pair and all four endpoint choices. At 64 inputs the smallest actual family has 1,998,561,146,400 words.

The probability estimates, use of the parent projections, whole-circuit construction and size bounds, integer representation and asymptotic conclusions are hand proofs. No independent verdict is claimed. First review targets are the use of fixed parts before (4), the joint event for all atoms in (6), and the strict cut at (9) when the margin is smaller than the block failure probability.


## Comparisons and priority

* [The counted-input source](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/result.md) provides both projections on all coordinates, the conditional order bound and the slack estimate before rounding. The assignment supplied the empirical-block idea. The new steps are concentration across partners with one projection per signed pair, the exact ceiling with simultaneous control of the support, and one-sided extraction using only positive pair tests.
* [The four-position result](https://github.com/amcnamara/research-complexity/blob/68d862fbb9f14c33482534bfa714cb8c1caa25df/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-random-pairs/support.md#arbitrarily-small-excess-on-few-atoms) already handles real weights at strict success for a fixed set of six pairs using a deterministic score. [The all-pairs result](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/calibration.md) gives the minterm control. [The slack comparison](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/result.md) instead concerns randomized decisions with one NOT on a disjunction and a price involving the reciprocal gain. Here the draw has no NOT and must supply the signals jointly before testing a pair.
* The integer weight and carry methods are standard. See the [Muroga theorem documentation](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/WeightedThreshold/Muroga.html), [Beimel and Weinreb, §2 and Theorem 2.5](https://www.cs.bgu.ac.il/~beimel/Papers/monoCCC.pdf#page=3) and [their journal treatment](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=4). [The implementation note](threshold.md) spells out nonnegativity and prices the sort. The Cslib documentation was read without rebuilding the external development.
* [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) addresses fixed savings near logarithmically many NOTs and [Corollary 6.4](https://arxiv.org/pdf/2612.00464v1#page=14) the separate class threshold. The [Cslib adjacent-budget attachment](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.lean#L18-L29) permits an output that need not be increasing. This ticket only addresses the last deletion for a total increasing output.
* **Priority is open.** Searches covered the program and shared semantic index, academic titles, references and citations, and external sources under real weights, strict success, polynomial support and monotone weighted thresholds. The partial S2AG CS v2 snapshot is dated 10 November 2026 with citing years from 2020 and abstracts from 2018. Crossref to arXiv data extend through July 2026 and arXiv metadata through 25 December 2026. The [conference](https://doi.org/10.1109/CCC.2005.12) and [journal](https://doi.org/10.1016/j.ipl.2005.09.008) threshold identifiers gave one and twelve incoming S2AG edges respectively and zero outgoing. The two texts were checked separately. Local coverage is incomplete.
