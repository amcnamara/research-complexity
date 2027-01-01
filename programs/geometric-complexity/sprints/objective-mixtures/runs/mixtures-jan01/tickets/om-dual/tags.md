# A witness at one vertex or many faces of the added body

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** For the [direct mixture model](../../../../MODEL.md), a polynomial positive width forces $`\Omega(D\log D)`$ inequalities on $Q$ **separately**, even for a nonnegative factorization of its mixture losses alone. If that count fails, the signed attack can stay at **one vertex** throughout. This is a necessary condition at the counting scale. Reuse above that scale remains open.

## Finite alternative

Use $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`D=n(n+1)/2`$ and binary logarithms. Take arbitrary nonempty real $Q$ and the entire nonnegative dictionary $F$ of width $b$ on all word and vertex pairs. Define

```math
 b_*=\max_{q\in\mathrm{vert}(Q)}
 \left|\{i:f_i(0,q)=0,\ \exists x,\ f_i(x,q)\gt0\}\right|.
```

Here $0$ is the all-zero word. Fix positive integers $`g,h,p,u,t`$ with

```math
 l=g(g+1)/2\le h,\qquad p\ge2,\qquad g\le r,\qquad t\le r-2,
 \qquad 1+t+h(2p+u)\le2r.
```

If $`b_*\lt (3/2)^g`$, at least one of the following holds.

1. Some mixture and some maximizing vertex $q$ admit $`\mathbf1^\top z=1`$, $`Fz\ge0`$, $`S_\lambda^\top z\lt0`$. All columns in $z$ use **that same vertex**. Only one column has negative mass, and at most $`b_*+1`$ have positive mass.
2. Among mixtures of the specified masks, $Q$ has at least $`2^L`$ distinct exposed faces where

```math
             L=t(h-l+1)u\log p.                                     \qquad (1)
```

