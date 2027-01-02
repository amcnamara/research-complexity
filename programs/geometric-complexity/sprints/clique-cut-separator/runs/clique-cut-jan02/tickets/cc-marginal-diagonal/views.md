# When no number of separate count tests suffices

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · method obstruction for the [common quadratic display](../cc-marginal-exchange/counts.md#the-display-of-moments) at `63d018f987a269c5c91eaf36670ec80cd3d303cc`. The [earlier counting argument](../cc-marginal-exchange/compare.md#what-remains-for-the-grid) only excluded a particular *proof* of completeness by a fixed catalog. Here the **actual shared moment relaxation fails**, even if all the views missing the stated threshold are used simultaneously. This can happen with full support, pairwise distinct singleton readings and a rank-one completion.

## Which observations are shared

A view fixes a core $C$ and partitions its exterior into $q$ cells. Strengthen the earlier test by conditioning on the entire core word and the exterior counts in every cell. Each slice may have its own moment functional on exterior bits through degree $2t$. Require nonnegativity on squares with base degree at most $t$, the Boolean identities and count identities multiplied through the available degrees. Sum over slices in each view and share **all** unconditional quadratic readings, including total mass one, across views. The list can be any function of the input. We use zero allowance in the obstruction. Coarsening the core conditions and reducing the square degree gives the earlier display, by summing exact slices. For the original exterior degree take $t=1$.

For an $r$-mask $A$ let the distance to a view be

```math
                  m(A)=\sum_{\text{cells }G}\min(|G\cap A|,|G\setminus A|).
```

This is the number of exterior membership changes to reach a union of cells. It is also the maximum number of disjoint pairs, each within a cell with one endpoint in $A$.

**Claim.** On input the pure clique of $A$, if *every* view has

```math
                       m(A)\ge M_t=\max(2,32(t-1)^2),               \qquad (1)
```

the display admits a common reading of the normalized loss at most $`-1/(2^{15}k^6)`$. At $t=1$ the threshold is exact in this strengthened test. One view at distance at most one proves nonnegativity. The negative result persists with bound $`-1/(2^{17}k^6)`$ on the explicit positive product below, applying (1) to the views actually generated there. Both magnitudes exceed the [registered display threshold](../cc-marginal-exchange/counts.md#a-common-test) $`1/(4r(r-1)d\,2^W)`$. In particular the display has minimum allowance zero. This causes a genuine corner to fail its acceptance rule.

## A signed functional in a single slice

Choose $M_t$ disjoint mixed pairs in a view. Select exactly one endpoint per pair and no other labels. All these words have the same cell counts and the same empty core. Use bits for choosing the inside endpoints. Their sum $j$ is the hit of $A$. Substitution of these bits or their complements does not increase degree.

On the nodes

```math
                      1,\quad 2,\quad z_i=32i^2\ (1\le i\le t-1)
```

take the interpolation coefficients $`a_j=\prod_{v\ne j}v/(v-j)`$ at zero. Thus $`p(0)=\sum_j a_j p(j)`$ for every univariate polynomial of degree at most $t$. We have

```math
                  |a_1|\le3,\quad |a_2|\le2,\quad
                           |a_{z_i}|\le5/z_i^2 .
```

For the first two, bound the products by $`2\exp(\sum_i1/(z_i-1))`$ and $`\exp(\sum_i2/(z_i-2))`$, using $`\sum_{i\ge1}1/i^2\le2`$ by telescoping after the first term. For a high node the contribution from the other high nodes is

```math
          \prod_{l\ne i}\frac{l^2}{|l^2-i^2|}
                =\frac{2((t-1)!)^2}{(t-1-i)!(t-1+i)!}\le 2 .
```

The two low nodes give $`2/((z_i-1)(z_i-2))`$.

Give the zero-hit word weight $-1$. At the other nodes put total weights $`w_1=w_2=256`$, $`w_z=|a_z|/z`$ at high nodes, uniform within each level. For a polynomial of degree at most $t$ its mean on level $j$ is a polynomial $p(j)$ of degree at most $t$, since a monomial on $l$ bits averages to $`\binom jl/\binom{M_t}l`$. The square has level mean at least $`p(j)^2`$. By weighted Cauchy,

```math
       p(0)^2\le\left(\sum_j a_j^2/w_j\right)\sum_j w_jp(j)^2,
           \qquad \sum_j a_j^2/w_j\le 13/256+\sum_i 5/z_i\lt1 .
```

Hence the signed functional is nonnegative on all required squares. Its reading of $`g(j)=(j-1)(j-2)/2`$ is at most $`-1+\sum_i5/(2z_i)\lt-1/2`$. Rescale by a positive constant so this reading equals $-1$. The resulting signed measure $\nu$ has total variation at most 1,028. Its count equations hold exactly since every word used lies in the same slice.

## Giving every view exactly the same quadratics

Write $`E_Z`$ for evaluation on the cut word of $Z$, restricted to constants, singleton bits and pairs. Let $\mathcal T$ consist of all words of size at most four with one or two hits of $A$. For each word there is an identity

```math
         E_Z=g(|Z\cap A|)E_\varnothing+\sum_{T\in\mathcal T}c_T E_T,
                            \qquad \sum_T|c_T|\le21 k^2 .           \qquad (2)
```

First expand by finite differences at the empty word through order two. This costs coefficient norm at most $`1+2k+4\binom k2\le3k^2`$. Words of size at most two hitting $A$ are already tight. For a nonempty remaining word $D$ outside $A$, take two distinct $a,b$ of $A$. The difference $`E_{D\cup S}-E_S`$ is affine in the indicators of $`S\subseteq\{a,b\}`$ because every term in that difference uses at least one label of $D$. Its value at the empty set equals its values on the two singletons added together minus its value on the pair. Thus $`E_D`$ can be replaced by $`E_\varnothing`$ and six signed tight evaluations. Reading the loss shows that the empty coefficient is exactly as claimed.

By (2) each view's signed functional equals $`-E_\varnothing+\sum_T b_T E_T`$ on quadratics, with $`\sum_T|b_T|\le1028\cdot21 k^2`$. Put $`B=2^{15}k^2`$. Add ordinary positive point masses $`B-b_T`$ at the tight words, each in its actual slice of this view. Summing and normalizing now gives the **same** functional in every view,

```math
               \overline L=\frac{B\sum_{T\in\mathcal T} E_T-E_\varnothing}
                                    {B|\mathcal T|-1}.             \qquad (3)
```

Since $`|\mathcal T|\le k^4`$, this proves the claimed negative value for a pure mask. The number of views does not reduce the margin. The construction uses one different positive completion of the same quadratic readings in each view. It does not require any independence among the views.

Conversely at distance zero or one, after fixing core bits and cell counts, the hit of $A$ equals an integer plus at most one signed bit modulo the count equations. On replacing a negative bit by its complement it is $n$ or $`n+x_i`$ for an integer $n$. Substitution in a quadratic needs only linear multiples of the equations. Its loss is a nonnegative combination of a bit and its complement, or a nonnegative constant, since $g$ is nonnegative at every integer. This proves the degree-one converse at zero allowance.
## A positive product on the full grid

For each $A$ set $`L=k^{20}`$, $`Q=k^{30}`$, and $`u_i=L`$ inside $A$, one outside. Use labels $`1,\ldots,k`$. The pair readings are

```math
               Y_{ij}=(Q u_i+i)(Q u_j+j)\qquad(i\ne j).
```

Even the estimate $`W\ge d^2`$ allows these integers and common cancelling units. This is a rank-one completion. All singleton readings are distinct because the difference at two labels factors as their factor difference times the sum of all other factors divided by $r-1$.

**Genuineness.** Work in units of $`Q^2`$. First realize the unperturbed product minus the constant pair value $1/2$. With $n=2r$ outside labels use uniform masks conditional on zero, one or two outside hits with respective masses

```math
 \begin{aligned}
 w_2&=\binom n2/2,\\[0pt]
 w_1&=\big(rn(L-1/2)-2(r-2)w_2\big)/(r-1),\\[0pt]
 w_0&=L^2-1/2-\big(\binom{r-1}2w_1+\binom{r-2}2w_2\big)/\binom r2 .
 \end{aligned}
```

These match the three pair classes by counting. All are positive since $`w_2\le k^2`$, $`0\lt w_1\le 2kL`$ and $`L^2\gt1+2kL+k^2`$. The remaining array, doubled, differs from constant one by at most $`4kL/Q+2k^2/Q^2\le1/(128k^2)`$. The [edge mixture formula](../cc-marginal-exchange/compare.md#genuine-by-a-short-list-of-two-cell-laws) at `63d018f987a269c5c91eaf36670ec80cd3d303cc` applies since its weight error is at most $`31/(128k^2)\lt1/\binom r2`$. All weights are strictly positive and every mask occurs. This gives full support.

**Margin.** Work now in units of $`(QL)^2`$. Each pair differs from the pure array by at most $`2/L`$, so the mass differs by at most $`24/L`$ and each singleton by at most $`8/L`$. Every unnormalized loss in (3) differs by at most $`68/L`$ since these words have size at most four. The coefficient norm in (3) is at most two. Thus the loss change is at most $`136/L\le1/(2^{16}k^6)`$. Dividing by mass at most two gives the asserted negative normalized reading.

## Cost of selecting views

Every successful list, **even when generated adaptively from the input**, needs a view within $M_t-1$ exterior changes of the designated $A$ in each instance of this family. A single view with at most $q$ exterior cells and core size at most $c$ covers at most

```math
                      2^{q+c}\sum_{j=0}^{M_t-1}\binom kj
```

possible designated masks in this sense. A fixed catalog used for all inputs therefore needs at least $`\binom kr`$ divided by this quantity in views. If a selector has $s$ bits of output naming one of at most $`2^s`$ lists with at most $v$ views each, their union gives

```math
             s+\log_2 v\ \ge\ \log_2\binom kr-q-c-
                                 \log_2\sum_{j=0}^{M_t-1}\binom kj .
```

Take binomial coefficients zero beyond $k$. With $`q+c=o(k)`$ and $`t=o(\sqrt k)`$ the last sum is $`\exp(o(k))`$. Hence a fixed list needs exponentially many views, or a quasipolynomial list needs order $k$ bits of selection. This measures the outputs needed by this mechanism. It gives no superpolynomial bound on selector circuits or arbitrary lifts. In fact the top $r$ singletons find $A$ on these positive products, and [the direct product branch](prefix.md) covers all of them. Sharing higher moments across views, using other measurements, and choosing an optimized positive shift in an unrestricted design are unaffected.

## Evidence and comparison

[Views.lean](Views.lean) proves positivity from the weighted interpolation budget, the high-node arithmetic, the affine relocation identity and the one-error inequality. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. [views.py](views.py) verifies the rational interpolation through $t=48$, all 512 quadratic word reductions at $k=9$, 90 alignments of the paired slice at degree one, and the full-support constructions at $k=9,15,27,57$. It evaluates (3) on the first perturbed product. The general signed-measure, counting and margin proofs are manual.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-diagonal
python3 -B "$D/views.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Views.lean")
```

The square-root scale of the single-cube lower bound is known. See [Lee, Prakash, de Wolf and Yuen, Theorem 1.1, p. 3](https://homepages.cwi.nl/~rdewolf/publ/other/approx-sos-degree-ccc.pdf#page=3), [published version](https://doi.org/10.4230/LIPIcs.CCC.2016.17), with roots one and two and constant uniform error. Compare the [upper bound of Kurpisz, Potechin and Wirth, Theorem 1, p. 3](https://arxiv.org/pdf/2107.04100#page=3), [publication](https://doi.org/10.4230/LIPIcs.ICALP.2021.90). The purpose of the explicit level calculation here is to control the variation while aligning different slices. The proposed additions are the common quadratic obstruction with no loss in the number of views, its degree-one threshold and the fully supported positive products. Priority and independent review are open.
