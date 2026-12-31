# A separation on a prefix of cost at most the minimum plus a quadratic term

For $`s\ge1`$, $`N=2^s`$, $`m=4s+e`$, $`e\ge0`$, there is a supplied homogeneous graph computing the entire $`h_m`$ with at most $`G(m)+O(D_m)`$ physical binary maxima. At a particular prefix, **one** additional maximum suffices in [the two-tree model](pair.md). Every single maximum tree of retained readings needs at least $N$ leaves, including when all intermediate signals are available. If $`e\gt0`$, both properties hold on a derivative after fixing the $e$ extra bits, using all the projected prefix readings. One can take $`1\le e=O(\log m)`$.

By [the reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md), total cost divided by $`G(m)`$ tends to one. This is a construction on a **supplied** graph. Even a lower-order overhead could account for all the apparent saving at a short restriction. No exact minimality of the parent is asserted.

## The price grid

Use $s$ bits for each of four unsigned integers $`a,b,p,q`$ in $`[0,N-1]`$. Lower indices denote bits, starting with the least significant. These are the core labels. Any extra labels come after them. Let $`w^0`$ have just core coordinates, scoring

```math
          -N\left(\sum_l(a_l+b_l)+(a-b-p+q)^2\right)-p-q .
```

This is a legal price after expanding and reducing bit squares. At grid index $`0\le i,j\lt N`$, add $`2N i_l`$ to the single price of $`a_l`$ and $`2N j_l`$ to that of $`b_l`$. Denote the core price by $`w^{ij}`$. Extend by minus two per extra singleton and minus one per pair touching an extra label. Let $`|i|`$ denote the number of set bits and put $`L_{ij}=N(|i|+|j|)`$. On the core the score is

```math
     L_{ij}-N\left(\mathrm{dist}(a,i)+\mathrm{dist}(b,j)+(a-b-p+q)^2\right)-p-q,
                                                                            \qquad (4)
```

where distance is Hamming distance on digits. Since $`|i-j|\lt N`$ for ordinary absolute difference, the unique winner has $`a=i,b=j,p=[i-j]_+,q=[j-i]_+`$ and no extra bits. The integer gap to every competitor is at least one. In particular the support equals $`L_{ij}-|i-j|`$. [Grid.lean](Grid.lean) verifies the integer penalty argument.

Define the raw linear function

```math
         d(w)=\frac{1}{2N}\sum_l 2^l(w_{a_l}-w_{b_l}) .
```

The original two singleton fields in $`w^0`$ coincide at each digit, so $`d(w^{ij})=i-j`$. In the next construction an additional input $z$ is allowed, set to $`d(w)`$ for this application. On the grid we always take $`z=i-j`$.

Call table values additive if they have the form $`A_i+B_j`$. Sums with arbitrary signs preserve this property. Suppose a prefix supplies

```math
                       F(w,z)=h_m(w)+|z|                                \qquad (5)
```

with **every** internal signal additive on the grid. Then use $`F-\max(z,-z)`$. A single dominated reading cannot touch two diagonal entries of $`h_m`$, because its sum there equals its sum on the two crossed entries, where the target sum drops by $`2|i-j|`$ for distinct indices. Thus at least $N$ readings are necessary for one tree. [Grid.lean](Grid.lean) proves the contact injection. The witness here compares two mixtures of prices. It is not the midpoint test on an affine region. The shared absolute value has exactly the opposite discrepancy, leaving $F$ additive.

## Constructing the prefix on every real input

A minimum graph for $`h_m`$ will be used once. Feeding the original prices straight to that graph could expose the answer as a reading. Instead compute the following local formula and join it to that graph on modified prices. Write $`[x]_+=\max(x,0)`$. Each minimum costs one maximum using signs, and absolute value also costs one.

### Recognize a neighborhood and obtain the perturbation

The core pair price between $`a_0`$ and $`b_0`$ at the grid is $`2N`$. Set $`t=[w_{a_0 b_0}/(2N)]_+`$. For each of the $`2s`$ digit positions $c$ of $a,b$ form

```math
       y_c=(w_c-tw_c^0)/(2N),\qquad
       x_c=\min(t,[2y_c-t/2]_+).
```

Write $`e_c`$ for the price unit at a singleton. Compute

```math
 \begin{aligned}
 \Delta &= w_{\rm core}-t w^0-2N\sum_c x_c e_c,\\[0pt]
 \zeta &= z-\sum_l2^l(x_{a_l}-x_{b_l}),\\[0pt]
 D &= \|\Delta\|_1+|\zeta|+\sum_c\min(|y_c|,|y_c-t|)\\[0pt]
   &\quad+\sum_{\text{extra singles }b'}[w_{b'}+t]_+
          +\sum_{\text{pairs touching extras }c'}[w_{c'}]_+,\\[0pt]
 g&=[t-8D]_+ .
 \end{aligned}
```

At grid prices $`t=g=1`$. The rounded and unrounded digits are the actual row or column bits. The residuals and $D$ vanish. Every intermediate comparison so far is constant, depends only on one index, or has value zero there.

