# Two separate parity tilts cost linearly many labels

DEPEND · `cr-two-marks` · `reuse`. Candidate hand proof. The lower bound allows all visible quadratic components. The main estimate holds for any number of disjoint parity blocks.

## Statement and application

Let $A$ be uniform on two blocks of $n$ fair signs each, $n\ge1$, and let $X,Y$ be their respective products. The target is $`P=A(1+X/2)(1+Y/2)`$. Each of $K$ prechosen labels selects one normalized law proportional to the exponential of an arbitrary real quadratic on **all** these signs. Graph, fields, strengths and interactions between blocks are unrestricted and may change with the label. The label probabilities sum to one. There are no extra sites or shared random choices. Charge list size at whole-word TV at most $`1/100`$.

Write $`B_r=\binom r{\lfloor r/2\rfloor}`$ and $`b_r=2^{-r}B_r`$, with $`B_0=1`$. Then

```math
 \frac{7}{150\,b_n^2}\le K_n\le(40\sqrt n+1)^2,\qquad
 K_n=\Theta(n). \qquad (10)
```

The fixed address cost is $`\log_2 n+O(1)`$ bits. The [joint count construction](counts.md#one-list-of-linear-size) at `332d02e3e0857b3c96ee097344009e6690e6cab2` proves the upper bound. It uses a single label indexing count pairs and finite penalties on both counts. Both bounds still hold for limits of components.

Here is the estimate for the lower bound. Partition any finite set of spins into blocks of sizes $`\mathbf r=(r_1,\ldots,r_m)`$, allowing empty blocks. A cell specifies the product of the signs in each block, with empty product one. Put $`B(\mathbf r)=\prod_j B_{r_j}`$. For any **unnormalized** $`f=\exp(p)`$ with $p$ quadratic, any cell $C$ and any $`t\gt0`$,

```math
 \sum_{x\in C}\min(f(x),t)-\sum_{x\notin C} f(x)\le B(\mathbf r)t. \qquad (11)
```

Only the desired cell is clipped. This distinction makes the product argument possible. The constant is sharp over the cells. Use penalties tending to infinity on deviations of each count from its central integer, with the corresponding cell and $`t=1`$. The limiting left side counts precisely the central count tuples. Flipping spins moves the example to any feasible cell.

To apply (11), let $C$ be the even-even cell and $`Q=\sum_{\ell=1}^K w_\ell q_\ell`$ any candidate. Use $`f=w_\ell q_\ell`$ for positive weights and $`t=(9/4)4^{-n}`$. On $C$, $`P(x)=t`$. Hence

```math
 \begin{aligned}
 9/16-\epsilon
 &\le\sum_{x\in C}\min(P(x),Q(x))
 \le\sum_{\ell=1}^K\sum_{x\in C}\min(w_\ell q_\ell(x),t)\\[0pt]
 &\le Q(C^c)+K B_n^2 t
 \le 7/16+\epsilon+(9/4)K b_n^2.
 \end{aligned}
```

The first inequality uses the total deficit, and the last uses the same whole-law TV bound. Thus (10) follows at the assigned error. In fact the order holds at every fixed $`0\lt\epsilon\lt1/16`$, enlarging the upper window as needed. The [larger-error control](cells.md#sharp-obstruction-to-sharing-via-one-parity) gives order $`\sqrt n`$ for $`1/16\lt\epsilon\lt1/4`$.

## Removing excess using a bounded number of atoms

Call a nonnegative weight balanced if no cell carries more than half its total mass. Suppose a finite weight $f$ satisfies (11) with right side $`Rt`$ for every cell and every threshold. Then it can be written

```math
 f=f_0+f_1,\quad f_0\text{ balanced},\qquad
 f_1(x)=\alpha_x f(x),\quad
 0\le\alpha_x\le1,\quad \sum_x\alpha_x\le R. \qquad (12)
```

If already balanced take $`f_1=0`$. Otherwise there is just one heavy cell $C$. Write $a$ for its mass and $b$ for the remaining mass. Remove $`a-b`$ in decreasing order of atom size inside $C$, using a fraction of the last atom if needed. The remaining cell mass is $b$, so the result is balanced. Let $t$ be the last atom size, positive even if all the mass must be removed. All larger atoms were removed completely, all smaller ones retained. Therefore

```math
 t\sum_x\alpha_x=\sum_{x\in C}\min(f(x),t)-b\le Rt.
```

This handles ties and real $R$. Conversely (12) implies the bound with $R$ by $`\min(f(x),t)\le f_0(x)+\alpha_x t`$.

## Products on disjoint spin sets

Suppose $f,g$ separately satisfy (12) at costs $R,S$. Each has an $m$-tuple of parities, and on the union the required parities are the coordinatewise product of these tuples. Then the weight $`f(u)g(v)`$ satisfies (11) with coefficient $`RS`$.

Indeed if either factor is balanced, the product is balanced. Conditional on a fixed word from the other factor, any desired combined cell specifies exactly one cell of the balanced factor. Sums of balanced weights are balanced. Split

```math
 fg=f_0 g+ f_1 g_0 + f_1 g_1 .
```

The first two terms together are balanced. The last uses fractions $`\alpha_u\beta_v`$ of the atoms of $fg$, totaling at most $`RS`$. Apply the converse in (12). This conjunction of requirements concerns the parities after **combining** the two parts of each block.

## Two draws and cancellation of the cross interactions

Let $`R(\mathbf r)`$ be the supremum of the left side of (11) divided by $t$, over all choices of $p,C,t$. It is finite by the word count, and at least $`B(\mathbf r)`$ by the central example. On zero spins it is one. We prove the reverse inequality by induction on total spin count, keeping $m$ fixed.

Fix $f,C,t$ on a nonempty system, and abbreviate

```math
 a=\sum_{x\in C}\min(f(x),t),\qquad b=\sum_{x\notin C}f(x).
```

Assume $`a\gt b`$, since otherwise (11) holds. Expand $`a^2-b^2`$ over ordered pairs of words. In the subtracted square discard terms from **different** cells. In the positive square bound the product of the two clipped weights by the product clipped at $`t^2`$. Consequently

```math
 (a-b)^2\le a^2-b^2\le
 \sum_{\substack{D:\ \text{even size}\\[0pt]\text{in every block}}}
 \left(\sum_{x\in C}\min(f(x)f(x^D),t^2)
       -\sum_{x\notin C} f(x)f(x^D)\right). \qquad (13)
```

Here $`x^D`$ flips exactly the coordinates in $D$. The surviving pairs run over all words $x$ and all such disagreement sets, once each. This is an identity of sums before applying the bounds. It does not require samples from the candidate mixture.

For fixed $D$, the exponent $`p(x)+p(x^D)`$ contains **no interactions across the cut** between $D$ and its complement. Every crossing term changes sign. Terms on one side remain quadratic there, and fields on $D$ cancel. Thus the product in (13) factors into two unnormalized quadratic laws. For block sizes $`\mathbf d`$ on $D$, the product rule bounds the bracket by

```math
 t^2 R(\mathbf d)R(\mathbf r-\mathbf d).
```

This holds even when one factor is empty by definition of $R$. Nothing restricts the original coefficients.

## Counting the cuts and closing the induction

For a single block of size $r$ the identity

```math
 \sum_{\substack{0\le d\le r\\[0pt]d\ \mathrm{even}}}
 \binom rd B_d B_{r-d}=B_r^2 \qquad (14)
```

counts ordered pairs of subsets of size $`\lfloor r/2\rfloor`$ by their symmetric difference. Inside that difference choose half for the first set. Outside it choose the common part of size $`\lfloor(r-d)/2\rfloor`$. Multiplying over blocks shows that the sum over the cuts in (13) of $`B(\mathbf d)B(\mathbf r-\mathbf d)`$ is $`B(\mathbf r)^2`$.

Abbreviate $`R=R(\mathbf r), B=B(\mathbf r)`$. For every proper nonempty cut the induction hypothesis applies to both factors. The empty cut contributes at most $`t^2 R`$, and so does the full cut when allowed. Let $c$ be the number of these two cuts present, so $`1\le c\le2`$. For these cuts the corresponding product in (14) would be $B$. Hence (13), division by $`t^2`$ and taking the supremum give

```math
 R^2\le B^2+c(R-B),\qquad (R-B)(R+B-c)\le0. \qquad (15)
```

If $`R\gt B`$ the second factor is positive because $`B\ge1`$ and $`c\le2`$. This is impossible. Thus $`R=B`$ and the induction proves (11). In particular the exceptional cuts are handled even at arbitrarily large couplings. There is no premise that doubling the coefficients leaves the law unchanged.

## Scope of the composition

For fixed $m$ and a target uniform within cells, (11) charges order $`\prod_j\sqrt{1+r_j}`$ labels whenever one specified cell has mass above $`1/2+\epsilon`$ by a fixed margin and $`\epsilon\gt0`$ is fixed. Use a density cap at most $`2^m A(x)`$ per word, apply the same overlap bound, and truncate the $m$ counts for the upper bound. This includes unequal lengths. The constant in this consequence may depend on $m$ and the margin. Two tilts of amplitude one half meet the premise here. Three such tilts do not. A single tilt on combined marks also has a different cell profile.

Equation (11) is a statement about exponential weights with **full mass retained outside the desired cell**. It does not assert the corresponding one-sided discrepancy for an arbitrary quadratic threshold event. The final proof needs neither this stronger assertion nor an assumption that a label singles out one level.
