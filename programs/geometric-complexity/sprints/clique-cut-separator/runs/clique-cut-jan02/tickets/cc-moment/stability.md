# Repeated quadratic tests with a margin can miss genuine inputs

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · author candidate for a method obstruction.** A single genuine array has a family of negative moment readings stable under **any number** of the quadratic tests below. This holds for arbitrary signed quadratics in the word coordinates, including all ellipsoids. The test may change after each round. The witness survives every small coordinate change comparison and bounded conditioning along a path. The margin in the statement matters. The proof gives no obstruction to a test that can exploit arbitrarily tight bounds.

## The rule and its scope

Use the [registered signs](../../../../MODEL.md), $`v=(1,x)`$ on the word cube, $`M(P)=P(vv^\top)`$ and $`g(j)=(j-1)(j-2)/2`$. Write $t$ for an integer tending to infinity. The examples have $`k=\Theta(t^{171})`$, so every polylogarithmic square degree is eventually below $t$. A moment reading $P$ is a normalized linear functional on Boolean-reduced word polynomials through degree $`2t`$, nonnegative on squares of base degree at most $t$. A scalar constraint $`q\ge0`$ **localized** means $`P(q f^2)\ge0`$ for every $f$ of degree at most $`t-1`$ when $q$ is quadratic. All the readings below obey the localized constraint $`-F-\delta_{\rm grid}\ge0`$, where $F$ is the normalized loss and $`\delta_{\rm grid}=1/(4r(r-1)d\,2^{dJ})`$ is the small gap from [PRICE](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/centers.md) at `273db730e75cc3bf685405d9e400549708b6bf67`. Even the literal tests $`F(x\oplus U)-F(x)\ge0`$ localized for **every** set $U$ of at most $t$ bit flips can be included. For actual violations, comparisons of this kind are appropriate only on a minimizing representative. The obstruction grants them even so.

Start with this slice. At a given stage take any quadratic $q$ satisfying, on the current feasible slice $`\mathcal K`$,

```math
  \inf_{P\in\mathcal K}P(q)\ \ge\space
       t^{-2}\sup_{P\in\mathcal K}|P(q)| .                              \qquad (1)
```

Add the localized constraint $`q\ge0`$, retain all earlier constraints and repeat. This rule covers taking bounds on arbitrary linear functionals of the second moment and relaxing the endpoint by a small fraction of the width before localization. It allows arbitrarily many simultaneous inequalities and exact real computations. A point evaluation in the slice survives each step with **the same word**. A certificate of emptiness would rule out those words. The issue is whether this process can certify emptiness on genuine inputs.

**Claim.** On an infinite family of genuine inputs no such sequence empties the slice. The conclusion includes the following variants.

* For a positive definite $B$ suppose $`\sup_{\mathcal K} P(v^\top B^{-1}v)\le1-t^{-2}`$. One may add the full matrix localizer for $`B-vv^\top`$ with vector polynomials through degree $`t-1`$. Indeed apply (1) to $`1-v^\top B^{-1}v`$, then use $`B-vv^\top=(1-v^\top B^{-1}v)B+[(v^\top B^{-1}v)B-vv^\top]`$. The bracket tested on a vector polynomial is a sum of squares by the two-by-two minors identity for $`B^{-1/2}v`$ and the transformed test vector. This needs only square degree $t$.
* Branches can condition on word coordinates. Along any path fixing coordinates in at most $`t^{132}/2`$ data groups, every choice consistent with the encoding below still has a surviving family. One can even condition on the entire contents of those groups. This permits adaptive tests and arbitrary sharing of valid constraints. At a merge it applies when the merged relaxation keeps the incoming families. It does not price the number of histories by the number of nodes.
* In all these cases **each untouched main mask** can still attain its entire data count in a surviving second moment. Even after removing the explicitly known zero-loss auxiliary masks, there is no common polylogarithmic cap on a positive fraction of this residual. The unconditioned center in the family has centered quadratic reading strictly below $`1/4`$ on each untouched mask.

