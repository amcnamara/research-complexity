# Exact minimum rank on every full optimizer region after a polynomial redesign

**GROUP · Main conditional result for [slack](../../../../../../OBLIGATIONS.md).** Let $G$ denote the matrix of the [direct target losses](../../../../MODEL.md) on all mixtures and all words. Use its ordinary rank $`d=\mathrm{rank}(G)\le D`$ and the single-region parameter $`R(Q)`$ of [equation (16)](slice.md#the-price-of-one-region). Every negative polytope has $`R(Q)\ge d`$, since a full cell affinely spans the mixture simplex. The lower bound is attainable under a polynomial change of the joint budget.

**Theorem.** Suppose there is a real negative lift of price $a$ and a joint nonnegative dictionary of width $b$ for its body, working on every mixture, word and negative vertex. With $`s=a+b+D+3`$, there is a possibly different negative polytope $`Q_*`$ whose total price for a negative lift and the entire joint dictionary is $`O(a+b s^2\log s)`$ and which satisfies

```math
 \begin{aligned}
 R(Q_*)&=d,\\[0pt]
 \max_{z\in Q_*}\mathrm{rank}_+\big([G_w(x)+T_w(z)]_{w,x}\big)&\le d+1.
 \end{aligned}                                                                  \qquad (33)
```

Here $`T_w(z)`$ is the **actual** support deficit on $`Q_*`$. Each full cell has nonnegative target rank exactly $d$. Every other cell has rank at most $d$. The second line holds separately at each point, with a fresh dictionary allowed. One joint dictionary is still paid for in the total price.

Consequently a polynomial solution, if it exists, has a polynomial representative on which **no excess over ordinary rank is needed within any optimizer region**. At that representative the raw grouped test with a target gap charges at most $`d+1`$ per group up to an arbitrarily small row shift chosen before the final scale. Even arbitrary convex combinations of words are allowed in this last assertion. The conclusion is conditional. It does not prove a polynomial solution exists, preserve a strict counting-order budget or bound the cost of sharing the different local dictionaries.

## Widely separated blocks

Start with [the bounded sections](redesign.md) and their rescaled dictionary. Thus the minimum strictly positive sampled entry $`\eta`$ satisfies (32), with $`\eta`$ reduced to at most $`1/2`$ for the added simplex slack. Regard each word as its column $`g_x`$ of integer losses on pure masks. Its value at $w$ is the expectation $`g_x(w)=G_w(x)`$. These columns span a space of dimension $d$, since the pure masks are included. Their entries lie between zero and $`(n+1)^2`$. Define

```math
 K=d!(n+1)^{2d},\qquad \delta=\frac1{100d},\qquad \tau=\frac1{100dK}.
```

Whenever an original word column lies in the span of independent original word columns, its unique coefficients have absolute value at most $K$. Use independent rows of the same number and Cramer's rule, with nonzero integer denominator. This bound concerns the target, independent of any real entries of the lifts.

Use [the ratio addition](ratio.md#the-relative-scales-needed-for-one-multiplier-list) with $l$ perturbed inequalities, mesh $`\beta=(1+\delta)^{1/l}`$, and a single change. For the last knot use the smallest positive integer $J$ with $`\beta^{2J-1}\ge l/(\eta\tau)`$. Thus the within-block factor stays $`1+\delta`$, while the tail bound uses $`\tau`$. The new polygon costs $`O(\log(2+J))`$ by reflection. Since $`\log K=O(d\log(n+2))`$ and $`l\le b+2`$, the total charge from (27), (32) is still $`O(b s^2\log s)`$ per side.

Fix any common optimizer region of the sum of the starting negative body and the addition. Every mixture in this region has the same winning point on the addition by fixing one decomposition. Use the [single basis and common minimizer](ratio.md#from-any-joint-dictionary-to-the-common-addition) there. To recall the shared data, the old positive slack vectors at **one** old winning vertex give a vector per word, each entry zero or in $`[\eta,1]`$. Their dot products against the perturbed basis multipliers, evaluated on the old slacks, give exactly the functions $`g_x(w)`$ on this region. The same permutation and adjacent knots minimize at every row, including ties. This needs no bound on the number of rows.

Group words by the first occupied block of their slack vector, in order from largest multiplier to smallest. Drop words identically zero on the region, restoring them by zero columns at the end. For a block let $`s_w`$ be its first multiplier and $`r_x>0`$ the dot product of the reference weights of the block with the word's slacks there. The [adjacent comparisons](ratio.md#what-one-minimizer-enforces) give the following simultaneous bounds for every word $x$ in the block and every word $y$ from a strictly later block.

```math
 \begin{aligned}
 (1-\delta)s_w &\le g_x(w)/r_x\le (1+3\delta)s_w,\\[0pt]
                          g_y(w)&\le\tau g_x(w).
 \end{aligned}                                                                   \qquad (34)
```

Indeed the leading dot product is between $`s_w r_x/(1+\delta)`$ and $`(1+\delta)s_w r_x`$. All tails, including the entire value of a later word, are at most $`\tau`$ times this leading contribution. This follows because the leading product is at least $`\eta`$ times the last multiplier of the block, and a tail is at most $l$ times the next multiplier. Use $`\tau\le\delta`$. Every retained block has some row with $`s_w>0`$. There may also be rows where it vanishes.

## A basis with nonnegative coefficients on the region

Use spans of the original columns **on the full pure list** in this argument. Inequalities on their evaluations need hold only in the region. Work from the last block to the first. Keep a basis $`y_1,\ldots,y_k`$ of original columns from strictly later blocks for their span, and quotient by this span. The current block has positive quotient dimension. Otherwise some current word $x$ would have a representation using at most $d$ later columns with coefficients bounded by $K$, contradicting $`g_x(w)>0`$ and $`dK\tau<1`$ at a row witnessing positivity.

Use the normalized quotient columns $`g_x/r_x`$ in this block. Choose a basis from them with maximum absolute determinant in any fixed coordinates on their span. Write the chosen **original** columns as $`x_1,\ldots,x_j`$ and $`Z_i=g_{x_i}/r_{x_i}`$. Replacing any one basis vector by any normalized column cannot increase the absolute determinant, so its basis coefficients $`c_i`$ have absolute value at most one. Lift the expression back to the pure space to obtain

```math
             g_x=r_x\sum_{i=1}^j c_i Z_i+\sum_{\ell=1}^k b_\ell g_{y_\ell},
             \qquad |c_i|\le1,\qquad |b_\ell|\le K.                               \qquad (35)
```

The second bound uses the **unscaled** basis of the $`x_i,y_\ell`$. The coefficients of the $`x_i`$ there are $`c_i r_x/r_{x_i}`$, and the coefficients of the later columns are unchanged. In particular small reference scores do not invalidate the integer bound.

Put $`S=\sum_i c_i`$. Evaluate (35) at a row with $`s_w>0`$. Each $`Z_i(w)`$ differs from $`s_w`$ by at most $`3\delta s_w`$. Each later evaluation is at most $`\tau g_x(w)\le2\tau r_x s_w`$. Dividing by $`r_x s_w`$ gives

```math
                 S\ge 1-\delta-3d\delta-2dK\tau\ge1/2.                             \qquad (36)
```

In particular the possibly signed sum of the normalized coefficients has a uniform positive lower bound.

Let $`r_*`$ be the minimum reference score in the current block, $`M=4j`$ and $`\bar Z=j^{-1}\sum_i Z_i`$. Use the following $j$ new row functions for the block.

```math
 V_i=M Z_i-(M-1)\bar Z-\frac{2K}{r_*}\sum_{\ell=1}^k g_{y_\ell}.                    \qquad (37)
```

These functions are nonnegative on the entire region. Before the last subtraction the lower bound is $`(1+3\delta-4M\delta)s_w`$. A word with score $`r_*`$ has value at most $`2r_*s_w`$, so the last subtraction costs at most $`4Kd\tau s_w=s_w/25`$. Use $`M\delta\le1/25`$. This includes vanishing rows without any division by the row's value.

For the word $x$ of (35), put $`t_i=c_i/M+(M-1)S/(Mj)`$. Then $`\sum_i t_i=S`$ and each $`t_i\ge0`$ because $`c_i\ge-1`$ and $`(M-1)S\ge j`$. Expanding gives the exact identity

```math
        g_x=r_x\sum_i t_i V_i
             +\sum_{\ell=1}^k\left(b_\ell+2K\frac{r_x}{r_*}S\right)g_{y_\ell}.      \qquad (38)
```

Every later coefficient is nonnegative by (35)–(36). The later word columns already have nonnegative representations by induction. Hence exactly $j$ more functions suffice for this whole block. Enlarge the independent original list by its $j$ selected words for the next step. The sum of these increments is at most $d$. This proves the first line of (33). Apply [the single-slice identity (17)](slice.md#exact-width-of-a-single-translated-slice) by one sufficiently large dilation, preserving both optimizer regions and the joint budget, to prove the second line.

## Consequences for arbitrary convex target columns

For any preassigned $`W<\infty`$ and $`\xi>0`$ one can take the final dilation large enough for the following uniform assertion. Within each group let some negative point lose at most $`W\alpha_A`$ on every row, at arbitrary positive row scales $`\alpha_A`$. The target matrix on the group, using even arbitrary convex word combinations fixed per column, has nonnegative width at most $`d+1`$ after adding **exactly** $`\xi`$ in normalized row units. Indeed in [equation (18)](slice.md#exact-width-of-a-single-translated-slice) and the ensuing uniform point bound take $`s_A=\xi\alpha_A`$, choosing the dilation at least $`C W/\xi`$ in that notation. Divide by the scales. The same dictionary on words extends by taking the required convex combinations. This prices the target alone. If the translation can pay the miss, add the actual negative lift price once per group as in (20).

For example take the [sparse test](cap.md) with $`h=4`$, $`m=\Theta(n)`$, target misses at least one and target hit mean at most $`1/4`$, all in row units. At $`\xi=1/n`$ divide by $`1+\xi`$, preserving a gap fraction $`3/(4(1+\xi))`$. Then $`L(d+1)=\Omega(n^3/(\ln n)^3)`$. The $`O(1/n)`$ change in gap costs a bounded factor since $`\ln n/n`$ tends to zero. Here a common near optimizer per group follows if the translations lose at most $W$ on the empty column. If the bound is given only on hits, instead fix one label in every row as in [the singleton restriction (26)](cap.md#what-dilation-forces-even-with-unbounded-misses), starting at $`h=5`$ to retain four free positions. Choose that label by averaging the target hit loss with a different uniform row member distinguished. The original singleton column supplies the group point. Thus these tests would require at least $`\Omega(n/(\ln n)^3)`$ groups at this representative. The price charged by (22) cannot force excess width there over what is already paid for by the ordinary target rank plus one, up to the chosen arbitrarily small shift.

For a binary word per column the [stronger order test](ratio.md) already charges the groups alone. Here the numerical gap can survive arbitrary convex word choices, where [even two incomparable rows](redesign.md#a-limit-on-extending-the-claim-to-arbitrary-target-points) may share a winner. These statements concern raw support losses and the stated grouped criterion. They leave open the initial existence question and other charges for simultaneous reuse.

## Verification and comparison

[Gillis and Glineur, Theorem 1](https://arxiv.org/pdf/1009.0880#page=4) gives the geometric interpretation of restricted nonnegative rank by nested polytopes. The basis replacement bound is elementary Cramer's rule. The point of (35)–(38) is the simultaneous treatment of arbitrarily small scales, zeros and signed coefficients on later blocks on the actual region. None of the local argument presupposes a normalized simplex lying between the two sets. Project and academic comparisons for nonnegative rank and nested simplices supplemented the [prior comparisons](ratio.md#scope-and-verification). Priority is unresolved.

[Local.lean](Local.lean) checks the basis expansion identity, nonnegative weights, the lower bound for each new function and correction of the signed tail. All four reports have only `propext`, `Classical.choice` and `Quot.sound`. [Exact tests](test_local.py) include 4,896 displayed-word checks in the three-mask model, with a negative later coefficient, and 1,715 illustrative integer-column cases with simultaneous negative coefficients within a block and in its tail. The latter test (38) separately from the mixture geometry. The choice of basis, induction, geometry, radius and asymptotic conclusions are by hand. No independent verification.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group
python3 -B "$d/test_local.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME"/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$d/Local.lean")
```