If $`g\gt0`$, every $`y_c`$ lies within $`t/8`$ of zero or $t$. Thus $`x_c`$ equals zero or $t$ exactly, determining two integers $i,j$. The core price is $`t w^{ij}+\Delta`$, and $`z=t(i-j)+\zeta`$. Clearing any nonempty set of extra bits improves the score since each such singleton costs more than $`7t/8`$ and the total positive extra pair contribution is less than $`t/8`$. On the core, the scaled gap of at least $t$ drops by at most $`\|\Delta\|_1\lt t/8`$. The word from (4) still wins. For $`i\ne j`$ the sign of $z$ is the sign of $`i-j`$.

### Evaluate the small correction without a mixed table entry

Use markers $`m_c=\min(D,x_c)`$ for the digits of $a,b$. For $`g\gt0`$ they equal the desired bits times $D$. Set $`u=\sum_l2^l(m_{a_l}-m_{b_l})`$. Start two registers with $`[u]_+`$ and $`[-u]_+`$. In each one, from $`l=s-1`$ down to zero, take a digit marker from the current value $Y$ and update it by

```math
      m_l=\min(D,[Y-(2^l-1)D]_+),\qquad Y\leftarrow Y-2^l m_l .
```

For $`g\gt0`$ and $`D\gt0`$, divisibility by $D$ and the remainder interval give precisely the digits of $p$ and $q$ times $D$. For $`D=0`$ all markers vanish as required. For a pair coordinate use the minimum of the two markers. Use sign markers $`S_+=\min(D,[u]_+)`$, $`S_-=\min(D,[-u]_+)`$, $`S_0=D-S_+-S_-`$.

For $`\mathop{\mathrm{cap}}\nolimits(v,b)=\min(b,\max(-b,v))`$, form

```math
 \begin{aligned}
 L &= N\sum_{c\text{ digit of }a,b} x_c
       +\sum_{a'\text{ core coordinate}} \mathop{\mathrm{cap}}\nolimits(\Delta_{a'},m_{a'})\\[0pt]
   &\quad+\mathop{\mathrm{cap}}\nolimits(\zeta,S_+)-\mathop{\mathrm{cap}}\nolimits(\zeta,S_-)+\mathop{\mathrm{cap}}\nolimits(|\zeta|,S_0).
 \end{aligned}
```

When $`g\gt0`$, each cap passes the perturbation or zero according to the corresponding marker, since $`|\zeta|,\|\Delta\|_\infty\le D`$. This is exactly (5) by (4), including the tie $`i=j`$. At the grid every marker and every comparison in the corrections is zero. The first sum is additive. In particular the circuit never exposes the unscaled bits of $p,q$ as extra readings.

### Join to an arbitrary minimum circuit

Take $`R=8N^3`$, larger than the absolute values of all grid entries including $z$, by expansion of (4). For each input component $v$ of $`(w,z)`$ form

```math
                  v'=[v-Rg]_+-[-v-Rg]_+ .
```

Compute $`F'=h_m(w')+|z'|`$ using the homogeneous minimum graph once. With $`C=(D_m+2)R`$, return

```math
            \widehat F=\max(F'-Cg,\ \min(L,F'+Cg)).                     \qquad (6)
```

The support changes by at most $`D_m Rg`$ and the absolute value by at most $`Rg`$. At $`g=0`$ the two outer bounds are the true value. At $`g\gt0`$ the local formula is exact and inside those bounds. Thus (6) computes (5) globally. [Grid.lean](Grid.lean) checks the splice. At the grid all clipped inputs and all signals in the inner graph vanish. Both final comparisons return $`L=L_{ij}`$. Every linear intermediate and every hinge therefore has additive grid values.

The cost outside the minimum graph is $`O(D_m)`$. The tests and markers take boundedly many maxima per coordinate, the two register passes take $`O(s)`$, and the final band and the clipped inputs use $`2(D_m+1)+3`$ maxima including $`|z'|`$. No coefficient size restriction is used. The last negative maximum on the **original** $z$ is additional. Replacing dependent retained signals by linear combinations, or just retaining the ancestors of (6), preserves the separation.

## A full exposed child of this same graph

Suppose $`e\ge1`$. Set all core prices to zero at the center and take all other coordinates strictly negative. This exposes every core word with extras zero and no other word. Use the projection onto the full core. The center can be chosen generic in this open part of the normal cone. Take $`z=d(w)`$. The derivative of (6) on child prices $v$ equals $`h_{4s}(v)+|d(v)|`$ by exactness, so the same final negative maximum gives the entire child.

At the center plus a sufficiently small positive multiple $`\epsilon`$ of any embedded core grid price, $`t=g=\epsilon`$ and $`D=0`$. All extra penalties are inactive. The clipped core and $`z'`$ vanish. Each clipped extra price is its fixed negative center coordinate plus $`R\epsilon`$, independent of both indices. The entire inner computation thus has constant entries across this grid, and its scalar is zero. The two final comparisons equal $`\epsilon L_{ij}`$. All earlier entries are additive by the same checks, even for strict extra slots. Subtracting the center value and taking the directional limit preserves the additive identities for every retained signal. Consequently the single-tree lower bound still holds on the child. [Exact checks](grid.py) include both versions of the grid.

The obstruction is specific to the given prefix. Its input-direction kernel must be zero on the child, since (1) of [the pair test](pair.md) with one positive leaf would otherwise make the full-dimensional support concave on some line through zero. The large one-cover clique here comes from the crossed prices. The same construction with a larger prescribed suffix is analyzed separately.
