# What survives when few ordinary pins carry reused values

Use [the same projection lists, gate conventions and exact decision](incidence.md). Use $E$ here in the sense of the [hour-five supervisor report, (1)](../../reports/2026-12-27-082444-hour-05.md#what-reuse-costs-for-a-full-projection) at `e51036c7313338191ccf580de48195489f2ee0e5`. Disconnect the inputs to all oracle gates and keep the remaining ancestors of the lists. Count ordinary input pins fed by an answer or by an ordinary gate feeding at least two retained ordinary pins. Raw inputs are free to repeat. The pins going into oracle gates are excluded from $E$ and remain charged in the total query pin count.

## Compare the bases at the same interface

Implement each parity by its own binary XOR tree, including fresh internal gates for equal subexpressions. First-stage trees take raw bits. In the second stage the leaves are occurrences of first-stage outputs. Internal tree wires have just one ordinary use. Empty bins can use the shared zero and a singleton can be referenced directly. Include **all** second-stage input occurrences in an upper bound, even repeated zeros. There is no path from an answer to an ordinary gate in this construction. Thus

```math
 E\le 4L\lceil B/D\rceil=o(N).
 \qquad (19)
```

Take $`D=\lceil\log n\rceil`$ in [the upper bound](incidence.md). At $`S\le 2N+o(N)`$, $`Q=O(T\log\log n)=o(H)`$ suffices using ordinary XOR. Under the same requirement of exact local projection information on every input, $`d=o(N)`$ and $`E=o(N)`$, the supervisor's separate candidate gives $`Q\ge(1-o(1))Ls\log s=\Theta(H)`$ with $`O(N)`$ **paid De Morgan** gates. That lower estimate even allows a joint decoder. Both upper constructions provide exact decision as well. The supervisor's small-formula sensitivity bound uses the De Morgan basis. XOR of distinct inputs is sensitive to every input on every background. This identifies the failing ordinary step. The comparison is conditional on the reuse bound, on the required information and on that separate lower estimate.

## An obstruction even with arbitrary binary functions

**Candidate.** Keep $`E=o(N)`$ and $`S\le 2N+o(N)`$. For **arbitrary** binary ordinary gates, the projection requirement still forces $`Q/T\to\infty`$. Thus at these prices the [incidence construction](incidence.md) approaches the limit in order up to an arbitrarily slowly diverging factor. This lower proof uses [the incidence lemma](trails.md) and elementary formula properties. It does not assume the supervisor's sensitivity estimate or [the reduction for shared affine DAGs](affine.md).

Suppose $`Q/T`$ is bounded on an infinite sequence. Cut every counted pin and cut any other outgoing ordinary wire of an observed ordinary gate. The latter cuts number at most $d$, since any remaining such gate has at most one ordinary exit. Make each removed incoming pin a formal leaf. As in the supervisor report, the remaining computation is a forest of $`R=O(1+d+E)=o(N)`$ formulas. Their root bits and the true answers suffice to reconstruct all the listed ordinary outputs, along with any observed raw inputs. A cut pin from another formula receives its root bit. Evaluation in the original acyclic order resolves all such pins for a given answer string.

Use signed wires to absorb unary gates and restrict away irrelevant inputs and constants. In particular, replace any subtree with only raw leaves whose value is constant as a function of those raw inputs by that constant and propagate it. This is a semantic simplification for the lower bound and never increases the number of leaves. Keep constant formula outputs as fixed values. After simplification each nontrivial internal gate depends on both inputs and every remaining subtree with only raw leaves is nonconstant. There are at most $`S+R\le2N+o(N)`$ leaf occurrences, by the binary tree identity. Only $`o(N)`$ are formal leaves. We refer throughout to the separate formulas before reconnecting the pins.

## Many positions confined to a single formula suffice

Assume on a subsequence there are $`\alpha N`$ or more distinct unobserved raw positions, for fixed $`\alpha\gt0`$, with the following property. Start from a table whose restriction to every block has a paid suffix circuit of cost $`O(n)`$. Any subset of these positions may be flipped. With the formal leaves treated as independent, each position can affect at most one fixed formula root, uniformly over the flips and all formal settings. Other raw positions stay at the starting table. In this statement a position with no effect is allowed. Assign such positions to a dummy root.

Put these positions into chunks by their assigned root, each chunk of size at most

```math
 g=\left\lfloor\min\left\{\sqrt{N/(R+1)},\sqrt{B/t}\right\}\right\rfloor .
```

Here $`g\to\infty`$. Packing full chunks first gives at most $`N/g+R+1=O(N/g)`$ chunks. Select chunks independently with probability $`gt/B`$. The expected number selected is $`O(T)`$. At least $`\alpha L/2`$ blocks contain at least $`\alpha B/2`$ of the positions. In each such block the selected count has mean $`\mu\ge\alpha gt/2`$ and variance at most $`g\mu`$ since every chunk contributes at most $g$ positions. Thus the chance it falls below $`\alpha gt/4`$ is $`O_\alpha(1/t)`$. Markov's inequality on both the number of chunks and the number of unsuccessful blocks gives one selection of $`O(T)`$ chunks leaving at least $`\alpha L/4`$ successful blocks. No independence across blocks is needed.

In each successful block flip exactly $t$ selected positions independently. All resulting local patterns are live. Ignore the prefix and XOR the cheap local background with the [suffix change indicator](trails.md#from-a-large-class-to-an-answer-count), using at most $`5t+O(n)\le s`$ gates. The number of distinct full inputs has logarithm at least

```math
 \frac{\alpha L}{4}\log\binom{\lceil\alpha gt/4\rceil}{t}
 \ \ge\ \frac{\alpha T}{4}\log(\alpha g/4).
 \qquad (20)
```

Yet the $Q$ true answers and the bits of the $`O(T)`$ selected roots determine all observations. Indeed, condition on common answers and common selected root values. Every other root sees the same incoming values in topological order and has unchanged output under the raw flips for any such values. Observed raw bits are fixed. This contradicts recovery since (20) is $`\omega(T)`$.

In particular at the zero background only $`o(N)`$ positions can occur in at most one formula, including unobserved positions with no occurrences. There are also at most $d$ observed raw positions. Thus $`N-o(N)`$ positions each have at least two occurrences in different formulas. By the total leaf bound, all but $`o(N)`$ raw **occurrences** belong to unobserved positions appearing exactly twice, once in each of two different formulas. Call these positions regular.

## A linear number of non-affine nodes would hide many occurrences

Suppose there are at least $`\delta N`$ non-affine internal nodes for fixed $`\delta\gt0`$ along a subsequence. Every essential non-affine binary gate can be forced to a constant by fixing either one of its pins suitably. Indeed the only essential binary tables with two ones are XOR and its complement. Tables with one or three ones have the stated forcing values.

Choose a constant $`K\gt 16/\delta`$. At most $`(2N+o(N))/K`$ nodes have both child subtrees larger than $K$ leaves. To see this, keep just subtrees of size greater than $K$ as vertices of a forest with the original parent relation. Its leaves represent disjoint subtrees of size greater than $K$. It has at most as many branching vertices as leaves. Also only $`o(N)`$ nodes have a smaller child of at most $K$ leaves containing a formal pin. Each formal occurrence lies in that role for at most $K$ ancestors of a full binary tree.

**Assign distinct leaf occurrences to all internal nodes**, taking the chosen leaf in the larger child, with ties settled arbitrarily. From the bottom up, each child subtree returns one unused leaf. Take the one from the larger subtree for the current node and return the other. Thus discarding choices of irregular or formal leaves loses only $`o(N)`$ nodes. On a linear number of remaining non-affine nodes, the assigned occurrence is regular and the smaller subtree has at most $K$ raw leaves and is nonconstant. A setting of those raw positions forces the gate. None is the assigned position, since its other occurrence lies in a different formula.

Keep one candidate per distinct assigned position, losing at most a factor of two. Each candidate has a prescribed assignment on at most $K$ other positions. Select a linear number of candidates none of which occurs in another selected candidate's prescription. For example, independently mark all raw positions with probability $`1/(K+1)`$ and keep a candidate if it is marked and all its controls are unmarked. Its chance is bounded below by a positive constant depending only on $K$.

A common cheap background realizes a constant fraction of the remaining prescriptions. Use the [affine hash control of CHARGE](../mag-charge-monotone/oracle.md#satisfying-many-requirements-with-a-cheap-background) at `585c9bfd025500feb349bab56011342729926efd`. Hash the $n$-bit addresses by a uniform binary linear map to $a$ bits with $`2^a\ge(K+1)^2`$, and assign an independent uniform bit to each bin. For one prescription the chance of no collisions is at least one half by the pair bound, and the chance that the labels then agree is at least $`2^{-K}`$. Fix a successful choice by averaging. Its local circuit after fixing the prefix costs $`O_K(n)`$ paid De Morgan gates by XOR chains and a constant-size lookup.

Flip any subset of the successful positions. The forcing controls stay fixed. The chosen occurrence of each such position remains hidden, for every formal setting, and the only occurrence left lies in one other formula. This supplies the family excluded by (20). Hence only $`o(N)`$ non-affine nodes remain.

## Finish by incidence

Split the forest further at the remaining non-affine nodes. List both their incoming values among the roots and use formal sources for their results. There are still $`o(N)`$ roots. On each affine piece, every regular raw occurrence contributes to at most one root by XOR, with signs absorbed in constants. Set all irregular raw inputs to zero. The vector of raw contributions has at most two ones per column on $`N-o(N)`$ remaining positions. Equal contributions and equal actual oracle answers imply equal observations by induction over the pieces. This is exactly the [incidence premise of (8)](trails.md), giving the final contradiction. This last step only uses sparse words on the zero background. The forced-occurrence argument separately used live projections near the cheap background.

Together with (16), any $`Q=O(T)`$ example at $`S\le2N+o(N)`$ would need both $`\Omega(N)`$ counted pins and $`\Omega(N)`$ non-affine ordinary gates. We have not ruled out that joint case. No comparison here applies to a lone decision bit without the recovery requirement.