The rule makes no restriction on how $q$ is found. It restricts the **reason it is valid**. If a quadratic is certified on actual words by another argument, it need not satisfy (1). If an exact extremum is reused with zero relative margin, the induction below does not follow. In particular the historical determinant procedure can reach a threshold with much less reserve than (1). This result does not refute its fourth-root upper bound. It rules out using even unlimited reiteration of the stated rule to reduce its degree to polylogarithmic. There is no unrestricted separator lower bound here.

## A block with a small negative loss

Set

```math
 m=t^{10},\quad N_b=t^{160},\quad H=t^{132},\quad \eta=t^{-4}.
```

Use $`N_b`$ disjoint groups of $m$ independent coordinates each. Independence refers to the tensor product functional below. For one group let $`J_b`$ be its count. A layer denotes the uniform probability law on words with the given count. Form a signed combination of layers with weights

```math
 w_0=-\eta,\qquad w_1=w_2=1/2,\qquad
 w_{j_i}=\frac{\eta}{4t j_i^2},\quad j_i=t^8 i^2,\quad 1\le i\le t .
```

Divide by their sum $`Z=1-\eta+o(\eta)`$ and call the result $L$. Let $`|L|`$ use the absolute weights with the **same** denominator. Then

```math
 -2\eta\le L(g(J_b))\le-7\eta/8,\qquad
 |L|(f^2)\le(1+O(\eta))L(f^2)\qquad(\deg f\le t+1).                 \qquad (2)
```

For the first estimate use $`g(j)\le j^2/2`$ on the high layers. To prove the second, average $f$ on each layer. The resulting polynomial in the count has degree at most $`t+1`$, by the falling factorial formula for a squarefree monomial. Interpolate its value $`f(0)`$ using the $`t+2`$ positive layers. The absolute Lagrange coefficients $`\ell_j`$ at zero for $`j=1,2`$ are bounded by four eventually since $`\sum_i 1/j_i=o(1)`$. At $`j_i`$ they are at most $`16/j_i^2`$, using

```math
 \prod_{a\ne i,\ 1\le a\le t}\frac{a^2}{|a^2-i^2|}
   =\frac{2(t!)^2}{(t-i)!(t+i)!}\le2
```

and the two factors from $`1,2`$. By Cauchy–Schwarz and the layer mean-square bound,

```math
 \eta f(0)^2\le
 \left(\eta\sum_{j\gt0}\ell_j^2/w_j\right)
     \sum_{j\gt0}w_j\mathbb E_j f^2,\qquad
 \eta\sum_{j\gt0}\ell_j^2/w_j
 \le64\eta+1024t\sum_i j_i^{-2}=O(\eta).
```

This gives (2) and positivity on the stated squares. Both forms on the polynomial space are PSD. Consequently (2) tensorizes on $s$ groups with factor $`(1+O(\eta))^s`$ by order preservation under tensor products of PSD forms. It applies to polynomials of degree at most $`t+1`$ **per group**. We will use this comparison on at most $t$ groups at once, never on all $`N_b`$.

We need two elementary estimates. For a quadratic $h$ on one group with $`L(h)=0`$,

```math
          0\le L(h^2)\le C\|h\|_\infty^2/m .                            \qquad (3)
```

Here and below $C$ can change by absolute factors. To see (3), bound $`L(h^2)\le |L|((h-h(0))^2)`$. Layer averages of the latter square are a polynomial of degree at most four vanishing at zero, bounded by $`4\|h\|_\infty^2`$ at every integer layer. Interpolate on $`0,\lfloor m/4\rfloor,\lfloor m/2\rfloor,\lfloor3m/4\rfloor,m`$ after rescaling by $m$. The four nonconstant cardinal functions have the factor $`j/m`$ and uniformly bounded remaining factors. Use $`|L|(J_b)=O(1)`$. Also the covariance $`\Sigma`$ of the bits under $L$ has $`\|\Sigma\|_{\rm op}\le C/m`$. Indeed by symmetry its eigenvalues are the variance of $`J_b`$ divided by $m$ and the difference between a singleton and a pair moment. Both bounds follow from $`|L|(J_b^2)=O(1)`$ and positivity.

