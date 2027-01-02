# Sharing the constant term and an obstruction on a circle

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · extension and limitation of [the plane test](pencil.md) at `1afd9076ea7c656580ce598da1cb7a688d704a39`. Sharing a fraction of the total mass between tested directions covers genuine sums for which no decomposition in the plane into separately safe products exists. Even allowing completely arbitrary redistribution of this constant leaves a quantitative obstruction. It occurs on positive genuine arrays with a unique rank-two completion, linearly many scales and a law with full support.

## A paid transfer between directions

Use the recovered $`M=RBR^\top`$ of the plane test and the original mass $m$. For a direction $w$ with $`Rw`$ nonnegative up to common sign, write $`m_w,F_w`$ for the mass and unnormalized loss of its product. In the interval test replace $`F_w`$ at **every** set by

```math
          G_w=F_w+\theta\left(\tfrac12 m w^\top B^{-1}w-m_w\right).          \qquad (1)
```

Use the actual factors of the chart in (1), scaling the whole modified reading together if clearing denominators. Use any polynomial list of rational $`0\le\theta\le1`$ of polynomial bit length, including zero. For one value use the same $\theta$ on every direction. Retain a direction when all generated checks hold with (1). Require the gap condition (4) of [the plane test](pencil.md#a-single-test-for-the-whole-sum) on the resulting closed set for at least one value.

This is sound. The skip argument compares differences of losses and uses the actual checked values for the two inequalities. The only change in the tree is a quadratic addition to the remainder at the root, identical at every node. Thus the secant proof still applies. In the microscopic intervals use the original prefix path with the changed checks, bounding heights also for the new quadratic term after common positive clearing. Its three coefficients use rational data of polynomial bit length. A zero product has nonnegative modified loss. Consequently every retained direction satisfies $`G_w\ge0`$ on all cuts. In a combination giving $B$, absorbing square roots of weights into $w$, we have

```math
              \sum w^\top B^{-1}w=2,\qquad \sum m_w=m
```

by trace and linearity. Thus the modifications cancel exactly. The same polynomial generation and $`2N+4G`$ price apply, counting all AND gates in all trials. In particular a sufficient promise is a generating combination in which each modified direction satisfies the ordinary and conditional union inequalities at every disjoint pair of sets for a common listed $\theta$.

### Application to the previous obstruction

Take $`\theta=1/8`$ and the two original directions of [the marker example](pencil.md#a-genuine-sum-outside-the-plane-test), each of unit length in the metric of $`B^{-1}`$ since their two squares sum to $B$. In units before clearing, the first direction gains $`(m_y-m_x)/16`$ in every loss, the second pays it.

For the second product first use units of $`C^2`$ and ignore the rare and marker entries. The resulting product has unit factors on $f=2r$ fillers only. For $a,b$ filler hits of disjoint $H,T$ the slack of the conditional check divided by three is

```math
    4+2e-(2+e)a+\binom a2-\frac{2(2+e-a)b-\binom b2}{3},
                   \qquad e=1/(r-1).
```

For $a=0,1,2$ the minimizing $b$ is respectively $5,3,1$, by first differences. For $a\ge3$ take $b=0$ and the minimum occurs at $a=3$. The overall minimum is $`(2-4e)/3\gt1/2`$ for $r\ge10$. This includes the ordinary checks by allowing $b=0$. Restoring the rare and marker factors changes each pair by at most $`2^r/C`$ in these units. Summing bounds the change of any displayed slack and of the mass by $`100 k^2 2^r/C\lt1/100`$. Thus $`4\le m_y/C^2\lt5`$ and paying at most $`5/16`$ leaves positive slack. In original units the first product has entries at most ten and mass and absolute slacks below $`10000 k^2`$. Its gain more than suffices. So the new branch covers that example.

## A limitation even for arbitrary transfers

Let $r\ge10$, $k=3r$, $f=2r$, $`C=2^{3k}`$. There is a marker $A$, a group of $r-1$ rare labels and $f$ fillers. For the rare labels take slopes $`t=C2^i`$ for $`0\le i\lt r-1`$ and for fillers $`t=1+j/C`$ for $`0\le j\lt f`$. Put

```math
     u(t)=\frac{(1,t)}{1+t^2},\qquad
     V=\sum_{i\ne A}u_i,\qquad a=(1,0),\qquad
     v=\frac{V-a}{r-2},\qquad u_A=(1-\epsilon)v.                   \qquad (2)
```

Use $`\epsilon=0`$ or $`\epsilon=C^{-3}`$. Observe the distinct inner products $`Y_{ij}=u_i\cdot u_j`$. All coordinates are positive and $`\|v\|\lt3`$, since the two filler coordinates are within $`2f/C`$ of $1/2$ and the rare contributions sum to at most $`2k/C`$ per coordinate. Every two nonmarker vectors are independent. Thus every diagonal is forced in rank two, by the disjoint bases in [the recovery proof](pencil.md#recovering-the-plane). The rare squared norms $`1/(1+t^2)`$ use $r-1$ separated bins. The marker and all nonmarker rows are distinguished by the other observed columns, even if two plotted points happen to be on the same ray. The marker has both coordinates above $3/4$, while the nonmarker second coordinates are at most $1/2$.

### Genuineness for both choices of the marker

On the nonmarker pairs $Z$ use either $`s=r-1`$ or $s=r$ slots. Both have a genuine law with strictly positive weights at all masks containing at most two rare labels. The construction works as in [the opposite-order example](pencil.md#opposite-orders-with-no-short-identities). Here are bounds for both slot counts.

Use the exact rare pair masses with uniform filler completions. For rare label $i$ use the remaining readings $`d_l=Z_{il}-(s-2)\sum_{j\ne i,\ j\text{ rare}}Z_{ij}/f`$ on fillers $l$. Each $`2t_i d_l`$ is within $`16k/C`$ of one. Indeed for a filler slope $t_l$ the original value is $`2(t_l+1/t_i)/((1+t_i^{-2})(1+t_l^2))`$ and for two rare labels $`Z_{ij}\le2/(t_i t_j)`$. Thus the single-rare formula there, with $s$ slots replacing $r$, gives strictly positive masses for every required filler. Its margin at equal readings is $`1-f(s-2)/((f-1)(s-1))\ge1/(2r)`$.

The mass spent is below $`4k/C`$ by summing these readings divided by $s-1$ and adding the rare pair masses. The remaining filler pairs doubled differ from one by at most $`20k/C`$ by (2). For the forced edge formula of [the previous positive mixture](../cc-marginal-exchange/compare.md#genuine-by-a-short-list-of-two-cell-laws) at `63d018f987a269c5c91eaf36670ec80cd3d303cc` on $f$ fillers, the mass and singleton errors are at most six and three times this error. The coefficients there obey $`a\le1/2`$, $`b\le1/4`$, $`1-2a+b\ge1/4`$, so the endpoint sum errors are at most twelve times and the edge weight errors at most 58 times this error. This is below $`1/\binom s2`$. Thus all required filler pairs have positive weights.

In fact each law can be chosen with **full support**. The indicated positive masks span the pair coordinates linearly. To verify this, take an edge array summing to zero on each such mask. On fillers alone swapping two labels implies the difference of the corresponding rows sums to zero on every $(s-1)$-subset avoiding them. Exchanging one more label makes these differences equal, hence zero. All filler edges then agree, hence vanish. Masks with just one rare label give zero row sums over all $(s-1)$-subsets of fillers, forcing every rare to filler edge to vanish. Masks with two rare labels force the remaining entries zero. Therefore use a basis of the positive masks to compensate for a sufficiently small positive addition on each missing mask.

Since $`\|u_i\|^2=a\cdot u_i`$, the $s=r-1$ law has singleton readings $`(u_i\cdot V-\|u_i\|^2)/(r-2)=v\cdot u_i`$. Adjoin the marker to every mask and use coefficient $`1-\epsilon`$. Use the $s=r$ law without the marker at coefficient $\epsilon$. The mixture gives precisely (2) on all distinct pairs. For positive $\epsilon$ it has full support. Clearing the row factors by

```math
         (r-2) C^3\prod_{i\ne A}(p_i^2+q_i^2),\qquad t_i=p_i/q_i
```

with reduced slopes, and the pairs by its square, takes $`O(k^2)`$ bits, within the prescribed grid with room for common cancellation for all sufficiently large $k$.

### Three cuts rule out every sharing of constants

Suppose the loss were a sum of safe product losses in this plane, each adjusted by **any real constant**, summing to zero adjustment. Matching the quadratic coefficients means matching all pairs. By uniqueness of completion and full column rank we can write the contributing factors as $`z_i=w\cdot u_i`$ with $`\sum ww^\top=I_2`$. Even signed factor entries are allowed here if the adjusted losses are nonnegative everywhere. Write $`e=1/(r-1)`$. Subtract the loss at the marker alone from the loss at the marker plus nonmarker $i$. For each direction this eliminates its constant and gives

```math
 \begin{aligned}
       \Delta_i(w)
        &=z_i z_A-e z_i\sum_{j\ne i}z_j\\[0pt]
        &= e z_i(z_i-a\cdot w)-(1-e)\epsilon z_i(v\cdot w) .
 \end{aligned}                                                       \qquad (3)
```

For unit $w=(b,c)$ the first term divided by $e$ is

```math
             \frac{t}{(1+t^2)^2}
                   \big(t(c^2-b^2)+(1-t^2)bc\big).
```

Use just the first two fillers. At $t=1$ this has magnitude at least $`1/(40C)`$ if $`|c^2-b^2|\ge1/(10C)`$. Otherwise $`|bc|\ge1/3`$ by squaring, so at $`t=1+1/C`$ the magnitude exceeds $`(2/3-1/5)/(25C)\gt1/(100C)`$. The perturbation in (3) costs at most $`3\epsilon`$ per site. By homogeneity these two absolute differences sum to at least $`\|w\|^2/(200r C)`$. Summing over directions gives at least $`1/(100r C)`$.

Yet for nonnegative adjusted losses each absolute difference is bounded by the sum of the two respective adjusted values. The law with the marker has zero loss on all three cuts. The other law has mass below twelve, by summing its pairs, and each of its masks has loss at most one on those cuts. Thus adding back the directional values gives an upper bound $`48\epsilon\lt1/(100r C)`$. This contradiction applies even to infinitely precise real constant transfers chosen separately for each direction. For positive $\epsilon$ every nonempty cut tested here has strictly positive loss, since some positive masks miss it.

### A different polynomial escape

Try every marker and every threshold among nonmarker pairs. Take as fillers all endpoints of pairs at least the threshold. This finds the true set because all its internal pairs exceed $1/4$ and all other nonmarker pairs are smaller before common scaling. For each guess, with the marker present or absent, enumerate the strata used above. They require just two specified nonfillers, one nonfiller and a specified filler, or two specified fillers, with the remaining positions drawn uniformly from the other fillers. Use these genuine columns in the same pool as [the contrast construction](balance.md#escaping-by-disjoint-contrasts). There are $`O(k^5)`$ slots with polynomial generation and precision. This covers both marker choices, even though no constant transfers work. The obstruction does not apply to changes of the linear coefficients, new diagonal dimensions, general moment tests, unrestricted lifts or arbitrary admissible shifts of the grid problem.

## Verification

[circle.py](circle.py) checks the slack on the filler product, both positive stratum estimates, the circle identity, the two test differences on five directions, and sufficient integer widths. The sizes $k=30,48,90,150$ use bounds of 10,750, 27,751, 98,201 and 273,639 bits respectively. [Circle.lean](Circle.lean) checks the constant sharing identity, the rational row expansion after clearing, the estimate near the bisectors, and the absolute difference bound. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The asymptotic estimates, obstruction and lift arguments are manual. Priority and independent review are open.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-diagonal
python3 -B "$D/circle.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Circle.lean")
```
