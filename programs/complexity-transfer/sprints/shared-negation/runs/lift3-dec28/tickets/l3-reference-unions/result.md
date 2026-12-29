# From moving references to one decision

**PRIOR · compare · candidate.** Joint compatibility extends the near-linear construction to exponentially many exterior choices. The resulting interval circuit handles a restriction of the actual residual. **The first missing condition is simultaneous coverage when adjacent ambiguous sites carry coupled choices on large regions.** Even when the successful row is a union of short paths, the graph of possible choices can encode an arbitrary sparse binary span instance. Bounding ambiguity before joining the choices has a provable obstruction. The unrestricted upper and lower endpoints remain open.

Keep the [ordered Lift2 graph, original alphabet, singleton charge, two full closures and physical count](regions.md#fixed-installation). All costs are exact nonuniform binary AND/OR and unary NOT costs, including every input complement and shared producer once. Write $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Keep the [reviewed regional pair](https://github.com/amcnamara/research-complexity/blob/79453438c693fad379d379ee50dc954d6d8cc325/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) with $`Z=\{F_-=0,F_+=1\}`$ and a single all-owner cube $Q$. No location, witness or flag is a new input.

## The sufficient lemma to try

At each sufficiently large supplying order $P$, choose one interval of $w$ consecutive physical weights a fixed positive fraction of $P$ inside the two ends of the positive range of $Q$. Seek a **single monotone decision** of size $`O(P^{8-\epsilon})`$ for some fixed $`\epsilon\gt0`$ that

* accepts all completions in $Q$ of a coherent logical row using only zero and one whose one-edges form vertex-disjoint paths of length at most two, and
* rejects all $`V\cap Q\cap Z`$ there.

All extra permissions in that interval are allowed. The paths may touch through unused edges. No bound on the number of paths is imposed. Under the three lower premises even the subpromise after [two global positive tests](controls.md) suffices.

**Implication.** By [the signed subdivision and one-copy return](paths.md), at receiving order $`p=\Theta(P/\ell^2)`$ with a sufficiently small multiplier, this supplies one raw $G$ valid on both full closures. Keeping the two original outputs and returning $`F_-\lor(F_+\land G)`$ adds $`O(p^{7/2})`$ gates beyond the single supplier, including a common selector. The choice of multiplier and all exponents are independent of the saving. With $`\ell_p=\log_2 p`$ and $`L_p=\log_2\ell_p`$ the following conclusions hold eventually at $p^8$.

| Supplying width | Sufficient number of NOTs | Status |
|---|---|---|
| $`\Theta(\sqrt\ell)`$ | $`\ell_p-L_p/2+O(1)`$ | Conditional on the lemma |
| $`\Theta(\ell)`$ | $`\ell_p-L_p+O(1)`$ | Conditional on the lemma |

For all receiving orders choose the larger order as in the proof. A subsequence of suppliers gives a subsequence of receivers. A bare supplying bound $P^8$ does not pay for rescaling. A fixed supplying exponent $b$ gives the implication at every fixed receiving degree above $`\max(b,7/2)`$ with the pair. Conversely any raw-interval selector attaining these savings with only monotone continuations has to handle such a width somewhere in the interior at the same order and no larger size. Arbitrary NOT transcripts need not give those intervals.

## Which joint tests succeed?

* [Idle boundaries](regions.md) allow arbitrary choices inside bounded cells, a moving packing of separated patches, and changes on $`h=o(\ell)`$ cells anywhere. The price is $`P^{1+o(1)}`$ and zero NOTs, with arbitrary additional permissions and rejection on the entire physical negative closure. This includes the independent matching example and unresolved linked cycles. Dropping the guard fails already on three sockets. With guards, a forced matching along a chain of adjacent cells can be missed even at a single interior weight.
* [Shared ambiguity tests](bands.md) admit adjacent choices. For a mask of relevant tuple positions use $t=2w$ and require a compatible row or matching odd marginals. At the bottom of an interval it suffices to have $w$ singleton sites in every connected $t$-set. A weaker condition suffices higher up. A shared unary count omitting the maximum ambiguity per disjoint family tests all guards. The monotone part costs $`P^{1+o(1)}`$ at square-root width. For a sufficiently small fixed logarithmic multiplier both regimes fit $`O(P^{7/2})`$ including the reviewed pair. At the respective NOT counts in the table this rejects **all** physical negatives and handles positives outside $Z$ plus these restricted positives inside $Z$ on all large orders. A single mask may already have a cheaper one-NOT implementation on a restriction. Positive interval composition is the point of the count here.

## What prevents a direct extension?

1. [Matching cut test](cuts.md). Even at one weight, all but an exponentially small fraction of the test matchings force linear shared data in every balanced cut of every accepting monotone proof at any fixed degree. A signed version allows few distinct negative data obligations. One common positive circuit still solves this entire installed band cheaply by reusing data. This excludes low-overlap decision circuits without requiring them to output any representation.
2. [Persistence test](channels.md). A monotone accepting alternative that filters local positions and requires every ambiguous component to be small cannot be repaired just by using polynomially many such alternatives. On growing intervals through logarithmic width the required number is $`2^{\Omega(w\ell)}`$, even with arbitrary shared monotone producers. Two close forced orientations persist together at their union. There is a version for the union of accepting proof leaves with the same physical marks. A linear factored circuit on the example evades the small-ambiguity premise.
3. [Shared NOT lower test](blocks.md). Suppose at most $J$ alternatives per transcript persist on comparable words of that transcript, each accepting through feasible retained lists. Allow ambiguity of any fixed polylogarithmic treewidth except in $d$ blocks per accepted alternative. With induced packing,

```math
 k\ge\ell-2\log_2 L-\log_2(1+d+\log_2 J)-O(1).
```

   This reaches the halfway **lower** target if $`1+d+\log_2 J=O(\sqrt\ell/L^2)`$, even for arbitrary NOT producers at any fixed degree. A separate minor theorem reduces the routing loss to $`\log_2 L`$. For bounded path ambiguity and bounded $J,d$ the [simpler path test](channels.md#lower-test-with-arbitrary-not-producers) gives the constant-gap lower within that class. The first failing premise for a general decision is the need for compatible thinning. On the block experiment projection alone gives a linear decision. The original induced packing, fixed-alphabet Index and rational Tseitin degree premises remain in force for the full comparison, with no improved unrestricted lower bound here.

**Next decision.** Test joint representations that keep correlations across large ambiguous sets, for example projection onto a set of independent controls. The check must include overlapping parity relations with dependent controls, all added permissions and both closures at one cost. In the current examples, simple surjectivity or a single shared orientation removes the need for local thinning. Neither property has been proved for arbitrary inputs to the sufficient lemma.

## Evidence and review scope

[Source comparisons and search record](sources.md) separate earlier results, priority gaps and the changes of hypotheses. The signed wires, guarded assembly, shared maxima, mixed proof supports, persistence and batch counting have local Lean checks. The six Lean files passed with trust zero and warnings fatal using the [pinned toolchain](regions.md#checks). All 22 axiom reports are subsets of `propext`, `Classical.choice`, `Quot.sound`. The five finite replays passed. Each proof file links its checks and states their limits. Global placement, asymptotics, width exclusions and original-to-receiving circuit costs are hand proofs. No independent review covers these new combinations.

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions
for script in patches paths overlap channels changes
do
    python3 -B "$ticket/$script.py" || exit 1
done
for file in Guard Runs Cut Exposure Persistence Batches
do
    (cd lean && ~/.elan/bin/lean --trust=0 -j 2 -DwarningAsError=true "../$ticket/$file.lean") || exit 1
done
```
