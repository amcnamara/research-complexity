# When almost integral ternary loads force dyadic counts

**Candidate quantitative obstruction to the [lift](lift.md).** Allow an arbitrary number of ternary places per symbol, arbitrary tags, repeated or unused colors, and different side families in every coordinate. We bound what the product estimate for the number of labels can certify. The proof uses no assumptions about the reader's array. The last section compares this restricted estimate against an explicit unrestricted redesign.

Put
```math
g=\log_3 2,\qquad \nu=\log_{3/2}3,\qquad \rho=\log_{3/2}2=\nu g=\nu-1 .
```

## A stability lemma

On the ternary words of length $d$, let $A_d$ have rows indexed by colors $y$, columns by tags $x$ and entry one exactly when $x$ and $y$ differ everywhere. It is the tensor power of the three-by-three matrix $J-I$ with zero diagonal and ones elsewhere. At depth zero use the one-by-one identity. For a real vector $u$ supported on a set $S$ of $s\ge1$ tags, put

```math
\epsilon=2^{-d}\sum_y \mathrm{dist}((A_d u)_y,\mathbb Z).
```

**Lemma.** If $\epsilon\lt 1/(8s^{1+g})$, rounding $A_du$ to nearest integers gives $A_d v$, where $v$ is supported on $S$, has a common power-of-two denominator at most $s^g$ and satisfies $`\|v-u\|_\infty\le\epsilon`. There are no ties under this hypothesis. The threshold is independent of $d$.

We use three facts.

* **Inverse.** Since $(J-I)^{-1}=(J-2I)/2$, all entries of $A_d^{-1}$ have absolute value $2^{-d}$. Hence the inverse image of any coordinatewise nearest integer vector differs from $u$ by at most $\epsilon$ in each coordinate.
* **Exact denominator.** If $A_d v$ is integral then the inverse makes $v$ dyadic. If its least common denominator is $2^r$ with $r\gt0$, then at least $3^r$ entries are nonzero. To see this, induct on $d$, writing $v_0,v_1,v_2$ for the slices at one place. Each pair sum has integral transform at depth $d-1$. If a pair sum retains denominator $2^r$, use induction on that sum. Otherwise the three slices after scaling by $2^r$ have identical parity vectors, nonzero since the denominator is least. Each $2v_i$ has integral transform by adding two pair sums and subtracting the third. All three have denominator $2^{r-1}$ and need at least $3^{r-1}$ entries each, using nonvanishing for $r=1$. Depth zero is integral.
* **Sum of distances.** For any $v$ on the grid of step $1/L$, $L$ a power of two, either $A_d v$ is integral or the sum of its distances to integers is at least $2^d/L$. At depth zero this is immediate. If two or more color slices have nonintegral entries, add their inductive bounds. If exactly one does, modulo integers that slice equals the transform of twice a tag slice up to sign. Indeed the three outputs are transforms of the three pair sums. The doubled slice has denominator dividing $L/2$, giving the same bound. The exceptional case requires $L\ge2$. Counting nonintegral outputs instead would fail already at $d=1,L=4$ on the tag numerators $(3,1,1)$, whose output is $(2,0,0)$ modulo four.

**Proof of the lemma.** Induct on $s$. For a singleton the one entry appears in $2^d$ rows, so round the entry itself. In general call a tag small in a place if its symbol there occurs in at most $s/2$ tags of $S$. At most one tag is small nowhere, since a strict majority symbol is unique in each place.

For any tag small somewhere, take that symbol slice $u_i$ of size $s_i$ in such a place. The transform of $2u_i$ is a signed sum of the three output slices. Its normalized error at depth $d-1$ is at most $2\epsilon$, which is below $1/(8s_i^{1+g})$. By induction, after dividing back by two, we can round the chosen entry with error at most $\epsilon$ onto a dyadic grid of denominator at most $2s_i^g$. Do this separately for all such tags. Take the largest of these powers of two, or one, as common denominator $L\le2s^g$. Set all entries outside $S$ to zero.

If one tag remains, some row containing it has error at most $\epsilon$, by averaging over its $2^d$ rows. Choose the remaining entry so that this row hits its nearest integer exactly. The entry still lies on the common grid and changes by at most $s\epsilon$. Thus the tentative vector $v$ has

```math
\|A_d(v-u)\|_\infty\le (2s-1)\epsilon\lt 1/(2L).
```

In a row where $A_d v$ is nonintegral its distance to the integers is at least $1/L$, so $A_d u$ retains at least half that distance. By the sum-of-distances fact, any such row forces $\epsilon\ge1/(2L)$, a contradiction. Hence $A_d v$ is exactly the nearest integer vector, uniquely. The inverse and exact-denominator facts now give the claimed stronger bounds.

## How many tags can be active?

Write $N(S)$ for the colors incident to at least one tag in $S$. Then

```math
2^{-d}|N(S)|\ge s^{1/\nu}. \qquad (1)
```

For the induction write $c=1/\nu$ and sort the three tag slice sizes $a\ge b\ge e$. Two color slices see at least the first tag slice and the third sees at least the second. Thus the left side is at least $a^c+b^c/2$. This is at least $(a+2b)^c$. For $0\lt x=b/a\le1$, the function $((1+2x)^c-1)/x^c$ increases to $1/2$ since its derivative has the sign of $1-(1+2x)^{c-1}$. Zero sizes and depth zero give the boundary cases.

## Which redesigns the estimate rules out

Use the exact [binary model](lift.md) and write $B=M^{1/t}$. Consider the following sufficient method of building supplier boxes.

