# Independent mixed responses after choosing the labels

The [equivalence with an exponential support-rank deficit](reduction.md#the-change-in-asymptotic-target) survives a stronger normalization. Take **all disjoint-linkage products** admitting the required history and all nonempty reached diagonal subsets. Even **after** selecting such a subset, allow an arbitrary change of ternary basis and drop every response direction that is a sum of a row function and a column function on this very square. This gives one representative per distinct mixed phase, the most favorable of the linear normalizations considered below.

In this convention a universal superpolynomial saving is still equivalent to a universal exponential saving in $`K/h(Q)`$. This result avoids padding by answers that are constant on a product. It uses a new estimate on quadratic observations built from a linear number of physically shared squares. As a second application, for $`u\to\infty`$ with $`u\le\log_2 n`$, these observations cut every constant-transcript rectangle down to size at most $`2^{u-1}`$ on one side with just $`O(n/\sqrt u)`$ replies. Here $n$ counts literal parameters, $`n=\Theta(r)`$.

## Image dimension of the polar map

Let $s$ be a positive integer with $`s\le n`$, and put

```math
m_0=\left\lceil 2^{16}(n/s)^2\right\rceil,\qquad
a=\left\lceil 64 n/s\right\rceil.
```

For sufficiently large lengths with $`m_0\le s/8`$ there exist $s$ homogeneous quadratics $Z$ on $`\mathbb F_3^n`$ such that for **every** integer $`m_0\le m\le s/8`$ and all subspaces $U,V$ of dimensions at least $a,m$ respectively,

```math
\dim\mathrm{span}\{Z(x+y)-Z(x)-Z(y):x\in U,\ y\in V\}
    \gt 3m/4.
\qquad (13)
```

The roles can be reversed. In fact with the proof below, it suffices to take one of the two dimensions merely $a$, even when $m$ is much larger. There is no disjointness requirement on these formal subspaces.

Use the ternary [shared encoder](../bit-linear-bank/rectangles.md#shared-encoder) at `6117baad0c91dedea147bdefa071f52f1bb01af0`. Its matrix $C$ has $`M=O(n)`$ rows, relative distance greater than $`3/5`$ and a linear wire circuit. Produce its symbols and all their squares once. Choose $s$ independent uniform linear combinations of the squares and eventually fix them. There are $`O(n)`$ preprocessing wires and products, including all inputs to squares. Dense free mixing takes $`O(ns)`$ trits to list and operations to evaluate. This choice is nonuniform with no runtime randomness. We may retain independent square coefficients on distinct Boolean pairs and affine terms as in [the physical normalization](reduction.md#prints-and-admissible-choices).

Write $`B_i`$ for the symmetric matrix of polar differences of response $i$ over the ambient ternary space. With weight vector $w$ the matrix is $`2 C^\top\mathrm{diag}(w) C`$. For any fixed nonzero vector $x$, the row $`x^\top B_i`$ is uniform on $`\mathbb F_3^n`$. Indeed the rows of $C$ where $`Cx`$ is nonzero span the whole dual. A dependence among the columns there would give disjoint supports of two nonzero codewords. Taking independent linear combinations of the $s$ random weight vectors gives independent uniform weight vectors for any fixed list of linearly independent coefficient vectors. We use no independence between different rows of an individual polar matrix.

### Count deficiencies while exposing matrices

Fix $m$. If (13) fails, we can select $a$ independent vectors in $U$, as the rows of an $`a\times n`$ matrix $P$. The output image span lies in some space of dimension $`q=\lfloor 3m/4\rfloor`$. There are at most $`3^{an}`$ choices of $P$ and at most $`3^{sq}`$ spaces of dimension $q$ by listing a basis. Choose once and for all a basis of the annihilator of each such space. It gives $`l=s-q`$ independent linear combinations of the polar matrices. Call these $`B'_1,\ldots,B'_l`$. The stack of the blocks $`P B'_i`$ must have rank at most $`n-m`$, since the common right kernel contains $V$.

For these **fixed** choices expose the blocks in order. If the current row space has dimension at most $`n-m`$, the conditional probability that the next block adds fewer than $a$ dimensions is at most

```math
(3^a-1)3^{-m}\le 3^{a-m}.
```

Some nonzero row combination would have to belong to the previous row space. For each such combination, independence of the rows of $P$ makes it the image of a nonzero vector, so the preceding uniformity applies. Crucially, this argument pays for **no enumeration of the possible kernels** $V$.

At most $`n/a`$ blocks can add all $a$ dimensions. To remain within the rank cap, every prefix must be within it. Allow any pattern of successful additions and multiply the conditional bounds at each deficient block. This bounds the failure probability for the chosen $P$ and output space by

```math
2^l 3^{-(m-a)(l-n/a)} .
```

[Stack.lean](Stack.lean) proves the underlying count `exposure`, with states the current row spaces and choices the independent weight vectors. The integer called `fuel` is $`\lfloor(n-\mathrm{rank})/a\rfloor`$. Staying valid without decreasing it requires a deficient block. With $`d=3^{m-a}`$ the count divided by the total number of sequences is at most $`2^l d^{\lfloor n/a\rfloor-l}`$.

Here $`l\ge29s/32`$, $`n/a\le s/64`$, $`a/m\le65/2^{16}`$ and $`an\le65sm/2^{16}`$. Thus including both choice counts we get

```math
3^{an+sq} 2^l 3^{-(m-a)(l-n/a)}\le 3^{-sm/10} .
```

The sum over $m$ is less than one. This proves the simultaneous estimate. It suffices to use the original homogeneous presentation in proving (13). On disjoint parameters all four-corner differences after restricting to Boolean words are unchanged by replacing diagonal squares by affine terms or collecting dependent products.

### Consequence for rectangles

For an integer $u$ in the opening range take $`s=\lceil512 n/\sqrt u\rceil`$ at sufficiently large lengths. Then $`a\le m_0\le u\le s/8`$. Any set with more than $`2^{u-1}`$ distinct Boolean labels has ternary difference span of dimension at least $u$, by projecting its affine hull onto pivot coordinates. On a constant-transcript rectangle, four-corner differences make the polar map vanish on the two difference spans. This contradicts (13) if both sides exceed $`2^{u-1}`$. It works across every cut of the explicit selectable family since there is one raw literal per parameter.

The previous [simultaneous rectangle proof](../bit-linear-bank/rectangles.md) used $`O(n/\log u)`$ replies on its range. Here one can take, for example, $`u=\lfloor(\log_2 n)^{3/4}\rfloor`$ to get a subpolynomial ceiling on the smaller side at $`O(n/(\log n)^{3/8})`$ replies. This is an obstruction to extracting large fully specified submatrices. It makes no assertion of low bond after a free filling.

## Dropping all separable combinations on the final square

On a reached square let $F$ denote the list of centered trits, of length $p$. Define $W$ to be the span of all four-corner differences of $F$ and set $`w=\dim W`$. A frequency annihilates $W$ exactly when its exponent is the sum of two pure functions. To see sufficiency subtract the row and column through a fixed pair of base labels, using the four-corner identity. The converse follows by subtraction. Frequencies in the same coset of the annihilator therefore have equal rank at **every** fixed weight, by nonzero row and column scalings. Let $`L_{\mathrm{mix}}(F)`$ minimize the sum over just one frequency from each coset. Thus

```math
L_{\mathrm{mix}}(F)=3^{w-p} L(F),\qquad L_{\mathrm{mix}}(F)\ge3^w .
\qquad (14)
```

This statistic is unaffected by the choice of representatives or a change of output basis. Keeping a basis modulo constants alone, or using the full list, gives at least this much cost. Deleting the pure terms can change the reached relation. For the decision lower bound one must restore the factor in (14) or separately pay for that change. At sublinear depth the factor has sublinear logarithm.

Use the maximum $A$ of $`\log_2(K/h(Q))`$ over **all** admissible disjoint-linkage products for the original tree and history, as in [the reduction](reduction.md#the-change-in-asymptotic-target). The same proof works when taking the maximum over all histories as well. We do not restrict this result to old maximum masks, since adding genuine observations may change which masks are maximum.

Suppose a sequence with $`t=o(r)`$ and a fixed linear physical budget has $`A=o(r)`$ on an unbounded subsequence. On that subsequence append $s$ new replies $Z$ constructed above, keeping the old tree on every extension, where

```math
s=\left\lceil\sqrt{n\left(A+t+n/\sqrt{\log_2 n}\right)}\right\rceil .
```

Then $`s=o(n)`$, $`A+t=o(s)`$ and $`m_0=O(\sqrt{\log n})`$. The extended observation scheme still has linear physical cost with a fixed constant. It can keep all old scalar completions wherever these had been specified. The new replies are computed once on the full parameter vector and are independent of the tree.

Take **any** chosen product, history and subset of $K$ reached diagonals for the extended scheme. It is also admissible for the preceding history. Let $`\ell\le t`$ be the old depth and write $`F=(Q,Z')`$ on the square, where $`Z'`$ is centered by the new replies. From (14) and [the frequency slice inequality](reduction.md#appending-replies),

```math
L_{\mathrm{mix}}(F)\ge3^{w-\ell}L(Q)
                   \ge3^{w-t}K2^{-A}.
\qquad (15)
```

If $`\log_2 K\lt m_0`$, no superpolynomial saving is possible even at unit cost. Otherwise use

```math
m=\min(\lceil\log_2 K\rceil,\lfloor s/8\rfloor).
```

Both ternary difference spans have dimension at least $m$. Equation (13) gives $`w\gt 3m/4`$ by projecting four-corner differences onto the added answers. If $`m=\lceil\log_2 K\rceil`$, (14) gives $`L_{\mathrm{mix}}(F)\ge K`$ since $`3^{3/4}>2`$. Otherwise $`w=\Omega(s)`$ and (15) gives a cost larger than $K$. This holds even for sets chosen with full knowledge of the bank and the unchanged tree.

Conversely, if every sequence admits a positive exponential rate for $`K/h`$, the untrimmed frequency cost is at most $`3^t h`$ for a suitable weight. All the trimmed costs are smaller still. This proves the claimed equivalence, including selection of a basis **after** the final diagonal choice. It addresses linear dependencies and arbitrary pure row and column terms. Replacing the responses by arbitrary nonlinear functions of a history is a different operation.

## Comparison and replay

This is a lossy two-source rank condenser in the terminology of [Forbes and Guruswami, Definition 4.1](https://arxiv.org/pdf/1411.7455#page=11). Their [Proposition C.13](https://arxiv.org/pdf/1411.7455#page=44) uses a uniform matrix on the entire tensor product, granting arbitrary bilinear coefficients. Here the output coordinates come from a fixed linear number of squares of linearly computed symbols. A single random output has only $`O(n)`$ random trits. The proof only needs uniform images of individual nonzero directions and independence between outputs. The dependence between rows within one matrix may be arbitrary subject to that property. The earlier encoder is a hand construction. Uniformity, the stack specialization, the union bound, the rectangle conclusion and the transfer to mixed ranks are hand proofs. The axiom report for `exposure` lists only `propext`, `Classical.choice` and `Quot.sound`. Replay with [the same toolchain](reduction.md#the-change-in-asymptotic-target).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-weight
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Stack.lean")
```
