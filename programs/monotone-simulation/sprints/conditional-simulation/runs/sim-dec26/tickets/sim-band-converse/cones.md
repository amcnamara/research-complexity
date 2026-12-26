# What the first and last surviving falls certify

**BAND · sim-band-converse · [partition](../../../../../../OBLIGATIONS.md)**

Use the [parent promise and cost model](https://github.com/amcnamara/research-complexity/blob/b7e1b439d93a5d86959be2331202241ed80385f9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight/weight.md#inputs-and-promise). On a set $S$ of Boolean words a signed DAG of size $s$ computes the increasing answer $f$. AND and OR have two inputs. Every gate including NOT costs one, constants, wires and fan-out are free, and the depth and sharing are unrestricted. Positive means using only AND, OR, constants and input wires. The key of a word is the tuple of inputs to the NOTs in a fixed topological order, followed by $f$. List distinct attained keys in lexicographic order. Call the number of answer falls through a key its rank $r$, counting a fall into that key. Let $`m=M-1`$ be the total number of falls. Thus $M$ counts runs of nondecreasing answers. A restriction just takes a subsequence.

## Necessity on comparable words

The score $`2r+f`$ is nondecreasing in the list. Each suffix, in particular

```math
H_t=[2r+f\ge t],
```

costs at most $s$ positive gates on $S$. For a nonconstant suffix freeze the outputs of the NOTs to the complements of the corresponding address bits at the first included key. At the final answer compare to the required answer bit by taking the frozen answer for one, constant one for zero. Fold back through the frozen entering bits, using AND with the running result at required ones and OR at required zeros. Up to and including the first mismatch the frozen entering bits are correct. That mismatch decides, and each removed NOT pays for one fold. See [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) and the [local verification](https://github.com/amcnamara/research-complexity/blob/5e30bcb7f6efc77df2b69d245d7721f5a0650e67/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs/review.md#one-cut-for-each-query). Even cuts show $r$ is increasing on comparable promised words.

If a restriction still has $M$ runs, the $i$-th retained fall, numbered from zero, has endpoints of ranks **exactly** $i$ and $`i+1`$. Each of the $m$ retained falls spends at least one rank increase, the intervening increases are nonnegative and the total available is $m$. In particular for $`m\gt0`$ there are a yes $y$ of rank zero and a no $z$ of rank $m$. Therefore

```math
H_1=f\ \text{on } S\cap\downarrow y,\qquad
H_{2m+1}=f\ \text{on } S\cap\uparrow z. \qquad (1)
```

The respective cuts are shared over the unions of these cones across **all** retaining placements. The first also answers every yes and the last every no. For $`m=0`$ the one cut answers everywhere. In particular coverage of all lower-band no words by the first down-sets, or of all upper-band yes words by the last up-sets, suffices for the respective conclusion. For $`m\gt0`$ one can never have $`z\le y`$, even between placements, by rank monotonicity. A chain of comparable outside pins gives no such order for whole inputs unless the data are ordered too. The existence of witnesses at two ends of a common weight interval gives no containment by itself.

## Sufficient local hypotheses for prescribing ranks

Here is a partial converse to (1). Give positive circuits on the original inputs for the following masks and local answers.

* $`A\le f\le B`$ on $S$.
* $`\neg D`$ and $V$, so $D$ is downward and $V$ upward on the promise.
* $`F_D=f`$ on $`S\cap D`$ and $`F_V=f`$ on $`S\cap V`$. They may take arbitrary values elsewhere.

Let $`c\in[0,m]`$ have positive comparison tests. Simultaneously force rank $c$ on $`A\cap D`$ and $`(\neg B)\cap V`$, without requiring the old rank to have any specified value there. Use the lower constraint $`r'\ge c`$ where $`A\lor V`$, and the upper constraint $`r'\le c`$ where $`D\lor\neg B`$. Clip $r$ to the resulting interval in $`[0,m]`$. When both hold the interval is the singleton $c$.

For any bit $e$ abbreviate $`J_t(e)=[2c+e\ge t]`$. For $`t=2i`$ this is $`[c\ge i]`$. For $`t=2i+1`$ it is $`[c\ge i+1]\lor([c\ge i]\land e)`$. Use only positive wires in

```math
\begin{aligned}
H'_t={}&(A\land J_t(1))\lor(V\land J_t(F_V))\\[0pt]
 &{}\lor\big(H_t\land(\neg D\lor J_t(F_D))\land(B\lor J_t(0))\big).
\end{aligned}\qquad (2)
```

This is exactly $`[2r'+f\ge t]`$ on $S$. Each active lower constraint contributes $`J_t(f)`$ as an OR term and each active upper constraint requires $`J_t(f)`$ in the old term. Thus even conflicting directions on intersecting regions give the same target test. This also explains why the local answers can be wrong off their domains.

One can combine many domains before applying (2). Take the OR of the sufficient yes tests for $A$ and the AND of the necessary ones for $B$. For a union of down-sets use $`\bigwedge_i(\neg D_i\lor F_{D_i})`$. For a union of up-sets use $`\bigvee_i(V_i\land F_{V_i})`$. Use the **same** $c$ throughout. There is no requirement that the old rank order inside an addressed set be preserved.

## Realization and a test for extraction

Take $`p=\lceil\log_2 M\rceil`$ and let $c$ be the binary value of $p$ designated data bits capped at $m$. The empty code is zero. Constant comparisons cost $`O(p+1)`$ by folding from the last bit with the required-bit rule. If the masks and local answers together cost $G$, the new signed size is at most

```math
O\big(G+M(s+p+1)\big),\qquad \text{NOT count }p. \qquad (3)
```

Use separate copies of the old positive suffix construction for each threshold $`1\le t\le 2m+1`$ and share $G$. The old signed DAG is only used to specify these positive copies. In a complete tree of depth $p$ with leaves numbered from zero, start a single flag at one. At each depth each right child gets its parent flag AND $`H'_{2i}`$ for the first leaf $i$ in the right half. Disable splits beyond $m$. Feed the OR of the right flags to one NOT. Each left child gets its parent flag AND this shared complement. Exactly one flag is live at every depth, and the inputs to the actual NOTs are the bits of $`r'`$, most significant first. At the leaves OR the flags gated by their $`H'_{2i+1}`$ tests with padded tests zero. This returns $f$. Compare [the reviewed readout](https://github.com/amcnamara/research-complexity/blob/5e30bcb7f6efc77df2b69d245d7721f5a0650e67/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs/review.md#recovering-the-prescribed-transcript).

In particular, if a restricted set meets both designated regions at every code, then it attains all keys

```math
(0,0),(0,1),(1,0),(1,1),\ldots,(m,0),(m,1), \qquad (4)
```

where the first coordinate denotes the $p$-bit address. This forces the same complete list on the source and makes $`r'`$ the actual rank. The count $M$ is preserved under redesign. The old keys may change.

If (4) holds even on **one layer** and $`M\ge2`$, no positive function of **all the suffix columns alone** answers even that layer. Its outputs on the ordered rows would be nondecreasing across the first fall. The same holds with any additional columns constant there. This tests a specified interface. Positive circuits that also inspect the original inputs are a separate question.

## Verification

[Cones.lean](Cones.lean) checks the rank arithmetic for (1), the consecutive endpoints of every retained fall, (2) with arbitrary off-domain bits, the forced rank and a two-choice elimination used for the graph domains. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. The frozen suffix, gate counts and circuit realization here are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Cones.lean")
node graph/github_math.cjs "$dir/cones.md"
```