Thus in case 2 both $`a=\mathrm{xc}(Q)`$ and $`\mathrm{rank}_+(T)`$ are at least $L$. Indeed each distinct face gives a different zero pattern of $`T_\lambda(q)`$ across the vertices. In any nonnegative factorization the support of the row coefficients determines this pattern. Negative lift slacks at arbitrary fixed preimages supply such a factorization by support duality, also with free equations and unbounded fibers. In a valid positive factorization $T$ already occurs on the zero word. For actual pure factors a case 1 failure has $`\Delta_\lambda\gt0`$ by [the signed calculation](prefix.md#one-vector-against-the-entire-dictionary) at `bbfd4ed2fa631d030ac1e80fcbba52c364e445d3`.

For $`b_*\le n^A`$ at any fixed $`A\gt0`$, take $`g=\lceil\log_{3/2}(n^A+1)\rceil`$, $`t=r-2`$, $`h=l\lceil\log r\rceil`$, $`p=\lfloor r/(h\lceil\log r\rceil)\rfloor`$ and $`u=\lfloor r/h\rfloor-2p`$. For sufficiently large $r$ all conditions hold, $`hu=r-O_A(r/\log r)`$ and $`\log p=\log r-O_A(\log\log r)`$. So $`L=r^2\log r-O_A(r^2\log\log r)`$. Even when $`a\le C D`$ for fixed $C$, case 1 follows at $`b_*\lt 2^{c_C\sqrt n}`$ for some $`c_C\gt0`$. Take constant $p$ sufficiently large, $`u=2p`$, $`h=\lfloor r/(4p)\rfloor`$, $`t=r-2`$ and $`g=\lfloor\sqrt{h/2}\rfloor`$. Then $`l\le h/2`$ eventually and $`L\ge(1/4-o(1))r^2\log p`$.

## Readings forced by tight comparisons

Reserve $r$ filler labels always zero in our words. For $S$ of at most $r$ other labels let $`w_S`$ be the uniform average over paddings of $S$ by fillers to size $r$. On any ambient direction $d$, the same coefficients serve all these readings,

```math
        w_S(d)=c-\sum_{i\in S}L_i+\sum_{\{i,j\}\subseteq S}B_{ij}.
        \qquad (2)
```

Indeed the inclusion probabilities of a fixed filler and two distinct fillers are $`(r-|S|)/r`$ and $`(r-|S|)(r-|S|-1)/(r(r-1))`$. The mixed terms multiply a membership bit by the first probability. Reduce squares of bits. The direct prices have degree at most two, as in [the scope check](prefix.md#checking-the-model). No extra directions are assumed.

Use $t$ mode labels, a separate pin $P$, and $h$ chains. Each chain has $p$ anchor bits with both literals $`U_j,\bar U_j`$ and $u$ item bits $Y$ with just their positive labels. For every mode and every item independently choose a tag in $`[p]`$. In the displayed words use $`(s,t_{\rm bit})=(0,1)`$, the pin on and just one mode on. Choose a prefix length independently in each chain. An anchor is on through that prefix, its opposite literal takes the complementary value, and an item equals its tagged anchor in the active mode. All other labels vanish. A set with one or two hits on all displayed words will be called tight. Its padded price has zero target deficit throughout those words.

For each tag array choose a generic positive average of the following tight padded prices. The lists depend on the tags but all use the same physical labels. In a mask write juxtaposition for union.

* Use $P$ alone, with each mode and with each pair of distinct modes.
* For each anchor pair $`U,\bar U`$ take the pair alone and with any one mode. Also use $`PU`$, $`P\bar U`$ and $`PU\bar U`$.
* For an item $Y$ and anchor index $j$ in its chain let $M$ consist of modes with tag strictly larger than $j$. Use $`Y\bar U_j M`$, and also $`Y\bar U_j M a`$ separately for every mode $a$ with tag equal to $j$.

In the last rule if the active tag is smaller, the two payload labels hit once or twice. For a larger tag they hit zero or one times and the mode adds one. For equality they hit once and the mode may be present or absent. Every mask fits by $`2+t\le r`$.

Write $E$ for the full maximizing face of $Q$ at this average. Generic means avoiding, for every vertex difference on which some listed price is nonzero, the proper hyperplane of weights giving zero average reading there. This is possible by finiteness and leaves every listed weight positive. Thus for every difference $d$ in $E$ each listed reading (2) vanishes separately, first on vertex differences and then by linearity.

For two different modes $a,e$ subtract the two pinned singles from the pinned pair and add the pin reading. Hence $`B_{ae}=0`$. From $`U\bar U`$ and $`U\bar U a`$ we get $`B_{aU}+B_{a\bar U}=L_a`$. Subtracting the two item comparisons at equality gives $`B_{aY}+B_{a\bar U_j}=L_a`$, since the other mode crosses vanish. Therefore

```math
                 B_{aY}=B_{aU_j}\quad
                 \text{for the tag }j\text{ at mode }a.             \qquad (3)
```

These are equalities of linear functions on differences in $E$. Call a chain bad in mode $a$ if some two distinct anchor functions $`B_{aU_j}`$ agree there. This depends only on $E$, the fixed layout and (2). If every mode has fewer than $l$ bad chains, (3) uniquely specifies each tag on the other chains. Among $`p^{thu}`$ arrays at most $`p^{t(l-1)u}`$ such arrays give the same face. This proves (1) unless some array has at least $l$ bad chains in one mode.

## When many anchor functions agree

Fix that mode $a$. On each of $l$ bad chains choose offending indices $`j\lt j'`$ and allow prefix lengths $`j-1,j`$. The earlier anchor $X$ is now free, the later anchor $W$ always off. Use the first $g$ such free bits as inputs and on each remaining chain use its free bit $Z$ for one distinct pair product $XY$ of inputs. Set every unused chain to length zero. This selects $`2^g`$ of our words, one per input subset. No equations on $Q$ have been added.

Refine the average by mixing in a sufficiently small positive weight on a generic positive average of the following further tight prices for these selected words.

* Use $a$ alone, $`Pa`$, and $`aX,PW,PaW`$ for each offending pair of anchors, including the product chains.
* For each product bit $`Z=XY`$ use $`X\bar Z,Y\bar Z,XY\bar Z`$. Each has one or two hits for all four input pairs, including $`X=Y=0`$.

All these sets have size at most three. The refined maximizing face $`E'`$ is contained in $E$ by the strict gaps to the finitely many excluded vertices. It maximizes the new average within $E$, so on its differences all new readings vanish separately as well. For every such difference, the same coefficients of (2) satisfy the following identities.

1. From $a$ and $`aX`$ we have $`B_{aX}=L_X`$. The second difference on $`PaW,Pa,PW,P`$ gives $`B_{aW}=0`$. The bad equality on $E$ then gives $`L_X=0`$ for **every** selected free bit, including products.
2. From $`P,PZ,P\bar Z,PZ\bar Z`$ one gets $`B_{Z\bar Z}=0`$. Hence $`Z\bar Z`$ gives $`c-L_{\bar Z}=L_Z`$. The second difference on $`XY\bar Z,X\bar Z,Y\bar Z,\bar Z`$ gives $`B_{XY}=c-L_{\bar Z}=L_Z=0`$. The singleton $`\bar Z`$ here is only an algebraic reading. It need not have been tight.

For $`I\subseteq[g]`$ let $`w_I`$ denote the padded price using the corresponding input labels. Its value on any difference in $`E'`$ is now just $c$, independent of $I$. Pick **one vertex** $q$ of $`E'`$ maximizing $`w_\varnothing`$ there. It maximizes every $`w_I`$ within that face. A common sufficiently small mixing weight $`\epsilon\gt0`$ on each $`w_I`$ separately, starting from the refined average, keeps this vertex optimal on all of $Q$. This again uses finitely many strict gaps outside the face. On the column at this vertex with input subset $J$ the actual loss at the new mixture is exactly

```math
                        \epsilon\,g_0(|I\cap J|),\qquad
                        g_0(j)=(j-1)(j-2)/2 .                       \qquad (4)
```

All refinements and tests are convex mixtures of the original prices. There is no transfer from arbitrary quadratic objectives.

## Passing every factor at once

At this vertex consider only the indices counted in $`b_*`$. For each take the rectangle whose columns $J$ are where the factor is positive and whose rows $I$ have no one-hit column among them. Each covers at most $`2^g`$ disjoint pairs by the [Kaibel–Weltge valid-set count, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), using the [corrected definition](https://arxiv.org/abs/1307.3543). The [direct induction](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md#what-the-positive-support-determines) at `495474b10c2286363154359abe58c33057adac47` gives the same count for these rectangles. Since $`b_*2^g\lt3^g`$, some disjoint $`(I,J)`$ is uncovered.

Use the losing column $J$ at $q$ with negative mass. For each counted factor positive there, some one-hit column is positive on that factor, by noncoverage. Put all those tight columns and the zero word at $q$ in the positive mean. Every other factor positive at the loser is positive at the zero word. Thus the support inclusion of [equation (4) in the signed argument](prefix.md#one-vector-against-the-entire-dictionary) holds, even if $I$ is empty. The same common scale gives case 1. Every translation term in this vector is zero at the tested row.

## Comparison and evidence

The [visible-chain proof](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) at `afe712a79fcef49b23a46c522943143dcc62852c` already forces a negative face count for full prices. Its [local version](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-local-formulas.md#the-count-inside-this-negative-face) at `8b681f296643928d71a6cb4b4748053c95b20bc0` also uses tag comparisons and product anchors. Those arguments use unrestricted target refinements. Here mode comparisons and the three product masks implement the needed identities **inside the given simplex**. Padding and generic ties follow [mixed faces](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md) at `a15027aa27475cf4b7aa00504922400ba2805579`. The new alternative uses only the local count $`b_*`$ and yields an explicit same-vertex failure, without assuming any multiplier regularity. The order count on the positive table in [prefix.md](prefix.md) alone could not imply this condition on $Q$.

[Tags.lean](Tags.lean) checks six scalar steps for mode crosses, tag comparison, the invisible anchor, product readings and mask hits, and comparison within the tied face. Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound`. [tags.py](tags.py) checks 64 arrays with 179,712 base contacts, 33,792 contacts after restriction, 2,048 input pairs and 120 uniform-padding identities. These are finite exact checks. The geometric steps, counting and application of the rectangle argument are by hand. Priority and independent review are open.

Replay from the repository root.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
python3 -B "$t/tags.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Tags.lean")
node graph/github_math.cjs "$t/tags.md"
```
