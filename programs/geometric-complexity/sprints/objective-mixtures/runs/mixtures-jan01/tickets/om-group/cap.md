# Sparse grouped tests without an upper bound on misses

**GROUP · Candidate for [slack](../../../../../../OBLIGATIONS.md).** Use all $h$-subsets $A$ of $m$ labels and all subset columns. A miss has empty intersection, a single hit has intersection size one. Put $`q=\lfloor m/h\rfloor`$. Draw a uniform row and put every label outside it into $Y$ independently with probability $`1/4`$. This gives the miss law. Add one uniform member of $A$ to $Y$ to obtain the hit law. Write $`\mathbb E_0,\mathbb E_1`$ for their expectations. Logs are natural unless marked otherwise.

Let $P$ be any nonnegative table, with $`P\ge1`$ at misses and $`\mathbb E_1 P\le1-\epsilon`$, where $`0<\epsilon\le1`$. There is **no upper bound on miss entries**, no pointwise upper bound on hits beyond the mean constraint and no test of higher intersections. With $`C=2(2+h\log_2 q)^3`$ and $`q\epsilon\ge128`$,

```math
 \boxed{\ln\big(C\,\mathrm{rank}_+(P)\big)
           \ \ge\ h\epsilon\left(\ln(q\epsilon/128)+1/2\right).}                  \qquad (22)
```

The same estimate holds on $h$ blocks of $q$ labels each with a uniform row choosing one label per block. The [comparison by averaging over small subsets](sparse.md) still shows the leading $`\epsilon h\ln q`$ is sharp for fixed gap and both $`h,q`$ growing.

For $L$ groups, with fixed joint columns within each group and positive row scales, substitute the **sum** of their widths for the rank by concatenating factors and extending row coefficients by zero. For example, take $`m=\Theta(n)`$, $`h=4`$ and mean hit loss at most $`1/4`$ after scaling misses to be at least one. With width at most $b$ in each group this gives

```math
                  Lb=\Omega\left(n^3/(\ln n)^3\right).                           \qquad (23)
```

Thus even a polylogarithmic group count would meet the proposed major bound for these parameters. The existence of the required columns is an extra hypothesis. See the [single-region test](slice.md) and the last section below.

## Conditioning on one comparison