1. In each axis separately, partition the indices arbitrarily into nonempty components. Within each component choose any depth $d$ and tag for each index. Give each color $y$ any integer number $m_y\ge0$ of available sides in that component, of size at most $w$. For each index and **each** color incident to its tag, some side of that color must contain the index. Sides may include other indices.
2. Price a component by $R_C=2^{-d}\sum_y m_y$, and an axis by $R_i=\sum_C R_C$. Using the ternary cover of the concatenated tags as in [the lift](lift.md#a-family-of-ternary-components) gives a budget of $2\prod_i R_i$ labels. In detail, independently permute the three symbols in each ternary place of the centers. Expand each center into all products of its available sides. Coverage is preserved since every incident color provides a side. For a given product of components the expected count is at most $2(3/2)^{\sum d}\prod_C(3^{-d}\sum_y m_y)$, where the product takes one factor per axis. Sum over choices and fix a realization no larger than the expectation.
3. For the obstruction grant the more permissive numerical test $\prod_i R_i\le M$ and ignore all array costs beyond width. Thus failure applies even with the factor two waived and arbitrary local decoders. The test is a restriction on the accounting. An economical selection of expanded boxes could beat the estimate. Unrestricted covers need not have this form.

Some axis has $R_i\le B$. On that axis give each tag weight $u_x$ equal to its number of indices divided by $w$ within its component. The side capacities force $A_d u\le m$. By (1), each component has $s\le R_C^\nu$ active tags. Its normalized error is at most its slack $R_C-\sum_x u_x$. These slacks sum to $\eta=R_i-h/w\ge0$. If

```math
\eta\lt \frac1{8B^{\nu+\rho}},
```

the stability lemma applies to every component. Rounding the loads gives integral transforms with dyadic tag weights of common denominator at most $B^\rho$, since all denominators are powers of two. The sum $z$ of the rounded tag weights over all components satisfies

```math
|z-h/w|\le\eta. \qquad (2)
```

Indeed each tag has $2^d$ incident colors, so the difference of totals is the signed sum of rounding errors normalized separately in each component. In the simpler method with $m_y=1$ everywhere, $R_i$ itself has denominator at most $B^\rho$ since $(3/2)^d\le B$ for every used depth.

## An unrestricted control and a growing penalty for the estimate

Take $k$ a growing multiple of three, $\alpha=\ell+1/3$ for an integer $\ell\ge1$, $h=k\alpha$, $t=k^2$ and

```math
p=\left\lceil\log_2\left(\alpha^t (th)^2\right)\right\rceil .
```

For $1\le\ell\le k$ we have $0\le B-\alpha=O(\alpha\log k/k^2)$. Draw $M$ independent products of cyclic intervals of length $k$, with independent uniform starts. Any word has miss probability at most $\exp(-M/\alpha^t)\le\exp(-(th)^2)$. The union bound over $h^t$ words is below one. Fix a successful cover. The [parent cyclic matrix](../sb-array/square.md#square-proof) realizes every interval with $k$ bits simultaneously. Volume gives $K\ge h/B\gt k-1$ for large $k$, so $K=Q=k$. This construction uses no randomness at execution time.

By contrast suppose $B-\alpha\lt1/(16B^{\nu+\rho})$. Every dyadic rational of denominator at most $B^\rho$ lies at distance at least $1/(3B^\rho)$ from $\alpha$. Any successful numerical test has $w\ge h/B$. If $w\lt k$, then $h/w$ is between $\alpha$ and $B$ and (2) gives an immediate contradiction. If $w\ge k$ and $\eta\lt1/(8B^{\nu+\rho})$, (2) would put $z$ within $(B-\alpha)+2\eta\lt1/(3B^\rho)$ of $\alpha$, again impossible. Thus $\alpha-h/w\ge 1/(16B^{\nu+\rho})$, and

```math
w-k\ge\frac{k}{16\alpha B^{\nu+\rho}} .
```

For example $\ell=\lfloor k^{1/6}\rfloor$ gives a polynomially growing penalty, since $1+\nu+\rho=2\nu\lt6$. This holds under all the tag and side changes above, including unbounded depths.

**One side per color.** For the simpler estimate it suffices that $B-\alpha\lt 1/(3B^\rho)$. Then $R_i\le\alpha-1/(3B^\rho)$, forcing $w-k\ge k/(3\alpha B^\rho)$. This is of order at least $k/\alpha^\nu$. On aligned widths the [upper comparison](aligned.md) matches the exponent. Neither penalty lower bounds $Q-K$.

**Shorter words.** With the same $p$ formula and $t=k$, the cyclic proof still gives $Q\le k$, with $K\ge k-O(\log k)$ by volume. For $\ell=\lfloor k^{1/6}\rfloor$ we still have $B-\alpha\lt1/(16B^{\nu+\rho})$ eventually. The polynomial obstruction to the price test persists even where volume and random cyclic covering alone leave a logarithmic interval for the true gap.

## Checks

[Lee.lean](Lee.lean) verifies the sum-of-distances inequality in integer form. For any integer input $f$, representatives specified by any integer array $q$ and modulus $2^r$, if the sum of absolute values of $A_d f-2^r q$ is below $2^d$, all transformed entries are divisible by $2^r$. Take nearest representatives and divide by the modulus. The other statements are hand proofs.

[stability.py](stability.py) checks all depth-one inputs modulo four and all depth-two inputs modulo two and four. In the last case it finds 64 exact vectors, minimum nonzero Lee weight four and minimum nonzero Hamming weight two. It also checks 511 nonempty supports and 4860 perturbations, of which 26 meet the stronger sufficient threshold with $s^2$ in the denominator. The replay does not test arbitrary protocols. Priority and independent review remain open.
