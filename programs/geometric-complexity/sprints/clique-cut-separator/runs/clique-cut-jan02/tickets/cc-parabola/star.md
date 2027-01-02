# A graph on the varying bits of one star

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · candidate, hand proof with partial Lean and exact finite checks.

Use the [registered grid](../../../../MODEL.md#the-registered-test) at `60b6b17981fd40c7e2126f7d24a3fea628649d0e`. Write $K$ for the clique cone. Write $`L_S`$ for the **unnormalized** cut loss, the total mass times $F(S)$ on nonzero nonnegative arrays. A clique meeting $S$ in $j$ labels contributes $`g(j)=(j-1)(j-2)/2`$. The loss is linear on arrays, including signed combinations.

**Claim.** Set $m=2r-2$. For every loopless graph on $m$ vertices with at most $`2r^2`$ edges counting multiplicities, and every $`0\le t\le m`$, a layer of weight $t$ on $m$ individual bits of the grid has precisely these colors.

* A selection containing an edge is required.
* An independent selection is forbidden, with nonnegative entries and strictly negative loss on a cut.

All other bits are fixed on that layer. The $m$ sites are the bits of weight two in the positive fields of a star, independent of the graph and of $t$. Thus even a bit order chosen in advance cannot decide how the graph connects the sites across a prefix. Both color claims hold on **every encoding** of the corresponding arrays. No free label is used.

## A common replacement

Use a set $R$ of $r$ old labels, a center $c$ and the set $V$ of $m$ leaves. One label is unused. For an outside set $T$ of size at most three, let $`[T]`$ be the mean of the edge indicators of $T$ extended uniformly to an $r$-clique with old labels. Abbreviate $`D=[\varnothing]`$ and write lists inside brackets. For distinct $`u,v\in V`$,

```math
 D+[uv]+[cu]+[cv]=[u]+[v]+[c]+[cuv].                         \qquad (1)
```

Assign the three tags distinct old labels uniformly without replacement. In each of three slots either keep the old label or use the tag. Each endpoint indicator of a physical edge is affine in the swaps, so its pair reading has no cubic term. Alternating over the swaps and averaging proves (1). This is the elementary [Pasch trade](https://encyclopediaofmath.org/wiki/Pasch_configuration) with a common core, also used in the sprint's [parity control](../../../../controls.py).

Let $x$ be the indicator vector of the selection, $E$ the edge multiset and $`t=\sum_i x_i`$. Put

```math
 p_0=\frac{2(r-2)}{r-1},\qquad H=4r^4+(4t\bmod r).
```

Use the following array with $`0\lt\lambda\le1`$ chosen below.

```math
 Y=-\lambda D+H[c]+r\sum_{uv\in E}[cuv]
       +\sum_{i\in V}\big(p_0 x_i[i]+(r-2x_i)[ci]\big).            \qquad (2)
```

If $`x_u=x_v=1`$ on one edge, subtract $`\lambda`$ from the coefficients of $`[u],[v],[c],[cuv]`$. All four have at least that much mass since $`p_0\ge1`$. By (1) this cancels the negative base term upon adding $`\lambda`$ times each of $`[uv],[cu],[cv]`$. This gives a nonnegative combination, with the same choice for all physical edges.

Otherwise take $S$ to consist of $c$ and the selected leaves. Every positive term in (2) meets $S$ once or twice. In particular $`[cuv]`$ cannot have three hits. The base has zero hits. Thus $`L_S(Y)=-\lambda`$ exactly.

## All variation has one bit per leaf

For an old label $a$ and distinct leaves $`i,j`$, write $`d_i`$ for the degree with multiplicity and $`d_{ij}`$ for the edge multiplicity. Direct averaging gives

```math
 \begin{aligned}
 Y_{ij}&=r d_{ij}, & Y_{ci}&=r(1+d_i)-2x_i,\\[0pt]
 Y_{ai}&=(r-2)+(r-3)d_i, &
 Y_{ac}&=\frac{(r-1)H+(rm-2t)(r-2)+r|E|(r-3)}r .
 \end{aligned}                                                     \qquad (3)
```

Indeed $`p_0(r-1)=2(r-2)`$ removes all variation on $ai$. The numerator for $ac$ is $-H+4t$ modulo $r$. Each old pair has value $`A-\lambda`$ for

```math
 A=\frac{(H+p_0t)\binom{r-1}2+(rm-2t)\binom{r-2}2
                 +r|E|\binom{r-3}2}{\binom r2}.
```

Use $`\lambda=A-(\lceil A\rceil-1)`$. Then the old pairs are integral and nonnegative since $`A\ge H(r-2)/r`$. This proves integrality everywhere. The unused label has zero row. All entries are below $`16r^4`$ by the sum of positive masses.

Choose $P$ a power of two strictly larger than $`r(1+|E|)`$. Take the least such power. Use the positive and negative fields

```math
        P+2(1-x_i),\qquad P-r(1+d_i)+2
```

on $ci$. On every other pair one may use $`Y_{ij}+17,17`$, also for zeros. These require only $`O(\log r)`$ significant bits and fit $dJ$ bits even at $r=3$, since $`d=\binom{3r}2`$ already suffices. This proves the bit assertion. The graph and the fixed weight determine every remaining bit.

## A single cheap lift defeats the whole example family

There is a polynomial-size real lift retaining **all** required grid inputs and excluding **all** the independent examples above. The same lift works for every relabeling, graph, layer and encoding, including simultaneous cancellations. It tests only some of the forbidden inputs on the full problem.

Reject any negative entry first. For each possible center $c$ test the exact cut at

```math
 S_c=\{c\}\cup
 \{i\ne c:Y_{ci}\le r(1+2r^2),\quad Y_{ci}\bmod r=r-2\}.
```

Require all these losses to be nonnegative. On (2) the true center recovers precisely the indicated $S$. Old labels exceed the threshold by (3) and $`H\ge4r^4`$, and the unused label fails the residue. On arbitrary genuine data every cut has nonnegative loss. This includes all encodings of zero, where no normalization is used.

Here are explicit resource bounds. Put $b=dJ$ and $N=2db$. A Boolean circuit can subtract the unsigned fields and test the threshold in $O(b)$ gates per pair. A running remainder uses $`O(b\log(r+1))`$ gates by doubling, adding a bit and conditionally subtracting $r$ at each digit. For each center form the sum of the entries, the sum of degrees on selected labels and the internal sum. Multiply these by $`2,-r,r(r-1)`$ respectively and add to get $`r(r-1)L_{S_c}`$. Signed adders of $`b+O(\log k)`$ bits and schoolbook constant products suffice. An upper bound is $`O(kd(b+\log k)^2)`$ gates overall. On a negative input mask out the invalid readings and reject by the first check. Indices, comparison constants and all gates can be generated in polynomial bit cost in $n$ including the prescribed field lengths, by taking the bit length of the integer defining the fourth power before rounding the exponent of $U$ as in [controls.py](../../../../controls.py). Use the given formulas for $`H_0,J`$ as well.

Following the [endpoint linkage](https://github.com/amcnamara/research-complexity/blob/0967b2fa1365fab5c78af3c45fd6e8573b2353b7/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape-plane/plane.md#endpoint-linkage), take boxes for input and gate variables, equations for complements, three inequalities for each AND and force acceptance. For $G$ gates the cube costs at most $2N+5G$. Couple to the full reflection lift with another $4N$ inequalities. Explicitly, start at $`t_{N+1}=v_{N+1}=0`$ and put $`w_i=2^{N-i}`$. Use

```math
 |t_i|\le w_i+t_{i+1},\qquad
 v_i=w_i^2+2w_i t_{i+1}+v_{i+1},\qquad
 2b_i\le w_i+t_{i+1}+t_i,\qquad 2(1-b_i)\le w_i+t_{i+1}-t_i
```

for circuit input bits $`b_i`$ relaxed to the unit interval. The unlinked segments project to the full polygon by taking convex hulls of the two affine endpoints. At a parabola point $`v_1=t_1^2`$ the telescoping sum of $`(w_i+t_{i+1})^2-t_i^2`$ vanishes. Each term is nonnegative and the half lengths are at least one, so every sign and then every input bit is forced. The affine projection to $`(t_1,v_1)`$ is allowed to keep other points. The coefficients use $O(N)$ bits at most. No margin, fixed shift, advice about a hidden distribution or testing of fractional inputs is required.

This control leaves the full separator question open. A lower bound from this family alone has to survive an actual polynomial lift on the family, even when all required vertices of the whole problem are retained.

## Verification

[Star.lean](Star.lean) verifies the scalar parity identity, reweighting with nonnegative coefficients given that identity, the strict loss for any finite independent selection and the incident cancellation. Averaging, the grid encoding, choice of $`\lambda`$ and the lift argument are by hand. With Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, all four axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. [star.py](star.py) expands the averaged masks and checks the actual integer fields, equal fixed bits, recovered cuts and repairs for $`r=3,4,5`$ on three graphs, one with multiplicities. It checks 274 repairs and 62 strict losses. These checks are finite. The particular use of the common trade and the one-bit restriction are author deductions, with priority open.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola
python3 -B "$d/star.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Star.lean")
```
