# How small can the set of positive-only inputs be?

**SUPPORT · circuit · candidate hand bounds.** Use the [complementary experiment](exposure.md#experiment) with $`\lg=\log_2`$. Allow both signs of inputs outside a prescribed set $J$ of size $k$, and only positive inputs in $J$, as in [the mixed test](restricted.md#statement). The cost counts binary AND and OR gates and all unary input complements once each. Here are two different ranges of $k$.

* **Direct bound.** On every matrix, for every such set, one circuit has advantage one simultaneously on every law, with size

```math
 O\left(P^3+(k+1)^3\sum_{i=0}^{\min(k,g)}\binom{k}{i}\right). \qquad (1)
```

  Thus $`k\le gP^{c/g}`$ for fixed $`0\le c\lt6`$ gives size $`P^{\max(3,c)+o(1)}`$ and meets the strict price for the **mixed** problem.

* **Consequence for larger blocks.** Fix $`0\lt\alpha\le1`$. Suppose for every matrix some cover by $`O(P^{1-\alpha})`$ sets chosen before the law admits tests separately on each set for every law, with size $`O(P^\sigma)`$ and advantage $`\Omega(P^{-\eta})`$. Then the fully monotone problem at order $`P_0`$ has size at most $`P_0^{\sigma/\alpha+o(1)}`$ and advantage at least $`P_0^{-\eta/\alpha-o(1)}`$. In particular this applies to balanced partitions into $`\lceil q/P^\alpha\rceil`$ blocks. For these partitions the existence of **some fixed polynomial** is equivalent to the original question. The strict eighth-power price follows if $`\sigma+2\eta\lt6\alpha`$.

## Amortize the signed work

Let $f$ be membership of the target in the span of the enabled variable columns. We use $f$ on weights from $H$ through $`H+g`$. It is monotone and correct at the paired endpoints by [complementarity](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#the-scalar-test).

For fixed outside bits, pass the $k$ columns and target to the quotient by the span of enabled outside columns. This operation uses no input from $J$. For the simultaneous circuit bound use the [parent's cubic signed echelon circuit](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/local.md#binary-gate-count) on the outside list. Reduction by its occupied pivots, skipping empty pivots, is one common linear map with kernel exactly the outside span. Indeed it subtracts only basis vectors, and a nonzero element of their span cannot have zero in every pivot. Apply it to each of the $`k+1`$ additional columns without inserting new pivots. The resulting matrix has $`O(P)`$ rows. Retaining an echelon basis of its rows preserves the full kernel on these $`k+1`$ column indices. Pad with zero rows to $`k+1`$ rows. This captures precisely which subsets of $J$ together with the outside enabled columns span the target.

The three operations together cost $`O(P^3)`$ gates once. One may evaluate each Boolean wire on both rails with De Morgan dual gates. Only outside raw inputs need unary complements. Compute all outside weight thresholds once for $`O(P^2)`$ further gates. Now a signed copy of $f$ on the remaining columns costs $`O((k+1)^3)`$ gates, using the compressed matrix. For example test for zero residual of the target after reduction by the selected columns. Its implementation by binary AND and OR gates on pairs of literal wires is monotone in **all** those wires viewed independently. We next supply the wires for inside negative literals without using a unary NOT there.

## Share by the set of cleared inputs

Use the [interval recursion and its cited antecedent, Kardeş v1 Lemma 5.1](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/local.md#direct-price-without-the-extra-hypothesis) on inside variables only. For every $`S\subseteq J`$ of size $`i\le g`$ clear $S$ and denote the resulting word by $y$. Construct one output $`T_S`$ that rejects below weight $H$, agrees with $`f(y)`$ from $H$ through $`H+g-i`$, and accepts above this interval. The weights include the outside bits. Use a lower threshold as an AND guard and an upper overflow threshold as an OR guard.

If $`i=g`$, each surviving inside bit has its correct complement on weight $H$ by testing whether weight at least $H$ remains after deleting that bit. If all of $J$ is cleared there are no surviving inside literals. In either case use the signed copy with these exact literals on the interval.

Otherwise retain the positive inside wires and replace the complement of each surviving $j$ by $`T_{S\cup\{j\}}`$. On the interval two implications suffice.

* When $`f(y)=1`$, every absent bit has child output one. Its deletion leaves $y$ unchanged and the child either agrees or overflows. All supplied negative wires dominate the true ones.
* When $`f(y)=0`$, every present bit has child output zero. Deleting it lowers the weight by one and preserves rejection by monotonicity. The child either agrees or is below its interval. All supplied negative wires are bounded above by the true ones.

Monotonicity of the circuit in its literal wires now proves the claim by induction. For each guard and each needed one-bit deletion threshold, take the OR over the possible inside counts of the AND of the inside and complementary outside thresholds. A fresh triangular threshold table on at most $k$ bits costs $`O((k+1)^2)`$ per threshold even without sharing, and there are $`O(k+1)`$ per state. All parents read the same child wire for a given cleared set. Counting these states proves (1) at $`S=\varnothing`$. When $`k\ge g`$ the sum in (1) is at most $`(ek/g)^g`$, by weighting the binomial expansion with $`g/k`$. Otherwise it is $`2^k`$. Using $`g=\lceil\lg\lg P\rceil`$ proves the stated exponent.

[Block.lean](Block.lean) proves the bottom-layer literal identity and the guarded induction step for arbitrary monotone functions of the negative wires with the positive and outside wires fixed. The deletion weights, monotonicity of membership, correct two-sign circuit on exact literals and child specification are hypotheses of the step. The quotient, construction and size estimates are hand proofs.

## Cost of hiding an instance in a polynomial-size block

Apply [the selectable-slot construction](routing.md#place-one-fixed-list-in-many-possible-slots) with

```math
 P=16\left\lceil (P_0(\lg P_0)^5)^{1/\alpha}/16\right\rceil .
```

For $`b(P)\le CP^{1-\alpha}`$ take the largest power of two $`N\le P/(4(\lg P)^2)`$. With the notation of that construction,

```math
 \frac{N}{b(P)}\ \ge\ \frac{P^\alpha}{8C(\lg P)^2}
 \ =\ \Omega_\alpha(P_0(\lg P_0)^3)
 \ \gt\ 2h+g
```

eventually for fixed $C$. Also $`h=O(P_0)=o(P)`$ and $`N(l+1)\le P/4`$ eventually, so the two finite routing conditions hold. The [two orientations](routing.md#use-the-partition-against-the-signed-test) give a fully monotone restriction at no extra cost or loss. Substituting $`P=P_0^{1/\alpha+o(1)}`$ yields the second assertion. The reverse implication for some fixed polynomial just uses fully monotone tests on each block.

The direct bound concerns subpolynomial **block size**. [The reduction with vanishing exponent losses](routing.md) concerns subpolynomial **number of blocks**. In particular (1) cannot be inserted at the required block size of that reduction to get a universal polynomial. The intermediate range remains open. See [the separate price at the host](transfer.md#weak-test-through-to-zero-final-error) for how a fully monotone estimate would be charged.
