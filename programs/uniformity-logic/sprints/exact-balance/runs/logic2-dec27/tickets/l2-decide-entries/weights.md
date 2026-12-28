# How repeated histories affect generation

DECIDE · [Decision](../../../../../../OBLIGATIONS.md) · [Descent (11)–(16)](descent.md) · candidate

The proof with few histories can be extended in two directions. The counts in this note are used to **construct a source**. A Boolean CLOCK test still counts an external word only once, regardless of how many paths accept it.

Use $`m_i`$ for the number of returning histories naming $i$, summed over the $L$ slots, and $`A=\sum_{i\in X}m_i`$. Do not count padding here. Use one canonical code per actual history by the trailing-zero convention of (11). Keep the same time, work and choice definitions per slot. Before applying the promises always use the capped trials of (6). This defines all the counts even when the printed instance fails some proposed guarantee.

## When every high receives more than average

No fixed entry routine, even one returning all possible labels across its slots, has the following guarantee on every large qualifying input.

```math
   i\in H\ \Longrightarrow\ N m_i\gt A,\qquad
   \text{time }O(N^{3/2}),\qquad 2b\lt1,\qquad b+s\lt 5/8 .
   \qquad (17)
```

The work and choice bounds are $`O(N^s)`$ and $`O(N^b)`$ for nonnegative exponents as in (11). For example if each slot has one value with between $R$ and $`2R`$ histories, then $`A\le 2LR\lt NR`$ eventually, for **any** positive $R$. Every covered high would satisfy the strict inequality. In (17) the conclusion also applies with arbitrarily unbalanced masses on other labels, provided only the displayed guarantee about highs.

At each split with left and right counts $c,d$, take the lighter side, breaking ties left. Its count is at most half the parent's, so at the selected leaf $`N m_i\le A`$. Use $`x_j=\sigma_j(2d-2c+1)`$ in (13), with the left sign positive. The actual capped total is at most $`L2^B`$, since every trial uses a slot and $B$ bits. Even before the promise the odd values have magnitude less than $`2^{B+n+3}`$ eventually. Extend the product grid to $`q=0,\ldots,B+n+2`$. The argument of (14) still gives an advantage of $`9^{n+1}`$ at one factor per correct node, and an incorrect turn still precludes a positive score. There are $n$ turns. Thus exactly the lighter path is high. It violates (17), including when the total is zero.

For the literal cost use $`D=2n(n+1)(B+n+3)`$ factors. A factor is $`2^q+\tau(2d-2c+1)`$, $`\tau\in\{1,-1\}`$. Use three field cases, for the constant and two copies of a trial returning left or right with the appropriate sign. Force unused bits zero as in (13). The constant needs an integer field of $`B+n+4`$ bits. Even a count comparison with this long field needs only a scan and counters, since the digits of $`2^q+\tau`$ are immediate. All intervals in a trial are determined by its depth and candidate label. The seed and record lengths have orders bounded by

```math
 O((B+n+1)^2(n+1)^{O(1)}),\qquad
 O((B+n+1) N^{3/8+2\epsilon}(N^s+n+1)(n+1)^{O(1)}).
 \qquad (18)
```

Both are $`o(N)`$ with rational slack as in (6). Use sequential field and record order, also keeping a copy of each terminal summary in this order by scanning the records. The consuming pass reads a choice string with its terminal cursor position and validates the tail in one pass. Reset no long tape per factor. Emit the commands in the same order, and locate a guessed defect by a separate sequential pass. These costs are within (7). This is why the second inequality of (17) concerning the exponents includes the choice exponent as well as the work exponent.

## A reference count permits the larger bounds of (11)

At the full $`b\lt1`$, $`s\lt5/8`$ of (11), allow a reference $\lambda$ defined as the number of successful histories of one fixed additional predicate on $`N,e`$ with the same resource bounds. For example count all returns at slot zero including padding. The multiplicity need never be explicitly calculated. Consider this proposed guarantee only on qualifying inputs. There is a vector of nonnegative integers $`v_i`$ such that

```math
 \lambda\gt0,\qquad \sum_i v_i\lt N,\qquad
 i\in H\ \Longrightarrow\ v_i\ge1,\qquad
 4\sum_i |m_i-\lambda v_i|\le\lambda .
 \qquad (19)
```

**This too is impossible.** In particular, if each of the $L$ slots returns one label or padding with the same arbitrary positive number of histories, one can take $`v_i`$ equal to the number of slots returning $i$. The witness $v$ and reference value are never given to the source. Equal path counts could depend on the input and be exponentially large in the choice bound. Taking a constant reference of one recovers the integer case.

Descend using the ideal counts $v$ for the argument. The actual source checks turns by the signed product with the following inputs, where $`c_j`$ is the actual count on the left side and $`h_j`$ its number of labels.

```math
 x_j=2\sigma_j\big((2h_j-1)\lambda-2c_j\big),\qquad
 P_\lambda(x)=\prod_{q=0}^{n+2}(x+2^q\lambda)^{2(n+1)} .
 \qquad (20)
```

Before assuming (19), use the actual capped reference and counts. Nonpositive $`x_j`$ gives a reflection at least as large as the original, since $`\lambda\ge0`$. In particular if $\lambda$ vanishes or the comparison ties, both orientations cannot pass. Paths differing at their first unequal turn use opposite tests there. Thus there is **at most** one high. The source qualifies.

Now for the ideal selected path write $`c_j^*`$ for the left count from $v$. Condition (19) gives $`4|c_j-\lambda c_j^*|\le\lambda`$. The ideal signed integer $`\sigma_j(2h_j-1-2c_j^*)`$ lies between one and $`2N-1`$. Hence $`\lambda\le x_j\le(4N-1)\lambda`$. Some grid point $`2^q\lambda`$ lies between $`x_j/2`$ and $`x_j`$, so (14) applies. The selected leaf has $`v_i=0`$ and is high, contradicting (19).

In this version a linear factor has the form $`a\lambda-4\tau c_j`$ with $`a=2^q+2\tau(2h_j-1)`$. The constant option of the earlier encoding now also needs a successful reference trial. Use an integer field of $`n+4`$ bits to make $`|a|`$ copies, with sign, and four copies on the count side with opposite orientation. The controller generates the reference or ordinary trial command according to the seed, and the capped deterministic run has a unique record in either case. Charge both machines at their common upper bounds. Pad failures and all unused fields as before, counting each real history with zero trailing bits. The number of factors is $`2n(n+1)(n+3)`$, so (15) still holds.

## Boundary

Pure single-valuedness controls only the distinct **values** of a slot. A high might be returned by one history while other slots each have $`2^B`$ histories and few distinct labels. Its mass can fall far below $`A/N`$. A reference equal to that large count cannot then satisfy (19) at this high. Even having the same set of correct Boolean address reports does not fix the distribution of returning histories. The [parallel construction (9)](records.md#parallel-boolean-answers-without-path-uniqueness) bypasses this issue at smaller space and choice exponents. None of these arguments assumes that a path-count restriction follows from the high cap itself.

[Weights.lean](Weights.lean) checks the descent to at most the mean, both orientations of the error estimate in (20), the resulting grid bounds and incompatibility of opposite strict tests. The resource accounting and coding of the factors are hand proofs.
