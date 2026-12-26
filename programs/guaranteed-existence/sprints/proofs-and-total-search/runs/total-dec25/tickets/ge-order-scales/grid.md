# Signed mixing across row budgets and block sizes has a quarter ceiling

**Candidate theorem.** We give an upper bound on the actual feasible dual value in a family of witnesses for the [real ordering coefficient problem](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). The family includes the exact character cutoff used for the [quarter lower bound](../ge-order-peak/exact.md) at `86bdb0850df64e66d66cf8498e6ff1c2e57df56a`. It allows signed mixtures across a two-dimensional grid, including differences of such placements with the same row budget or the same block size. The test uses actual triangle refinements after source deletion and tail averaging.

Let $`L=\log_2 n`$ and take all integer pairs

```math
\mathcal G=\left\{(k,j):
\left\lceil(\log_2 L)^2\right\rceil\le k,\quad
k+\lceil\log_2(2k+1)\rceil\le j\le L-10\log_2 L\right\}.
```

For each pair choose one law as in [the response lemma](response.md) at `680d25fb05a7ab37c2d168c061f4f6d5e80a43cf`, using $k$ covering rows and $`m=2^j`$ labels. Use its exact character cutoff, delete sources, then put the law on a uniform $m$-subset of the $n$ labels, ahead of an independent uniform transitive tail. Denote the resulting mass-one signed measure by $`Y_{k,j}`$. The block laws are invariant under relabeling by the character rule and rank symmetry.

For arbitrary real $`c_{k,j}`$, write $`Y=\sum c_{k,j}Y_{k,j}`$. For sufficiently large $n$ there is a set of at most $`L^2`$ fixed allowed columns, independent of the coefficients, with

```math
\boxed{\displaystyle
\max_{(u,l)\in\mathcal G}|Y(W_{u,l})|
\ \ge\ 2^{-L^2/4-O(L\log L)}
\sum_{(k,j)\in\mathcal G}|c_{k,j}|.}
\qquad (8)
```

In particular, unit constraints on every triangle refinement force total mass at most $`2^{L^2/4+O(L\log L)}`$. The estimate is stable even under very large cancellations between mixing coefficients. Together with the separate [exact exposure candidate](../ge-order-peak/exact.md), this would identify the leading constant within this family. The upper argument here does not assume that lower estimate.

## The fixed columns

For $(u,l)$ specify one directed triangle and $u$ disjoint partial stars, each with

```math
D=\lfloor 5n/2^l\rfloor
```

wins, on labels disjoint from the triangle. Choose any fixed such labeling. Since $u\le L$ and $`2^l`$ exceeds every fixed power of $L$ uniformly on the grid for large $n$, these labels fit. The column fixes $3+uD$ literals. No sums, signs or auxiliary tests are needed to read one column.

For a given measure let $p=m/n$ and set $`x=5\cdot 2^{j-l}`$. We first evaluate the column with the block measure **before** deletion, using a tilde for this evaluation. A triangle must lie inside the block. Within a fixed placement a tested center outside the block cannot beat any selected leaf. All tests involving only the tail or crossing the cut can be checked after fixing the tail order. Thus, conditional on compatibility, only selected centers with their selected leaves impose internal stars. Write $`H_i`$ for the selected leaf count of center $i$.

By (4) of the response lemma, the evaluation is zero for $u\lt k$. For $u\ge k$ choose $k$ of the tested centers and condition on those centers and the triangle entering the block. The probability is

```math
p_*=\frac{(m)_{k+3}}{(n)_{k+3}}
```

with falling factorials. The $k$ leaf counts $`H_1,\ldots,H_k`$ now come from sampling $M=m-k-3$ labels without replacement from $N=n-k-3$ labels with $k$ disjoint groups of size $D$. There is no need to condition on choices involving other groups. Write $Z$ for the centered expectation in (4) for this subset. All other factors, including compatibility and any powers of $1/2$, are bounded by one. Consequently

```math
|\widetilde Y_{k,j}(W_{u,l})|\le
\frac{p_*}{8}\binom uk\mathbb E|Z|.
\qquad (9)
```

At $u=k$ the signed evaluation is **exactly** $`p_*\mathbb E Z/8`$. All centers must then enter, so every leaf in the tail is beaten and no additional tail tests remain.

### Deleting sources is small on this list

