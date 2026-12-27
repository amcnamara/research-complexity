# Scope controls and a matched oracle

Use the [balanced branch setting](branches.md). The ordinary step in [the shared gate bound](cost.md#the-ordinary-gate-step) counts incoming pins. Here an oracle gate has one Boolean answer and unit gate cost, with all query pins, arity and nesting counted separately. Raw inputs and answer wires can be observed. A query has no further observable internal wires. These are arbitrary functions, with no circuit upper bound for the language.

## A nonlinear exterior bit can hide a live collision

Fix a suffix literal $`\lambda`$. Take one exterior bit indicating **any deviation from that literal** outside a block. When zero, send a tagged decision on the input with this exterior. When one, send a tagged index of the local pattern among projections of $Y$ with a failure word for all other local patterns. This is sufficient for each fixed exterior, including failures, and costs $`O(\log_2(|Y|+1))`$ bits per block. A joint decoder can use any zero tag or reconstruct from the indices and reject failures.

The zero branch is attained with all exterior blocks balanced. The literal and a word obtained by interchanging one zero and one one inside the block are balanced and have the same message there. Both full tables are accepted by changing at most two addresses of a literal. Thus separation already fails with one unrestricted bit on a **live** branch. The bit is nonlinear even on balanced exteriors. In any exterior block toggle either, both or neither of two disjoint zero-one pairs in the literal. The four responses on this affine square have odd sum. For the stronger failure of the entire capped image estimate with unrestricted selectors see [CHARGE, (11)](../mag-charge-weight/limits.md#one-unrestricted-exterior-bit-can-defeat-every-large-capped-face) at `a41a6cc458a42897779bd5652ada834bae574ec4`. No small ordinary implementation of the messages is inferred.

## Realizing the supported interface

Use the [MERGE projection construction](../mag-merge/decision.md#smaller-oracle-interface) at `17cd902514466798689f3623a3d6b2ea475cf952`. Let $`w=\Theta(n^2\log n)`$ suffice for an index or failure, $`d=2^{\lfloor\log_2(n^2)\rfloor}`$, and use any of the stated power-of-two block lengths $`B=\Theta(n^4\log n)`$. Thus $`dw=\Theta(B)`$. Each node of a tree stores the index of its pattern among projections of $Y$ or failure. A parent of at most $d$ children propagates failure, otherwise indexes the concatenation or returns failure. At the root use only validity. Each bit of each such function is an arbitrary query. An accepted table has live projections throughout. Conversely a live root indexes an actual member of $Y$.

For actual dependence on both allowed types of exterior data, first use one query per block testing weight $`B/2`$ and a tree of fan-in at most $d$ computing their conjunction $G$. In each bottom message include $G$, two chosen raw exterior bits, and a projection word with alternate digits masked by the respective exterior bits and also by $G$ using XOR. This is a function of the stipulated data since the block computes its own weight. The requested digit is computed directly by one query. The first join can undo the masks internally. The listed width is $`L(w+3)=o(N)`$ even with repetitions. Equality at fixed exterior preserves the decision, and the vector also decides jointly.

All queries can use a single Boolean language, with mode, dimensions, node and digit specified by $`O(n+\log w)`$ header pins. Two ordinary charged constants suffice. There are $`O(L)`$ nodes, at most $`O(w)`$ answers per node and $`O(B)`$ pins per answer, including header and mask pins. Thus we have the following simultaneous upper bounds.

```math
 \begin{aligned}
 \text{one-bit answers}&=O(N/n^2),&
 \text{maximum arity}&=O(n^4\log n),\\[0pt]
 \text{answers on a path}&=O(n/\log n),&
 \text{total pins}&=O(Nn^2\log n).
 \end{aligned}
 \qquad (12)
```

The construction uses $`\Theta(Lw)`$ answers, beyond the range $`q=o(Ln)`$ in (10). It prices an explicit interface in the class. There is no assertion that arbitrary prescribed exterior affine forms are this cheap, or that the oracle saves pins.

## One redesign for all prefix partitions

Here is an exact decision example at the **same four orders** in (12) forcing at least $`B-1`$ raw observations per covered block, simultaneously for every choice of the $h$ prefix coordinates. Start with the unmasked projection tree for any one fixed partition. Discard the count queries and raw masks. Adapt the guard of [SYNTH](../mag-synth-adaptive/packed.md) at `329f7b6c46732de6523a107f4344d905458e4bc1` and the [earlier raw observation test](../mag-oracle-two/price.md#a-packed-oracle-redesign-forcing-raw-observations) at `99bd581b7e04babdd915afc102d954994301ec46`. The issue is that a different prefix partition can cut a guard block into singletons and can fix any particular reference coordinate. We use guard blocks on which **all** address literals can be recognized.

Take a binary $`n\times m`$ matrix with distinct nonzero rows, including the $m$ unit rows, possible since $`B-1\ge n`$. Partition the address set into cosets of its column space. Each such pack has $B$ addresses. On any pack every coordinate is balanced and any two distinct coordinates have all four ordered values equally often. Thus the $`2n`$ signed address literals are pairwise at distance at least $`B/2`$ there. The pack projects onto at least four different prefixes for every set of $`h\ge2`$ prefix coordinates.

1. In each pack, query a name for the unique signed literal at distance at most six, or failure, and an activity bit for a nonzero distance on success. Use a fixed bit on failure. Each digit comes directly from the pack inputs. Uniqueness follows from $`B/2\gt12`$.
2. In a tree of fan-in at most $d$ combine these names, rejecting disagreement or failure, and sum the activities capped at seven. Activate substitution if all names agree without failure and there are at most six active packs. Supply the outcome and common name, or a fixed dummy name, to every bottom query of the unmasked projection tree.
3. With substitution active, each bottom query evaluates on the named literal, ignoring the actual bits. Otherwise use the original input. Keep all joins. Substitution is exact because the actual table then differs from one literal on at most 36 addresses. A disjunction of at most 36 address minterms and a final XOR with the literal cost $`O(n)\le n^2`$ eventually. The substituted literal is also accepted.

The guard uses $`O(L\log n)`$ answers and $`O(n/\log n)`$ depth. Each raw pack fits one arity budget per digit, and $`O(d\log n)`$ child pins suffice at a guard join. Fix the matrix as a function of $`n,m`$, for example using the unit rows first then the first remaining nonzero rows in binary order. The pack, node and digit headers fit the same bound. There is no separate substitution gate per raw bit. This verifies (12).

**Adversarial choice after construction.** Fix any target prefix partition, any covered block $p$, any suffix literal $`\lambda`$ of this partition and any two distinct raw positions $`u_1,u_2`$ of $p$ omitted from a proposed vector. We make two full inputs.

* Begin with the literal everywhere. In each distinct guard pack containing either omitted position choose one address outside $p$, in mutually different exterior prefixes. The projection property above guarantees these choices. Flip each such address and also its mate obtained by changing just the literal coordinate. These changes are common to both inputs, balance every exterior block and activate the pack of **each** omitted position. Mates may lie in other packs.
* For opposite literal values at the omitted positions, leave the target block at the literal on one input and flip both positions on the other. For equal values, flip a common third position of opposite value in $p$ on both inputs, and flip $`u_1`$ on one and $`u_2`$ on the other. The local words are balanced, different and within two edits of the literal. The inputs differ only at the two omitted positions.

Each full input has at most six changes. All guard names identify the literal and every activity bit is identical between the inputs, since only already active packs can change. Every subsequent nonraw wire is identical as well. Their common exterior even gives the same permitted side information for $p$. This contradicts [separation on that branch](branches.md) if the proposed vector supplies the message. Consequently for any $c$ covered blocks, its width must satisfy

```math
 D\ge (B-1)c .
 \qquad (13)
```

This is one oracle DAG for each $n,B$, **before** the prefix partition, coverage, taps and selector forms are chosen. It uses atomic arbitrary queries. For ordinary gates the [fixed-partition balanced redesign of CHARGE](../mag-charge-weight/limits.md#an-exact-redesign-forcing-almost-all-raw-observations) also works here. Its conflicting pairs have the same exterior and are in (2), so the extra affine observations cannot help. Its additive $`N+o(N)`$ cost is for a prescribed sublinear budget and $`2N+o(N)`$ covers all sublinear budgets. Neither redesign excludes a normalization theorem for small ordinary circuits. The missing step toward an unrestricted decision lower bound is forcing the signals, or producing them from a small decider with controlled extra cost.
