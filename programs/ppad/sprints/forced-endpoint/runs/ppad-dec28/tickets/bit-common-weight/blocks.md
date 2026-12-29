# A limit on expanding columns in blocks

Here is a different obstruction for a rank estimate, with **no restriction on the description length** of its proposed weights. Use the [bank in the control](limits.md) with $`T=\Theta(r/\log\log r)`$ trits, or just its inherited [joint list](../bit-linear-bank/joint.md) at `6117baad0c91dedea147bdefa071f52f1bb01af0`, adjusting $T$ accordingly. In both cases there is a separate superpolynomial lower bound on the actual scalar for every tree and completion.

The estimate studied here expands weighted columns in a product basis, retains terms below an additive cost threshold, and pays one unit of rank per exceptional column. It can use the entire bank to choose arbitrary local bases, costs, weights, row blocks, cut, mask and reached diagonal subset. It must keep the local choices fixed across frequencies. It can vary thresholds by frequency. This estimate does **not** yield even a superpolynomial saving. The proof allows growing blocks and arbitrary dependence on the full column word. It does not lower-bound ordinary matrix rank by the number of expansion terms.

## A dimension lemma for modulations

Let $`S\subseteq\{0,1\}^b`$ and work in $`\mathbb F_4^S`$. For each $`x\in S`$ take a vector $`v_x`$ with $`v_x(x)\ne0`$. No other components are prescribed. Write $`D_\alpha`$ for the diagonal matrix on $S$ with entries $`\omega^{\alpha\cdot z}`$ at $`z\in S`$ for uniform $`\alpha\in\mathbb F_3^b`$. Then for **any** linear subspace $U$,

```math
\sum_{x\in S}\Pr_\alpha[D_\alpha v_x\in U]\le\dim U .
\qquad (5)
```

For each $x$ call the event's probability $`p_x`$. On any remaining coordinates $`A\subseteq S`$ let $`r(A)`$ be the dimension of the projection of $U$ there. Choose $`x\in A`$ with maximum $`p_x`$ and write $`J\subseteq A`$ for the support of its projected vector. It contains $x$. On these positions the modulated vectors span the coordinate space of dimension $`|J|`$ by character orthogonality on distinct labels, since all the entries on $J$ are nonzero.

Choose $`|J|`$ frequencies giving a basis. Translating all those frequencies by the same group element preserves independence by invertible diagonal scaling. Among these translated frequencies, every hit of $U$ projects to a vector on $A$ that is zero outside $J$. That subspace of the projection has dimension $`r(A)-r(A\setminus J)`$ by rank-nullity. Average over translations and use maximality of $`p_x`$ to get

```math
\sum_{y\in J}p_y\le |J|p_x\le r(A)-r(A\setminus J).
```

Remove $J$ and repeat until empty. The sum telescopes, proving (5). The probabilities always concern the original $U$, even as its projections are used to bound them. [Peel.lean](Peel.lean) verifies the translate count and the induction with the projected basis and dimension constraints as hypotheses.

Fix any ordered basis on the full local cube, put positive masses $`p_j`$ summing to one on its elements and give them costs $`-\log_2 p_j`$. Let $`c(v)`$ be the maximum cost among the nonzero coefficients of a nonzero vector in this basis. Then

```math
\sum_{x\in S}\mathbb E_\alpha\, 2^{-c(D_\alpha v_x)}\le1 .
\qquad (6)
```

For a proper subset $S$, interpret this statement for vectors on the **full** cube, with nonzero designated coordinates in $S$ and diagonal modulation on all positions. More generally the modulation may be arbitrary off $S$ as long as its restriction to $S$ has the stated law. For any threshold $z$ in $`[0,1]`$ the event $`2^{-c}\ge z`$ forces the vector into the span of basis elements of mass at least $z$. Project that span onto $S$ and use (5). Its dimension is at most the number of these basis elements. Integrate the resulting bound over $z$ to get (6). This is just summation over the intervals between distinct masses. Each summand may maximize independently over its vector and any fixed nonzero scalings on $S$ before drawing the modulation, since (5) held for every such list. The argument also applies to any coordinate slice obtained by fixing some of the local bits, with uniform modulation on the remaining bits.

## What is being priced

