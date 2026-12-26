# A positive circuit from separators of reversed pairs

**RANDOM · saving · candidate.** The answer is yes. A single list of polynomially many products suffices. One product can combine points from exponentially many cells. Each purchased separator only has to answer on the two sides of its own product.

## Claim

Take a nonconstant increasing bit $h$ on $m$ raw inputs. Let $`s=S_1(h)`$ and $`M=S_0(h)`$ be the minimum exact sizes with at most one NOT and with none. Charge each binary AND, binary OR and unary NOT, including input complements. Constants, wires and fan-out are free. Allow arbitrary nonuniform redesign, depth and sharing. Set $`d=m+1`$. Let $Y$ be the minimal winners and $Z$ the maximal losers. For any positive tests $`P_i`$ with nonnegative weights $`w_i`$, write

```math
\begin{aligned}
W&=\sum_i w_i,\qquad T=\sum_i w_i(s+1+S_0(P_i)),\qquad a(x)=\sum_i w_iP_i(x),\\[0pt]
g(y,z)&=a(y)-a(z)\ge1,\qquad B(y,z)=\sum_i w_i(1-P_i(y))P_i(z).
\end{aligned}
```

Require the gap on **every** pair in $`Y\times Z`$. Pool by truth table if necessary. We may take $`1\le W\le T/(s+1)\lt\infty`$. For $`b\ge1`$ call a nonempty product $`U\times V\subseteq Y\times Z`$ eligible if $`B\gt bg`$ throughout it. Its price is the minimum positive circuit size on the raw inputs accepting $U$ and rejecting $V$ with no other requirements. Write $`R_b`$ for the largest of these minima, zero for an empty collection.

**Theorem.** There is an absolute constant $C$ such that

```math
M\le C\left((1+b)(d^2T+d^3 W)+d^3 R_b\right)
  \le 2C d^3\left((1+b)T+R_b\right). \qquad (1)
```

The cubic estimate uses the standard sorting network theorem. An elementary proof below gives $`d^4 W`$ in place of $`d^3 W`$. More precisely, in the first bound we can replace $`C d^3 R_b`$ by the **joint** positive gate count to supply a particular list of at most $`C d^3`$ eligible separators, one output per product. Their specifications depend on the given tests and the nonuniform choices below, before choosing any of the separator circuits. The construction tolerates every simultaneous choice of their unspecified answers on $`Y\cup Z`$.

For any two nonempty subsets of the winners and losers the same estimate bounds the minimum price of *separating those subsets*, with eligibility restricted accordingly. The base charge $`s+1`$ is retained. The full-bit conclusion uses the complete extremal sets or a separate extension argument.

## Two products at each scale

If $`(1+b)T\ge2^m`$, use at most $`2(2^m-1)`$ gates for $h$ by recursively ORing the low cofactor with the high cofactor AND the selected variable. This works by monotonicity and takes no separators. Otherwise $`\log(2+(1+b)W)=O(d)`$.

Take $`\theta`$ midway between $`\min_Y a`$ and $`\max_Z a`$. On both sides $`1/2\le |a(x)-\theta|\le W`$. Group each side by the unique level $`j=0,\ldots,m`$ with $`D_j=2^{j-1}\le |a(x)-\theta|\lt 2D_j`$. Write $`Y_j,Z_j`$ for those sets, and use subscripts $`\le j`$ for cumulative unions. Build separators $`A_j,C_j`$ respectively for

```math
Y_j\times Z_{\le j},\qquad Y_{\le j}\times Z_j .
\qquad (2)
```

An empty side allows a constant. Starting at zero, replace the current output $F$ at each successive level by $`(F\lor A_j)\land C_j`$. It accepts all winners through this level, since the OR accepts the old and new winners and the AND preserves them. Earlier losers survive the OR as zeros, and $`C_j`$ kills new losers. No circuit needs to recognize a level. Positivity extends the extremal decisions to the entire cube.

