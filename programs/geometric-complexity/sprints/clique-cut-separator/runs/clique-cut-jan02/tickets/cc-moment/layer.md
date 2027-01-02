# Many conditional caps on the same marked input

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · author obstruction for rectangular implications.** On the [registered grid](../../../../MODEL.md), the marked example of [PRICE](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/cap.md) obstructs even separate, overlapping cap tests with arbitrary applicability sets. I give a second input passing the covariance test and arbitrarily close, within the grid precision below, to a genuine tie. Its violating selections are all inclusion-minimal. Neither example forces a test to pay for caps on a forbidden input. This distinction is important for the genuine-input question.

## What is counted

Put $`r=p^2`$, $`k=3r`$, $`s=\lfloor p/256\rfloor`$, for large integers $p$. Use $r$ data labels, an anchor and $`f=2r-1`$ fillers. The words under consideration select the anchor and an arbitrary $s$-subset $X$ of the data. Use **all** $p$-subsets $I$ of data, each completed to a mask by adjoining the anchor and the same $`r-p-1`$ fillers. The hit is $`1+|X\cap I|`$.

A single implication specifies any family $`\mathcal U`$ of these words and any family $`\mathcal V`$ of these masks. When applicable to $`X\in\mathcal U`$ it certifies hit at most $`1+t`$ on **all** $`I\in\mathcal V`$. This includes arbitrary matrix inequalities with a fixed domain of validity and specified directions satisfying the cap. Both families may depend on the entire input. Use uniform probabilities on the two layers. For $`0\le t\lt s`$,

```math
  \Pr(\mathcal U)\Pr(\mathcal V)\le \exp(-(s-t)^2/(4p)).                 \qquad (1)
```

Thus if each word gets at least $`\rho`$ mask mass from the union of its applicable implications, the number of distinct implications is at least $`\rho\exp((s-t)^2/(4p))`$. Even an average of $`\rho`$ over words suffices, by the union bound on pairs. For inverse polynomial $`\rho`$ and polylogarithmic $t$ this is $`\exp(\Omega(\sqrt k))`$. A single branch covering many masks is a special case. Charging separate rectangle contributions does not require choosing one branch for every mask simultaneously.

**Proof.** Assume nonempty $`\mathcal U`$. On a random $I$ put $`Z=\max_{X\in\mathcal U}|X\cap I|`$. A uniform $s$-subset of $I$ is uniform among all words after adding the anchor, hence $`\Pr(Z=s)\ge\Pr(\mathcal U)`$. For $`I\in\mathcal V`$ one has $`Z\le t`$. Each exchange changes $Z$ by at most one. Expose $I$ in random order. Conditional expectations for any two next labels differ by at most one, by pairing completions through their transposition. Each martingale increment thus has mean zero conditionally and lies in $`[-1,1]`$. Its conditional exponential moment at $`\lambda`$ is at most $`\cosh\lambda\le e^{\lambda^2/2}`$ by convexity and the series. Iterating and taking $`\lambda=u/p`$ gives either tail at distance $`u\ge0`$ bounded by $`e^{-u^2/(2p)}`$. Apply the two estimates at $`s-\mathbb E Z`$ and $`(\mathbb E Z-t)_+`$ and multiply, using the sum of the distances at least $`s-t`$. This proves (1).

For the original marked ray at `ba365e8c2e1d48dcb21a83792958d3238647c3bc` use its prime sequence. Every displayed word violates by its equation (1). Its estimates (3)–(4) still apply since each data label occurs with probability $`1/p`$ and each pair with probability at most $`1/p^2`$. The latter follows from $`p(p-1)/(r(r-1))`$. Thus for **each** eligible near-negative moment center at least a third of the masks have centered quadratic reading at most $`1/2`$. The earlier line family would have only $`p^2`$ masks. Enlarging the family is essential for this use of (1).

## A perturbation retaining covariance and local minimality

Write $A$ for the anchor bit of a mask, $D$ for its data count and $`L=r-A-D`$ for its filler count. Within each part use uniform subsets of the indicated sizes independently. The following signed masses define observed pairs by linearity. Set

```math
 e=2^{-b}\le r^{-4},\quad H=2s^2-1,\quad
 d_0=2r(2s-1)/H,\quad u=4r(r-1)/H .
```

Also allow $`e=0`$. Use the table

```math
 \begin{array}{c|ccc}
     &D=0&D=1&D=2\\ \hline
 A=1 &1/2+e(d_0-1)&1/2-ed_0&0\\[0pt]
 A=0 &e(1-d_0+u/2)&e(d_0-u)&eu/2
 \end{array}
```

At zero this is a genuine law. Total mass is one, $`\mathbb E D=1/2`$, $`\mathbb E[D(D-1)]=eu`$ and $`\mathbb E[(1-A)D]=ed_0`$. Use $`h_a,h_d,h_f`$ for individual frequencies and $`z_{ad},z_{af},z_{dd},z_{df},z_{ff}`$ for distinct pairs. The rows give

```math
 \begin{aligned}
 h_a&=1-e,\quad h_d=1/(2r),\quad h_f=(r-3/2+e)/f,\\[0pt]
 h_d-z_{ad}&=ed_0/r,\qquad h_f-z_{af}=e(r-d_0)/f,\qquad z_{dd}=4e/H,\\[0pt]
 z_{df}&=\mathbb E[DL]/(rf)=((r-2)/2+e(d_0-u))/(rf),\quad
 z_{ff}=\mathbb E[L(L-1)]/(f(f-1)).
 \end{aligned}
```