## Stability of all quadratic readings

Let $`P_D`$ fix arbitrarily the bits in a set $D$ of groups and use $L$ independently on the rest. The assignment on $D$ is part of the subscript. We may pre-fix a separate set of groups, consider only the remaining ones, and take any budget $`H/2\le h\le H`$ for $`|D|`$. There are at most $`N_b`$ groups. The following estimate is uniform in **every real quadratic** $Q$.

```math
 \begin{aligned}
 & |P_{D'}(Q)|\le1\quad\text{for every fixing of at most }h\text{ groups}\\[0pt]
 &\hspace{6mm}\Longrightarrow\quad
 |P_D(Q f^2)|\le(1+O(t^{-3}))P_D(f^2)
 \quad (|D|\le h,\ \deg f\le t-1).                                   \qquad (4)
 \end{aligned}
```

We prove it in detail because a bound only on unweighted second moments would not survive a reset of the square degree.

### Extra fixed groups

If $`a\le h/2`$ further groups are set deterministically beyond $D$, their conditional mean for $Q$ has absolute value at most $`1+O(a/h)`$. If the budget is exceeded, unfix $z$ uniformly random groups of $D$ and restore $L$ on them. The expected reading is a polynomial in $z$ of degree at most two, since every monomial uses at most two groups. Write $`d'=|D|`$. We need its value at zero. At the three integers $`b=d'+a-h,\lfloor(b+d')/2\rfloor,d'`$ the reading lies in $`[-1,1]`$. Their gaps are of order $h$ since $`d'-b=h-a\ge h/2`$. Evaluation at zero by interpolation gives coefficient $`1+O(b/h)`$ at $b$ and $`O(b/h)`$ at each of the other two nodes. This proves the estimate including $`d'=h`$.

### Coefficients controlled by replacements

After fixing $D$ and optionally at most $t$ extra groups, expand $Q$ in the other groups around their means,

```math
 Q=c+\sum_i u_i(x_i)+\sum_{i\lt j} y_i^\top A_{ij}y_j,\qquad
 y_i=x_i-L(x_i),\quad L(u_i)=0 .                                      \qquad (5)
```

Here $`x_i`$ denotes a whole group, each $`u_i`$ is quadratic and the matrices for the mixed terms are constant. Use $`A_{ji}=A_{ij}^\top`$ and $`A_{ii}=0`$. Further deterministic replacements in at most $`h/4`$ groups have bounded readings by the preceding estimate. We claim, uniformly even with the optional extra groups,

```math
     \sum_i\|u_i\|_\infty^2=O(1),\qquad
     \sum_{i,j}\|A_{ij}\|_F^2=O(1).                                   \qquad (6)
```

For any such choices, independently retain each replacement with probability $p$. The expected reading is $`c+p\sum u_i+p^2\sum y_i^\top A_{ij}y_j`$ on the chosen groups, so evaluation at $`0,1/2,1`$ bounds the two sums separately by constants. Put $`a=\lfloor h/16\rfloor`$. For the largest $a$ values of $`\|u_i\|_\infty`$, choose maximizers of the absolute value and use the positive and negative groups separately. Their total is $`O(1)`$. Every remaining norm is $`O(1/a)`$, giving total square sum $`O(1+N_b/a^2)=O(1)`$.

For disjoint sets $`I,J`$ of at most $a$ groups each, the matrix on those rows and columns satisfies $`|\sigma^\top A_{IJ}\tau|\le C`$ for all sign vectors. Indeed take the mixed difference of the four readings using complementary bit vectors in each part. This cancels both the means and the within-part terms. For the ordinary scalar rows, sum their Euclidean norms to obtain