Take a square of $K$ diagonal labels across a data cut, with distinct Boolean row words and distinct Boolean column words as in [the reduction](reduction.md#prints-and-admissible-choices). Denote the paired labels by $`x(y),y`$. These words use $k$ data coordinates per side, with all other inputs pinned. The following proof applies even to an arbitrary pairing. If $`K\le3^T`$ the nonzero diagonal already rules out savings, so take $`K>3^T`$.

Partition the row positions into blocks of length at most $b$ with

```math
b h=o(T),\qquad h=3\lfloor\sqrt{\log_2 r}/3\rfloor .
```

For example any fixed power $`b\le r^{1-\varepsilon}`$ with $`\varepsilon>0`$ works. For each full column word $y$ the weight on row $x$ is a product of arbitrary functions $`g_{i,y}(x_i)`$ on the row blocks $i$. Its value at $`x(y)`$ is one, so each factor is nonzero there. Nonzero row and column scalings can always be removed for free. Drop also the pure row and pure column parts of the phase. Each weighted column extends to the whole row cube as the product of

```math
v_{i,y,\lambda}(x_i)=g_{i,y}(x_i)\omega^{x_i^\top (B_\lambda y)_i}
```

for the mixed matrix $`B_\lambda`$. Use a fixed local basis and masses as above for each block, across all words and frequencies. Set $`C_\lambda(y)=\sum_i c_i(v_{i,y,\lambda})`$. The maximum total cost in the product expansion is exactly this sum, since products of nonzero local coefficients are nonzero.

At frequency $`\lambda`$ one can upper-bound rank by

```math
R_\lambda=2^{a_\lambda}+\#\{y:C_\lambda(y)>a_\lambda\},
\qquad a_\lambda\ge0 .
\qquad (7)
```

Indeed the retained product basis indices have mass at least $`2^{-a_\lambda}`$ each under a probability distribution. There are at most $`2^{a_\lambda}`$ of them. Restricting to the selected rows cannot increase the rank. One may also simply pay $K$ for all columns at a frequency. This is a specific counting rule. Direct exploitation of sparse coefficient sets, cancellation across terms, changing bases with the frequency, and dimensions of general spans may give better estimates.

## Why most blocks see a uniform phase

Call a block bad at a column word $y$ if the frequency-induced modulation from the inherited trits $`Q(z)`$ in [step 2 of the bank](../bit-linear-bank/joint.md#what-the-bank-reads) is not uniform on the block's ordinary positions. Here ordinary means outside the special set of size $`M=2^{\lfloor(\log_2 r)^{3/4}\rfloor}`$. The trits in question ignore all special positions. Hold all other frequencies fixed. Uniformity fails only if there is a nonzero direction on those ordinary row coordinates pairing to zero against the ordinary part of $y$ under **every** polar matrix of these trits.

If $h$ distinct blocks are bad, choose one such direction per block. They are independent by disjoint supports. Their common annihilator on ordinary columns has dimension below $h$, by [the simultaneous polar property](../bit-linear-bank/rectangles.md#reduce-the-question-to-bilinear-maps) at the same revision. It applies to any two $h$-spaces, using zero extension of the row directions and the ordinary column directions to the whole parameter space. The pure terms and the switches are irrelevant to these mixed differences.

There are at most $`r^h3^{bh}`$ choices of the blocks and directions once the partition is fixed. Each permits fewer than or equal to $`2^{h+M}`$ Boolean words, by projecting the ordinary words to pivots and allowing all special bits. Thus there are at most

```math
r^h 3^{bh}2^{h+M}=2^{o(T)}
```

columns with at least $h$ bad blocks. No probabilistic union bound over partitions or possible supports is needed. The polar property and the resulting count are deterministic and simultaneous.

## Total cost on all frequencies

For block $i$ and fixed values of its special row bits, let $`q_i(a)`$ be the largest possible expected value of $`2^{-c_i}`$ under uniform modulation on the ordinary bits, among all local vectors with nonzero value at the word with ordinary part $a$ and those special bits. Allow fixed scalings from other frequencies. Their effect is absorbed into the vector before maximization. Equation (6) on the coordinate slice gives $`\sum_a q_i(a)\le1`$. This holds separately for each special pattern. On a good block, Jensen's inequality shows that the expected cost at the designated row word is at least $`-\log_2 q_i(a)`$. No independence between different blocks is used.

We may assume each mass on a block of length $`b_i`$ is at least $`r^{-3}2^{-b_i}/(1+r^{-3})`$. To see this, replace the old distribution by its mixture with the uniform distribution in proportions $`1:r^{-3}`$. All costs increase by at most $`\log_2(1+r^{-3})`$ per block. A proposed threshold can be raised by this much per block at total multiplicative loss $`1+o(1)`$ in (7). This also handles zero masses with infinite old costs by ignoring them before the change. Under this convention costs and the numbers $`-\log_2 q_i`$ are at most $`b_i+O(\log r)`$ on each block.

For uniform $y$ over the selected columns, the average of the sum of $`-\log_2 q_i`$ over all blocks is at least $`\log_2 K-M`$. Indeed, for fixed values of all special row bits the product of the $`q_i`$ sums to at most one on the remaining row words. The row words are distinct. Summing these products over all chosen words gives at most $`2^M`$, so the estimate follows by concavity of the logarithm. Discarding bad blocks costs at most $`h(b+O(\log r))=o(T)`$ on every column with fewer than $h$ bad blocks. The other $`2^{o(T)}`$ columns have negligible contribution since $`K>3^T`$ and all costs total $`O(r\log r)`$. Therefore

```math
\mathbb E_{y,\lambda} C_\lambda(y)\ge\log_2 K-o(T).
```

Let $`p=\mathbb E_\lambda R_\lambda/K`$, allowing the direct payment $K$. At directly paid frequencies count every column as exceptional and use threshold zero for the estimate below. The overall fraction of exceptions is at most $p$ and $`\mathbb E_\lambda 2^{a_\lambda}\le Kp`$. Hence

```math
\log_2 K-o(T)\le\mathbb E C_\lambda(y)
 \le \log_2(Kp)+O(r\log r)p .
```

It follows that $`p\ge 2^{-o(T)}`$. Otherwise on a subsequence $`p\le2^{-\delta T}`$ for some constant $`\delta>0`$, contradicting this display. In particular $`\sum_\lambda R_\lambda\ge 3^T K\,2^{-o(T)}`$. The same obstruction holds with column and row roles exchanged for the whole test.

The conclusion survives if the full column is presented as a sum of products and the truncation test retains it only when **all** those products meet the same cost threshold. Choose one product per column nonzero on the diagonal. Those choices can be made before the frequencies. They are covered by the proof, and counting exceptions for all the products can only be more expensive.

This argument bounds the numerical estimate (7), including the best masses for a prescribed expansion. It leaves open whether a common weight can give a much smaller sum of actual ranks. The probability, projection, entropy and application steps are hand proofs. The finite counting result `peel` uses only `propext`, `Classical.choice` and `Quot.sound`, with [the same Lean installation](reduction.md#the-change-in-asymptotic-target).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-weight
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Peel.lean")
```