In particular $`rz_{df}\to1/4`$ and $`z_{ff}\to1/4`$ uniformly over these perturbations. All entries are nonnegative for large $p$, and the degree equations hold since every mask has size $r$. The covariance on the three totals is PSD since $L$ is affine in the first two and the determinant for $`1-A,D`$ equals

```math
 e(1-e)(1/4+eu)-e^2(d_0-1/2)^2\ge0 ,
```

using $`d_0=O(p)`$ and $`e\le r^{-4}`$. The only other eigenspaces are the within-part contrasts with eigenvalues $`h_d-z_{dd},h_f-z_{ff}\ge0`$. This proves the grid covariance condition.

On a word with anchor $a$, data count $j$ and filler count $l$, let $F$ be the normalized loss. For $`a=1`$,

```math
 F=e\,\frac{2(j-s)^2-1}{H}-e\frac{r-d_0}{f}l
         +z_{df}jl+z_{ff}\binom l2 .                                \qquad (2)
```

For $`e\gt0`$ the only negative signs in this mode are $`l=0,j=s`$. Indeed for $`j,l\ge1`$ the mixed term dominates both subtractions since $`z_{df}\gt 2e`$ eventually. For $`j=0`$ use $`(r-d_0)/f\lt1/2`$ and $`z_{ff}\gt 2e`$. For $`a=0`$ drop the nonnegative $`z_{dd}\binom j2`$. The remainder is affine in $j$. At $`j=0,r`$ respectively its coefficients as polynomials in $l$ tend to those of

```math
  1-l/2+\tfrac14\binom l2,\qquad
  1/2-l/4+\tfrac14\binom l2 .
```

Even after subtracting $`(1+\binom l2)/100`$ both have negative discriminant and positive leading coefficient. Thus every violating selection loses its violation after deleting any label. At $`e=0`$ the whole tested layer ties. The other modes are safe by entry signs in the [word formula](../../../../../objective-mixtures/MODEL.md#a-direct-realization-on-the-original-bits).

**Near-negative moments.** The same estimates give the following inequality on squares through base degree three, with $`c=1/100`$,

```math
 F\ \ge\ c(1-a+\tbinom l2)+e\left(j^2/(2s^2)-3\right).                \qquad (3)
```

For $`a=0`$ subtract also $`er^2/(2s^2)=o(1)`$ at both endpoints in the discriminant argument and use $`r^2-j^2=(r-j)(r+j)`$. The interpolation weights $`j/r,1-j/r`$ are averages of bits and complements. For $`a=1`$ use $`(j-s)^2\ge j^2/2-s^2`$, $`l/2\le1+\binom l2`$ by the affine-square identity $`1-l/2+\binom l2=((l-1)^2+1)/2`$, and $`(r-d_0)/f\lt1/2`$. This yields (3) directly. Unused mixed and pair counts are sums of indicator squares. Multiplying by the anchor or its complement costs one base degree, within three.

For a normalized square-positive functional $P$ with $`P(F)\le0`$ and $`e\gt0`$, (3) gives $`P(j^2)\le6s^2`$ and $`P(1-a+\binom l2)\le300e`$. Thus $`P(l^2)\le3`$ eventually, by $`P(l)^2\le P(l)+600e`$. Let $Q$ count the common padding hits and $`j_I`$ the hits on $I$. Expanding as in PRICE, $`(a+Q-3/2)^2=1/4+2(1-a)(1-Q)+2\binom Q2`$. Therefore

```math
 \begin{aligned}
 \mathbb E_I P((a+Q-3/2+j_I)^2)
 &\le 1/4+600e+2P(Qj)/p+P(j)/p+P(j^2)/p^2\\[0pt]
 &\le 1/4+600e+(2\sqrt{18}+\sqrt6)s/p+6s^2/p^2\lt1/3 .
 \end{aligned}
```

Here use the two incidence probabilities, nonnegative pair moments, $`P(Q^2)\le P(l^2)`$ and Cauchy–Schwarz. So the same small-reading fraction and (1) apply, even to tests aimed only at inclusion-minimal violations.

## Grid, scope and checks

Clear the scale with $`2^{b+1}H r(r-1) f(f-1)`$, taking $`b=0`$ for the zero perturbation. For $`b\le k`$ these entries have $`b+O(\log r)`$ bits. This fits the prescribed fields, including every cancellation encoding, and twice the largest cleared entry is below the original $`H_0`$. Hence the ratio forms fixing every coordinate relative to a positive one are protected on the [original body](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/wires.md). As in the marked-ray argument, they have fixed weak sign on each containing vertex cone and vanish at a relative interior normal. They vanish on that whole face cone. The exposed face is therefore a facet there. The separator test itself needs no facet hypothesis. Parameters and pair values have polynomial generation cost with integer arithmetic.

This is a lower bound on distinct rectangular implications, even if their coefficients and domains are free. A computation generating many different implications with shared work need not have that many gates. A rule whose applicability and direction vary jointly need not be a rectangle. A test can also reject these inputs without generating **any** small cap. Equation (1) gives no lower bound for arbitrary lifts, or for a guarantee made only on genuine inputs.

[Exact controls](layer.py) check 2,520 loss probes including exact ties, row identities, PSD conditions, discriminants, integer encoding and 5,115 rectangle cases on small layers. Run `python3 -B layer.py` here. The asymptotic argument is a hand proof. External comparison is the general bounded differences inequality in [Warnke, Theorem 15 and the subset example, v1](https://arxiv.org/pdf/1212.5796v1#page=8), [published version](https://doi.org/10.1017/S0963548315000103). The transposition estimate is standard. The contribution claimed here is its application to the enlarged family and the covariance-preserving perturbation, with priority and independent review open.