Let $J$ count all selected leaves among the $uD$ tested leaves, without conditioning. There are at most $3+J$ required internal edges. In (7) of the response lemma the expectation of $`3^J`$ is bounded by

```math
(1+2p)^{uD}\le\exp(2m uD/n)=\exp(o(m)).
```

Expand over subsets of leaves and use joint selection probability at most $`p^h`$ on each specified $h$-set. All other factors in (7) apart from $`2^{-m}`$ are at most $`2^{O(L^2)}`$, while the minimum $m$ exceeds every fixed power of $L$. Thus the change in each entry is at most $`2^{-m/2}`$ for large $n$, regardless of the relative scales. The argument uses the spectrum of a source intersection. Its signed mass on the bare source alone would not control these entries.

## Separating the scales

In this section $u\ge k$. Put $`b_k=m/2^k`$, $`H=\sum_{i=1}^k H_i`$, $p'=M/N$ and $\theta=Dp'$. Uniformly over the grid,

```math
\theta/x=1+O(L^{-10}+L/m),\qquad
\mathbb E H=k\theta\le 5 k\,2^{j-l}\le 3 b_k.
```

The last inequality uses $`2^l\ge (2u+1)2^u`$. For any positive integer $h$, the union bound on $h$ specified hits gives

```math
\Pr(H\ge h)\le\binom{kD}{h}(p')^h\le (e k\theta/h)^h .
```

Here $p'\le p$. Since $`b_k\ge2k+1`$, the event $`H+k\gt k b_k`$ requires $`H\ge k b_k/2`$. Its probability is at most $`(6e/k)^{k b_k/2}`$ for large $k$. Equations (5) and (6) of the response lemma give, both with and without absolute values on $Z$,

```math
\mathbb E Z =
\mathbb E\prod_{i=1}^k B_{H_i}
+O\left(\exp(-\Omega(k^2\log k))\right),
\qquad B_h=\frac1{h+1}-2^{-h}.
\qquad (10)
```

The nonnegative product is the same in the two estimates. The exceptionally large counts cannot reverse the main signal.

### Bounded means

For $x\le5$ compare the leaf counts with independent Poisson variables of mean $x$. For $`h=\sum_i h_i\le k^2`$ the exact probability is

```math
\left(\prod_{i=1}^k \frac{(D)_{h_i}}{h_i!}\right)
\frac{(M)_h (N-M)_{kD-h}}{(N)_{kD}} .
```

It equals $`(1+o(1))e^{-kx}\prod_i x^{h_i}/h_i!`$ uniformly. To check the relative error, use $`(N)_{kD}=(N)_h(N-h)_{kD-h}`$. Replacing the group factorials, $`(M)_h`$ and $`(N)_h`$ by powers costs $`O(h^2/D+h^2/M)`$ in the logarithm. The remaining no-hit factor is

```math
\prod_{a=0}^{kD-h-1}\left(1-\frac{M-h}{N-h-a}\right).
```

Its logarithm is $-k\theta$ up to $O(hp'+k\theta(h/M+kD/N+p'))$, by expanding each logarithm to first order. The errors tend uniformly to zero since $`D\ge4L^{10}`$, $m$ grows faster than powers of $L$, $`kD/N=O(L/2^l)`$ and $`p'\le L^{-10}`$. Replacing $\theta$ by $x$ in both the exponential and the powers also costs $o(1)$ in the logarithm, even when $x$ is very small. Above $`k^2`$ the hypergeometric and Poisson tails are each $`\exp(-\Omega(k^2\log k))`$ by the same factorial moment bound. This is a multiplicative comparison on the retained counts, essential because the target signal itself decays exponentially in $k$.

For a Poisson count of mean $x$, the expectation of $`B_h`$ is

```math
B(x)=\frac{1-e^{-x}}x-e^{-x/2}.
```

This follows by summing the two series. Thus the right side of (10) is $`(1+o(1)) B(x)^k`$ up to the same additive tail error. Here $B(5)\gt 0.115$, while $B(5/2)\lt0.09$. For example $`0.286\lt e^{-5/4}\lt 0.287`$ by the alternating series through successive orders nine and ten. For $x\le5/4$, use $`0\le B_h\le\binom h2/12`$ by checking $h\le3$ directly and using $1/(h+1)\le1/5$ thereafter. This gives $`B(x)\le x^2/24\lt 0.066`$.

### Larger means

