# Exact adjustment with all preceding ranks retained

Here is the tree lemma used for the crossing construction. Let $`U,H,B_h^*`$ and the initial ordered table be as in [the support construction](supports.md) and [the tie lists](ties.md). We may also OR the table with a fixed increasing tree event $D$ all of whose words contain an entire spare block of zeros. Use only the lists whose chosen supports omit the spare block. At their safe free sets $D$ is impossible.

**Lemma.** Prescribe an integer count $`a_h`$ and integer incidence vector $`y_h\in\mathbb Z^r`$ with $`\sum_i y_{h,i}=ha_h`$ at each tree weight through $H$. Suppose their differences from the counts and incidences of $U$ and the counts of $D$ are all at most $`w^{-\omega(1)} B_h^*`$ in absolute value. There is one increasing Boolean tree rule with those data throughout the range. It includes $D$ and otherwise only uses the original witness union with the changes described in (4) and in the tie lists. In particular, to fire outside $D$ it still needs all the seed failures of some original support, allowing at most one bit of one seed to be supplied for free.

The difference hypothesis means separately that the target is close to $U$ and that $D$ is small. When the scale vanishes both comparisons are exact. We give a proof because a count of available switches on each isolated rank would not guarantee their simultaneous use.

## 1. Cost of one list on higher ranks

For signed changes of count $a$ and incidences $y$ at weight $h$ use
```math
E_h(a,y)=|a|+\left\|y-\frac hr a\mathbf1\right\|_1 .
```
This is subadditive. It matters that the average incidence has been subtracted. Bounding a change per incidence separately and summing could charge order $h$ per word each time the error advances.

Use a prefix of $v$ units of a list at $h$. At weight $`h+l\le H`$ for $`l\ge1`$ its effect on this error is at most
```math
C(p+1)\binom pl\left(v+\epsilon_w B_h^*\right),\qquad
\epsilon_w=w^{-\omega(1)}. \qquad (9)
```
Here the bound is simultaneous over all prefixes and $`p=Km-1`$ is the internal length. Pure deletions have zero later effect. An addition can force only internal supersets with the **same** free set. Every strictly larger free set already uses $`G_1`$. These changes lie on safe sets so neither another term nor $D$ affects them.

For each complete free set in the adding list we include the same $`\mathcal C_s`$ of internal minimum words. Thus the same number $`z_l\le m_s\binom pl`$ of later internal words is added at each. We may count this number exactly as the union of their internal extensions still outside $`G_0`$, so overlapping extensions cause no multiplicity. Projecting onto free bits, the incidence vector is $`z_l`$ times that of the complete free sets. Their prefix distribution from [section 4](ties.md#4-size-and-distribution-of-the-lists) differs in summed absolute error from the prescribed uniform mean times their number by at most $`w^{-\omega(1)}\binom Nk`$.

The unconditioned free-set mean has value $`k/N`$ on free coordinates. Prescribing the two exchanged entries changes this vector in summed absolute deviation by at most four. The distance on the $N$ free entries from $`k/N`$ to $`(h+l)/r`$ sums to at most $`2p`$ because $`h+l=k+s+l`$ and $`s+l\le p`$ for a nonzero contribution. The internal entries cost at most $p$ per word. This proves (9) for the complete sets since $`B_h^*=m_s\binom Nk`$. A partial last set adds at most $`m_s\binom pl`$ words. Even charging $`2r+1`$ per word fits the small term since $`\binom Nk`$ grows faster than any polynomial. This proves (9) including for paired exchanges.

## 2. Paying for a count and its individual labels

Process increasing $h$. Let $`(a,y)`$ be the target minus the current data and $`e_h=E_h(a,y)`$. The identity $`\sum y_i=ha`$ holds. Use $`|a|`$ units of one count list with the right sign. At the current weight their incidence vector differs from $`(h/r)a\mathbf1`$ in summed absolute value by at most
```math
C(p+1)|a|+\epsilon_w B_h^*.
```
This is the same distribution argument with the complete internal family of size $`m_s`$ and no higher extensions. For a count deletion use the deleting side.

The residual incidence sum is zero. For each position other than the hub route the required integer difference directly to or from the hub on the corresponding exchange list, giving the correct hub value by subtraction. The total units required, including the count, are at most
```math
C'(p+1)e_h+\epsilon_w B_h^* .\qquad (10)
```
All lists at this rank were reserved on different terms. Formula (10) suffices if its right side is below the capacity $`B_h^*/(16N)`$. There is no divisibility condition beyond the incidence sum. Each unit is a single labeled change or a pair of them.

## 3. Closing the induction

Before any repair the error is a small fraction of $`B_h^*`$ at each rank by [the tie construction](ties.md#2-opening-ties), the target hypotheses and the polynomial cost of summing the coordinates. Using (9)–(10), with uniform small fractions enlarged by polynomial factors if needed, gives
```math
e_h\le \epsilon_w B_h^*+
 C''(p+1)^2\sum_{l=1}^h\binom pl(e_{h-l}+\epsilon_w B_{h-l}^*) .\qquad (11)
```
Terms with $`l\gt p`$ vanish. The sum of the relative multipliers is bounded by
```math
C''(p+1)^2\big((1+1/(cw))^p-1\big)=o(1)
```
using (7). Thus $`e_h\le 2\epsilon_w B_h^*`$ by induction for sufficiently large lengths, including the initial zero scales. This validates the capacity assumption at every use of (10). No operation at a later weight alters earlier data. The tie changes are specified on the full internal cube, so the resulting rule is ordered even above $H$. Its data above $H$ are unconstrained by the lemma.
