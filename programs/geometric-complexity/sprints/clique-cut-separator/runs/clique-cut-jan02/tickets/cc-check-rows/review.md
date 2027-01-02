# Independent review of the signed row criterion

**Confirmed.** An admissible set exists for every observation map. Both implications hold under both price conventions. The independent count for the converse gives the stronger bound

```math
 \tau\le s+2n+7m-2\le s+2n+13m+3.
```

| Price | What a factorization of width $s$ prevents on all rows | What suffices on one common admissible $D$ |
|---|---|---|
| Fixed $`\sigma_a`$ | Every $`H(v,y)\lt a`$, with equality allowed | Exclude every such strict failure at this same $a$ |
| Minimum over positive shifts | Every $`v\in Y`$ | Exclude all of $Y$ and derive one positive shift |

This reviews [the parent's (32)–(34)](../cc-adversary-canonical/criterion.md#exact-criterion) for `cc-adversary-canonical` under [transfer](../../../../../../OBLIGATIONS.md). The pin is `3b39d10be21ed8f3940d6f9fa442eee835282831`. All 38 pinned hashes matched. The verdict is limited to the statement supplied for this check. It does not cover the optional error criterion (35) or the parent's other reductions.

## Independence and setting

I froze the test and prior exposure before reading the parent. I had previously reviewed the opening, scale, dimension, equivalent, coupling, accuracy, selection and squares questions. That includes related shifted ranks, determinant arguments with repeated rows in the accuracy work, and affine lifts. The frozen challenges concerned high leverage, norm approximation cost, exceptional rows, vacuous tests and the possibility of needing a different set or shift per column. I checked these by a simultaneous deletion identity, a different planar construction and direct finite separation. [Sources and replays](sources.md) distinguish the overlap, formal coverage and priority.

Let $X,Y$ be disjoint nonempty sets of binary words of length $n$. Write $`\delta=\min_{x\in X,y\in Y}H(x,y)\ge1`$, and $`\sigma_a=\mathrm{rank}_+((H(x,y)-a)_{x\in X,y\in Y})`$ for $`0\lt a\le\delta`$. Take $`\tau=\sigma_a`$ for a specified admissible shift or $`\tau=\min_{0\lt a\le\delta}\sigma_a`$ for the optimized question. Rank counts real nonnegative products exact on the whole table, with rank zero for the zero table. Let $`s\ge0`$ and $`k\ge1`$ be integers. Choose one $`f:X\to\mathbb R_{\ge0}^s`$. Set

```math
 b_x=(1,x,f(x)),\qquad
 t=\dim\mathrm{span}\{b_x:x\in X\},\qquad
 m=\min\{|X|,(1+2k^2)t\}.
```

The signed test on $D$ uses all real coefficients satisfying

```math
 \sum_{x\in D}\lambda_x=1,\qquad \|\lambda\|_2\le1/k,\qquad
 v=\sum_{x\in D}\lambda_x x\in[0,1]^n,\qquad
 \sum_{x\in D}\lambda_x f(x)\ge0
```

with the last inequality coordinatewise. There is no randomness, uniformity or coefficient bit budget.

## Existence and the unrestricted implication

The [row calculation](selection.md) chooses $m$ distinct rows in their actual $t$-dimensional span. It gives every omitted $z$ an expansion of $`b_z`$ with squared coefficient norm at most $`t/(m+1-t)\lt1/(2k^2)`$ whenever $m$ is untruncated and rows are omitted. This is stronger than required. When $D=X$ the covering condition is empty. For the converse below **any** set satisfying the stated non-strict radius works.

For the forward direction take the specified shift or choose one attaining the minimum. Such a shift exists because the possible ranks form a nonempty subset of the finite integers from zero through $`\min(|X|,|Y|)`$. No limiting shift at zero is needed. Pad an exact factorization to $s$ products and let $f$ be its left vector and $`g_y\ge0`$ its right vector. Since $y$ is binary, on the cube

```math
 H(v,y)=\sum_{j:y_j=0}v_j+\sum_{j:y_j=1}(1-v_j).
```

For any signed affine combination on **all** of $X$ retaining the cube and nonnegative combined observations, this gives

```math
 H(v,y)-a=\sum_x\lambda_x(H(x,y)-a)
 =g_y^\top\sum_x\lambda_x f(x)\ge0 .
```

The norm is unrestricted. This excludes every fixed-shift failure, and positivity of the chosen shift excludes all forbidden words. With $s=0$ the right side is an empty sum. For example, $`X=\{01,10\}`$ and $`Y=\{00,11\}`$ at $a=1$ give a zero table, so treating equality as failure would break the implication.

## One shift for every column

Now assume one $f$ and one admissible $D$ prevent all failures in the chosen test. If $D=X$, the singleton decomposition always uses at most $m$ products for any admissible shift. This covers the vacuous case $`k^2\gt m`$, when the affine and norm requirements alone are inconsistent by Cauchy–Schwarz.

Otherwise put $`W=X\setminus D`$. The exact coefficient test is nonempty. For each $`z\in W`$ the coefficients from admissibility give sum one, projection $z$, nonnegative observation vector $`f(z)`$ and norm at most $`1/(\sqrt2\,k)`$. The signed test domain on $D$ is compact as a closed subset of a bounded ball. Write $V$ for its compact projected image.

* **Fixed.** On all of $V$ the distances are at least the supplied $a$. Use it unchanged.
* **Optimized.** Since $`V\cap Y=\varnothing`$, continuity and finiteness give a single positive number

```math
 a=\min\left\{\delta,\ \min_{v\in V,\ y\in Y}H(v,y)\right\}.
```

The cap by $`\delta`$ protects the selected rows too. There is no promised numerical lower bound on this shift. The [two-column example](columns.md#two-columns-with-very-different-admissible-margins) attains margins $1/2$ and $`2^{-2048}`$ on the same $D$.

Replace only the norm bound by the [coefficient lift](ball.md). Every previously chosen representation of an omitted row fits. Every point of the new lift still projects into $V$. The number of inequalities is at most

```math
 B=s+2n+6m-3,
```

charging all observation and cube bounds and using affine equations for the sum and projection. Fix one lift point per omitted word. The [finite separation argument](columns.md) uses the $B$ slack functions evaluated there and one constant to factor all omitted rows. Every column gets its own nonnegative coefficients on this **same** list. Restoring the $m$ selected words by indicators costs $m$ further products. This proves the displayed upper bound $B+1+m$ at exactly the chosen shift. For the minimum price use $`\tau\le\sigma_a`$.

## Check of the original argument and limits

The pinned argument also works as written. Its padded tree costs at most $12m+1$ inequalities. The subsequent convex hull costs $m+1$ for the nonnegative scale and selected weights. At scale zero the homogenized cube bounds force the old projected part to zero. At positive scale division recovers a valid point. Convex combinations preserve the common affine distance lower bound. Affine Farkas on a nonempty system pays one constant in addition to the inequalities, giving $`s+2n+12m+1+(m+1)+1=s+2n+13m+3`$. No boundedness of hidden fibers is needed. The improved count above uses direct row restoration and a smaller coefficient lift.

**Remaining decision.** This is an equivalence up to the stated overhead. It provides no small successful $f$ on the full [clique grid](../../../../MODEL.md#the-registered-test) and no proof of failure for every small $f$. A distinct follow-up would test whether allowing different admissible sets for different columns still bounds the price with comparable overhead. The current proof would then lose its single list of slack functions. No such relaxation is used here.