The remaining dyadic possibilities have $x\ge10$. Use $`B_h\le1/(h+1)=\int_0^1 z^h\,dz`$. For $`0\le z_i\le1`$,

```math
\mathbb E\prod_i z_i^{H_i}
\le \left(1-\frac DN\sum_i(1-z_i)\right)^M
\le \prod_i e^{-\theta(1-z_i)} .
```

For the first inequality the expectation is the average product of $M$ distinct entries from a list of $N$ nonnegative numbers, equal to $`z_i`$ on group $i$ and one elsewhere. At a fixed sum this average is maximized by equal entries. Indeed averaging two entries preserves terms containing exactly one of them after pairing, and can only increase terms containing both. Choose a maximizer of least sum of squares to conclude. Integrating gives an upper bound $`\theta^{-k}`$ for the product expectation in (10), at most $`0.102^k`$ for large $n$.

It follows for $\beta=B(5)$ that

```math
\begin{aligned}
\mathbb E Z,\ \mathbb E |Z|&=(1+o(1))\beta^k &&(l=j),\\[0pt]
\mathbb E |Z|&\le 0.104^k &&(l\ne j).
\end{aligned}
\qquad (11)
```

All error estimates are uniform, and $\beta\gt0.115$. The strict gap between scales is the reason for using a separated size grid.

## Inverting the responses without a sign assumption

For each measure put $`a_{k,j}=p_* \beta^k/8`$ and $`v_{k,j}=a_{k,j}c_{k,j}`$. Let $T$ be the pre-deletion response matrix, with entries $`\widetilde Y_{k,j}(W_{u,l})/a_{k,j}`$ at row $(u,l)$ and column $(k,j)$. Use the maximum absolute row sum norm. By (9)–(11) this is a block lower triangular matrix in the row budget.

* At $u=k$, the diagonal entries are $1+o(1)$. The sum of the off-diagonal absolute values within that block is at most $`L(0.104/\beta)^k=o(1)`$. Thus the block inverse has norm at most two for large $n$, by the geometric series.
* At $u\gt k$, the block norm is at most $3\binom uk$. There is at most one matched size per row, and all mismatched sizes give the same geometric saving.

If $z=Tv$, write $`z_u,v_k`$ for the vectors at each row budget, with absent budgets filled by zero. Forward substitution yields

```math
\frac{\|v_u\|_\infty}{u!}
\le 2\|z\|_\infty
+6\sum_{k\lt u}\frac{\|v_k\|_\infty}{k!}.
```

Inductively the left side is at most $`2\cdot 7^u\|z\|_\infty`$. Hence $`\|T^{-1}\|_\infty\le 2^{O(L\log L)}`$. The factorial scaling prevents a loss exponential in the square of $L$.

Each normalizing factor satisfies

```math
-\log_2 a_{k,j}
=(k+3)(L-j)+O(k+1)
\le L^2/4+O(L)
```

because the falling factorial ratio is $`p^{k+3}(1+o(1))`$ uniformly, and $j\ge k$. Let $E$ be the change to the normalized matrix from deleting sources. By the deletion estimate above,

```math
\|E\|_\infty\le L^2\,2^{L^2/4+O(L)-\min_{(k,j)\in\mathcal G}2^j/2}.
```

This gives $`\|T^{-1}E\|_\infty=o(1)`$. Thus the inverse of the actual response matrix $T+E$ has norm at most $`2^{O(L\log L)}`$. Since $(T+E)v$ lists the actual column masses, summing the absolute coefficients over at most $`L^2`$ grid points proves (8).

## Scope and falsifier

The grid includes $`k=\lfloor L/2-2\log_2 L\rfloor`$, $`j=k+\lceil\log_2(2k+1)\rceil`$ from the earlier exact exposure. It also allows independent choices of the two parameters with polynomially larger blocks at a fixed budget. The theorem covers differences of nested placements whenever the marginal functional is the indicated linear combination. Coupling the random placements does not change a linear expectation.

Equation (8) could be falsified by a sequence of grid coefficients of unit absolute sum for which every listed column has mass below $`2^{-(1/4+\epsilon)L^2}`$ for some fixed $\epsilon\gt0$. The proof leaves open interactions that change the character moments above cutoff, apply conditional corrections depending on observed comparisons, or use many closely spaced sizes. It gives no upper bound of this order on arbitrary signed witnesses or on the minimum proof mass itself.