Fix one nonempty product from (2), and put $`D=D_j`$. All its cross gaps lie in $`[D,4D)`$ and $`D\le W`$. On the union of its sides use the pseudometric

```math
\Delta(x,x')=\sum_i w_i|P_i(x)-P_i(x')|,\qquad
\Delta(y,z)=g(y,z)+2B(y,z).
\qquad (3)
```

Set $`\ell=4(1+2b)D`$. Every cross pair at distance greater than $`\ell`$ satisfies the required strict inequality. We need a way to use this pairwise fact for **whole products**.

## Cells and boundary points

Use $`H=16d`$. Put all points in a uniformly random order and independently pick a uniform integer $`r\in\{1,\ldots,H\}`$. Assign each point $x$ to the first center within $`r\ell`$ of it, using every point as a possible center. This is always defined. Call $x$ good if its assigned center is within $`(r-1)\ell`$. This is a discrete variation of the random permutation and radius construction in [Krauthgamer, Lee, Mendel and Naor, proof of Lemma 1.7](https://arxiv.org/pdf/cs/0412008#page=6).

Let $`n_r(x)`$ denote the number of points in the closed ball of radius $`r\ell`$. Conditional on $r$ the assigned center is uniform in that ball. Therefore

```math
\Pr[x\text{ is not good}]
=\frac1H\sum_{r=1}^{H}\left(1-\frac{n_{r-1}(x)}{n_r(x)}\right)
\le \frac{\log(n_H(x)/n_0(x))}{H}
\le\frac{m\log 2}{H}\lt\frac1{16}.
\qquad (4)
```

The log here is natural. Multiplicity at distance zero causes no issue. If two good points are within $`\ell`$, each chosen center is an admissible center for the other point by the triangle inequality. They must have chosen the same first center. Thus **good points in different cells** lie more than $`\ell`$ apart. All points in a single cell lie within $`2H\ell`$ of each other.

Fix $`K=2d+1`$ independent partitions so that each point is good in a strict majority. Indeed, the probability of failure for one point is at most $`2^K(1/16)^{K/2}=2^{-K}`$, so a union bound suffices. These partitions are used only in specifying products for separators.

## One shared sample for nearby pairs

Put $`L=8H(1+2b)`$, so $`2H\ell=LD`$. Take $`J=\lceil32LdW/D\rceil`$ independent indices with probabilities $`w_i/W`$. Write $`N(x)`$ for the unweighted count of ones among the sampled answers. There is a list with total charged price at most $`4JT/W`$ for which

```math
N(y)\gt N(z)\quad\text{whenever}\quad \Delta(y,z)\le LD
\qquad (5)
```

on this product. Indeed, a single difference $`X=P_i(y)-P_i(z)`$ has $`\mathbb E X\ge D/W`$ and $`\mathbb E X^2=\Delta(y,z)/W\le LD/W`$ there. With $`\lambda=1/(2L)`$, the inequality $`e^u\le1+u+u^2`$ for $`|u|\le1`$ gives

```math
\mathbb E e^{-\lambda X}
\le 1-\lambda D/W+\lambda^2 LD/W
\le \exp(-D/(4LW)).
```

Markov's inequality on the product of exponentials bounds failure by $`e^{-8d}`$ per pair. There are at most $`2^{2m}`$ pairs. Price failure has probability at most one quarter by its expectation. Fix one successful list for all $K$ partitions. This pays for every occurrence even if a gate could be shared.

## One product per digit

Within a partition, for each cell $c$ choose $`k_c`$ equal to the minimum $N$ of any winner there, or $`J+1`$ if absent. Every loser there has $`N\lt k_c`$ by (5). Give the cell offset $`t_c=J+1-k_c`$, with $`0\le t_c\le J+1`$. For each of its $`p=\lceil\log_2(J+2)\rceil`$ binary digits $q$, take

```math
\begin{aligned}
U_q&=\{y:\ y\text{ is a good winner and bit }q\text{ of }t_{c(y)}\text{ is one}\},\\[0pt]
V_q&=\{z:\ z\text{ is a good loser and bit }q\text{ of }t_{c(z)}\text{ is zero}\}.
\end{aligned} \qquad (6)
```

The domain here is the fixed product from (2). Every pair in $`U_q\times V_q`$ lies in different cells and has both endpoints good. Hence the entire product is eligible if nonempty. Take **one** positive separator $`Q_q`$ for this product, using a constant for an empty side. Output

```math
\left[N(x)+\sum_{q=0}^{p-1}2^q Q_q(x)\ge J+1\right].
\qquad (7)
```

At a good winner all required one bits are present. Additional ones can only help. At a good loser all required zero bits are present. The reconstructed integer is thus at least the offset on good winners and at most the offset on good losers. This proves (7) correct on every good point, even if none of the separators behaves predictably elsewhere. Majority over the $K$ outputs now separates (2).

The sets of good points and the offsets may be expensive to compute. The only information about them used by the circuit is supplied by the **paid** outputs $`Q_q`$. Arbitrarily many products for *individual pairs* of cells would not give the stated price. Formula (6) uses unions on both sides.

## Gate count

Sort the $J$ sampled wires once for this product to obtain all thresholds of $N$. The [Ajtai–Komlós–Szemerédi sorting theorem](https://doi.org/10.1007/BF02579338) gives $`O(J\log(2J))`$ comparators, each one AND and one OR. For an elementary alternative sort two halves recursively and merge using [Batcher's odd-even merge](https://doi.org/10.1145/1468075.1468121), padding by zeros to a power of two. For descending Boolean lists, recursively merge odd positions and even positions separately. Their one counts differ by zero, one or two, with the odd list ahead. Interleave, then compare positions $`(2,3),(4,5),\ldots`$ to fix the sole possible inversion when the difference is two. A pair is the base case. Thus merging costs $`O(J\log(2J))`$ gates and this alternative sorting costs $`O(J\log^2(2J))`$.

Each partition needs just $`O(J)`$ additional gates for (7). For each possible offset word $v$ use the sorted threshold $`[N\ge J+1-v]`$ or a constant. Combine these $`2^p\lt2(J+2)`$ leaves as a binary tree in digit order. At any split let $`G_0,G_1`$ be the two continuations. Since $`G_0\le G_1`$ for the same remaining digits, $`G_0\lor(Q_q\land G_1)`$ selects correctly. This tree uses no negative literals. For majority use insertion sorting on the $K$ output wires in $`O(K^2)`$ gates.

Since $`J=O((1+b)d^2 W/D)`$ and $`p=O(d)`$, per product the cost outside the $`Kp`$ separator outputs is

```math
O(JT/W+Jd+KJ+K^2).
```

Sum over at most $`2d`$ products with $`\sum 1/D\le 2\sum_{j\ge0}2^{1-j}=8`$, and add $`O(d)`$ for composing levels. Since $`W\ge1`$, this gives the first term of (1). Elementary sorting adds at most $`O((1+b)d^4 W)`$. The number of purchased outputs is $`O(d^3)`$. Separate minimum circuits suffice, and joint production can only improve the estimate. This proves (1).

## What the bound forces

If $`(1+b)(d^2T+d^3W)\le M/(2C)`$, with $`M\gt0`$, **one** eligible product already requires at least $`M/(2Cd^3)`$ gates on its own two sets of inputs. It lies within a product (2). This conclusion allows every positive redesign. Conversely, if every eligible product has one side of size at most $u$, then $`R_b\le mu`$ by ORing winner minterms or ANDing clauses excluding individual losers. For the latter use the OR of all coordinates zero at that loser. In either construction no winner is below a loser. This recovers the small-side case as a consequence.

The estimate is structural. It supplies no universal small price for the products (6), nor a polynomial one-NOT source for a hard total bit.
