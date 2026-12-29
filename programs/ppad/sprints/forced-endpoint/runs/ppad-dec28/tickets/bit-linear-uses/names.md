# The cost of projecting variable names

The distinction between a rewrite and a projection already matters on blue matchings. At fixed target arity and a fixed joint read cap, a bit projection preserving the original endpoint labels needs $`\Omega(m\log m)`$ target **vertex bits** in the worst case, even for unary source tables. Repeating old print bits arbitrarily often does not remove the obstruction. The target can use arbitrary stretch and need not preserve crossings. The proof uses the labels alone.

## Format

The input consists of the two explicit proposal lists on $m$ vertex bits. For each size the output has a fixed layout of two lists on $M$ bits. Each printed bit is a constant, a source print bit or its negation. In particular, selecting the copied input position cannot depend on the instance. There are at most two named arguments per target row and at most three uses of each target coordinate across both lists. All real names count, including repetitions and ignored arguments. Use ordinary fixed-width binary names with unique codes and an arity field per row. Unused slots, if present, have no effect. The old label is read from the same fixed coordinates on every target answer, with the resulting set equal to the old answer set. A fixed decoder of the word alone also suffices.

This is the bit operation considered in [the variable-wiring comparison](../bit-linear-subdivision/result.md) at `dd920eac518286780f7b67a218f8b4541a422786`. There the single-copy lower bound uses crossing normalization. Here the projection may repeat print variables without limit. The new hypothesis is a joint cap on the names of **vertex coordinates**. See also [the ordered-circuit comparison](../bit-promised-copies/promise.md) at `191f8a425603db48e66d077b27dc1308cface816` for a different restriction on copies of print bits.

## A capacity bound on names

Suppose a collection of address fields ranges over $M$ genuine names, for all settings of independent Boolean variables. Each address bit is a literal or a constant and every setting uses each name at most $c$ times. Put $B=cM$, a positive integer. Then at most $B-1$ distinct variables occur in the fields.

Take any $j\ge1$ remaining fields. For each field $s$ let $r_s$ count variables occurring there but nowhere else among these $j$ fields. Count distinct variables even when repeated within a field. Fix all the other variables. Field $s$ can now take exactly $`2^{r_s}`$ names, since changing one of its private variables changes at least one address bit. These choices are independent across fields. A given name belongs to at most $c$ of these sets, or it could be used more than $c$ times simultaneously. Consequently

```math
 \sum_s 2^{r_s}\le B .
```

Remove a field with the fewest private variables. This loses $`b_j=\min_s r_s`$ variables from the union of the remaining fields, with $`j2^{b_j}\le B`$. Recompute privacy at every deletion. Every variable is lost exactly once. Since $`b_j\ge t`$ implies $`j\le \lfloor B/2^t\rfloor`$,

```math
 \sum_j b_j\le\sum_{t\ge1}\lfloor B/2^t\rfloor\lt B .
```

The last inequality follows by comparison with the geometric series, strictly at all sufficiently late terms. [Names.lean](Names.lean) proves the integer bound from the deletion inequalities by halving the budget. It uses `propext` and `Quot.sound`. The assignment and deletion arguments are by hand.

The order is tight for address fields in isolation. At $`M=2^k`$ use one field per bit string of length $k$. Its bit at each position is the original bit of that string flipped according to a variable indexed by the strict prefix before that position. Two different strings give different names by their first differing bit. This uses $M-1$ independent variables at cap one. Take $c$ disjoint sets of variables and $c$ such lists for cap $c$.

## A source-valid subcube

For $`m\ge 4`$ choose the largest power of two $n$ with $`2n+2\le m`$. Use data bits $`a_0,\ldots,a_{n-1}`$ at zero-based physical indices $`n,\ldots,2n-1`$. Use the remaining positions for colour (index zero), a phase and $n$ bits $z$, with any surplus bits set to zero by both maps. In the order colour, phase, data and $z$, write

```math
 S=(0,1,a,0),\qquad
 P=(0,0,a,(a_{k_j})_{j=0}^{n-1}) .
```

Every $`k_j`$ ranges independently over $0,\ldots,n-1$. The low $`\log_2 n`$ bits of its address are independent print variables. The higher bits are fixed. A fixed-arity convention can add ignored arguments with fixed valid names. The maps have the required zero source and pair exactly the tails $`(0,0,a,(a_{k_j})_j)`$ with the heads $`(0,1,a,0)`$. Every other word is isolated. All answers are blue.

The set of labels distinguishes all $`n\log_2 n`$ variables jointly. For two choices differing at $j$, a unit vector on one differing index gives different tails at the same nonzero data. The distinguished source plays no role in this comparison.

Fix all variables that feed an arity field, a truth bit or framing, at most $`12M+O(\log(M+1))`$ for two arity bits and at most four truth bits per row. The remaining subcube still has independent variables. The genuine name fields are now fixed as positions. Every remaining variable must occur in at least one such field since otherwise flipping it could not change the decoded answer set. The capacity bound gives

```math
 n\log_2 n\le 12M+O(\log(M+1))+3M-1 .
```

This proves the claimed vertex bound. With the fixed-width slot format it costs $`\Omega(m\log^2 m)`$ printed bits. This last price uses records reserving both slots. The vertex bound uses only the indicated projection layout.

For a rewrite that computes routing from the old names there is no reason for the private variables to generate independent selections. Nor does this argument apply to preserving just one colour. The entire source family has the same answer.
