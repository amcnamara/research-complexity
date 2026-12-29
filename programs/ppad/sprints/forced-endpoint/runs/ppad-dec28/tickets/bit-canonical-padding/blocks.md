# A print count for simultaneous truth equations and fixed rows

**Claim.** A simple family of loop backgrounds allows arbitrary truth entries except for the values at zero and three entire successor tables. If an error on such a background is forced by $s$ full records and $r$ independent affine truth equations, it costs at least

```math
2^{-\gamma m-H_m(n,s)-O(r+\log m)}
```

of all promised prints at dimension $m$. The bound also holds when the full records are chosen after seeing the error. Keeping the loss logarithmic for $`r=O(\log m)`$ matters when $s$ is much larger.

## Domain and notation

Use [the fixed measure](../bit-dense-control/density.md#measure) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e` and the [forced endpoint convention](../../../../../../CONTROL.md) at `1d34fa95118387f96738a6686ea53b55c263fc2c`. A dimension-$`m`$ print has $m$ successor and $m$ predecessor rows, each with arity in $`\{0,1,2,3\}`$, an ordered tuple of that many distinct one-based names, and the lexicographic truth table. Unused names and truth slots are right-padded with zeros. Different orders and irrelevant names count separately.

Write $`W_j=2+4j+16(j)_2+256(j)_3`$ with falling factorials, $`F_j=W_j/2`$ for the rows zero at zero and $`G_j=128(j)_3`$ for the arity-three subset. Let $`B_m`$ count all promised prints. The only counting inputs used here are the [promised count](../bit-uniform-padding/mass.md) and [asymmetric row count](../bit-uniform-padding/width.md#completions-with-asymmetric-fixed-rows) at `7d0f55cf16a49756bae673d3211ac7eade58569a`. We keep those candidate estimates explicit. With base-two logs and binary entropy $`h_2`$,

```math
\begin{aligned}
\gamma&=\max_{0\le x\le1}\big(h_2(x)+\log_2(1+(1-x)^3)-1\big),\\[0pt]
B_m&=F_m^{2m}2^{\gamma m+O(\log m)} .
\end{aligned}
```

Only the upper bound, already given by the [source count](../bit-dense-control/density.md#counting-the-first-and-second-steps), is needed for the positive claim. Write $`1\le n\le m/2`$, $`k=m-n`$ and

```math
H_m(n,s)=2m\log_2 F_m-(2k-s)\log_2 F_k=(6n+3s)\log_2 m+O(n+s).
```

Use $`0\le s\le k/10`$ and $`0\le r\le k/4`$ for large $k$. All constants in this note are uniform in this range.

Let $X$ be a promised core on $n$ coordinates. A loop background has $S(0)=P(0)=0$ with no other fixed tail of $`P\circ S`$. Its only mutual edge is the zero loop. As in [the product proof](../bit-uniform-padding/width.md), take independent blocks for $X$ and the background, core first. An edge of the product is exactly a pair of edges. Thus every old edge survives once with zero suffix and every other vertex is isolated. Both source tests, the full set of endpoint labels and the distinction between sources and sinks are preserved. The edge statement holds even for mixed cores. Offset the used background names by $n$ and widen core names by leading zeros. The two prints can be recovered from the product.

## A family with free truth entries

Fix three background coordinates $`A=\{1,2,3\}`$. Work inside the slice $`\mathcal D_k`$ of loop backgrounds with every row of arity three and the three successor outputs at $A$ identically zero. Record the $`D=7(2k-3)`$ noninitial truth bits of the remaining rows in print order as $`z(L)`$ for a background $L$. Bit positions refer to lexicographic slots **before** any reordering of named variables.

Consider members for which every row reads the three anchors in any order. Every $`z\in\mathbb F_2^D`$ is possible here. Indeed $S$ outputs zero on all anchors, so $`P(S(w))=0`$ for every input $w$. We call these members the printed family. The larger slice permits arbitrary names and is the domain for the following implication.

For a bad member $L$ of the printed family, prescribe at most $s$ complete row records from $L$, and a consistent affine system on $z$ of rank $r$ satisfied by $`z(L)`$. Suppose **every** agreement with these records and this system inside $`\mathcal D_k`$ gives a bad product at $X$. A record includes its ordered names. Neither these indices nor the equations have to be recoverable from the print. We will show that the number of agreeing backgrounds is at least

```math
F_k^{2k-s}\,2^{-O(r+\log k)}. \qquad (1)
```

## Lifting the previous count to arity three

The cited asymmetric count gives at least $`F_u^{2u-t}u^{-O(1)}`$ loop backgrounds in dimension $u$ agreeing with any $`t\le u/5`$ prescribed records computing the constant zero, in either map. We need every other record to be ternary as well. Use ternary prescribed zeros. For every other record of arity $a$ append a uniformly chosen ordered tuple of $3-a$ fresh names and repeat entries across the new arguments. This preserves the entire function. A given final row has at most one predecessor at each arity since the old names must be a prefix and its table is determined. Thus its incoming weight from all original records, each of initial weight one, is at most

```math
\sum_{a=0}^3\frac{1}{(u-a)_{3-a}}\le1+\frac{3}{u-2}.
```

Each output print receives weight at most $`(1+3/(u-2))^{2u}=O(1)`$. Total weight is preserved. So the same lower bound up to an absolute factor holds using only arity-three records. This step preserves the count on the scale of distinct prints without assuming a unique way of adding names.

## Solving the equations without losing the wiring count

Freeze all six anchor records of $L$ in addition to the prescribed records. Let $t$ count the prescribed records outside $A$, so $`t\le s`$. Substitute the frozen truth values. The remaining system is consistent by the original member, with rank $`r'\le r`$. Choose $`r'`$ independent columns. Every assignment of the other unfrozen bits extends uniquely in those columns, by taking a maximal independent system of rows and inverting the corresponding square minor.

Let $V$ be the set of positions bearing those pivot bits, $`b=|V|\le r'`$. Let $U$ be all remaining nonanchor positions, $`u=k-3-b`$. Write $`t_U+t_V=t`$ for the prescribed records on the two blocks, counting the two maps separately. In particular a prescribed row can share a position with a pivot on the other side.

1. On $U$ choose a ternary loop background with $`t_U`$ zero placeholders at the prescribed positions, with a fixed legal triple for each placeholder. Here $`t_U\le u/5`$ for large $k$. Relabel into $U$ and replace the placeholders by the actual prescribed records from $L$. The latter read only anchors.
2. On $V$ retain the $`t_V`$ prescribed records. For each other row choose any ordered triple of distinct names from $U$. Choose all nonpivot free truth entries on $V$ arbitrarily. The free entries on $U$ have already been chosen. Set the pivots by the equations. All initial entries remain zero.
3. Restore the frozen anchors. Every successor anchor is zero, and every predecessor anchor reads only anchors and is zero at zero.

To verify the loop, suppose $`P(S(w))=w`$. On $A$ the successor is zero, so the predecessor forces $`w_A=0`$ too. All prescribed rows now act exactly as their zero placeholders in the respective applications. The equations on $U$ therefore give $`w_U=0`$ by the chosen loop, and $`S(w)_U=0`$. Each predecessor on $V$ reads either $A$ or $U$, so all remaining coordinates of $w$ vanish. Conversely zero gives the required loop. [Blocks.lean](Blocks.lean) checks this implication with abstract projections and verifies the edge identity for products.

The choices are injective since the placeholder records can be restored, and all free names and nonpivot bits are printed. The number of completions is at least

```math
F_u^{2u-t_U}\,u^{-O(1)}\,
G_u^{2b-t_V}\,2^{-r'}.
```

Here $`\log_2(F_u/G_u)=O(1/u)`$ and $`\log_2(F_k/F_u)=O((b+3)/k)`$ since $`u\ge k/2`$. Replacing both row counts by $`F_k`$ therefore loses $`O(b+1)`$ bits. The six anchor records cost $`6\log_2 F_k=O(\log k)`$ more. This proves (1). Only the positions of the pivots and anchors had to be removed from the large block. Removing all positions of prescribed rows instead could cost $O(s)$ additional bits.

Distinct backgrounds give distinct errors. Dividing (1) by the upper bound on $`B_m`$ proves the claim.

## Finite checks

[blocks.py](blocks.py) checks the incoming weights at every arity in dimensions three through six and exhausts all tails on 8,192 seven-bit examples with the two sides pinned independently at a pivot and in the large block. A negative case lets one predecessor anchor read a pivot whose successor copies that anchor. Two fixed tails survive. The wiring assumption on frozen anchors is material to this particular proof.
