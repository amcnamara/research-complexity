# (ii) One table on all listed changes

**Confirmed** with the stated $`O(D)`$ additive costs. I give a different common addition first. It has a single optimizer at every tested anchor. I then check [the interval construction in repair, §4](../changing-splits/repair.md#4-a-matching-repair-with-one-addition-for-every-anchor) at `08de8e0e83ea4a07980b7536e2396b2e87ec15d0`, including the cost of keeping the interval endpoints ordered.

## The independent construction

Keep the original identity $`C_n+Q_0=R_0`$, the specified $H$, $M$ and all-ones display $p$. Put $`\ell=\lfloor\log_2 n\rfloor`$ and partition the $n$ labels once into $`q=\lceil n/\ell\rceil`$ blocks of size at most $`\ell`$. This partition is independent of all the tested choices.

Define a polytope $T$ of displays $`(r,d)`$ in normalized units. Each single satisfies $`0\le r_i\le1`$. Write the pairs as an antisymmetric array $`d_{ij}=-d_{ji}`$ with zero diagonal, storing only the upper triangle. Introduce a symmetric capacity array $C$. For every block $E$, take nonnegative masses $`\mu_{E,U}`$ on its subsets summing to one. Impose

```math
 \begin{aligned}
 C_{ij}&=\sum_{U\subseteq E}\mu_{E,U}[i\in U][j\in U]
                          &&(i,j\in E,\ \text{including } i=j),\\[0pt]
 C_{ij}&\ge0,\qquad -C_{ij}\le d_{ij}\le C_{ij}
                          &&(i\lt j),\\[0pt]
 \sum_j C_{ij}&\le n r_i+2 C_{ii} &&(1\le i\le n).
 \end{aligned}                                                    \qquad (1)
```

The diagonal is the first moment of the corresponding bit. Between blocks only the displayed bounds and symmetry are used. All variables are bounded by (1) and the single and mass bounds. The empty subsets and zero entries are feasible.

Take $`A=\mathrm{conv}(\{0\}\cup(p+MT))`$. Implement the convex hull with a weight $`0\le\theta\le1`$. Replace each block's mass total and the single upper bounds by $`\theta`$, keep the homogeneous inequalities, and output $`\theta p+M(r,d)`$. At weight zero the single and mass variables vanish, then the diagonal, all capacities and all pairs vanish. Positive weights reduce to (1) by division. A valid cost bound is

```math
 2+3n+3\binom n2+\sum_E2^{|E|}
 \le 2+3n+3\binom n2+q2^\ell=O(D).
```

Every positive weight gives strictly positive singles. Thus $`F_A(-e_h)=\{0\}`$ for **every** anchor. No price-dependent choice of $z$ is necessary.

## Support at the tested rows

Use $`w_Y\cdot(r,d)=\sum_{i\in Y}(\sum_j d_{ij}-n r_i)`$. The internal directed terms cancel. Bound the external terms by their capacities and apply the last inequality in (1). Discarding only nonnegative capacities between blocks gives

```math
 \begin{aligned}
 w_Y\cdot(r,d)
   &\le \sum_{i\in Y}\left(2C_{ii}-\sum_{j\in Y}C_{ij}\right)\\[0pt]
   &\le \sum_E\sum_{U\subseteq E}\mu_{E,U}
                       \left(2|U\cap Y|-|U\cap Y|^2\right)\le q .
 \end{aligned}                                                    \qquad (2)
```

This is a bound for every feasible choice, even if the local moments do not extend to one global law. Since $`a_i(p)=1-2i`$, $`w_Y\cdot p\le0`$. Thus $`h_A(w_Y)\le qM`$. Also $`p+v\in R_0`$ and $`\lVert w_Y\rVert_\infty\le n`$. The scale hypothesis gives

```math
 0\le\lambda_y\le q+\frac{n\,\mathrm{diam}_1 R_0}{M}
 \le q+2^{-10n}=O(n/\log n).
```

## One representative of each sum

The zero binary display puts $`Q_0`$ inside $`R_0`$. A listed sum, now $`p+v+u_X^i`$, has a second presentation in $`R_0+H+A`$. Use $v$ in $`R_0`$, zero in $H$ and $`p+u_X^i`$ in $A$. For the last term set $`\theta=1`$ and take

```math
 r_j=\frac{k-2}{n}[j\in X],\qquad
 C_{jl}=[j\in X][l\in X],\qquad
 d_{jl}=(u_X^i)_{jl}/M\quad(j\lt l).
```

In each block put all mass on $`X\cap E`$. The row sum in (1) is $k$ on $X$ and zero elsewhere, exactly the allowed budget. Each pair fits its capacity. Only the pair entries $d$ change between the center and any mark.

Two different vectors $`u_X^i`$ are separated in some coordinate by at least $`M/n`$. Different sets differ on a single by at least that much because $`k\ge3`$. For the same set the size is fixed, and a changed mark differs by at least $M$ on an incident pair. This separation exceeds the diameter of $`Q_0`$. Hence the displayed sum determines $`X,i,v`$ even across pools and sizes. It need not determine the anchor, which does not enter this assignment. Fix one old preimage per $v$. Give listed points this assignment even if they have other presentations, and choose one preimage at every remaining sum. This rule never asks for the presenting decomposition at evaluation time.

## One set of row multipliers

Adjoin the ordinary lift of $H$ using $`g_i\ge0`$, $`g_i\ge a_i(u)`$, $`\sum_i g_i\le M`$ and the coordinate bounds. It costs $`2D+2n+1`$. Together with the supplied lift and the displayed lift of $A$, this is a lift of $R$ with $`b+O(D)`$ inequalities. The common additions preserve $`C_n+Q=R`$.

For an arbitrary real price $w$, eliminate $d$ from the optimization over $A$ first. The explicit inequalities $`C_{ij}\ge0`$ ensure a nonempty interval for each pair at every remaining feasible point. Maximizing in $d$ contributes $`M\sum_{i\lt j}|w_{ij}| C_{ij}`$. The gap to this value at a chosen preimage is the sum of

```math
 M[w_{ij}]_+(C_{ij}-d_{ij})+M[-w_{ij}]_+(C_{ij}+d_{ij}) .          \qquad (3)
```

Use these row coefficients on the two pair inequalities. For the remaining objective and for the $`R_0,H`$ parts use optimal LP multipliers on their own inequalities. Indeed a finite feasible LP with finite maximum has an optimal dual. Subtract the objective at any feasible point from the dual value to express that gap as the nonnegative multipliers times inequality slacks. Equality terms cancel, as do affine constants. Unbounded fibers cause no difficulty since the output is bounded. Pick one dual solution for each price, including ties. This yields the required exact table with the fixed preimages above.

At any listed change the only varying slacks are those in (3). For any finite signed combination, the two payment differences on a pair are therefore

```math
 -[w_{ij}]_+\delta_{ij},\qquad [-w_{ij}]_+\delta_{ij}.
```

The scale $M$ is already in the actual display difference. Sum the absolute values **after** mixing. All single differences vanish, giving exactly $`\sum_c |w_c||\delta_c|`$. In particular zero total display change forces zero total payment change even for different old preimages across the mixture. The argument covers the full requested list and imposes no rule on unlisted changes.

## Audit of the pinned interval proof

The construction in [repair (5)–(6)](../changing-splits/repair.md#4-a-matching-repair-with-one-addition-for-every-anchor) uses the enlarged balance capacity $`qM`$, a correction box with zero singles and pair entries in $`[0,1]`$, and the separate apices $`-e_j`$. At $`-e_h`$ the unique optimizer is $`-e_h`$ itself. The tested $Y$ excludes $h$, so this apex has score zero. A general apex scores at most $n$, the correction contributes at most $`\binom n2`$, and the balance part contributes at most $`qM`$. With $`M\ge n^2`$ this gives the stated order including the old slack.

The per-block inequalities of (6) use every subset of that block. At any point in the intervals choose the subset of positive balances in each block. Their sum is at most $`qM`$. Conversely degenerate intervals realize every point of the enlarged body. For the full box of a listed $X$, with fixed singles and independent pair entries in $`[-M,M]`$ on $X$, the maximum subset score for subset $J$ is

```math
 M\big(-(k-2)t+t(k-t)\big)=M(2t-t^2)\le M,\qquad t=|J\cap X|.
```

This verifies [neutral (3)](../changing-splits/neutral.md#2-the-same-base-point-tested-against-many-splits) and permits every block bound to be set to $M$ throughout that box.

For a listed sum use the binary display with just bit $h$ cleared, plus the old $v$, in $`R_0`$. Use zero in the original $H$. In the new addition take full base weight, set precisely the correction pairs incident to $h$ to one, and use the displayed box. This gives $`p+v-e_h+u_X^i`$. Exactly one single of that sum equals the minimum of its coordinate on $`Q_0`$, namely $h$. All others exceed their respective minima by at least one. This identifies the anchor. The separation argument above then identifies the remaining data.

**Eliminating the interval point.** Write the bounds as $`L\le u\le V`$. The reduced LP must retain $`L\le V`$. To obtain the claimed moving slots, store $`V-L`$ separately as a slack in every coordinate. This adds at most $D$ to the parent's formulation count and stays within the asked bound. Price the two moving slacks by the positive and negative price parts. A multiplier on the reduced order condition is paid on the fixed slack. Assigning it to both moving slacks instead could increase their absolute payment differences. The order constraints also homogenize with the bounds in the convex hull, and the zero base weight forces all base variables to zero. This makes the optimal-multiplier step valid without a premise about which reduced multipliers vanish.

For a check on dropping that condition, use $`n=25`$ and blocks of four consecutive labels, with a final singleton. In units of $M$, use zero singles and $`Y=\{1,25\}`$. Set all intervals except the pair $`(1,25)`$ to points at the corresponding coefficients of $`w_Y`$. Give that last pair the reversed bounds $`L=25`$, $`V=-25`$. They satisfy the separate lower bound on $L$ and upper bound on $V$. No block contains both special labels. The linear subset expressions in (6) are all nonpositive, since including one special label incurs $`-25`$ against at most $23$ positive units, and all other labels have nonpositive balances. Yet the reduced objective at $`w_Y`$ is $46$ against an actual bound of $7$ for the enlarged balance body. This refutes the relaxation that forgets order. It leaves the asserted $`b+O(D)`$ width intact.
