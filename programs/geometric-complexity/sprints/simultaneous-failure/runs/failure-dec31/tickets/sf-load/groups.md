# What must cancel between groups of actual payments

**SHARE · [Slack](../../../../../../OBLIGATIONS.md) · structural lower bound.** Take any partition of the two whole physical lists into groups of at most $d$ positions. Give full credit for all cancellations *inside* each group, using the actual numerical payments. On a hypothetical subcubic sequence with fixed $d$, at almost every calibrated price there is still a constant amount of cancellation **between** groups on target zeros. The same conclusion holds for arbitrary signed readings of each group that add to the true loss. Large raw support gaps alone give no such conclusion about the surviving amounts.

The estimates below extend [the clipped budget](boundary.md) at `1552015e1255257964382ed334058d3121de0278`. That note defines the bodies, root face, full histories and costs. The [prefix argument](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` allows arbitrary replacements. The [boundary test](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63` changes the optimizer. Here all readings act on the whole root. No assumption extends a choice of local multipliers beyond its actual range.

## 1. Resource and assertion

Use the one-selector root of the two lifts of $Q$ and $`R=C_n+Q`$. Fix a translation and lifted columns on both sides for **each** full history $`c=(j,X,Y)`$, as in [Section 1](boundary.md#1-statement-and-quantifiers). They can depend arbitrarily on all the bits. Draw a uniform label and independent fair bits to take averages. At position $`e=(h,k)`$ and mask $s$ let

```math
        G_r(c)=[X_{jh}=Y_{jk}\ne s_j],\qquad r=(h,k,s).
```

These are exactly the target losses of the calibrated linear prices. Nonnegative support multipliers on the two lifts yield $`G_r`$ by subtracting the negative payment from the positive. This is true at every column, whether or not the translation optimizes this price. A physical position provides one fixed scalar function on all columns, its actual slack.

More generally fix a menu of $N$ real spaces of functions of the columns, each of dimension at most $`d\ge1`$. At each price, take one signed reading $`z_{ri}`$ from each space $i$ with

```math
                \sum_i z_{ri}(c)=G_r(c)\qquad\text{for every }c.       \qquad (6)
```

Unused readings may be zero. Define the clipped amount at target zeros and the mass transferred there by

```math
 \begin{aligned}
 C_r&=\mathbb E_c(1-G_r)\sum_i\min(1,|z_{ri}|),\\[0pt]
 J_r&=\mathbb E_c(1-G_r)\sum_i\max(z_{ri},0).
 \end{aligned}
```

On a target zero the sum in (6) vanishes, so the total positive and total negative magnitudes there agree. Hence $`C_r\le2J_r`$. In a physical partition $`J_r`$ counts only the transfer that remains between groups. For example, a common summand carried in two copies with identical slack payments, one on each side, contributes exactly zero when each such pair is grouped together. Affine readings are also allowed by adjoining the constant function to the relevant spaces and counting the dimension.

For $`u\ge0`$ allow price weights $`0\le w_r\le e^u`$ satisfying $`\mathbb E_s w_r\le1`$ at every position. All averages over $s$ are uniform before weighting. Put

```math
 W=\sum_{h,k}\mathbb E_s w_r,\qquad
 A_1=1,\qquad A_d=(4096d^2)^{2d}\quad(d\ge2).
```

Then, for all these choices,

```math
 \boxed{\displaystyle
 \frac{pW}{4}\le 2^{24}(1+u)A_d N+
           128p\sum_{h,k}\mathbb E_s w_r C_r.}                       \qquad (7)
```

A partition uses $`N\le a+b`$. Even the partition may depend on the complete lifts and column choices. Different groups at different prices are allowed if the single menu includes their spaces. Counting just the number of groups on one selected path would not justify (7).

Apply (7) with the indicator of $`C_r\le1/1024`$ and $`u=0`$. At $`p=t=m=\lfloor n/3\rfloor`$, the exceptional fraction is at most $`2^{27}A_d N/(ptm)`$. It tends to zero on every sequence with $`A_d N=o(ptm)`$, in particular for arbitrary partitions into bounded groups at subcubic cost. Outside that fraction $`J_r\gt1/2048`$. The exceptional set can depend on the choices. This is a lower bound on an average of individually clipped amounts. It does not require that a fixed fraction of columns carry the transfer.

## 2. One scale in a signed space

For one of the spaces write $`F_r=\min(1,|z_{ri}|)`$, $`M_r=p\mathbb E_c F_r`$. Keep the prices with positive $`M_r`$ satisfying

```math
              128p\,\mathbb E_c(1-G_r)F_r\le M_r.                     \qquad (8)
```

Fix a nonempty class with $`L=2^l\le M_r\lt2L`$ for an integer $l$. I claim that at most $`A_d`$ functions $F$ from this class suffice so that for every price in it some such $F$ has

```math
 p\,\mathbb E_c(1-G_r)F\le (p\,\mathbb E_c F)/32 .                    \qquad (9)
```

For dimension one all absolute readings are multiples of one fixed function before clipping. Choose the smallest multiplier in the class as in [Section 2](boundary.md#2-a-numerical-budget-for-one-physical-row).

In higher dimension choose a basis among the *unclipped signed* readings in this class for their span, with largest absolute determinant in any fixed coordinates there. Replacing one basis vector shows that every expansion coefficient has magnitude at most one. The sum $H$ of the corresponding clipped absolute basis functions therefore satisfies

```math
       F_r\le H,\qquad p\,\mathbb E_c H\le 2d L .                      \qquad (10)
```

The first inequality follows by the triangle inequality if every basis magnitude is at most one at the column. Otherwise $`H\ge1`$. This argument places no restriction on the condition number of the basis.

Take a maximal subfamily of size $P$ at pairwise distances greater than $`L/128`$ in the distance $`p\,\mathbb E_c|F-F'|`$. This family is finite since the prices are finite. By maximality, each price has a representative at distance at most $`L/128`$. By (8) the left side of (9) is then at most $`2L/128+L/128\le L/32`$.

Here is the size estimate. Suppose $`P\ge2`$. Draw a column with density $`H/\mathbb E_c H`$, then an independent uniform threshold on the interval from zero to $`H(c)`$ conditional on that column. By (10) two separated functions disagree in their strict comparison to this threshold with probability at least $`1/(256d)`$. Thus with $`q=\lceil1024d\ln P\rceil`$ independent draws, the probability of some undiscriminated pair is at most $`P^2 e^{-q/(256d)}\lt1`$. Thresholds equal to one or a measured value can be excluded with probability one.

A threshold above one gives a constant result. For a smaller threshold $v$ the comparison at $c$ is $`|z(c)|\gt v`$, decided by the sides of two affine hyperplanes in the space of readings. Constant comparisons may be omitted. The number of distinct patterns attained away from the hyperplanes is at most $`\sum_{j=0}^d\binom{2q}{j}`$. Indeed each successive hyperplane splits at most the previous number of regions on that hyperplane. Induction on dimension and number, starting with one, gives this sum. Encoding each subset by its ordered elements padded with zeros bounds the sum by $`(2q+1)^d`$. Therefore

```math
 P\le(2q+1)^d\le (4096d\ln P)^d .
```

Writing $`x=(\ln P)/d`$ gives $`x\le\ln(4096d^2)+\ln x`$. Use $`\ln x\le x/2`$ for $`x\gt0`$ to get $`P\le A_d`$. This proves (9) with the stated cardinality bound.

## 3. A price distribution with nonuniform masks

Assign each eligible price in this class to one representative satisfying (9). For a representative write $`T=p\,\mathbb E_c F`$ and let $K$ be the least number of its largest label masses accounting for half the total. For its assigned prices we have $`M_r\lt2T`$. For each index pair the fraction of assigned masks is at most $`e^{-K/16}`$ by the fresh mask estimate in [Section 2](boundary.md#2-a-numerical-budget-for-one-physical-row). If there are $P'$ such pairs then $`TP'\le1024\sqrt{KT}`$ by (5) there. Both arguments use only (9). Consequently the total $`w_r M_r`$ summed with uniform mask weight over these prices is at most

```math
                 2048\sqrt{KT}\min(1,e^{u-K/16}).                     \qquad (11)
```

To sum over classes, number their representatives in any order and sum at each fixed index first. There is at most one representative per class at that index. Put $`U=1+u`$. When $`K\le32U`$, one has $`T\le2K\le64U`$ and the sum of $`\sqrt T`$ over these classes is at most $`40\sqrt U`$ by the geometric series. For $`K\gt32U`$ the minimum in (11) is at most $`e^{-K/32}`$. Use $`\sqrt K e^{-K/64}\le6`$ and $`e^{-K/64}\le e^{-T/128}`$. The sum of $`\sqrt T e^{-T/128}`$ is at most $326$ by the same split at $`l=0`$ as in the clipped budget, using $`128/\sqrt T`$ in the upper tail. Combined, (11) sums to at most $`2^{24}U`$ per representative index. This bounds the eligible contribution by $`2^{24}UA_d`$ per space.

Finally on the unit entries of (6) the absolute values clipped individually sum to at least one. Each reading missing (8) is paid by its own clipped amount on the target zeros times $128$, and a zero reading requires no charge. Sum over the fixed spaces to obtain (7). The argument also gives the following nonnegative version, even when (6) is replaced by a nonnegative sum equal to $`G_r+d_r(q_c)`$ as in [Section 3](boundary.md#3-charging-all-actual-inequalities-together).

```math
 \frac{pW}{4}\le 2^{24}(1+u)b+
    128p\sum_{h,k}\mathbb E_s w_r\,\mathbb E_c(1-G_r)d_r(q_c).        \qquad (12)
```

For (12) use one space per positive coordinate and bound the total of the clipped terms on the target zeros by the negative loss.

## 4. What this test would need

A bound $`\sum_{h,k}\mathbb E_s C_r\le tm/1024`$ for one choice of columns and readings, at bounded $d$ and $`N\le C(a+b)`$, would imply $`a+b\ge ptm/(2^{27}A_d C)`$ by (7). On [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` the estimate on the original budget loses at most a further factor two. All chosen coordinates of any replacement must be paid. Equation (7) proves the opposite necessary behavior on a hypothetical cheap sequence. It supplies no upper bound on that transfer for a general pair.

[Clipping.lean](Clipping.lean) checks the clipped demand, envelope given the coefficient bound, transfer on zeros, movement to a representative, large-label mass and aggregation, plus one complementary-price implication. The maximal determinant argument, sign estimates, counting, geometric application and summation are hand proofs. Priority and independent review are open.