```math
                  \sum_\alpha\|(A_{IJ})_{\alpha,*}\|_2\le C\sqrt3.
```

For a uniform sign vector $`\tau`$, the scalar product with a row of norm $d$ has second moment $`d^2`$ and fourth moment at most $`3d^4`$. Hölder gives expected absolute value at least $`d/\sqrt3`$. Optimize the other signs and average. The same bound holds for the columns. The sum of block-row Frobenius norms is bounded by the scalar row sum. For overlapping parts randomly color all group indices with two colors, keep rows of the first and columns of the second. Every off-diagonal block survives with probability $`1/4`$. Convexity of the sum of block-row norms extends the estimate by factor four.

Partition all groups into chunks of size at most $a$. Sum over pairs of chunks. The full sum of block-row norms and the full sum of block-column norms are both bounded by $`K=O((1+N_b/a)^2)`$. Keep the largest $a$ rows of groups and largest $a$ columns of groups. Their submatrix has bounded Frobenius norm by the preceding estimate. The remaining squared energy is at most $`2K^2/a`$ by the norm tails on the two sides. Here $`N_b^4/h^5=O(t^{-20})`$. This proves (6).

### From those bounds to every square

Use the finite-dimensional inner product on polynomials induced by $L$, modulo the null space, in each free group through degree $`t+1`$. Split off the constants and decompose $`f=\sum_S f_S`$ orthogonally by its set of nonconstant groups. Centering the individual factors of each monomial shows $`|S|\le t-1`$ and each component still has total degree at most $`t-1`$. Denote the squared norm by $`\|f_S\|^2=P_D(f_S^2)`$. Products below can use concrete polynomial representatives. Every application of Cauchy–Schwarz is within the positive range of (2).

**Same set.** With $`x_S`$ fixed, the conditional mean of $Q$ is bounded in absolute value by $`1+O(t/h)`$. Take total variation on these groups only and apply (2). The sum of absolute diagonal contributions is at most

```math
        (1+O(t/h))(1+O(\eta))^t\sum_S\|f_S\|^2 .                       \qquad (7)
```

**One added group.** For the pair $`S,S\cup\{i\}`$ fix $`x_S`$ and use (5) on the remaining groups. Only its centered term $`u_i^{x_S}`$ contributes. This is quadratic jointly in $`x_S,x_i`$. By (3) and (6), $`\sum_{i\notin S}L_i((u_i^{x_S})^2)\le C/m`$ for every fixed $`x_S`$. Here $`L_i`$ integrates just group $i$. Thus

```math
  \sum_{i\notin S}\|f_S u_i^{x_S}\|^2
  \le (C/m)(1+O(\eta))^t\|f_S\|^2 .
```

Indeed after integrating $i$ bound the sum by taking total variation on $S$ and applying (2) to $`f_S`$. Pair with $`f_{S\cup\{i\}}`$ by Cauchy–Schwarz over all incidences. Each larger set has at most $t$ predecessors. This costs $`O(\sqrt{t/m})\sum_S\|f_S\|^2`$ including both orders.

**Two added groups.** Put $`b_{ij}=y_i^\top A_{ij}y_j`$. By (6) and the covariance estimate,

```math
      \sum_{i\lt j}\|b_{ij}\|^2
       =\sum_{i\lt j}\|\Sigma^{1/2} A_{ij}\Sigma^{1/2}\|_F^2
       \le C/m^2 .
```

Only this term connects $S$ to $`S\cup\{i,j\}`$. Its product with $`f_S`$ has norm $`\|f_S\|\|b_{ij}\|`$ by independence. The same incidence estimate, with at most $`t^2`$ predecessors, costs $`O(t/m)\sum_S\|f_S\|^2`$.

