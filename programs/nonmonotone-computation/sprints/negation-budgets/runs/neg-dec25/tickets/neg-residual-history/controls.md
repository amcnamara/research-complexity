# Controls for the common history condition

Use the [stage model and board sizes](history.md#model-and-necessary-answers), and write $`M=n^2`$. All upper controls are deterministic. No preliminary source calls are required.

## A history can pay for stages

Choose any $`0\le c\le M`$. Partition the $`M+1`$ possible board weights into $`c+1`$ nonempty consecutive bins with maximum length $`D=\lceil(M+1)/(c+1)\rceil`$. Give the decoder the $c$ positive weight thresholds at the starts of all bins after the first. The shared history changes exactly $c$ times on every saturated chain between corners. Use $`b\ge1`$.

* In the first stage complement each start bit in a separate one-NOT block. Each answer is constant at a fixed observation. Bin flags are positive ANDs of the start and the negated next start, using constants at the endpoints.
* Independently compute the matching clip on each bin. A clip is zero below the interval, agrees with perfect matching inside and is one above. At a single weight $w$, a complemented edge is given on that layer by a positive threshold of $w$ on all **other** edges. Use the usual polynomial-size ordinary matching circuit with both signs at each gate, exchanging signs at NOTs and applying De Morgan to the opposite signs of binary gates. Add the lower and upper weight guards. Each singleton clip is positive and every interval clip is increasing.
* Merge consecutive groups of up to $`2^b`$ children inside a bin, using the [parent's bisection construction](https://github.com/amcnamara/research-complexity/blob/38a541e1a396e5333806aa8996eca30b150e023b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-decode/stages.md#an-increasing-answer-at-every-boundary). One shared NOT per comparison depth suffices. The exposed bit is the interval clip. Fold the singleton computations into the first of these stages. Finally select the bin clips by their flags with a positive OR of ANDs.

The shared threshold tables, ordinary circuits, clipped replies, complements, selection flags and all gates cost polynomial size in $n$, with grouping capped at the number of children. All signed internal comparisons stay inside a block. The final answer is exact increasing perfect matching, so both closures hold. The number of stages, counting the parallel operations by their maximum, is at most

```math
H\le 1+\max\{1,\lceil(\log_2 D)/b\rceil\}.
```

This gives $`Hb+\log_2(1+c)=O(\log n+b)`$ and matches [the lower bound](history.md) in order of the total charge for $`1\le b=O(\log n)`$. No matching constant or pointwise residual lower bound on $H$ for every fixed $c$ is claimed. When $`c=M`$, two stages at $`b=1`$ suffice. When $`b=0`$ a history has no mechanism to generate a sign in the decoder. Without sources the whole decoder stays positive and fails by the reviewed Hall theorem irrespective of $C$. With globally increasing sources the previous positive-decoder bound applies. If locally increasing sources are allowed to provide signs, those two arguments for zero decoder NOTs no longer apply.

On the first scale the unpadded size is $`N^{o(1)}`$. Conjoining $`N-M`$ fresh bits at the last block makes the result essential on $N$ bits with size within $`N^2`$, since every edge is pivotal at some permutation. Fix the extra inputs to one for board use. This does not bound the total number of NOTs by the cap of a single block.

## Removing the common vector

Let each transmitted sign have a private observation. Give the block for edge $e$ just $`F^{(e)}(x)=x_e`$. Its reply $`\neg x_e`$ is constant on its own histories, whose chain count is one. A second, positive block uses the raw edges and all these signs for the two-sign simulation above. This solves both closures in two stages at $`b=1`$. All observations together still cost polynomial size. Thus the **maximum individual** change count cannot replace the joint one. The joint vector here is the identity, changing $M$ times. A single permitted history distinguishing every input would have the same effect. Without any monotonicity requirement on messages the same solution works even for a constant history.

There is an intermediate case. For one common vector per layer, concatenate all the vectors. Comparable equality of the concatenation implies equality at every layer, and its changes number at most the sum of the layer bounds. This argument applies to any polynomially many explicitly paid vectors of the raw board. For $`b\ge1`$ and one per layer including the optional source layer, the difference between log of one plus the sum and log of one plus the maximum is at most $`\log_2(H+1)\le H`$, absorbed by the stage term up to a factor. With unboundedly many parallel messages this reasoning cannot absorb the number of messages.

## Where the promise and observation costs enter

With no condition on other inputs, a single negated threshold $`\neg[|x|\ge n+1]`$ accepts permutations and rejects the indicated full negatives eventually. It uses no history. Even either closure separately admits one-NOT controls, by [the original tests](https://github.com/amcnamara/research-complexity/blob/38a541e1a396e5333806aa8996eca30b150e023b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-decode/first.md#the-promise-changes-at-one). With a total increasing final bit the two specified layers force both closures, and the new marker argument applies. In particular the two-stage signed controls above solve the harder version with both closures.

The shared DAG in the proof pays for **local tests of history equality** in each principal ideal. If other polynomial positive tests on the ideal implement that same marker, and any observation values used inside the blocks can still be supplied at the charged cost, the argument goes through. One cannot freely supply a semantically increasing bit implemented using arbitrary uncharged negations. Perfect matching itself would then give a single observation with chain count one and a positive identity decoder. Likewise, globally small positive threshold cost for a numerical compression is sufficient, yet [the doubling example](rank.md) shows why the proof should avoid assuming this follows from height.
