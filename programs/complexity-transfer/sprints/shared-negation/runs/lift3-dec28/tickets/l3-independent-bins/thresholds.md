# Arbitrary thresholds between OR and AND

**GUARD · reuse · candidate.** The effective budget changes if every candidate is retained and an arbitrary threshold is applied to the two counts. On the same independent laws this gives a sharp interpolation. In particular AND already attains the endpoint scale **with one permitted product per candidate and no individual errors**. This is why the [OR result](leakage.md) specifies the aggregation rule.

Use the [fixed experiment](dimensions.md#fixed-experiment), both full closures, the original lower premises, the equal-length [independent placement](crossings.md#putting-the-two-directions-in-the-reviewed-residual) with fixed-witness controls, and the resources of [the masking experiment](leakage.md#the-price-of-hiding-individual-errors). Use $`h=\Theta_a(P/\ell)`$, $`N\le P^2`$, $`\epsilon=P^{-8}`$ and count $`\eta=\sum_u\nu(A_u-B_u)`$ with multiplicities. For integer $`1\le t\le N`$ set

```math
       A=\left[\sum_u A_u\ge t\right],\qquad
       B=\left[\sum_u B_u\ge t\right]. \qquad (23)
```

Require the actual resulting pair to meet the price bound. Sharing gates or repeating occurrences in the sum is permitted. All occurrences enter the budgets.

## Sharp response

For $`1\le t\le h`$ and $`0\le\lambda\le1`$, allow any list length up to $`P^2`$ and require $`\eta\le\lambda`$. If each candidate veto has at most $s$ minimal zeros on each interior positive grid, the best score of (23), up to constants, is

```math
 \begin{cases}
 t/h^2 & s=1,\\[0pt]
 \min\{1/h,\ t/h^2+\sqrt{t\lambda}/h\} & s=2,\\[0pt]
 1/h & s\ge3.
 \end{cases} \qquad (24)
```

The constructions use at most $`O_a(P^4)`$ positive gates including aggregation. The upper bounds hold at every fixed polynomial degree with the corresponding law, including $`P^8`$. They impose no size or sign restriction on a proposed internal representation beyond compiling it to the stated whole-cube positive pairs. They concern (23), without any claim that every positive pair has a useful decomposition of this type.

In the one-generator case a margin of order $`g/P`$ requires and can use $`t=\Theta_a(gP/\ell^2)`$, for $`1\le g\le\ell`$. In the two-generator case the price can instead be paid in errors. For some constant $`c_a\gt0`$, one needs

```math
            t\ell^2/P + \ell\sqrt{t\lambda}\ \ge c_a g .
```

For example, if $`t=o(P/\ell^{3/2})`$, then attaining the upper midpoint requires $`t\lambda=\Omega_a(1/\ell)`$. At $`t=o(P/\ell)`$, the endpoint requires $`t\lambda=\Omega_a(1)`$. At $`t=O(P/\ell^2)`$ with $`t\lambda=O(1/\ell^2)`$ this mechanism has no unbounded gain. All claims are separately for these representations, on the same law.

## Upper bound from the first and last permitted ranks

Let $K$ be the number of simultaneous final drops with hits, and write their positions in increasing row and decreasing column order as $`(i_p,j_p)`$, $`1\le p\le K`$. At each such point fewer than $t$ candidate vetoes fire. Since at least $t$ acceptances occur, assign the point to one candidate with a hit. In the notation of [the arm calculation](leakage.md#a-geometric-charge-to-earlier-hits), let $F$ count all individual hits away from double drops of their own veto.

With one minimal zero per veto, $`K\le t`$. Indeed, at every position after the first there is at least one candidate veto on at the preceding row and off here. Its permitted product must start at exactly this row. These witnesses are distinct and each vetoes the first position. There are at most $`t-1`$ of them.

With two minimal zeros per veto, for every assigned candidate $u$ let $`l_u,r_u`$ be the first and last **ranks in this list** at which its veto is zero. Among all the assigned candidates there are at most $t$ distinct values of $`l_u`$, since at most $`t-1`$ candidates veto the first point. Likewise there are at most $t$ distinct values of $`r_u`$.

At rank $p$ assigned to $u$, either the generator of smaller row lies below the point, or the generator of smaller column does. In the former case its row is at most $`i_{l_u}`$. Charge the column arm of length at least $`p-l_u`$. In the latter case use the row arm of length at least $`r_u-p`$. As in the OR proof, each candidate-cell pair is charged at most twice. Group ranks by the direction used and the corresponding endpoint rank. There are at most $`2t`$ groups. A group of size $b$ costs at least $`b(b-1)/2`$ in distances, since the distances are distinct nonnegative integers. By Cauchy-Schwarz,

```math
      2F\ge K^2/(4t)-K/2,\qquad
      (\max\{K-2t,0\})^2\le 8tF.
```

Use $`\mathbb E F\le 2h^2(\eta+N\epsilon)`$ and the two-substitution bound on the final pair. This gives

```math
 \Phi\le 2\epsilon+
  \min\left\{\frac1h,\ \frac{2t}{h^2}
        +\frac4h\sqrt{t(\eta+N\epsilon)}\right\}. \qquad (25)
```

For $`s=1`$ replace the minimum by $`t/h^2`$. For larger $s$ the general estimate $`K\le h`$ always applies. The error terms are negligible uniformly in the stated ranges.

## Circuits attaining the bounds

**One permitted product.** Use $t$ singleton pairs from [the two separate scores](pooling.md#constructions-and-the-third-minimal-cell), with unmasked overflows, targeting the cells $`i+j=t+1`$. Each veto permits one quadrant and fires at every other target. Each pair is individually sound on all negatives. With (23) at $`N=t`$, all upper bits are one at each target and exactly one veto is off. There are no final negative hits since a hit of any common threshold implies an individual hit. At $`t=h`$ this is the claimed AND construction.

**Three permitted products.** Use the bank at (14) for the whole central diagonal, producing its clean OR. Add $`t-1`$ copies of the constant pair $`A_u=B_u=1`$ to realize the same result at threshold $t$.

**Two permitted products.** Suppose now that $`b=\lfloor\min(h/t,h\sqrt{\lambda/t})\rfloor\ge2`$. Otherwise the one-product example suffices within a constant. Set $`k_0=tb`$. Split the $`k_0`$ targets on $`i+j=k_0+1`$ into $t$ consecutive segments of $b$ rows. Use the [joint diagonal test](crossings.md#diagonal-escape-on-exactly-these-laws) $`A_*,B_*`$ for this diagonal, using the two partial scores $`W_1,W_2`$ and $`B_*=[W_1+W_2\ge c+w]`$, where $c$ is the exact target score. Increase the common step $`D_*`$ by marker repetition so it is at least $w$ plus the largest number of variable ports in one logarithmic system. It is still $`O_a(\ell)`$. A failure substitution can reduce a positive step score by at most that many variable ports since its marker was already zero. Its increase is bounded by one full step.

For each segment starting at row $x$ let $`y=k_0+1-(x+b-1)`$ be its least column. Use one base candidate

```math
 \begin{aligned}
   B_u &= [W_1\ge W_1(x)+w]\lor [W_2\ge W_2(y)+w],\\[0pt]
   A_u &= B_u\lor A_* .
 \end{aligned}
```

Here $`W_1(x),W_2(y)`$ are the deterministic positive step values. Its permitted grid region is the quadrant $`i\ge x,j\ge y`$. Each target has exactly one silent base veto, and all base upper tests accept it. Add $t$ copies of each threshold-split veto of $`B_*`$ from [the OR construction](leakage.md#achieving-the-square-root-with-genuine-masking), with equal acceptance and veto bits. Each of these has at most two minimal zeros. Whenever $`B_*=1`$, the added terms alone ensure $`B=1`$. Otherwise all added terms are zero. Thus a final hit requires a hit of the sound joint test. All targets hit, giving $`k_0/h^2`$ with no negative hits anywhere.

A base error on a negative substitution requires $`A_*=1`$, hence $`B_*=1`$. It follows that $`i+j\le k_0+1`$ by the one-step increase bound. Moreover $`i\ge x`$ and $`j\ge y`$, because a decrease in the changed score cannot undo an entire extra step less the overflow width. Thus that candidate can err at at most $`b(b+1)/2`$ index pairs for either negative direction. The total error sum obeys

```math
             \eta\le t b(b+1)/(2h^2)\le t b^2/h^2\le\lambda .
```

The achieved score is of the claimed order. There are $`O_a(Pt)`$ terms, eventually at most $`P^2`$ since $`t\le h`$. Shared unary tables and the joint test cost $`O_a(P^3)`$. Even quadratic threshold tables for both lists use at most $`O_a(P^4)`$ gates.

## A general sufficient condition and its limit

On **arbitrary** residual laws let a bank have joint positive price $`O(P^5)`$ and at most $`P^2`$ candidates. Suppose a positive event of mass $\alpha$ has an individual hit and the count of fired vetoes lies in some set of $b$ integers. The set can be anywhere, with gaps. If $`\eta=\sum_u\nu D_u`$, then a single threshold selected after both laws gives

```math
                       \Phi\ge(\alpha-2\eta)/b.
```

Indeed, try one plus each of those counts. Each such positive is captured at least once. Each negative contributes to at most as many tried thresholds as its number of individual hits. Sum and average. All count gates fit below $`P^6`$. The aligned levels in the AND example are at the **top** of the list. A uniformly bounded number of *different* relevant counts can be useful even with many vetoes firing. There is no uniform argument that supplies the event and controls $\eta$ on arbitrary laws.

Conversely, for $`2^k`$ exact word comparisons implemented by (23) with at most two minimal zeros per candidate, average (25) over the representations. Denote the respective means by $`\overline t`$ and $`\overline{t\eta}`$. With $`1\le t\le h`$, concavity gives

```math
     2^{-k}\le 2\epsilon + \frac{2\overline t}{h^2}
             +\frac4h\sqrt{\overline{t\eta}+hP^2\epsilon}.
```

Thus $`\overline t=O(P/\ell^{3/2})`$ with $`\overline{t\eta}=O(1/\ell)`$ implies $`k\ge\ell-L/2-O_a(1)`$. The bounds $`O(P/\ell^2)`$ and $`O(1/\ell^2)`$ respectively imply $`k\ge\ell-O_a(1)`$. The condition is on the actual representations and price, with no consequence asserted for every $`P^8`$ pair.

[Leakage.lean](Leakage.lean) checks the group-size inequality in addition to the OR lemmas. [leakage.py](leakage.py) adds 69,904 group-size checks and 357,904 grid trials with score changes at either fresh position. The construction, probability laws and scaling are hand deductions.