**One exchanged group.** For $`R\cup\{i\},R\cup\{j\}`$ only $`b_{ij}`$ contributes. Integrating the two different groups gives a bilinear form of norm at most $`\|b_{ij}\|`$ on their two Hilbert spaces, tensored with the identity on $R$. This follows by writing $`b_{ij}`$ in orthonormal bases and bounding operator norm by Frobenius norm. For each $R$ sum the absolute values using Cauchy–Schwarz in $`i,j`$, giving at most $`(C/m)\sum_{i\notin R}\|f_{R\cup\{i\}}\|^2`$. The sum over $R$ costs a factor at most $t$.

All other pairs vanish because some centered factor is integrated against a constant. Combining these estimates proves (4), using $`t\eta=t^{-3}`$. If the initial maximum is zero, apply (4) to arbitrary scalar multiples of $Q$.

## Why localization cannot remove the family

Write $`M=\max_{D'}|P_{D'}(q)|`$ for the family, with any prescribed pre-fixings as above. If the family is feasible and (1) holds then all its readings of $q$ lie in $`[t^{-2}M,M]`$. Apply (4) to $q$ minus the midpoint of this interval, normalized by its half-width when $`M\gt0`$. Every localized value is at least

```math
      \big(t^{-2}-O(t^{-3})\big) M P_D(f^2)\ge0 .                       \qquad (8)
```

Zero maximum was handled above. No new error passes to the next round. The very same family satisfies the enlarged slice. This proves the induction for any order and any number of constraints.

It remains to put the family inside the initial slice. For the main loss $`G=N_b^{-1}\sum_i g(J_i)`$, (2) shows $`-2\eta\le P_D(G)\le-\eta/2`$ even with $H$ arbitrary deterministic groups because $`Hm^2/N_b=t^{-8}`$. Center the interval and use (4) again, giving $`P_D(G f^2)\le-(\eta/3)P_D(f^2)`$ for large $t$. This step gives a **localized** negative sign at every fixing, a stronger premise than requiring just negative expectation.

## A genuine array, with every local change checked

Set $`R=t+1`$, $`r=2R N_b m`$, $`k=3r`$ and $`n=12r`$. Allocate $R$ copies of each bit in each group and $R$ copies of its complement. Add $R$ anchors, a pool of $`r-2`$ padding positions and leave any other positions unused. There is room since the copies take $r$ positions. In the moment family substitute the same bit for every copy, its complement for every opposite copy, one for each anchor and zero for the padding and unused positions. This affine substitution preserves degree and reduces every word quadratic to a quadratic covered by (4).

Use the following actual $r$-sets to define a nonnegative **integer** array. Add each weighted edge indicator. Use the same specified padding subset whenever a size is specified, except for the two variants indicated.

* For each group, take the first copy of its $m$ bits and $`r-m`$ padding positions, with weight one. Its loss on the substitution is $`g(J_i)`$.
* For every underlying bit and every pair of one direct and one opposite copy of that bit, take the pair and all $`r-2`$ padding positions. Also take the pair with each individual anchor and $`r-3`$ padding positions, in two variants omitting different padding positions.
* Choose $R$ more positions, set to zero in the substitution. For every anchor and each one of these positions, take the two together with all $`r-2`$ padding positions.

All weights in the last two rules are $`W=10N_b(m+t+2)^2`$. Denote the sum of all mask weights by $`M_0`$. Each auxiliary mask hits once or twice on the substitution, identically. Thus $`F=N_b G/M_0`$ there. The number of masks, total weight and time for listing and adding their edges are polynomial in $k$ (for example $`O(N_b m R^3+R^2+N_b)`$ masks, $`O(r^2)`$ additions per mask, integers of $`O(\log k)`$ bits). They fit in the fields. The bound $`N_b\eta/(3M_0)`$ exceeds $`\delta_{\rm grid}`$ eventually. The moments pass the exact localized negative sign. The grid includes every duplicate encoding and the construction uses only the decoded entries. No fractional-input claim is involved.