Work on blocks. Let $X$ denote the full row and $Y$ the column. For each block independently use the [selector experiment](sparse.md#one-block). Given the row symbol $i$, put it into a selector $R$ along with each other symbol independently with probability half. Then choose the block column uniformly among subsets of the complement. The row given $R$ is uniform in $R$. The column is conditionally independent of the row. Use $W$ for the tuple of selectors, and write $`\sigma`$ for the base law of $`W,X,Y`$.

Consider a single comparison event $E$ given by $`f(X)g(Y)\ge s`$, for nonnegative functions and $`s>0`$. Put $`p=\Pr_0(E)`$, $`p'=\Pr_1(E)`$. For $`p>0`$ let $`\nu`$ denote $`\sigma`$ conditioned on $E$. Use the same comparison on hit cells.

**Splitting the comparison.** Give the $`N=q^h`$ rows increasing odd scores $`1,3,\dots,2N-1`$ in order of $f$, breaking ties arbitrarily. Give a column even score twice the number of rows failing the comparison there. Success means the row score exceeds the column score. Let $Z$ consist of the first differing bit position and the common prefix, reading the two scores in $`\lceil\log_2(2N+1)\rceil\le2+\log_2 N`$ bits from the top. Each successful label specifies a rectangle, fixed before $W$ is seen. They are disjoint and cover the event on **all** cells.

We use an adaptation of the [conditional prefix charge](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/caps.md#why-clipping-costs-only-logarithmic-information). Given $W$ under $`\nu`$, the allowed rows at each column are nested subsets, uniform within each nonempty set. Bin the columns by the integer part of the binary log of the number of allowed rows. Inside a bin all rows lie in the largest such set, of size less than twice the smallest. Subtracting the entropy of the row given the column from its entropy given the bin therefore costs at most $`\ln 2`$ beyond the bin entropy. Consequently

```math
 I_\nu(X;Y\mid W)\le\ln(1+\log_2 N)+\ln2,\qquad H_\nu(Z\mid W)\le\ln C .
```

For the latter, the prefix is determined by either side given the differing position. Its conditional entropy costs at most the mutual information after revealing that position. Conditioning increases the mutual information by at most the entropy of the position, so pay twice the log of the bit length. Only the row count enters $C$.

**Accounting for the tilted selectors.** Write $D$ for relative entropy in this proof. Since $Z$ is determined by the successful pair and $`D(\nu\Vert\sigma)=\ln(1/p)`$, the chain rule gives

```math
 D(\nu_W\Vert\sigma_W)+
 \mathbb E_\nu D(\nu_{X,Y\mid W,Z}\Vert\sigma_{X,Y\mid W})
        =\ln(1/p)+H_\nu(Z\mid W)\le\ln(C/p).                                  \qquad (24)
```

The second term dominates the sum over blocks of the conditional row and conditional column divergences from their respective base laws given the selectors, by product structure and subadditivity. This argument only uses a product **reference** law given $W$.

## A symbol and its corresponding bit

For block $j$, hold all other selectors fixed. For each rectangle $z$ average its row indicator over the other row symbols and its column indicator over the other column blocks, using their base laws. These laws are independent, so the product of the averages $`f_z(i),g_z(Y_j)`$ is the correct rectangle probability, also after inserting a hit in block $j$. The averages do not depend on the selector $R$ of block $j$.

Use the [one-block notation and calculation](sparse.md#moving-the-index-to-the-column). For clarity, put

```math
 r=|R|,\quad F=\sum_{\ell\in R}f_z(\ell),\quad
 b=\mathbb E_{U\subseteq R^c}g_z(U),\quad c=\mathbb E_{U\subseteq R^c}g_z(U\cup\{i\}),\quad
 u=f_z(i)/F,\quad a=(1-c/b)_+ .
```

Here $U$ is uniform and $`i\in R`$. Use $`u,a`$ only on positive mass. Under $`\nu`$, the mass of the other selectors together with $`R,i,z`$ is their **base** other-selector mass times

```math
                              \frac{f_z(i)b}{p q2^{q-1}} .
```

The row divergence in (24) on this block averages $`\ln(ru)`$, since $u$ is the conditional row probability given $`W,Z`$. Thus $`\mathbb E_\nu(1/(ru))\le1`$ by cancellation. The column divergence pays at least $`\mathbb E_\nu[(1-u)a^2/(8u)]`$. Indeed in the neighboring selector $`R\setminus\{i\}`$ the bit $i$ is free and fair under the reference. Its conditional probability of zero given the rectangle is $`b/(b+c)`$ when defined. Omitting the common base mass and denominator, the charge from this bit for $`0\le c\le b`$ is at least

```math
 (F-f_z(i))\frac{(b-c)^2}{4(b+c)}
                 \ \ge\ f_z(i)b\frac{(1-u)a^2}{8u}.
```

This uses the binary divergence bound $`2(x-1/2)^2`$ and subadditivity across free bits. Every bit and neighboring selector identifies its original selector uniquely, the empty neighbor has $`u=1`$, and zero-mass terms make no demand. Finally $`\mathbb E_\nu a\ge1-p'_j/p`$, where $`p'_j`$ is the hit success probability with hit block fixed to $j$. This follows by replacing $`(b-c)_+`$ by $`b-c`$ and summing over all the rectangles and selectors.

Apply [inequality (12)](sparse.md#a-bound-linear-in-the-mean-gap) and average over the blocks. For $`t\ge1`$, since $`p'=h^{-1}\sum_j p'_j`$, (24) yields

```math
 \ln(C/p)\ge h(\ln t+7/8)(1-p'/p)
       +D(\nu_W\Vert\sigma_W)-\mathbb E_\nu\sum_{j=1}^h 8t/|R_j| .
```

The last two terms together are at least $`-h\phi`$ where $`\phi=\ln\mathbb E_\sigma\exp(8t/r)`$. Compare $`\nu_W`$ to the law proportional to $`\sigma_W\exp(\sum_j 8t/|R_j|)`$ by nonnegativity of relative entropy, using independent selectors in the base law. This payment matters because rare selector sizes under the reference can become frequent on success.

Under the reference $`r=1+\mathrm{Bin}(q-1,1/2)`$. For $`q\ge128`$ and $`1\le t\le q/128`$,

```math
 \Pr_\sigma(r\lt q/4)\le 3^{q/4}\mathbb E_\sigma 3^{-r}
   =\tfrac12(2/3^{3/4})^q\le e^{-q/8},\qquad
 \phi\le\ln\left(e^{32t/q}+e^{-q/16}\right)\le 33t/q .
```

Indeed $`e<11/4<(27/16)^2`$ by the exponential series, and $`\ln q\le q/16`$ from 128 onward. This proves, including $`p=0`$ by the zero convention,

```math
 p\ln(C/p)\ \ge\ h(\ln t+7/8)(p-p')-h(33t/q)p.                    \qquad (25)
```

## Summing over the factors

Write $`P=\sum_{\ell=1}^b f_\ell g_\ell`$ with nonnegative products. Clip each product at one and denote the sum by $`Z_*`$, so $`\min(1,P)\le Z_*\le\min(b,P)`$. Apply (25) to every product with threshold uniform on $`(0,1]`$, then sum the integrals. For the full $h$-subset version, average also over a uniform partition of a random ordering into $h$ blocks of length $q$ and a remainder, fixing the remainder column bits by independent inclusion with probability $`1/4`$. This gives exactly the desired pair laws by symmetry. Every term in this average is a block comparison after fixing the remainder.

The masses on the two sides are $`M=\mathbb E_0 Z_*`$ and $`N_1=\mathbb E_1 Z_*`$. By concavity of $`p\ln(C/p)`$ with total reference weight $b$,

```math
 M\ln(C b/M)\ \ge\ h(\ln t+7/8)(M-N_1)-h(33t/q)M .
```

This is finite averaging, as only finitely many product values split the threshold interval. Since $`M\ge1`$ and $`N_1\le1-\epsilon`$, use $`t=q\epsilon/128`$ and $`7/8-33/128\gt1/2`$ to get (22). The same proof permits just $`\mathbb E_1\min(b,P)\le1-\epsilon`$ as a hit assumption.

## What dilation forces even with unbounded misses

Use [the local parameter](slice.md#the-price-of-one-region) $`R(Q)`$, and $`a=\mathrm{xc}(Q)`$. Fix $`n,Q,m,h,L,\epsilon`$ with $`h\ge2`$ and $`q\epsilon>128`$. Suppose tests satisfying the hypotheses of (22) with **total** joint losses exist on arbitrarily large dilations of $Q$. They can change every row, scale, word and translation between dilations. Convex columns are allowed. Take $`q'=\lfloor(m-1)/(h-1)\rfloor`$ and $`C'=2(2+(h-1)\log_2 q')^3`$. Then

```math
 \ln\left(C' L(a+R(Q)+1)\right)
        \ \ge\ (h-1)\epsilon\left(\ln(q'\epsilon/128)+1/2\right).                \qquad (26)
```

If the **target alone** is at least one on misses, one can replace $`a+R(Q)+1`$ by $`R(Q)+1`$ in (26).

Indeed choose a uniform member $i$ of the row **different from** the random hit. Some fixed $i$ has conditional hit mean at most $`1-\epsilon`$. Keep the rows containing it, omit $i$ from every column and remove it from the logical row. These are precisely the new pair laws on $`h-1`$ against $`m-1`$ on the hit side. All misses still meet the lower bound. Use the original singleton column $`\{i\}`$ as the anchor in its group. Its normalized total loss is bounded by a finite number independent of the dilation since each such cell had strictly positive probability in the **original** hit law and all entries were nonnegative. For any fixed $`0<\zeta<\epsilon`$ use (20) with a sufficiently small positive anchor multiple to increase each retained row by at most $`\zeta`$ in normalized units. If the target itself paid the misses, use (18) with the same surcharge and drop all negative losses. Either way the retained hit mean is at most $`1-\epsilon+\zeta`$. Apply (22) with this reduced gap and pass to the limit in the numerical bound as $`\zeta`$ tends to zero. Here the true mean bound is used, not its clipped variant.

Thus even the unbounded-miss test at $`h=5`$, $`\epsilon=3/4`$, $`m=\Theta(n)`$ and polylogarithmic $L$ would already force a near-cubic charge in the negative lift plus one local rank if it survived all dilations. This is a necessary condition. It is compatible with the current open verdict on unrestricted width.

## Comparison and checks

[Sinha, v1, (1.1) and Theorem 1.3](https://arxiv.org/pdf/1711.10145v1#page=4) uses exact disjoint values and pointwise gaps. [The first sparse bound](sparse.md#comparison) applies to a mean gap and exact disjoint values. [Earlier caps (9)–(11)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/caps.md), `3e28deb14438430c7361ed2b2c5d4d914af62aa8`, already permit unbounded miss heights on fixed sizes. Their exponent for a symmetric choice of sizes and the [ordered sunflower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/sunflowers.md) have different laws or gap requirements. The new part here is charging the sparse symbol and its free neighbor after conditioning on a comparison, including the exceptional selectors in (24)–(25). Sorting just the row scores makes the divisor polynomial in the **log** of the row count. Source coverage and priority limits in [the sparse comparison](sparse.md#comparison) apply.

[Cap.lean](Cap.lean) checks finite log-sum, exponential tilting and aggregation of comparison charges, with three axiom reports limited to `propext`, `Classical.choice` and `Quot.sound`. The [earlier scalar checks](Selector.lean) apply to the bit and row charges. The [exact examples](test_cap.py) use 60 coupled two-block comparisons, 882 rectangles, 25 clipping pairs and rare selector counts for sizes 128 through 512. They compare both hit laws to the neighboring-selector calculation, including the inverse probability estimate. The information identities, prefix proof, parameter choices and application to dilation are hand arguments. No independent verification.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group
python3 -B "$d/test_cap.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME"/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$d/Cap.lean")
```
