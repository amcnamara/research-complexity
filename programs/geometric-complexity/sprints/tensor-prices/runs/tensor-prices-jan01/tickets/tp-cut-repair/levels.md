# Keeping all ties by rounding signed comparisons

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. The [exact midpoint](midpoint.md#a-slice-of-the-midpoint) at `61a7398b57d9ba781d85323faf117cabeda8935e` can be expensive. For the guarded body itself there is a **linear lift inside a positive mixture**, including all legal ties. The weight here is smaller than the half achieved in [the unguarded case](../tp-cut-ever/half.md#one-threshold-for-all-segments) at `0c6b20b2948260dc454261616e110d5b131a9c1d`.

Use the [guarded intervals](guards.md#all-upper-vertices-of-the-guarded-example) at `529207bdf758af98c31ecf78b1581a59fb29e9a7` on any graph with $O(d)$ edges. Let $P$ equal their sum up to positive dilation and translation. Let $H$ be the hull of all ever-winning vertices. For sufficiently large common tangential scale, we obtain

```math
                 H\subseteq R\subseteq (1-1/K)P+(1/K)H,\qquad
                 \mathrm{xc}(R)=O(d).                                  \qquad (15)
```

Take $K=10$. Also, for the [simultaneous conflict addition](guards.md#simultaneous-conflicting-endpoints) with extra intervals $`[0,t_i+5m]`$, take $K=14$ with the choice of center below. In each statement the prior here is a point. The repair works for **every** mixed cone for this $P$. In particular (15) applies to the conflict cone with exponentially many simultaneous bad faces. It even preserves the row factors of a given mixed payment at $K$ times its original dilation by [the interpolation identity (10)](../tp-cut-ever/half.md#a-condition-on-the-replacement-body). All words, losing vertices and boundary laws are included.

## A bounded list of signed levels

Write $`p=y_{12}`$, $`p_0`$ for its value at the uniform law $u$, and $`h=m-p/p_0`$. For this proof $`r\ge6`$. A genuine law has $m=1$, $`0\le p\le1`$. Center the readings at $`s_i=t_i+h/2`$. Apart from the pair endpoint the comparisons for the nonzero endpoints of the intervals are

```math
 \begin{aligned}
    s_i&\ge h/2 &&\text{for a node},\\[0pt]
   -s_i&\ge s_j &&\text{for an edge},\\[0pt]
    s_i&\ge 5p-7h/2,\quad -s_i\ge 5p-9h/2 &&\text{for the guards},\\[0pt]
    s_i&\ge h/2-5m &&\text{for an extra interval if used}.
 \end{aligned}
```

Include as levels all constant right sides and their negatives, omitting the last when appropriate. At each $p$ sort the **distinct** values as $`a_1\lt\cdots\lt a_L`$. They are symmetric, with $`2\le L\le6`$ or $`2\le L\le8`$ respectively. There are only constantly many weak orders including ties. Distinguish $p=0$ from $`p\gt0`$ as well.

Choose one representative per occurring order and pair status. Every winning pattern, including any pattern of ties and fractional choices, can be represented with all $`s_i`$ in the representative level range. First clip to the original extreme levels. Then use the odd strictly increasing piecewise linear map on that range matching the two lists of distinct levels. These maps preserve weak comparisons and equalities among signed readings and levels.

We need the whole resulting box of readings to be available legally at each representative.

* With guards alone and $`h\ge0`$, the unperturbed price $`hc+(p/p_0)u`$ is genuine, relatively interior on the wall for $p=0$ and interior in $X$ relative to $m=1$ otherwise. Here $c$ is the chosen relative interior wall center. For $`h\lt0`$ the order is constant since the magnitudes are $`|h|/2`$, $`5p+7|h|/2`$ and $`5p+9|h|/2`$. Choose the representative just above $`p_0`$ so this price stays interior.
* With extra intervals choose $c$ to be the uniform law conditional on the pair $12$ being absent. For every $`0\lt p\lt1`$ the unperturbed price is the mixture of the two conditional laws with weights $1-p,p$. At $p=1$ all magnitudes are distinct, namely $b,5+7b,5+9b,5+b$ with $`b=|h|/2\gt0`$. That order therefore occurs strictly below one as well.

All unperturbed tangential readings vanish. The coordinate isomorphism on $m=p=0$ and a sufficiently large common scale now put the finitely many prescribed boxes into the stated legal neighborhoods. This includes $p=0$ by the full affine span of the wall.

## Linear constraints for one order

A symbol $v$ is a signed reading or a level. Its opposite is written $-v$. Use variables

```math
 1=x_{v,1}\ge x_{v,2}\ge\cdots\ge x_{v,L}\ge0,\qquad
 x_{-v,j}=1-x_{v,L+2-j}\quad(2\le j\le L).
```

At a level $`v=a_i`$ fix $`x_{v,j}`$ to one for $`j\le i`$ and zero otherwise. For the segment with nonzero choice tested by $`v\ge w`$ and coefficient $`\alpha\in[0,1]`$ impose

```math
             \alpha-1\le x_{v,j}-x_{w,j}\le\alpha
                        \qquad (2\le j\le L).                           \qquad (16)
```

Require the pair coefficient to be one at $`p\gt0`$, and allow any coefficient at $p=0$. Read out the sum of interval points. Every winning choice lifts. For a reading between levels interpolate linearly between the two neighboring level vectors. This respects reflection and is coordinatewise nondecreasing, so an enforced choice, including either endpoint at equality, satisfies (16). Finally take the convex hull over the constant list of orders by scaled bounded lifts with weights summing to one. This costs $O(d)$ and contains $H$.

## Simultaneous rounding and the upper inclusion

For a feasible point of one order take one common uniform threshold in $(0,1)$. Give each symbol $v$ the provisional value $`b_v`$ equal to the largest level $`a_j`$ for which $`x_{v,j}`$ reaches that threshold. Replace it by

```math
                        S_v=(b_v-b_{-v})/2 .
```

This fixes all levels, respects the opposite signs and stays in the box. It is therefore realized simultaneously at a legal price. The threshold partitions into finitely many intervals on which the chosen values are constant, so this describes a finite convex combination.

For a comparison $`v\ge w`$, strict $`S_v\gt S_w`$ implies $`b_v\gt b_w`$ or $`b_{-w}\gt b_{-v}`$. For the first event some level $`j\ge2`$ is reached for $v$ and missed for $w$. Its interval has length at most $`\alpha`$ by (16). The same holds for the reflected event by the reversed complements of the threshold vectors. The opposite strict comparison costs at most $`1-\alpha`$ per level and orientation. Summing gives

```math
      P_+=\Pr(S_v\gt S_w)\le K\alpha,\qquad
      P_-=\Pr(S_v\lt S_w)\le K(1-\alpha)
```

since $`2(L-1)\le K`$. At equality choose one common fraction for this segment on all tied outcomes. The possible expected fractions form $`[P_+,1-P_-]`$. This interval meets $`[K\alpha-(K-1),K\alpha]`$ by the two inequalities. For any fraction $a$ in the intersection write $`K\alpha=a+(K-1)b`$ with $`0\le b\le1`$. Do this on every segment at once, keeping the pair coefficient unchanged. The expected maximizing point belongs to $H$ and the residual coefficients give a point of $P$. This proves (15) for each order and hence for the full convex hull.

## Limits and checks

Even the factor ten in the probability estimate can be attained for this rounding. At $h=1,p=0$ use the two signed readings of an edge as $v,w$, with vectors after the first level
$(5,4,3,2,1)/10$ and $(4,3,2,1,0)/10$ respectively. Set $`\alpha=1/10`$. Take a one-edge graph. For every other comparison set the coefficient to the maximum coordinate difference including level one. This is feasible in (16) since the differences of two nonincreasing vectors in the unit interval have range at most one. Between any ordered positions each vector drops by a number between zero and one. The rounded comparison is strictly positive with probability one, so the estimate cannot be replaced by two for this rule. This is no obstruction to other choices of a body or of a rounding. In particular the half weight for the guarded sandwich remains unsettled.

With an arbitrary prior one can add (15) to a prior repair for the [ordinary added-deficit cone](guards.md#what-a-prior-body-changes). The exact new winner hull can be smaller than the sum of the separate winner hulls. A rounded price for the added segments need not expose a prescribed prior vertex. Thus (15) with an arbitrary prior remains open.

[Levels.lean](Levels.lean) checks the reflected strict comparison, the threshold length bound, the weighted union estimate given a pointwise covering family and the common tie interpolation. Four trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](levels.py) check 63,504 comparison pairs and the extremal charge, and all affine wall crossings for the extra intervals at five sizes. The order representation, legal price box, lift construction and conclusion are hand proofs. This extends the linked common-threshold argument by using signed pairs of symbols and multiple levels. Independent verification and priority are open.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-repair
python3 -B "$d/levels.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Levels.lean")
```