Here are the local comparisons. Flip a prescribed subset of at most $t$ word coordinates.

1. If a padding bit changes, one variant of a pair-plus-anchor mask contains that position. Choose untouched copies and anchor, possible since $`R\gt t`$. Its hit is now at least three.
2. Otherwise, if a direct or opposite copy changes, pair it with an untouched opposite copy and take an untouched anchor. The new pair count is zero or two. The pair mask and a pair-plus-anchor mask together incur exactly one unit of unweighted loss, since $`g(0)+g(1)=g(2)+g(3)=1`$.
3. Otherwise, if an anchor changes, take that anchor with an unchanged position from the last rule. This costs one unit. If none of these three cases occurs the main loss is unchanged.

Every changed auxiliary loss is nonnegative on squares because it is a nonnegative function of at most one original bit after substitution. The main loss before a change costs at most $`N_b(m+1)^2`$ on squares, by expanding counts into bits and pairs. For a changed main mask the count is still a sum of at most $`m+t`$ Boolean literals or ones. Its loss is at least $`-1/8`$ by completing a square. These comparisons as stated for bits and pairs require care at the top degree. For a pair of bits the base degree of its indicator square is two. Our product is positive through degree **$`t+1`$**, so multiplication by a test of degree at most $`t-1`$ is legitimate in the proof. The resulting quadratic localizer itself uses moments only through $`2t`$. Hence the weight $W$ more than covers any possible main decrease in steps 1 through 3. This proves the local inequalities with strict reserve whenever a copy or anchor changes, in particular for deletions of selected coordinates.

For a path with a consistent completion, choose any such completion. At each prefix pre-fix every group touched so far according to that same completion. Leave budget $`h=H`$ minus the number of pre-fixed groups. This is at least $`H/2`$. The resulting family is contained in the previous one, so all earlier inequalities remain satisfied. This works inductively for every such path. A test of several groups at once can be handled in the same way if it permits a deterministic completion there and those groups are charged. A particular coordinate branch with no consistent completion need not be feasible.

For any remaining group, fix it to the all-one assignment as one more replacement. This attains $`J_i=m`$ in a surviving member. Yet at the reading without any optional replacements, $`P((J_i-3/2)^2)=1/4+2L(g(J_i))\lt1/4`$ for every untouched group. A universally valid cap below $m$ misses each of them. The same argument works without the auxiliary masks when local change comparisons are omitted, simply using the main masks and padding. In the augmented example the auxiliary loss is zero on the whole family, so even granting its removal in the residual accounting leaves all $`N_b`$ main terms. Removing the auxiliary masks **before** testing local changes defines a different slice.

## How far this obstruction goes

An explicit joint cap cover of the surviving readings also has a cost. Fix $h$ untouched groups uniformly without replacement and set them all to ones, using $L$ elsewhere on the untouched groups. A single domain certifying cap below $m$ on a fraction $`\rho`$ of those groups can contain at most a fraction $`(1-\rho)^h`$ of these readings, by avoidance. So such domains covering the family require at least $`(1-\rho)^{-h}`$ distinct cap sets for $`0\lt\rho\lt1`$. This counts distinct outputs. Computing them by a smaller shared circuit is a separate possibility. Covering only actual violating words is another. In particular this argument must not be applied to every conditional proof.

For perspective, these arrays themselves admit a short **positive** certificate if supplied the indicated decomposition. The labels, masks and weights are fixed by the size for the displayed family. Check entry equality after clearing a common scale, then use the integer hit identity on every mask. Even testing the one fixed integer array only requires $`O(d^2 J)`$ gates for field subtraction and comparison with the generated entries. This branch is sound, costs polynomially many linear gate inequalities on the Boolean corners and accepts all encodings of that array. It is not complete for other genuine inputs. A general test cannot assume these masks are supplied, but may use any paid information in the observed pairs. Thus an obstruction to the margin rule cannot be converted into a lower bound on the price of the [whole promise](../../../../MODEL.md).

