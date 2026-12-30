# Concentrating the support changes into one factor per edge

WILD · [Recourse](../../../../../../OBLIGATIONS.md) · Author argument

**Claim.** On the repeated-tuple tests with one optimizer per tuple, it suffices up to additive $O(D)$ width to study columns that win at their own tuple. They must still be tested at **every other** tuple. With arbitrary redesign, the same $O(D)$ additive allowance can put all the large pattern counts into $pq$ coordinates. For the latter conclusion we also give a transfer on genuine Minkowski pairs, preserving the full identity and using the old positive lift once on the positive side.

## Prices and the smaller table

Use [variation (1)–(2)](../dense-mixtures/variation.md) and [contrast (20)](../dense-mixtures/contrast.md) at `25079de5effcb086fa39e8cff71314ca447e56bd`. Let $n=t+p+q$, $D=n(n+1)/2$, with $`t,p,q\ge1`$. Write $c=c(y,x,v)$ for a generator of the correlation polytope $C$ on selector, left and right bits. Put $`u=\sum_i y_i`$. Test all binary matrices $A$ of size $t$ by $p$ and all $`X_{aj}=1+\delta\sigma_{aj}`$ for sign matrices $`\sigma`$, with $`0\lt\delta\lt1`$ fixed. All upper arguments also allow the closed weight box. Put $`R_a=\sum_j X_{aj}`$, $`b_{ia}=(1-A_{ia})R_a`$, and take $`P\gt pq(1+\delta)`$. The price $w=w(A,X)$ gives

```math
 T_A(c)=P-w\cdot c
 =P(u-1)^2-\sum_{aj} X_{aj}x_av_j
 +\sum_{ia}y_i\left(b_{ia}x_a + A_{ia}\sum_j X_{aj}v_j\right).
 \qquad (1)
```

The letter $X$ is suppressed in $T$. For a column label $B$ define

```math
 c_{Bi\eta}=c(e_i,B_i,\eta),\qquad
 T_A(c_{Bi\eta})=\sum_{aj}(A_{ia}-B_{ia})X_{aj}(\eta_j-B_{ia}).
 \qquad (2)
```

These are winners at $B$ for all right words $`\eta`$. The support is $P$. Indeed $`T_B(c)`$ equals $P$ times $`(u-1)^2{\bf1}_{u\ge1}`$, plus $`P-\sum X_{aj}`$ times $`\mathbf1_{u=0}`$, plus $`\sum X_{aj}d_{aj}(B,c)`$ where

```math
 d_{aj}(B,c)={\bf1}_{u=0}+
 \sum_i y_i\big((1-B_{ia})x_a+B_{ia}v_j\big)-x_av_j\ \ge\ 0.
 \qquad (3)
```

For $`u\ge1`$ each selected summand dominates $`x_av_j`$. This decomposition retains the exact zero set, including other winning words.

Take a nonempty polytope $Q$. Write $`E(w,z)=h_Q(w)-w\cdot z`$ and fix $`z_B\in Q`$ maximizing simultaneously for all $X$ at $B$. The full table is $`T_A(c)+E(w,z)`$ on every $c,z$ with $`z\in Q`$. The **smaller table** uses just $`c_{Bi\eta},z_B`$ as columns and all the same rows. Width counts products of a nonnegative row function and a nonnegative column function summing to the prescribed entry. A column vector is fixed per sum across all rows.

Let $`r_0,r_*`$ be the minimum smaller and full widths respectively, each minimizing over all such $Q$, simultaneous choices, common factors and sections. No negative budget is imposed for this comparison. Then

```math
 r_0\le r_*\le r_0+pq+2+2tp .                                      \qquad (4)
```

The first inequality is restriction. The reverse construction works also with a paid lift of $Q$ of size $m$ if the input table includes $`c_{Bi\eta},z`$ for **all** $`z\in Q`$, independently of $B$. It then uses at most $m+2tp$ negative inequalities. In particular it works from the full table under this budget.

## A common positive combination

Set $K=3t$. For each $i$ use mass three on right words, with positive weight on **every** word, choosing the bits independently with means $`(1+y_i v_j)/3`$. Denote expectation under this distribution by $`\mathbb E_i`$. These weights specify exact convex combinations. The model is deterministic. Set

