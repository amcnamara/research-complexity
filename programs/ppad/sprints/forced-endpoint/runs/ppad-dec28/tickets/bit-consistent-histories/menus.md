# The price of fixed consistency checks for the final colour

The [global coverage bound](rows.md) preserves possible pointer tables. Here **only final colour safety** is required. The caller and the verification positions stay fixed. Consider adding equality checks to an independently supplied transcript. A single repeated key can force quadratically many checks if their **positions** must be fixed. Choosing the positions after seeing the calls changes this cost.

## Model

Use the exact three-evaluation verifier of [the history construction](histories.md). Label its calls $`X,Y,Z`$ at $`x,S(x),P(x)`$ respectively. A position specifies a call and a gate within it. All replies are individually verified on their actual keys. The original verifier checks the endpoint and reads its first bit. A filter may add tests on pairs of positions $`i,j`$ of the form

```math
q_i=q_j\ \Longrightarrow\ w_i=w_j.
```

Here $w$ is the entire reply. The filter may reject a certificate **only** when a tested implication fails. It leaves every consistent certificate intact. The aim is to discard every accepted wrong-colour history. Keeping some inconsistent histories with the correct colour is allowed.

Price the worst number $p$ of such comparisons in one selected list. A fixed design supplies at most $`2^s`$ lists. An observer seeing the transcript can send $s$ bits choosing a list before comparisons. A single fixed list is $`s=0`$. No extra channel or error is allowed. The lower bound grants unlimited preprocessing, free computation and arbitrary selection of the list. For the upper bound only the phase and two steering indices are needed. The metric charges neither local evaluation nor the multiplexer as a comparison. We account separately for this circuitry below.

For an accepted wrong-colour history let its conflict set contain all position pairs failing the implication. This set is nonempty by the promise on consistent histories. A fixed list works exactly when it intersects every conflict set, taking rejection on any failure. Thus the fixed minimum is the minimum size of a hitting set for these sets. The union of all lists must also hit them. This reasoning permits any consistent-history promise and any final readout. It is independent of the number of reachable keys.

## A tight family

For each $`k\ge1`$ put $`g=2^k`$. For **either** promised bit $b$ there is an explicitly wired caller with one steering gate and $g$ data gates per evaluation such that

```math
p_{\min}(s)=\left\lceil\frac{2g^2}{2^s}\right\rceil .
```

Every adverse test in the lower bound visits $`3(g+1)`$ positions at three different names. Exactly $`3g+2`$ keys occur. The sole repeat crosses evaluations. Each individual circuit evaluation is internally consistent, even if it is given no cache.

Use the [tagged inner family](rows.md) with reply width $`k+2`$ and legal answers $`2g,\ldots,3g`$, all red. Its low $k$ bits attain every steering index and its low bit attains either shift. Each of the following tags describes a distinct key with this same relation.

Names are colour, block bit, two phase bits and one payload bit. Append $g$ padding bits, all zero on the active part. Outside it use loops. At block zero include just the edge from the all-zero root to $`(b,0,0,1)`$ with missing proposals self. In block one at colour $`1-b`$ use the four cyclic phases from [the common-state example](rows.md), now with a one-bit payload. The only variable transition is from phase zero to one and its inverse. All other unspecified names loop.

For any joint row at phase $a$ do the following, evaluating the gates even when their outputs are ignored.

1. Ask the steering key for phase $a$. Let $i$ be its low $k$ reply bits.
2. At data slot $j$ ask the common key $Q$ if $a$ is zero or one and $`j=i`$. Otherwise ask the private key tagged by $`(a,j)`$. The three types of tags are disjoint.
3. At phase zero XOR the selected data reply's low bit into the forward payload. At phase one XOR it into the reverse payload. This rule applies only in the variable block.

With a consistent choice for $Q$ these transitions are inverse across the two phases, even if the two steering replies differ. Hence the block is balanced. The only remaining answer is the endpoint of colour $b$. All source conditions always hold.

**Lower bound.** At centre phase zero take arbitrary steering choices $`i,j`$ in $`X,Y`$. Set the two replies to $Q$ to $2g$ and $`2g+1`$. The incoming port at $x$ is reciprocal and the outgoing port fails. The three phases are distinct, so the only conflict is between $`(X,i)`$ and $`(Y,j)`$, using data-slot numbering. At centre phase one prescribe the same choices in $`X,Z`$. Now the incoming port fails and the outgoing port succeeds. The sole conflict is between $`(X,i)`$ and $`(Z,j)`$. All other keys can receive any valid replies. No other position check can reject either history. Thus the union of the lists must contain all $`2g^2`$ pairs, giving $`2^s p\ge 2g^2`$. These failures also work with permissive acceptance under the same full evaluation schedule.

**Upper bound.** No other phase or block can produce a wrong-colour answer. At the two relevant phases such an answer requires different low bits on the common key. Number the candidate check by concatenating the phase bit and the two $k$-bit indices in the relevant calls. Let $`\ell=\min(s,2k+1)`$. Send its first $`\ell`$ bits and test the list of pairs with that prefix. There are exactly $`2^{2k+1-\ell}`$ comparisons in a list. This proves the formula, including the single-comparison case. The filter does not require prior knowledge of the right answer. It can test the designated pair even when the two low bits agree. Consistent certificates always pass.

## Costs and scope

The caller uses $`O(gk)`$ ordinary fan-in-two gates and wire positions for the tags, selection, padding and phase logic. With explicit pins and fixed-width wire indices its input length is $`N=\Theta(gk\log(gk+2))`$. The possible key set over all branches is linear in $g$. A fixed filter needs $`\Theta(N^2/(\log N)^4)`$ comparisons in this format. A general prefix implementation can multiplex the two original fields for each comparison using $`O(g^2 k)`$ total gates, followed by $p$ equality implications of $`O(k)`$ gates each. At full selection, two indexed multiplexers suffice with $`O(gk)`$ gates total. Printing fixed-width indices costs an additional logarithmic factor in gate and wire count. These lists and multiplexers have uniform polynomial-time constructions.

This obstruction is to fixed tests of **original** positions. Comparing computed aggregates, directly inspecting the proposed colour to reject it, or replacing the graph changes the model. There is no lower bound here for a general verifier or a separator. Pairwise functional consistency constraints and the quadratic all-pairs expansion are classical. See [Pnueli–Strichman, Sections 1–2](https://ofers.dds.technion.ac.il/publications/pdpar05.pdf#page=2). The result here is necessity of every member of a specified cross-call set even with just the endpoint-colour requirement.

From this directory run `python3 -B menus.py`. For $`g=2,4,8`$ the respective forced sets have $`8,32,128`$ pairs on both promised sides. The test varies both relevant controls and full data replies, checks the unused phases and checks all prefix lengths through saturation. It omits unused dummy values and nonzero padding, whose outputs do not influence the test. The general result is a counting proof.

[Checks.lean](Checks.lean) proves the counting implication from distinct required pairs, a wrong history with no other possible conflict for each, and safety of the selected lists. It allows repeated checks. Run Lean 4.19.0 from the repository’s `lean/` directory on the file by relative path. The reported axioms for `budget` are `propext`, `Classical.choice` and `Quot.sound`. The construction of the histories, the matching upper bound and the wiring costs are proved above.
