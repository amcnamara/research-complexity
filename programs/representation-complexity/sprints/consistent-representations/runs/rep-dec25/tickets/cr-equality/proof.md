# Recovering slack with one joint count

**Independent proof for cr-equality.** Fix $`m\gt s\ge 1`$ and $`0\lt\epsilon\lt 1`$. Write $`r=m-s`$, $`N=mn`$ with $`n\ge1`$. Assume the target $P$ is uniform within each occupied parity cell and its profile lies within TV $`\epsilon`$ of the convex hull of uniform laws on affine spaces of dimension $s$ in $`\mathbb F_2^m`$. We construct **one prechosen list** of finite visible quadratic laws. All probabilities and parameters can depend on $P$ and $n$. The upper constant is uniform in the profile.

## Measure excess on the joint counts

The negative counts in the $m$ blocks form a vector $T$ taking exactly $`D=(n+1)^m`$ values. Its parity vector specifies the cell. Every cell contains $`2^{N-m}`$ words since either parity has exactly half of each block's words. Choose a witness from the convex hull within TV $`\epsilon`$ of the target profile. Such a witness exists even for an infimum equal to the tolerance, by compactness of the finite hull. Lift to words uniformly in each cell and call the resulting law $Q$.

Write $p$ and $q$ for the laws of $T$ under $P$ and $Q$. On each nonempty count fiber the two word laws are their masses times the same uniform conditional. This identity with coefficient zero holds also for unoccupied fibers. Summing absolute differences first within each fiber or within each cell gives the same distance

```math
 d=\mathrm{TV}(P,Q)=\tfrac12\sum_t |p_t-q_t|
   =\sum_t (p_t-q_t)_+=\sum_t (q_t-p_t)_+\le\epsilon .
```

**Fix the amount before choosing the count.** Set $`a=\epsilon/(2D)`$ and $`b=a\epsilon`$. If $`d\le\epsilon/2`$, keep $Q$ as the ideal list target $R$. Otherwise one count $c$ satisfies $`p_c-q_c\ge d/D\gt a`$. Use

```math
 R=(1-a)Q+a\,U_{\{T=c\}},
```

where $U$ denotes a uniform law. The new count mass at $c$ is at most $`q_c+a\le p_c`$. At every other count $t$, the excess over the target satisfies

```math
 ((1-a)q_t-p_t)_+
  =((1-a)(q_t-p_t)-a p_t)_+
  \le (1-a)(q_t-p_t)_+ .
```

No tie can increase the excess. Since $R$ is normalized and still uniform conditional on each count, summing bounds its whole-word TV by $`(1-a)d`$. In both branches $`\mathrm{TV}(P,R)\le(1-a)\epsilon=\epsilon-b`$ since $`a\le1/2`$. This argument uses the full count partition directly, with no lower bound on individual occupied cell probabilities. [Repair.lean](Repair.lean) checks the finite-vector step.

## A single finite list

Combine equal affine spaces in the witness. There are at most $`2^{(m+1)r}`$ systems of $r$ binary affine equations, since each row has $m$ coefficients and a right side. Every affine space of dimension $s$ has such a description by choosing a basis of the annihilator of its direction. Use one description per space. Denote its rows by $`h_j`$ and its right sides by $`v_j`$. On signs $`x_i\in\{-1,1\}`$ define

```math
 Y_j=\sum_{k:\,h_{jk}=1}T_k
     =\sum_{i\text{ in the selected blocks}}\frac{1-x_i}{2},
 \qquad M_j=n\sum_k h_{jk}\le N .
```

Thus membership is equivalent to $`Y_j\equiv v_j\pmod 2`$ for every $j$. The lifted law of this space is the fair word law conditioned on membership, of density at most $`2^r`$. The conditioning identity uses full row rank over the binary field. Integer counts for different rows can overlap.

**Truncation.** Under fair signs each centered row count has exponential moment
$`\cosh(u/2)^{M_j}\le \exp(Nu^2/8)`$
at real $u$, by the series inequality $`(2k)!\ge 2^k k!`$. Apply the exponential bound in both directions with $`u=4w/N`$. The two tails beyond $w$ sum to at most $`2\exp(-2w^2/N)`$. Choose the following widths, rounded for exact replay.

```math
 H=\left\lceil\log_2(8r\,2^r/b)\right\rceil,\qquad
 w=\sqrt{NH/2}.
```

Keep the realized row tuples of the required parities with $`|Y_j-M_j/2|\le w`$ simultaneously. The conditional discarded mass is at most $`2^r\cdot 2r e^{-H}\le b/4`$, by the density bound, union bound and $`e^{-H}\le2^{-H}`$. This leaves positive mass. Conditioning on the kept box costs precisely the discarded mass in TV, obtained by summing the loss on the discarded event. The conditioned law mixes uniform laws on entire row fibers, in proportion to their cardinalities among retained words. At most $`(\lfloor 2w\rfloor+1)^r`$ tuples occur per space.

**Finite coefficients.** For each retained tuple $y$ take one law proportional to

```math
 \exp\!\left(-L\sum_j(Y_j-y_j)^2\right),\qquad
 L=\left(N+\left\lceil\log_2(4/b)\right\rceil\right)\ln 2 .
```

The score is quadratic in visible signs. For the repair use the same formula with the $m$ individual block counts and tuple $c$. Each desired fiber contains at least one word of weight one. Outside, an integer deviation costs at least one unit in the sum of squares. Hence the normalized mass outside is at most $`2^N e^{-L}\le b/4`$. This outside mass is the TV cost, since conditioning the normalized law back onto its fiber gives the uniform law there.

**Pricing the list.** Multiply each affine weight by the retained conditional tuple probabilities and, in the repair branch, by $`1-a`$. In that branch append one label of weight $a$. These are fixed probabilities summing to one. Only this single label is drawn before generating a word. The conditionings above describe the calculation of weights. They require no observation, rejection step, hidden site or additional shared random choice. Convexity of TV bounds the truncation cost by $`b/4`$ and all finite replacements together by $`b/4`$, irrespective of the number of labels. The resulting law $F$ satisfies

```math
 \mathrm{TV}(P,F)\le\epsilon-b+b/4+b/4
 =\epsilon-b/2\lt\epsilon,\qquad
 K\le 1+2^{(m+1)r}(\lfloor 2w\rfloor+1)^r .
```

Since $`b=\epsilon^2/(2(n+1)^m)`$, we have $`H=O_{m,s,\epsilon}(\log(2n))`$ and $`K=O_{m,s,\epsilon}((n\log(2n))^{r/2})`$, including $`n=1`$. The lookup of a suitable profile, bit complexity of parameters and computation of probabilities are outside the charged list length.

## The maximum-mass example

For $`0\lt\epsilon\le1-2^{-s}`$ fix one affine space of size $`h=2^s`$. Assign its designated cell probability $`1/h+\epsilon`$, its other cells probability $`1/h-\epsilon/(h-1)`$ each and every outside cell zero. Lift uniformly within cells. These masses are nonnegative and sum to one, including when only the designated cell survives. The uniform law on that space differs by TV $`\epsilon`$. Every hull law gives the designated cell at most $`1/h`$, so the singleton event proves the opposite inequality. Thus the **minimum** profile distance equals $`\epsilon`$. The ratio of the label upper bound to $`n^{(r+1)/2}`$ is $`O((\log(2n))^{r/2}/\sqrt n)=o(1)`$ for fixed parameters.
