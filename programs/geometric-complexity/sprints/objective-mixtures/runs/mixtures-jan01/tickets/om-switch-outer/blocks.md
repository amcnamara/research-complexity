# A shared loss table for the unrestricted labels

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author proof on the [direct mixture simplex](menu.md#model-and-first-adverse-tests). Use $`k=3r`$, $`r=\lfloor n/12\rfloor\ge3`$ and the [same fixed outer body](../om-switch-local/local.md) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. The premise is V4 on the supplied zero-function comparisons as specified in [the residual note](prefixes.md#1-what-must-be-certified-on-a-prefix). The [local review](../om-check-local/review.md) covers the geometry there.

**Improved upper bound.** With $Z$ the entire open list, a single polytope and a single finite $`\gamma\ge1`$ satisfy

```math
 Z\subseteq Q\subseteq H,\qquad \gamma q-a_x\in\gamma H
 \quad(q\in Q,\ \text{every direct word }x),\qquad
 \mathrm{xc}(Q)\le 7^{2r/3} n^{O(1)}.                            \qquad (1)
```

The exponent of two drops from $2r$ in [the full-list bound](all.md) to about $1.872r$. The same improved bound holds for $B(n)$ by charging the outer lift too. This is still exponential. The savings come from using **one cone of nonnegative readings on the unrestricted part of each word**, shared across many ways of choosing which labels are unrestricted.

## 1. Exact table on a block

Write $`g(t)=1-t+\binom t2`$. For subsets $A,W$ of $m$ positions consider $`G_m(A,W)=g(|A\cap W|)`$. This is an auxiliary table of the direct losses. It has a nonnegative factorization of width $`O(7^{m/3})`$.

First let $m=3$, with cyclic indices. Let $`e_S`$ denote the point mass in column $S$. Use the seven nonnegative row functions

```math
 C_* = e_\varnothing+e_{[3]},\qquad
 C_i=e_\varnothing+e_{\{i\}},\qquad D_i=e_{\{i\}}+e_{\{i,i+1\}} .
```

The row for all three is $`C_*`$. For the complement of a singleton $i$ take $`C_i`$. For the complement of $`\{i,i+1\}`$ take $`D_i+C_{i+1}`$. For the empty row take $`C_*+\sum_iD_i`$. This gives exactly one at zero and three hits, zero at one and two hits.

Now write $j$ for the hits in the first triple and $s$ for the hits elsewhere. For all four values of $j$,

```math
        g(j+s)=g(j)g(s)+(1-g(j))\binom s2+\binom j2 s.             \qquad (2)
```

If $`R_m`$ denotes the nonnegative rank, the first term costs at most $`7R_{m-3}`$ by multiplying the respective factors. The second uses at most eight row indicators times $`\binom{m-3}2`$ common-pair indicators. The third uses at most $`3(m-3)`$ products of pair and singleton indicators. Thus $`R_m\le7R_{m-3}+O(m^2)`$, with $`R_i\le2^i`$ for $`0\le i\le2`$. Iteration gives the bound since $`\sum_{j\ge0}(j+1)^2/7^j`$ converges.

Adjoin the constant, the coordinate functions and all pair functions of $W$ to those factor rows. Call the resulting nonnegative functions $`f_b(W)`$. **For any number of hits $q$ already contributed outside these positions**, the remaining row $`g(q+|A\cap W|)`$ lies in their conic hull. For $q=0$ this was just proved. For $`q\ge1`$ use $`g(q+s)=g(q)+(q-1)s+\binom s2`$. This also handles $m=0$.

## 2. Which positions are unrestricted

Use the [cone transfer (1)](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale), including the guards and forced terminal zero. Retain one true strict exposure $w$ for each $`z\in Z`$ and a successful copy and length there. At a contact with a facet the live first digits are binary. Group labels using the first vector $`v_1`$. Write $`M,P_i,D_T,F_T`$ for the mass, incident readings, pair-minus-single forms and mode $01$ forms in [the full-list proof](all.md#1-inputs-and-charging-a-test).

Take $`h=\lceil\log_2 k\rceil`$. The group of a label $i$ is the first $`3\le j\le h`$ with

```math
                  P_i(v_1)\ge (7/8) 2^{-j}M(v_1).
```

Otherwise use a last group. Use [the two boxes for a threshold](cone.md#3-paying-for-the-label-split) and successive binary flags. Hence the classification is forced at **every** contact. At a true exposure $`\widehat w=A_1v_1/q_1`$ differs from $w$ in infinity norm by at most $`1/C`$. Consequently the errors in $`P_i,M`$ are at most $`4/C,12/C`$. As $`16/C\lt2^{-h}/8`$, the true frequency $`p_i`$ of a label in group $j$ is at least $`(3/4)2^{-j}`$ and, if $`j\ge4`$, at most $`2^{1-j}`$. The last group has frequencies at most $`2^{-h}`$.

As before take $`m_j=4\cdot2^j`$. Group three is active, later groups are active for $`N_j\ge8m_j`$ where $`N_j`$ is group size, and the last group is inactive. At **each** prefix require the array $y$ serving as $`z_i`$ in the cone transfer to have nonnegative pair entries. Require $`D_T(y)\ge0`$ for every $`m_j`$-set in an active group. These tests accept $w$ because the mean on such a set is at least three, and the pair expectation is at least the quadratic at that mean. The tests also accept every nonnegative multiple of $w$.

The [deletion argument](all.md#3-removing-large-selections) applies on each such $y$. It suffices to impose mode $01$ signs for each active selection $U$ taking fewer than $`m_j`$ labels from each active group, together with an arbitrary selection of the $m$ inactive labels. Order inactive labels by their original indices and let $`L_t`$ be the label in position $t$.

## 3. Charging the slots

Let $`\alpha=\log_2(7)/3`$. For each active group of size $N$ set $`Z_B=\sum_{a\lt m_j}\binom Na`$ and charge $`\lceil\log_2 Z_B\rceil`$ bits, omitting summands with $a\gt N$. Sum these charges to get $l$. Use separate pieces for the copy, length and the integers $m,l$ satisfying

```math
             l+\alpha m\le 2\alpha r+120\lceil\log_2(2k)\rceil.      \qquad (3)
```

Require the declared counts by the [finite tables and offsets](all.md#5-sharing-the-slots-across-different-group-sizes), counting only active groups in the offsets. There are polynomially many pieces.

To check (3) at a true exposure, write $p(B)$ for the sum of the true frequencies in a group. Group three costs at most $`32\lceil\log_2(k+1)\rceil`$. For a later active group the binomial estimate gives

```math
             8^N Z_B\le 8^{m_j}9^N,\qquad
             Z_B^{16}\le2^{9N},
```

using $`9^{16}\le8\cdot8^{16}`$ and $`8m_j\le N`$. Since $`p(B)\le N/8`$ and $`\alpha\gt7/8`$, the bit charge is at most $`\alpha(N-p(B))+1`$. Each inactive intermediate group has $`p(B)\le 8m_j2^{1-j}=64`$, and the last group has $`p(B)\le1`$. Thus the inactive cost $`\alpha N`$ per such group exceeds $`\alpha(N-p(B))`$ by at most $64$. Sum using $`\sum_B(N-p(B))=2r`$ to get (3).

Charge the conditional dense tests across the **whole** label list using conjunctions as in [the earlier count](all.md#3-removing-large-selections). Group three needs at most $`\binom k{32}`$, and the binomial estimate including size $`m_j\le k/8`$ gives at most $`2^{9k/16}`$ at any other level. This fits the bill since $`27/16\lt2\alpha`$.

## 4. One nonnegative representation per active slot

Use the $`2^l`$ slots of [the full-list proof](all.md#5-sharing-the-slots-across-different-group-sizes) for active choices only. Every admissible $U$ is represented. For each slot and prefix impose, with new weights $`\lambda_b\ge0`$,

```math
   F_{U\cup\{L_t:t\in W\}}(y)=\sum_b\lambda_b f_b(W)
                      \qquad(W\subseteq[m]).                        \qquad (4)
```

For $y=w$, every mask contributes a row from section 1, with $q$ its number of active hits and $A$ its inactive positions. The mixture and its nonnegative scalings therefore admit the weights. Conversely (4) forces all the indicated signs, regardless of the provenance of $y$.

Here is the precise linear cost. Represent membership of $i$ in $U$ by $`u_i`$ and equality $`L_t=i`$ by $`c_{it}`$, using cumulative counts among the inactive labels. The left side of (4) is a quadratic polynomial of the indicators of $W$ with these coefficients

```math
 \begin{aligned}
  &M(y)-\sum_i u_iP_i(y)+\sum_{i\lt j}u_i u_j y_{ij},\\[0pt]
  &-\sum_i c_{it} P_i(y)+\sum_{i\ne j}c_{it}u_j y_{ij}
       &&(t\in[m]),\\[0pt]
  &\sum_{i\ne j} c_{it}c_{jv} y_{ij} &&(t\lt v).
 \end{aligned}
```

Here $`y_{ij}=y_{ji}`$ in the ordered sums. Pay once per slot and prefix for the products of the flags, and for multiplying the resulting flags by bounded nonnegative pair variables as in [the cone transfer](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale). The same finite caps from the chosen exposures suffice. Thus the coefficients cost polynomially many inequalities and are exact at a live contact. All the rows in (4) are then **free equations on the same variables**. One could keep just a basis. There is no inequality per $W$. The nonnegativity charge is $`O(7^{m/3})`$ per slot and prefix.

By (3) the total cost is as in (1). Each chosen exposure supplies valid data at every prefix, including the scaled arrays from the cone transfer. At a touching facet every live prefix has forced bits and every corresponding $y$ has all word signs by (4), deletion and pair nonnegativity. By [the residual sign proof](cone.md#1-a-cone-of-valid-signs-can-be-used-at-every-residual-scale), a first negative integer would contradict proximity to $y$ and $`H_0/C\lt1`$. Termination handles an all-zero sequence. Thus the facet cannot be marked. The convex hull over the pieces still avoids each marked facet, including at extra vertices. Homogenization costs their summed sizes plus one weight inequality each since the projected images lie in $H$. Compactness yields a common dilation by [the facet test](gates.md). This proves (1) and pays all ties and actual deficits by [the support identity](prefixes.md#what-the-lift-retains).

## Comparison and verification

[Sergeev, v1, Theorems 1–2](https://arxiv.org/pdf/2607.27014v1#page=3) gives upper bounds for a partial table specifying disjointness and single hits. See also [the program comparison S2](../../../../../../SECOND-LOOK.md). Here two hits must have value zero and every higher entry has a prescribed value. Even increasing the distance in the union rectangles of Theorem 1 to six leaves a possible overlap. Take rows and columns indexed by four-sets, $`A=\{0,1,2,3\}`$, $`B=\{0,1,2,4\}`$. Extend their union by either of $`\{5,6,7\}`$ or $`\{5,6,8\}`$ to a set $S$. In each case $A$ and $`S\setminus B`$ have distance six. Grouping them with their complements includes the entry $`(A,B)`$ twice, even though $g(3)=1$. This illustrates why the distance condition alone does not justify the exact table. It does not challenge the partial-table bound.

[Exact checks](blocks.py) compare 349,525 entries through nine positions and 43,008 expansions with active and inactive slots in the nine-label family. They also check the overlap and the binomial bound up to size 2,048. [Lean](Blocks.lean) verifies all 64 triple entries, the two loss splittings and the binomial discount from the weighted inequality. The four trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. The table recurrence, full geometry, caps, cost and assembly remain hand arguments. These checks do not implement the supplied comparison graph. I checked the program records and academic graph under arXiv 2607.27014 and its DOI, including references and empty citation results on [the snapshot here](checks.md#related-work). Further editions, independent review and priority are unresolved.

The inactive length can still reach $2r$ and (4) uses a common table even when particular exposures are cheap individually. Exponential cost for that table does not imply a lower bound for all intermediate bodies. The first gap remains a polynomial simultaneous shrink or a lower bound on arbitrary lifts in [the gate criterion](gates.md#1-exact-cost-on-gate-choices).

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/blocks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Blocks.lean")
```
