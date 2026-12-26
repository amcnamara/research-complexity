# One extra pigeon preserves a signed lower bound

For $m=n+2$ pigeons and $n\ge 1$ holes, let $T$ and $T_F$ denote minimum **real** total coefficient size without and with functionality. In the complete unary encoding,

```math
\frac{n^2 2^n}{10n+1}\ \le\ T_F\ \le\ T,\qquad T_F=\Theta(n2^n).
```

The lower bound uses one signed measure supported on maps. Its projection after forgetting **any** row is the normalized Potechin–Zhang measure. Their zero-pairing rule after forgetting one row fails, but only two sizes of centered products need estimates. The upper bound for $T_F$ uses Tripodo's certificate. A matching upper bound for $T$ does not follow.

## Accounting and competing extensions

Use [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9, Remark 10, Proposition 12, Definition 13 and §4 question 1. The input in each case is any assignment of $mn=n(n+2)$ bits $`x_{ij}`$. Twin literals are complements. Return any violated clause. There are $m$ empty-row events, $`n\binom m2`$ same-hole pairs of distinct pigeons and, only with functionality, $`m\binom n2`$ same-pigeon pairs of distinct holes. On a board with row sums $`r_i`$ and column sums $`c_j`$, the numbers violated are respectively $`\#\{i:r_i=0\}`$, $`\sum_j\binom{c_j}2`$ and, when present, $`\sum_i\binom{r_i}2`$. The Boolean and twin relations add no violation on this domain.

A column is a violation indicator times any consistent product of literals. An identity writes one pointwise as a real linear combination of columns. Its cost is the sum of absolute coefficients. This is the Boolean quotient with uncharged Boolean and twin relations. There is no degree cap, auxiliary variable, approximation or random choice of proof. For a signed functional $L$ of mass one, $`|L(W)|\le b`$ for every column implies cost at least $1/b$ by linearity, also for integer identities.

* **Primal.** Ignore the extra row. Every old violation remains valid and the old identity still holds, with unchanged costs. Theorem 2 gives $`T\le 2^{5(n+1)}`$. Projecting a surplus dual to fewer rows likewise preserves feasibility, in the direction giving an **upper** bound on the surplus optimum.
* **Independent dual extension.** Attaching a uniform one-hot row to the mass-one tight witness produces a new bare collision of mass $`1/n^2`$, even though old collision masses vanish for $n\ge2$ before refinement. Every old column bound survives by factoring out the probability of a new row constraint. Old row marginals are uniform, so even an arbitrary independent one-hot law gives some collision of mass at least $`1/n^2`$. This caps the objective after rescaling at $`n^2`$. Neither convention removes those collisions. Attaching a zero row instead costs one on its empty-row event.
* **Copying the formula literally.** On $n+2$ rows, reusing the tight alternating sum over all subsets of size at most $n$ with signs $`(-1)^{n-s}`$ on normalized injection laws of size $s$ gives total $n+1$ by the partial binomial sum. For a fixed collision, terms with both rows selected vanish. The remaining signed count is $`0+2=2`$ (neither row gives a full alternating sum, each choice of one row gives a sum truncated just before the last term). Its mass after normalization is $`2/((n+1)n^2)`$ because the unselected letter is independent uniform. Again the failure already occurs before refinement.

## A compatible extension

Identify a one-hot board with a word in $`[n]^m`$ and give all other boards weight zero. For each set $S$ of at most $n$ rows let $`P_S`$ be uniform injection on $S$ with independent uniform letters elsewhere. For $m=n+1$ or $m=n+2$ define

```math
L_m=\sum_{S\subseteq[m],\ |S|\le n}
(-1)^{n-|S|}\binom{m-|S|-1}{n-|S|} P_S. \qquad (1)
```

At $m=n+1$ this is Definition 15 divided by its expectation under the uniform word law, since the density of $`P_S`$ is the injection indicator times $`n^{|S|}(n-|S|)!/n!`$. At $m=n+2$ the extra factor is $`n+1-|S|`$.

For row tests $`f_i`$ write $`a_i`$ for their uniform means and $`g_i=f_i-a_i`$. Let $`E_U`$ average over a uniform injection of $U$ into the holes. Then

```math
L_m\left(\prod_i f_i\right)
=\sum_{|U|\le n}\left(\prod_{i\notin U} a_i\right)
E_U\prod_{i\in U}g_i. \qquad (2)
```

Indeed expand each centered product on the right. For the term indexed by $S$ of retained uncentered tests the coefficient is $`\sum_{k=0}^{n-|S|}(-1)^k\binom{m-|S|}k`$, precisely (1) by Pascal cancellation. The injection marginal on $S$ is uniform. Thus the mass is one. Setting any test to one deletes that row in (2), proving the projection claim. On at most $n$ tested rows one recovers the full injection law by expansion.

Empty rows and functionality violations vanish even after refinement. For any surviving collision column the two colliding rows are fixed to the same hole $j$ and all others have arbitrary allowed sets, including empty or full sets. Every such box is realized using negative literals. This covers all columns in both conventions, even those containing multiple violations.

## The first refinement and the bound on every column

Index the $n$ rows outside the collision by $i\in[n]$, with allowed-set indicators $`f_i`$. Let $\pi$ be a uniform permutation of the holes. Put $`G=\prod_i g_i(\pi(i))`$ and $`G_i=\prod_{k\ne i}g_k(\pi(k))`$. For $L=L_{n+2}$,

```math
n^2 L(W)=\mathbb E G+
\sum_{i=1}^n a_i\left(2\mathbb E[G_i\mid\pi(i)=j]-\mathbb E G_i\right). \qquad (3)
```

Group (2) by the set of selected rows outside the collision. For size at most $n-2$ all four choices of the colliding rows fit, and summing reconstructs two identical singleton tests on distinct images, hence zero. For size $n$ neither fits and the two means give $`1/n^2`$. For size $n-1$ omit row $i$. With $q=1/n$, the possible collision factors sum to $`q^2+2q(\mathbf 1_{\pi(i)=j}-q)`$ since either selected collision row takes the remaining hole. This gives (3).

Two unrestricted rows outside the collision force zero. With one unrestricted row and the other $n-1$ rows fixed to $j$, only the omitted unrestricted row contributes. Its pinned product is $`(-1/n)^{n-1}`$. Its unpinned mean is $`(2-n)(-1/n)^{n-1}`$, by considering where $j$ falls. Thus the mass is $`(-1)^{n-1}/n^n`$. This uses the minimum $n-1$ extra literals to break zero. For $n\ge2$ it disproves the analogue of Lemma 19 and the corresponding exact sign flip of Corollary 21. It does **not** disprove dual feasibility after scaling. For $n=1$ the collision already has mass one.

Use the [Carlen–Lieb–Loss permanent inequality, Theorem 1.1](https://arxiv.org/abs/math/0508096) (Methods and Applications of Analysis, 2006). On $r$ letters the absolute uniform permutation average of a product of row functions is at most the product of their uniform root mean squares. This follows by dividing the theorem by $r!$. For completeness, take absolute values and normalize each nonzero row to mean square one. Among tuples of nonnegative normalized rows maximizing the permanent, minimize the sum of squared distances of their entrywise squares to the all-ones vector, possible by compactness. Replace two rows $u,v$ by two copies of $`\sqrt{(u^2+v^2)/2}`$ entrywise. Each paired contribution on distinct letters $a,b$ cannot decrease since $`u_a v_b+v_a u_b\le\sqrt{u_a^2+v_a^2}\sqrt{u_b^2+v_b^2}`$. Strict convexity forces all rows identical. The arithmetic-geometric mean inequality now gives the bound, with zero rows trivial.

The full mean square of $`g_i`$ is $`a_i(1-a_i)\le 1/4`$. Consequently $`|\mathbb E G|\le 2^{-n}`$ and $`|\mathbb E G_i|\le 2^{-(n-1)}`$ by inserting a constant row. After pinning, each remaining mean square on $n-1$ letters is at most $`n/(4(n-1))`$. For $n\ge 2$ this costs a factor at most $`(n/(n-1))^{(n-1)/2}\le\sqrt e\lt 2`$ on the product. For $n=1$ the empty product is one. Equation (3) gives

```math
|L(W)|\le \frac{2^{-n}+5n\,2^{-(n-1)}}{n^2}.
```

This proves the claimed lower bound without relying on a preprint. For even $n$, giving all $n$ remaining rows the same half of the holes containing $j$ makes $G$ a constant of magnitude $`2^{-n}`$, $`\mathbb E G_i=0`$ and each pinned product $2G$. Thus $`|L(W)|=(1+2n)/(n^2 2^n)`$. This particular lift has the right order even before comparison with a primal.

## Matching functional upper bound and prior comparison

[Tripodo, Hexagon 2611.01187v1](https://hexagonmath.org/pdf/2611.01187v1), 27 November 2026, Proposition 14 and Lemma 15, treats these same real columns. The matching-supported lower witness there yields $`(2^{n+2}-n-3)/(n+1)`$ for $n\ge4$. It already proves exponential mass in both conventions. The new lower estimate gains a factor of order $`n^2`$ over that expression. The following is the specialization of the preprint's upper construction, included so the comparison can be checked directly.

On **every** Boolean board let $z$ count empty holes. Write $2+z$ as the number of empty rows plus the sum of column excesses minus the sum of row excesses, where excess at count $k$ is $`\max(k-1,0)`$. Indeed total marks cancel. In each line count each mark after the first by specifying the first and later mark and excluding all positions before the first. This uses $`R=m+n\binom m2+m\binom n2`$ unit terms including the empty rows. Subtraction of row excess uses functionality. Multiply by

```math
\frac1{2+z}=\int_0^1 u\,u^z\,du
=\sum_{H\subseteq[n]}\frac{(-1)^{|H|}}{(|H|+1)(|H|+2)}
\mathbf 1_{\text{all holes in }H\text{ empty}}.
```

This is the expansion of a product with one factor $1-(1-u)$ for each empty hole and one for each occupied hole. Every surviving product is a permitted column. The resulting mass is at most

```math
R\int_0^1 u(2-u)^n\,du
=R\,\frac{2^{n+2}-n-3}{(n+1)(n+2)}
=O(n2^n).
```

Before merging, at most $`R2^n`$ terms have degree at most $mn$, coefficient magnitude at most $1/2$ and $O(\log(n+2))$ coefficient bits each. Enumerating all pairs of an excess or empty-row term and a hole subset takes $`O(R2^n mn)`$ elementary bit operations using dense literal masks, with denominators precomputed. Merging cannot increase mass. A common denominator dividing $`((n+2)!)^2`$ suffices after merging, so $O(n\log(n+2))$ coefficient bits per column suffice. The upper bound is rational and does not imply an integer identity of the same cost. No small binary comparator or ordinary search bound is asserted.

## Exact checks and scope

Run `python3 check.py` here. It forms atom weights by (1) using elementary symmetric functions of occupancy counts, sums directly over boxes and compares with (3). Row and hole symmetry fix the colliding pair and hole. Permuting residual rows permits multisets of masks. The check also verifies deletion, mass and the first failure.

| Holes | Maps | Box representatives | Maximum absolute mass |
|---|---|---|---|
| 1 | 1 | 2 | 1 |
| 2 | 16 | 10 | $5/16$ |
| 3 | 243 | 120 | $22/243$ |
| 4 | 4096 | 3876 | $9/256$ |

These are finite checks of the given measure. The argument for all sizes is a hand proof. Priority remains open. The plain upper comparison still lacks a way to charge a within-row pair to a legal source. For example, a row occupying two holes with every other row empty has row excess one and no same-hole pair. The two encodings cannot simply share the excess calculation as a certificate.