```math
 U=\sum_i 3\mathbb E_i c_{Bi\eta},\qquad
 \gamma_{ia}=\begin{cases}
 1+y_i x_a & B_{ia}=0,\\[0pt]
 2-y_i x_a & B_{ia}=1 .
 \end{cases}
```

At every row, including outside the winning tuple, we have

```math
 T_A(c)=\sum_i 3\mathbb E_i T_A(c_{Bi\eta})+T_B(c)
        -\sum_{ia}\gamma_{ia}|A_{ia}-B_{ia}| R_a .                  \qquad (5)
```

Indeed the change $`T_A(c)-T_B(c)`$ has coefficient $`y_i(v_j-x_a)`$ on $`(A_{ia}-B_{ia})X_{aj}`$. In the average of (2) it is $`1+y_i v_j-3B_{ia}`$. Their difference after multiplication by $`A_{ia}-B_{ia}`$ is $`-\gamma_{ia}|A_{ia}-B_{ia}|`$. In particular $`1\le\gamma_{ia}\le2`$.

Use the box $`H_0=\sum_{ia}[-L h_{ia},0]`$ where $`w\cdot h_{ia}=2b_{ia}-R_a`$. Here $`P,X_{aj},b_{ia}`$ are linear readings of $w$ via a selector singleton, a cross-payload pair and a negated selector-left pair. A reading specifies its representing vector. This box has one segment per bit. Its unique maximizer $h(B)$ on tuple $B$ has deficit $`L\sum_{ia}|A_{ia}-B_{ia}|R_a`$ at $A$. Choose $`L\gt2`$ large enough that $`Lq(1-\delta)`$ exceeds the maximum range of word scores over the tested rows. It suffices to exceed $`2P(1+t^2)+2(t+1)pq(1+\delta)`$.

For (4) take $Q'$ to be the convex hull of $`Kz_B+h(B)`$ over all $B$. The point with the row label maximizes both summands. This hull can use exponentially many listed points. In the paid version take $`Q'=KQ+H_0`$. Its support on the test is identical, with the same designated optimizers. The independent sum also allows $Kz+h(B)$ for **arbitrary** $`z\in Q`$, which requires the extra input columns.

First use columns $c+Kz+h(B)$ with $`z=z_B`$ in the hull case, arbitrary in the paid case. The old factors contribute the first term in (5) plus $K E(w,z)$ by using the column functions $`\sum_i 3\mathbb E_i g_\ell(c_{Bi\eta}+z)`$. Each is positive precisely when some old entry here is positive, independently of $c$. Add (3) with its two penalty terms and the residual

```math
 \sum_{ia}(L-\gamma_{ia})|A_{ia}-B_{ia}|R_a .                        \qquad (6)
```

Two oriented factors per bit suffice, with row functions $`b_{ia},R_a-b_{ia}`$ and column functions $`(L-\gamma_{ia})B_{ia},(L-\gamma_{ia})(1-B_{ia})`$, respectively. This proves the asserted costs.

Extend to other translations by convex combinations. At a selected translation $`Kz_B+h(B)`$ always use its displayed prescription. Selected sums of different labels cannot coincide. At the price of one label the other translation loses more than the entire range of word scores, even before including its nonnegative old deficit. Within a label the sum determines the word. At any remaining coincidence choose just one decomposition, giving selected sums priority. All decompositions have the same slack at every row. This proves (4) with all ties of the actual tested sum. The nonnegative coordinates and affine slack equations give an outer lift with exact tested supports, bounding the visible coordinates by a box at $2D$ additional inequalities if needed. The argument gives no equality to the sum at other prices.

## Preserving a genuine pair

Suppose now $R=C+Q$ on **every** direction, with a real lift of $R$ of size $r$, and negative size $m$ when charged. We give a genuine redesign with the same pattern concentration. Choose $`c_0=c(e_1,0,0)`$ and let $`s=c+(K-1)c_0`$. Then $`w\cdot(U-s)`$ is the right side of (5) after deleting the averaged term. In particular

```math
 U-s=G(B,c)-\sum_{ia}\gamma_{ia}h_{ia}^{B_{ia}}+\kappa(B,c),
 \qquad w\cdot\kappa(B,c)=0\quad\text{for every test }w.           \qquad (7)
