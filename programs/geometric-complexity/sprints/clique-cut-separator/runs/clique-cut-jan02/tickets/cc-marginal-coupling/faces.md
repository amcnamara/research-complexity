# Prescribing ties on all completions of a partial choice

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · supporting geometry for the [grid](../../../../MODEL.md). The [earlier center](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/interior.md) at `898420e99cad7b61405d4584c52a3f4ce7df9ab3` and the [proper slice](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc` used one pair of endpoints per variable. Here several labels can encode the **same** literal. The point is to move a prescribed loss polynomial to different edges without changing it anywhere on a common family of words.

Use unnormalized mass and losses throughout. For a mask $A$ of size $r$ write $`v_A`$ for its edge indicator, $`Y(q)=\sum_A q_A v_A`$ for the pair array of a measure, and $d$ for the number of edges on $3r$ labels. For an arbitrary real edge vector $Z$ define $`\ell_S(Z)`$ by the linear mass, singleton and internal-edge formula in the model. It takes the value $`g(j)=(j-1)(j-2)/2`$ on a mask hitting $S$ in $j$ places.

## All completions

Assume $r\ge4$. Partition the labels into at least two markers, at least $r+2$ fillers and groups carrying literals of $m$ binary variables. Each variable occurs in both polarities, with arbitrary positive multiplicities. A cut $`S_x`$ selects all markers, no fillers and all labels whose literal is true under $`x\in\{0,1\}^m`$. For a partial assignment $a$, a mask is tight for $a$ when it meets every completion once or twice. Denote this set by $`\mathcal T_a`$, using $`*`$ for the empty assignment. On restriction, the selected fixed literals become additional markers and the others become fillers.

**Span.** If $h$ variables remain, then

```math
 \mathrm{span}\{v_A:A\in\mathcal T_a\}
 =\{Z:\ell_{S_x}(Z)=0\text{ for all completions of }a\},
 \qquad \mathrm{codim}=1+h+\binom h2 .                            \qquad (1)
```

First work in the restricted partition. All loss functions of $x$ have degree at most two. For four distinct labels write

```math
 E(u,v;f,t)=e_{uv}+e_{ft}-e_{ut}-e_{vf}.
```

Here $`e_{uv}`$ is an edge unit. The row sums are zero, and on a cut with indicators $s$ its loss is $`(s_u-s_f)(s_v-s_t)`$. With $f,t$ fillers this realizes the constant, individual bits and all distinct products using markers and positive literals. Thus the right side has the stated codimension. Tight vectors belong to it.

For the reverse inclusion let an edge functional vanish on every tight vector. For any two fillers compare masks obtained by exchanging them. Let $`d_j`$ be the difference of their incident coefficients at each other label. It sums to zero on every common core of size $r-1$ completing to a tight mask with either filler. Use one marker and $r-2$ other fillers. Exchanging fillers in this core shows all remaining filler differences are one value $l$, so every marker difference is $`-(r-2)l`$. A core with two markers gives $`-(r-1)l=0`$. A marker and one literal with the remaining fillers now show that every literal difference also vanishes.

Consequently on an $r$-mask the functional is a polynomial in the nonfiller indicators $`z_u`$ of the form

```math
                c+\sum_u b_u z_u+\sum_{u\lt v} p_{uv} z_u z_v.
```

Indeed the number of fillers is $`r-\sum z_u`$, all filler pairs have one coefficient and each nonfiller has a common coefficient towards the fillers. This polynomial representation is injective in the original edge coefficients. The constant recovers the filler pair coefficient, the linear terms then recover all filler to nonfiller coefficients and the remaining terms recover the others.

Use the indicated patterns with enough fillers to reach $r$. A marker alone, two markers and a marker with a literal give marker linear terms $-c$, marker pair terms $c$ and marker to literal terms $`-b_u`$. Opposite literals $u,v$ form a guaranteed single hit. Using them with and without a marker gives

```math
 p_{uv}=0,\qquad b_u+b_v=-c.
```

Adjoining any third literal $w$ gives $`p_{uw}+p_{vw}=-b_w`$. Thus all copies of the same polarity have the same linear coefficient. A pair of copies of that polarity has coefficient minus this linear coefficient, by taking an opposite copy for $v$. For two different variables, fixing an opposite copy in the first shows the pair coefficient is independent of the copy in the first polarity, and likewise in the second. One cross coefficient per variable pair determines the other three by the displayed relations. This leaves at most $`1+h+\binom h2`$ dimensions, proving (1).

**Cost of changing representatives.** An edge difference in (1) of maximum norm at most $W$ has a signed representation on at most $d$ tight masks with coefficients bounded by $d!W$. Choose a basis, restrict to an invertible row minor and expand the replacement determinants. The denominator is a nonzero integer. In particular integral pairs do not require integral atom weights.

## Integer pairs with reserves on every tight mask

Let $`B=2^{r^3}`$. Use all sufficiently large $r$, so that $d!$ and $`2^{3r}`$ times any fixed polynomial needed here are each smaller than $B$. Let $H$ be the edge array of weight $`B^{14}`$ on **each** mask in $`\mathcal T_*`$. Every edge is positive. Two literal endpoints can be completed by adding an opposite copy of the first if the two do not already form an opposite pair. A marker and a literal always work. With fewer nonfillers one can use a marker if needed, then fill out. For each $i,b$ choose any four-edge trade $`E_{i,b}`$ reading $`\mathbf1[x_i=b]`$ on the full family, with one endpoint of the indicated polarity, a marker and two fillers.

For $a$ fixing a set $I$ of variables there is a genuine measure $`V_a`$ of the same mass and singleton frequencies as the common base and with **exactly** the following pair readings and reserves.

```math
\begin{aligned}
 Y(V_a)&=H+B^{11}\sum_{i\in I} E_{i,1-a_i},\\[0pt]
 |V_a(A)-B^{14}|&\le B^{13} &&(A\in\mathcal T_*),\\[0pt]
 B^{10}\le V_a(A)&\le B^{12} &&(A\in\mathcal T_a\setminus\mathcal T_*),\\[0pt]
 V_a(A)&=0 &&(A\notin\mathcal T_a).
\end{aligned}                                                       \qquad (2)
```

To prove this, start a separate measure with $`B^{10}`$ on every member of $`\mathcal T_a`$. Write $`y_i`$ for the indicator of disagreement with the prescribed value on $I$, and use either polarity on the other variables. The loss polynomial vanishes identically on $`y_I=0`$. Its multilinear constant is zero and every nonzero monomial involves some $`i\in I`$. The sum of absolute coefficients is at most $`B^{10}2^{3r}\mathrm{poly}(r)`$ by evaluating each coefficient by differences.

For a mixed coefficient of $`y_i y_j`$ orient the pair with $`i\in I`$. A marker and two literals give a mask of loss $`y_i y_j`$. Changing the second polarity gives $`y_i(1-y_j)`$. Use the first with weight equal to the magnitude of a negative coefficient and the second with weight equal to a positive coefficient. This kills each cross term, only adding linear terms on $I$. The polynomial left is nonnegative, hence all its linear coefficients are nonnegative, and they are less than $`B^{11}`$ for large $r$. Two markers and a literal realize $`y_i`$. Increase each of those coefficients to $`B^{11}`$. All added masks are still tight for $a$. The resulting total mass is at most $`B^{12}/2`$ for large $r$.

The resulting loss equals the desired change in (2) on **all** assignments. By (1) at the empty assignment the remaining edge difference of norm at most $`B^{12}`$ can be corrected on $`\mathcal T_*`$ with individual cost at most $`d!B^{12}`$. Add the base and these signed corrections. They fit the first reserve of (2), including the mass already placed there. The zero row sums of the trades fix all singleton readings and the mass.

When all variables are fixed, (2) has a single tight cut among **all** cuts. Indeed for $S=S_a$ and any other cut $U$, three labels of $`U\setminus S`$ can be used with one hit in $S$. With at most two outside labels and some missing member of $S$, use that member alone from $S$ and avoid $U$ in the filler positions. A strict superset of $S$ can take two hits in $S$ and one outside. The original fillers already number at least $r+2$. In all cases some mask of weight at least $`B^{10}`$ contributes at least one per unit to $U$. The statement also follows directly from the mask test if there are no remaining variables.

## Checks

[Faces.lean](Faces.lean) verifies the core difference implication, both opposite-pair identities, the trade evaluation and the two polynomial padding steps. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. [faces.py](faces.py) tracks exact rational incidence identities. It finds the stated number of independent columns, constructs (2) and checks supports, individual weights and exact edge equality for 45 partial assignments at $r=4,5,6$, including repeated literals of both signs. Sampling only changes the order of columns tried. The dimension upper bound and large-size proof are manual. This is a construction for proof witnesses. Enumerating them would cost exponential work.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-coupling
python3 -B "$D/faces.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Faces.lean")
```
