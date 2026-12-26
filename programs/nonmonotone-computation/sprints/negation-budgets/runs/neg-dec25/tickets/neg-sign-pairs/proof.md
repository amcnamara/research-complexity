# One NOT on independent conflicts

**SIGN · reuse.** A total increasing output with this guard always has a polynomial positive simulation. A single pair or any bounded number costs at most a constant factor. For growing numbers of pairs, a fixed power saving is possible under the [external sparse matching premise](saving.md#premise-and-comparison). In particular the premise gives infinitely many even $N$ with a linear source, all $N$ bits essential and paired, and positive size greater than $`N^{1+\delta}`$ for a fixed $`\delta\gt0`$, even with pointwise error one third. The [colored block construction](saving.md) is the main lower bound.

Three distinct substitution tests are useful. Recovering the input while preserving the guard has an exact width-two criterion below. Positive wiring that uses the same branch interface for every target has a [sharp order of query growth](calls.md). For arbitrary redesign we get a numerical limit on transfers from the earlier hard split and a different construction that does transfer a power gap.

## Upper bound for arbitrary rewriting

Use exact Boolean DAGs with binary AND and OR, one unary NOT, free inputs, constants and wires, and unrestricted sharing. Let $n$ count the independent inputs, including any auxiliary data, and $s$ all gates. Write $`M(F)`$ for minimum positive gate count. Identify words with supports. For disjoint two-element sets $`e_j`$ of input positions define

```math
C(x)=\bigvee_{j=1}^m [e_j\subseteq x].
```

The NOT complements $C$. Freeze its output **at every use simultaneously** to zero and to one, giving positive circuits $`A\le B`$ respectively. The output is $`F=A\lor(B\land\neg C)`$. For it to be increasing it is necessary and sufficient that on every conflict-free $x$ with $`B(x)=1`$, all $`A(x\cup e_j)=1`$. Necessity uses those full-cube extensions. For sufficiency, any larger word with a conflict contains such an extension. Within either side the appropriate branch is increasing.

Specialize [SHARE's forced-word identity](../neg-share-eliminate/masks.md) at `cff622e60b41ac41628b751006e6e8e565b87f5c` to obtain

```math
F(x)=B(x)\land\bigwedge_{j=1}^m A(x\cup e_j),
\qquad M(F)\le(m+1)(s-1)+m. \qquad (1)
```

Indeed any true input passes every test by total monotonicity and branch order. A false word with no conflict fails $B$. Otherwise one force leaves the word unchanged and $A$ rejects. Each frozen DAG uses at most $`s-1`$ gates, constants implement each force, and the final AND costs $m$. For $`m=0`$ use $B$ alone. One pair costs at most $`2s-1`$. Always $`m\le n/2`$, so even the unrestricted minimum is at most quadratic in $`n+s`$. There is no expansion in the number of consumers of the complemented wire.

[Ikenmeyer et al., Theorem 1.3, p. 3](https://arxiv.org/pdf/1711.01904#page=3) identifies hazard-free size with monotone size for increasing functions. Hazard freedom requires stable ternary evaluation when all Boolean resolutions agree. Here only the Boolean cube, including inconsistent pairs, is prescribed. For a data bit $w$, take $`A=C\land w`$ and $`B=C\lor w`$. The displayed switch computes $w$ on every word. At $`w=1`$ and one pair with ports one and unknown, all other pairs zero, its ternary evaluation is unknown. Neither constant substitution for the NOT suffices on all Boolean words. The hazard-free theorem does not apply to this source.

## Recovering the input and the guard

Here $G$ is a nonconstant increasing guard on $k$ original bits. Allow a positive encoder $E$ into arbitrary independent pairs and data and a monotone decoder $D$. Demand

```math
D(E(x))=x,\qquad G(D(z))=C(z)\quad\text{for every lifted word }z. \qquad (2)
```

This works **if and only if every minimal true support of $G$ has size at most two**. The fewest pairs then equal the number of minimal true supports.

**Width.** For any true $x$, join the encodings of the singleton inputs supported in $x$. The decoded join contains $x$. By (2) the join itself must have a conflict. Its two ports were supplied by at most two singleton encodings. Encoding their union dominates both, so this union is already true for $G$. Apply this to minimal $x$.

**Count.** For each minimal true $x$ choose an active pair in $`E(x)`$. The word consisting of this pair alone lies below $`E(x)`$. Its decoding is true for $G$ and contained in $x$, hence equals $x$. Two different minimal supports cannot charge the same pair.

**Realization.** Write $G$ as an OR of products of endpoint bits, using a repeated endpoint for a singleton. Copy every original bit onto a data position and onto each incident port. Decode bit $i$ by OR of two conditions.

* Its data bit and every port labeled $i$ are one.
* Some pair incident to $i$ is active.

This recovers the original bits on the encoding. An active pair makes both its decoded endpoints true. In the absence of a conflict, a true product of decoded endpoints would force both of its ports to one, a contradiction. This also works for overlapping edges, repeated labels and loops. Compute all pair products once. The incident conjunctions use at most $`2m`$ ANDs, the updates at most $`2m`$ ORs, and the conflict OR at most $m$ more gates. Thus any total increasing single-switch output guarded by a graph with $m$ listed products transfers to disjoint pairs with $`O(m)`$ extra gates. Compose its branches with $D$ and use (2), which makes the result increasing on the full cube. Copying the input bits back to the ports is free. The constant zero guard uses zero pairs. Constant one cannot satisfy (2) since the all-zero lifted word has no conflict.

Even a weakened low-side decoder meets a barrier. Suppose $`G=[|x|\ge t]`$ with $`3\le t\le k`$, the encoder sends low words to conflict-free words, and the decoder sends conflict-free words to low words. Require only $`D(E(x))\supseteq x`$ at one weight $`1\le a\le t-2`$. Fix a $t$-set and a core of $`a-1`$ of its elements. Join the encodings of the core plus each individual remaining element. Any two such supports have union of size at most $`a+1\lt t`$, so the join cannot contain a conflict. But its decoding must cover the entire $t$-set. This is why the [saving construction](saving.md#one-split) reads a separate support per live cell.

### Test for a prescribed encoder

For an arbitrary fixed positive $E$, define $`L(z)=\{i:E(\{i\})\subseteq z\}`$ and $`U_j=\bigcap\{x:e_j\subseteq E(x)\}`$, with an empty intersection equal to the full original word. A decoder in (2) exists exactly under the following three conditions.

1. $E$ reflects inclusion.
2. $`G(L(z))=0`$ on all conflict-free $z$.
3. $`G(U_j)=1`$ for each pair $j$.

They are necessary since $`L(z)\subseteq D(z)`$, $`D(e_j)\subseteq U_j`$, and a monotone left inverse reflects order through the encoder. For sufficiency use $`D(z)=L(z)\cup\bigcup_{j:e_j\subseteq z}U_j`$. Inclusion reflection gives $`L(E(x))=x`$ and the added sets lie in $x$ there. The other two conditions decide the guard off the encoding. This gives a positive decoder of size $`O(k(N+1))`$ on $N$ lifted bits using fixed masks, with no efficiency assumption about finding those masks.

## Preserving just the target

Let a positive substitution of total DAG cost $p$ recover a particular function $h$ from a total increasing pair source, regardless of how that source was designed. By (1),

```math
M(h)\le p+(m+1)(s-1)+m. \qquad (3)
```

Compute the substituted wires once and share them across all forced evaluations. This applies even with gates selected after inspecting $h$ and without either equality in (2).

In [SHARE's price comparison, (4) and (5)](../neg-share-eliminate/price.md) at `c42c36dba7b491b442d17b753dddfdd876e92b11` take the binary split. Conditional on its sparse seed, the parent $`h_I`$ needs $`K^{2-o(1)}`$ positive gates, on $`K^{o(1)}`$ bits, while the two clipped children each cost at most $K$. With $`s\le K^{1+o(1)}`$ and $`p\le K^{2-\eta}`$ for fixed $`\eta\gt0`$, (3) requires $`m\ge K^{1-o(1)}`$. Thus even target-specific transfers at this cost cannot use only polynomially many pairs in the **original bit length**. This bound leaves open using nearly $K$ pairs. A universal construction limited to positive access to branch values faces the separate [exponential obstruction](calls.md#a-universal-lift-of-a-weight-switch-would-be-expensive).

The [power example](saving.md) chooses its own block split and pays explicitly for both the new ports and the positive encoding. It uses a whole list of layer-specific child circuits and has no implication that a particular near-square majority split admits such a lift. The exponent between the power lower bound and the quadratic upper bound remains open. See [checks and comparisons](checks.md).
