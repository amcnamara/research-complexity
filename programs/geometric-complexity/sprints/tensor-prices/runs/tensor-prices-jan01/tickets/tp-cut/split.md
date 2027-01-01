# What splitting the actual column costs

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author arguments on the [shared direct table](../../../../TRANSFER.md#1-the-actual-table). Use the notation and dual of [the four readings](square.md) at `106f2317c4d09192dcb186216eaa5a22cbbb921b`. The [independent check](../tp-check/review.md) at `b35a87fe7313d3541d569f70801c50c33f81d0a2` concerns the original Section 2 only.

**Result.** On the native three sites the word cut forces an exponential price for *every* body. Under a single contact law only an exponentially small fraction can be paid by polynomially many cheaply split column factors. This happens even on the pure rows of the inexpensive opponents. On all rows a single dilation of the published ESCAPE body caps a much larger family of tests, including nonlinear ones, subject to a quantitative condition on their sensitivity.

## Three cuts and one law

Fix any nonempty real polytope $Q$. Use every word $x$, every vertex $q$, and all mixture rows $i$ from the finite list of all closed-cell vertices, including the pure rows. Write $`X(i,x,q)=S_{i,(x,q)}=M_{ix}+T_{iq}`$ and let $`\alpha,\beta,\gamma`$ be the weights on the cuts isolating $i,x,q$ respectively, summing to one. Put $`m=c(M)`$. It equals the cost on pure rows alone by convex interpolation of each dominated atom. For any shared factorization $`S=\sum_{h=1}^b u_h(i)V_h(x,q)`$ with nonzero nonnegative terms, and $`a=\mathrm{xc}(Q)`$,

```math
 \begin{aligned}
 m^\beta\ \le\ F_w(X)
 &\le c(S)^\alpha (m+1)^\beta (a+1)^\gamma,\\[0pt]
 F_w(X)&\le\sum_{h=1}^b c(V_h)^{\beta+\gamma}
 \le b\min(2^n,2^a)^{\beta+\gamma}.
 \end{aligned}                                                     \qquad (4)
```

In particular the second bound is at most $`(a+b)2^{(a+b)(\beta+\gamma)}`$. For the first upper bound use the one-cut costs. On the word cut $T$ costs at most one and $M$ at most $m$. On the vertex cut $M$ costs one and $T$ at most $a$ by support duality. The mixture cut has exactly the original cover cost. For the second bound use (2) of [the dual calculation](square.md#a-dual-that-survives-overpayment). Each term is free in log price on the mixture cut. On each other cut a cover of $`V_h`$ extends by multiplying on one side by $`u_h`$. Splitting by single rows or columns costs at most the smaller alphabet. A lift with $a$ inequalities has at most $`2^a`$ nonempty faces by active sets. Each vertex of the image has a distinct nonempty preimage face, even with free equations and unbounded fibers. The bound counts index sharing once on each separating cut. No split is free.

For each pure row choose any winning vertex $`q_i`$, independently of $x$. Restricting the word cut to these columns $`(i,q_i)`$ gives the transpose of the pure $M$. Choose an optimal dual $z$ on that pure matrix and put

```math
 P(i,x,q_i)=z_{ix} M_{ix}/m .
```

It gives loss at least $`\log_2 m`$ on the word cut by the fixed-law dual and nonnegative losses on the others. This proves the lower bound with one law. In fact $`m\ge(3/2)^r`$. Use $r$ free labels and $r$ fillers. For each subset $A$ of free labels use the pure mask with just $A$ there, filled to size $r$. A mode $01$ word turning on just subset $B$ has value one for disjoint pairs and zero at one hit. A dominated atom meets at most $`2^r`$ of the $`3^r`$ disjoint pairs by [Kaibel–Weltge, v6, Theorem 1 proof](https://arxiv.org/pdf/1307.3543v6#page=3), since its positive rectangle avoids the forbidden hits. Taking score $`2^{-r}`$ on those pairs and zero elsewhere works if one prefers an explicit law and the smaller lower bound. This uses only the established counting result.

## Which factors carry the price?

Even allow a weighted cover by $`u_hV_h\le S`$ of total weight $B$, with weights $`t_h`$. On the **same** law the expected fraction paid by any collection $J$ of terms satisfies

```math
 \mathbb E_P\frac{\sum_{h\in J}t_h u_h(i)V_h(x,q_i)}{M_{ix}}
 \le \frac1m \sum_{h\in J} t_h c(V_h).
                                                                    \qquad (5)
```

Indeed for any dominated rank-one minorant $`v(x)w(q)\le V_h(x,q)`$, the matrix $`u_h(i)w(q_i)v(x)`$ is rank at most one and dominated by $M$. Its pairing with $z$ is at most one. Apply a minimum numerical cover of $`V_h`$ and use nonnegativity of $z$. This proves (5). The distribution depends on the word table and tie choice alone, so it works simultaneously for every refit. With the explicit disjoint law replace $m$ on the right by $`(3/2)^r`$.

In an exact factorization of width $b, sample a cell from this law and then a factor proportionally to its actual payment. The probability that the selected column matrix has cover cost at most $L$ is at most $`bL/m`$. For a weighted cover even with excess the corresponding expected relative payment is at most $`BL/m`$. Thus the exponential charge can reside *inside* one arbitrary paired-column function. The true width counts that function only once.

**Concentration on a genuine body.** Take the cube in [Section 6](../../../../TRANSFER.md#6-coordinated-recovery) scaled by $k=3r$. On pure masks with incidence $A$ and cube vertices $B$ in $`\{0,1\}^k`$ the deficit is $`k\sum_i |A_i-B_i|`$. Extend the word loss $G$ to any incidence by the same consecutive-factor formula. The following is an exact decomposition on all pure rows, all vertices and all words, with mode $s,t$ and selected label bits $`v_i`$.

```math
 S=G(B,x)+\sum_{i:A_i\ne B_i}\left(
 1+\sigma_i(s-t)v_i
 +\sum_{j\lt i}(1+\sigma_i B_jv_iv_j)
 +\sum_{j\gt i}(1+\sigma_i A_jv_iv_j)\right),\quad
 \sigma_i=A_i-B_i .                                                \qquad (6)
```

Replace $A$ by $B$ in order in the quadratic expression and telescope. The $k$ ones per difference pay its deficit. For each direction of difference, select the value of $`A_i`$ on the row and $`B_i`$ on the column. In the final sum split also on $`A_j`$. This takes at most $`1+4k^2`$ row versus column products. Each correction column separates $x$ and $B$ with at most two terms by splitting on $`B_j`$ if needed. Every correction vanishes at $B=A$. The first term alone pays all contacts, and restricting $B$ to masks shows that its split costs at least $m$. This is the degree-two disagreement expansion, compare [KERNEL's paid disagreements](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/thresholds.md). It is an example of concentration. The same cube has hard mixed rows.

## Testing the specified opponents

Take the [layers body](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) at `73eda8e451684e494278509b412b321342d633b1` first. Its candidate polynomial payment on rank $`O(\log k)`$ and **entire segments to the uniform law** includes all pure rows. The [deletion body](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md) at `af28ad3b023e1458a2a48d836fe4fc93dbe14f5e` also includes them. For either body (4)–(5) apply unchanged to that restricted domain. For their sum fix a decomposition of each vertex once. On the first domain use its dictionary plus the second deficit, and on the rest of the union reverse the roles. Concatenating with zero row coefficients on the unused part costs at most $`b_1+b_2+a_1+a_2`$. Both deficits are paid including at ties. This union observation also appears in [TUPLE §2](../tp-tuple/tuple.md) at `27815582f29028e04a66c9dc9cb876ceb2a97056`. Thus, on the stated candidate payments, no polynomial split bound for every factor can hold even on this single union. These restricted opponents alone say nothing about exact payment on arbitrary rows. No count of winner changes is used, in view of the [packing repair](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-packing/review.md) and [segment example](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/crossings.md).

## A ceiling with no independence assumption on repeated inputs

Here is a transfer of the [ESCAPE construction, §§2–5](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd`. I use its candidate polynomial lift and colored subdivision as inputs, without claiming an independent review. Its rational comparison step invokes [Lenstra, Lenstra and Lovász, 1982, Proposition 1.39](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=11). The analogous approximation is in [TUPLE, §4](../tp-tuple/tuple.md) at the pin above. [CONTACT](../tp-contact/flags.md) at `15d813443fb857d240d6baa1d1089a1da7453595` supplies the color idea independently with a conditional polynomial comparison in that version.

**Inputs and quantifiers.** Put $`d=\binom{3r}{2}`$. Use a real body $E$ of polynomial lift size $p$ and a nonnegative table $H$ of width at most $d$ agreeing with $M$ on every contact of $E$, affine in each closed optimizer cell for *every* column. ESCAPE takes barycentric weights by face dimension on a flag subdivision and word losses at the corresponding simplex vertices. This suffices even at a tie since the common simplex face carries all positive coefficients. On the finite list of cell vertices there is one finite $C\ge1$ such that $`|M-H|\le CT_E`$. Agreement handles zero deficits and the other ratios form a finite set. Extend by affinity and the triangle inequality. Let $R$ be a point, or the sum of both preceding opponents with polynomial lift cost $`p_R`$. Use the one physical body and one dictionary

```math
 Q=\lambda E+R,\qquad S=M+\lambda T_E+T_R,\qquad
 Y=H+(\lambda-C)T_E+T_R,\qquad h=d+p+p_R.                              \qquad (7)
```

Use one fixed decomposition of each vertex into scaled and unscaled summands. Both can be vertices since their sum is extreme. Any fixed choices preserve deficit additivity. The product lift gives $`\mathrm{xc}(Q)\le p+p_R`$ and duality gives $`\mathrm{rank}_+(Y)\le h`$ for $`\lambda\ge C`$. Given $`0\lt \delta\lt1`$ choose $`\lambda\ge 2C/\delta`$. Then

```math
 0\le S-Y=M-H+CT_E\le 2CT_E\le\delta S .
```

This retains *all* rows, arbitrarily small positive losses and every tied optimizer. The payment is exact where $`T_E=0`$. When both old bodies are used, the exact width on their union remains polynomial by adding the full scaled deficit of $E$ to their union dictionary. This optional strengthening uses their candidate exact payments. The all-row approximation needs only ESCAPE.

**First consequence.** Take $`\delta=1/2`$. Then $`c(S)\le2h`$ by doubling the weights of the exact terms for $Y$. For **every** placement in the positive multilinear or crossing-cost classes of [the square result](square.md#how-far-positive-placements-can-go), the entire price comparison holds with $2h$ substituted for the claimed width. There is no degree bound for this conclusion. The network can depend on the dilation and on all entries. For (4) this gives

```math
 1\le F_w(X)/m^\beta\le (2h)^\alpha (1+1/m)^\beta (a+1)^\gamma .
```

Thus on the native sites even optimizing weights after seeing the body leaves only a polynomial factor beyond the unavoidable word charge. The raw exponential word price persists.

**Second consequence.** Fix *any* finite function $D(n)\ge1$ before the choice of $Q$. It need have no polynomial or computability bound. Choose $`1-\delta=2^{-1/D(n)}`$ in (7). After observing this body, take any order-preserving placement $L$ with

```math
 L(tS)\ge t^j L(S)\qquad (0\lt t\le1).
```

For example, entrywise polynomials with nonnegative coefficients of total degree at most $j$ qualify, with repeated arguments allowed. So do choices made before substitution of a fixed collection of minima and maxima of such polynomials. Constants may encode arbitrary information about the observed body. The placement, sites and cut weights are fixed when comparing the two inputs. Then

```math
 2^{-j/D(n)}L(S)\le L(Y)\le L(S),\qquad
 F_w(L(S))\le 2^{j/D(n)} F_w(L(Y)).                                    \qquad (8)
```

The second inequality is exactly the dual restriction argument, or use a minimizing dominated mixture for $L(Y)$ in the loss for $L(S)$. Their supports coincide, so even **each fixed-law loss** increases by at most $`j/D(n)`$ bits. The support prices coincide for arbitrary $j$.

In particular suppose the upper charge is $`K\,\mathrm{rank}_+(Z)^t`$ for every nonnegative input $Z$ of the same shape, with $t\gt0$ and $`j/t\le D(n)`$. Then $`F_w(L(S))\le K(2h)^t`$. If the charge uses $`a+\mathrm{rank}_+(Z)`$ the corresponding bound is $`K(2(a+h))^t`$. The same holds for sums of such budgets when the ratio condition holds for each exponent. No assumption is made on the proof of that upper charge, including use of the same factors at several occurrences. It need only apply to the approximant too. A finite set of arbitrary mixture rows can use the same $Y$ restricted to it, so no family of separate finite tests escapes this comparison. A common-law lower bound by these charges cannot force superpolynomial cost.

**Limits.** This is a ceiling on inference by the specified inequalities, not on the exact number of terms in $S$. A proof that requires the identity $`Z=M+\lambda T_E+T_R`$ on losers need not hold for $Y$. Also the ratio $`j/t`$ may itself be chosen without a bound after seeing the coefficients. The order of choices in (8) matters. There is no improvement to the counting-order floor, no construction for the unrestricted exact width, and no conclusion about the full sum lift or a decision compiler.

## Verification

[Split.lean](Split.lean) checks the contact restriction of one split atom, the weighted tail summation, the relative error estimate and monomial scaling, with `propext`, `Classical.choice` and `Quot.sound` only at trust zero. The full dual and rank arguments are by hand. [split.py](split.py) checks (6) on 245,760 paired entries at mask size two and 516,096 at size three, including 4,848 contacts. The first control uses every word on six labels and the second uses three word subsets on nine labels, both with all modes. The earlier KERNEL comparison above is pinned at `b5aa15c5ae28290fe46b8b085340d5f4549db419`. See [the source and snapshot record](square.md#checks-and-source-comparison) for the price comparisons. For Kaibel–Weltge I checked the corrected preprint and citation links for arXiv 1307.3543 and DOI 10.1007/s00454-014-9655-9, including the 30 December OpenAlex supplement. Priority is open.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut
python3 -B "$d/split.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Split.lean")
```
