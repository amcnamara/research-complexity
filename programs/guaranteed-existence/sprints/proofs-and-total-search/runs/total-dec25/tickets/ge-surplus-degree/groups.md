# Integer identities from groups of holes

[Degree lower bound](width.md) · [Exhaustive checks](groups.py)

Use the same board and charges as in (1). Write $`T_D^{\mathbb Z}`$ for the integer minimum. Use only the first $`n+1`$ rows of any $`m\gt n`$, including $`m=2n`$. For an integer $`D\ge 2n`$ let

```math
b=\min(n,\lfloor D/n\rfloor-1),\qquad
g=\lceil n/b\rceil,\qquad
M=\frac{n!}{\prod_{a=1}^g b_a!}.
```

Here the holes are partitioned into $g$ groups of sizes $`b_a`$, each of size $b$ except possibly the last.

**Claim.** There is a list with unit integer signs, degree at most $`n(b+1)\le D`$ and length at most $`M\,2^{O(n)}`$. The construction gives

```math
n!\left(\frac{n}{D-n}\right)^n\le T_D(m,n)\le T_D^{\mathbb Z}(m,n)
 \le M\,2^{O(n)}\le g^n 2^{O(n)}. \qquad (7)
```

At degree $`2n`$ the upper bound improves to $`O(n^2 n!)`$. This also proves that the minimum feasible degree is exactly $`2n`$. Uniformly for $`2n\le D\le n^2`$ it follows that

```math
\begin{aligned}
\log T_D(m,n)&= n\log(n^2/D)+O(n),\\[0pt]
\log T_D^{\mathbb Z}(m,n)&= n\log(n^2/D)+O(n).
\end{aligned} \qquad (8)
```

Indeed $`b\ge D/(3n)`$ in this range, so $`g\le 6n^2/D`$, and (2) gives the other side. Both leading terms are asymptotic equivalents of the logs for $`D=o(n^2)`$. The additive errors permit exponentially different prices at quadratic degree.

## One row at a time

A hit $`H_{ia}`$ means that row $i$ contains a mark in group $a$. Expand it as one minus the conjunction of all negatives there, or just the mark itself for a singleton group. On every board

```math
1=E_i+\sum_{a=1}^g H_{ia}-R_i,\qquad
R_i=\sum_{a\lt h}
\mathbf1_{\text{first hit group in row }i\text{ is }a}\,H_{ih}.
\qquad (9)
```

This subtracts one for each active group after the first. The last sum is a list of at most $`\binom n2`$ within-row terms. Specify the first marked positions in $a$ and $h$, exclude earlier positions in both groups and exclude every group before $a$. This fixes at most $n$ cells and counts the required event once, even when either group has several marks. Functionality sources pay for this correction. No assumption on the input row was used.

Start with one. A continuing word of length $`\ell`$ denotes the product of one prescribed group hit on each of the first $`\ell`$ rows, with no group occurring more than its capacity $`b_a`$. Apply (9) to the next row. Output the empty and negative correction terms multiplied by the prefix. For each new hit either continue or, if it gives a group $`b_a+1`$ rows, output the collision expansion below for those hits multiplied by all other hits. Each step is an identity of board functions. After $`n+1`$ rows no continuation is possible.

## A local collision expansion

We use the split from [Potechin and Zhang, Appendix B, Theorem 29](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=17), also recorded in [the cover comparison](../ge-surplus-cover/cover.md) at `721c67d1d58d6af9bd7fed81f442adecbc923709`. With $r$ holes and $`r+1`$ rows, the product of their hits is a sum of $`2^{O(r)}`$ signed collision terms using just this rectangle. For $`r=1`$ use the collision itself. Otherwise split the holes into two nearly equal sides. Each hit is a hit on the first side plus a miss there times a hit on the second side. In each of at most $`2^{r+1}`$ products a side has more hits than its size. Select one more such row than that size and recurse on those side hits. Expand every other hit at cost at most two. Retain all miss factors, including those on selected rows. This costs a factor at most $`2^{2(r+1)}`$ times the largest child price. The child size in holes is at most $`\lceil r/2\rceil`$, giving a sum of sizes $`O(r)`$ on every branch. The signs remain integral units.

A prefix times a row correction or empty row has degree at most $`nb+n`$. Every term in an overflow has at most $b$ cells in each of at most $`n+1`$ rows. Thus even the local collision expansion has degree at most $`(n+1)b\le n(b+1)`$. These bounds pay for the source as well.

## Cost and matching check

Each continuing word extends to a full word with exactly $`b_a`$ copies of each group. At any length there are at most $M$ choices since different prefixes have disjoint extensions. Each contributes at most a polynomial in $n$ times $`2^n 2^{O(b)}`$ terms, including all outgoing overflow choices. This proves (7) by summing over lengths. At $`b=1`$ there are no expensive hit expansions or recursive splits. Each prefix of length $`\ell`$ contributes $`1+\binom n2+\ell`$ terminal terms, and the total number of continuing prefixes is $`\sum_{\ell=0}^n n!/(n-\ell)!\le e n!`$.

The exact functional (5) checks the construction. Only empty terms can contribute. To cover all holes by a matching one needs all $n$ earlier rows, each with a nonconstant hit summand. There are $M$ such terms before merging. For each, the choices in its groups give exactly $`\prod_a b_a!`$ injections. The negative-literal sign in (5) cancels the expansion sign, even for a mix of singleton and larger groups. Their contributions thus sum to $`n!`$ with no cancellation. This attains equality in the absolute-value step using (5), before the relaxation (6).

The unmerged length bounds support, merged absolute mass and peak coefficient separately from above. Coefficients after merging have $`O(n\log(n+1))`$ bits, with denominator one. For $`m=2n`$ each mask takes $`O(n^2)`$ bits. Enumerating and sorting these signed lists uses at most $`M\,2^{O(n)}`$ bit operations by the same branching counts. There are no new variables, random choices or input-dependent coefficients. No polynomial integer upper at quadratic degree follows.