```

Here $G$ is the combination of the $pq+2$ reading vectors in (3) and its penalty terms with their displayed nonnegative column coefficients. Now use **two** distinct vectors per bit with readings $`w\cdot h_{ia}^0=R_a-b_{ia}`$ and $`w\cdot h_{ia}^1=b_{ia}`$. At $A$ the selected reading $`w\cdot h_{ia}^{B_{ia}}`$ is $`|A_{ia}-B_{ia}|R_a`$. Equation (7) defines the remainder, and (5) proves the annihilation.

Take $H$ to be a sum of segments as follows.

* For each reading vector $d$ in $G$ take $[-N d,0]$ with $N$ strictly greater than every possible coefficient.
* For each $`h_{ia}^b`$ take $`[-Lh_{ia}^b,0]`$ with the above $L$.
* In a basis of the span of the finitely many remainders take a centered box containing every $`-\kappa`$ strictly inside in basis coordinates. It is invisible on all tested prices. This costs at most $2D$ inequalities.

The resulting budget is $`b_H\le 2(pq+2+2tp+D)`$. All tested supports of $H$ are zero. At $B$ choose $`h_B=-L\sum_{ia}h_{ia}^{B_{ia}}`$ with the other coordinates zero, using ties on the selected mismatch segments. Form

```math
 R'=K R+H,\qquad Q'=(K-1)R+Q+H.
```

Then $R'=C+Q'$ as sets, with every exposed face added at every price. The lifts use at most $`r+b_H`$ positive and $`r+m+b_H`$ negative inequalities. Dilation reuses one lift, even with unbounded fibers. At every price of $B$ take the same optimizer $`(K-1)c_0+Kz_B+h_B`$ of $Q'$. For the selected sum with word $c$, use the identity

```math
 s+Kz_B+h_B=(U+Kz_B)+\big(h_B-(U-s)\big).
```

The first part lifts in $K R$ using the combination above of fixed old preimages of $`c_{Bi\eta}+z_B`$ with total weight $K$, equivalently their average in $R$ followed by dilation. The second part belongs to $H$ by (7). Its first segment magnitudes are the coefficients in $G$, its selected mismatch magnitudes are $`L-\gamma_{ia}`$, the other mismatch magnitudes are zero, and its box displacement is $`-\kappa`$. The score-range argument again separates the selected sums. Assign this preimage first, extending by any one preimage at every other point.

Use optimal LP multipliers for the tested supports to get actual common factors from these inequality slacks. Equations cost nothing. On the segment product choose the direct endpoint multipliers, zero at ties. On the old lift the slacks at the chosen preimages are averages with strictly positive weights over the same list for every word at fixed $B$. Thus even their support before multiplication is independent of the queried word for each $B$. This proves the assertion for genuine pairs without assuming such a cheap starting pair exists.

## The resulting pattern counts

As in (20), for each factor and selected translate record the bits indexed by $i,S$ indicating positive column value for at least one right word missing exactly one right label, with selector $i$ and left subset $S$. Let $`M_\ell`$ count distinct arrays over tuples. In either construction all old coordinates have $`M_\ell\le2`$. The oriented mismatch coordinates have the same bound because $`L\gt2`$. In the lift the unused opposite bounds of the segments have constant supports, and both bounds of each invisible coordinate are strict. Penalty coordinates have fixed supports. Only the $pq$ terms of (3) need more. Each depends just on the $t$ bits $`B_{ia}`$ at its left label $a$, so $`M_\ell\le 2^t`$. In particular at output width $r'$ we have

```math
 \sum_\ell \ln M_\ell\le (r'+tpq)\ln 2.                            \qquad (8)
```

For $`q\ge2`$, each of those $pq$ arrays actually reads all $t$ bits in this prescription. At $`S=\varnothing`$ its value at $i$ is $`B_{ia}`$ by choosing a missing right label other than $j$. Thus the exceptional coordinates suffice to account for the entire order $tpq$ on their own. This last observation concerns the displayed choice of witnesses only.

For comparison, [the additive redesign](../paired-columns/redesign.md) at `102b0e243cdecb9628ce77ceb4baa7d0a79a1776` buys additivity using the rank of the untranslated target slack. That cost can already be near cubic here by (20) with the zero summand. The present operation changes supports on winner columns and leaves an explicit exceptional set. It does not make the section additive. The smaller table still tests a single vector of column functions against every price. Taking only its diagonal would erase the constraint.