The useful next test is to work with exact endpoints, or with a valid inequality obtained from the input by another method. In particular, no matter how many additional **fixed relative margin** second-moment queries are made inside this process, the hypothesis for halving by small caps will still be false. The proof concerns geometric tests on a single input and gives no conclusion about other objectives.

## A tight endpoint breaks this witness

The reserve is substantive even for one group. Let $`c=-L(g(J_b))\gt0`$ and $`q=g(J_b)+c`$. Every replacement has nonnegative mean for $q$. On an untouched group $`L(q)=0`$ but $`a=L(J_b q)\gt0`$ because $`j g(j)=3\binom j3`$ and all nonzero layers have positive weights. Also $`b=L(J_b^2 q)\gt0`$. At $`f=1-aJ_b/b`$ the reading $`L(qf^2)=-a^2/b`$ is strictly negative. Thus exact localization of an inequality valid in expectation on the family can discard the base reading. The inequality might fail on other feasible readings of the current slice. Knowing the family alone does not license the cut under the query rule.

## Verification and comparison

* [Exact arithmetic](stability.py) checks 110 interpolation identities, the signed leverage and negative margins at seven block parameters, the exact endpoint failure on each, 28 restoration identities, 120 sector pairs and 6,560 changes of padded words on a smaller literal construction. Run `python3 -B stability.py` in this directory. These are component checks. No large tensor matrix was enumerated.
* [Lean](Stability.lean) checks the signed domination arithmetic, thinning identity, squared norm tail, variance summation, centered margin implication, negative interval estimate and the [layer](layer.md) distance step. With the pinned Lean 4.19.0 and `--trust=0 -DwarningAsError=true`, all seven `#print axioms` lines give only `propext`, `Classical.choice` and `Quot.sound`. Interpolation bounds, Hilbert space estimates, induction on the slice, examples and cost claims remain hand proofs. No independent verdict is assumed.
* On one block the obstruction to low square degree already follows in stronger quantitative form from [Lee, Prakash, de Wolf and Yuen, v2, Theorem 1.1](https://arxiv.org/pdf/1601.02311v2#page=3), [CCC edition](https://doi.org/10.4230/LIPIcs.CCC.2016.17), applied to twice our loss. Compare [Kurpisz, Potechin and Wirth, v1, Theorem 1](https://arxiv.org/pdf/2107.04100v1#page=3), [ICALP edition](https://doi.org/10.4230/LIPIcs.ICALP.2021.90) for upper bounds and [Kurpisz, Leppänen and Mastrolilli, v1, Theorem 10](https://arxiv.org/pdf/1510.01891v1), [journal edition](https://doi.org/10.1287/moor.2016.0797) for the earlier use of a negative weight at the penultimate level. Here we need domination by the **same** signed functional up to a vanishing error in (2), including on low-degree squares, and uniform stability (4) for all quadratics after arbitrary sparse replacements. The argument is self-contained.
* I searched the project index for marked facets, localizing matrices and conditional caps, and the semantic index for tensorization of pseudoexpectations and symmetric quadratics. The marked-ray and center sources are linked above and in [layer.md](layer.md) at `0699625cb955a7fa55f1f9856599dc6629bf23a3`. The combined search reported a stale historical local shard. Academic title searches included symmetric quadratic functions and forbidden intersections. I checked both reference and citation summaries by preprint and DOI for the three comparisons and Warnke. The CCC DOI did not resolve locally and several preprint reference lists were empty. The snapshot included S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026 and arXiv 316 with changes through 29 December 2026. I inspected primary preprint statements and did not reconcile every edition or follow every citation. Attribution for (4) and the adaptations here remains open.

From the repository root, replay the Lean check with

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-moment
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Stability.lean")
```
