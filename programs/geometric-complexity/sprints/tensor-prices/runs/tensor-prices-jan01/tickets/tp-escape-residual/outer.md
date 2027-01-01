# The original comparison body works on the outer side too

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author candidate. The [supervisor transfer](../../reports/2027-01-01-patches.md#one-fixed-outer-body-from-all-initial-blocks) at `8bd9ff454d74f5863d36d87f713f1431b28a03a7` fixes an augmented body $H$ with distinct branch guards and imposes every prefix test in an inner lift. Here take **exactly the original body** $P$ of [the contact construction](../tp-escape/flags.md#3-a-polynomial-lift-refining-all-the-required-signs) at `0472b75f210815668f2ea2896af33010f7d6fefd`, in positive pair score convention. No extra summand, no change of the fan, no conditions on branch flows. Reverse the two lists of the [fixed grid](grid.md) at `aacbdcb5295355dcec68e91ff18700c13400a3c3` and lift the *marked normals*. This also handles any finite collection of word-negative directions simultaneously. We do not improve the polynomial multiplier on the grid price.

## 1. Costs

Use $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom k2`$, genuine pair hull $X$, $`K=\mathrm{cone}(X)`$, $`W=\{y:y^\top a_x\ge0\text{ for every word }x\}`$. Keep the original graph with $m$ copies, $g$ convex maxima after splitting signs, and $R$ input rounding digits in total. Let $N$ and $`\sigma`$ denote the bit length and the minimum nonnegative rank at one strictly positive shift in [the grid statement](grid.md#statement). Count the inequalities $E$ to read the stipulated signed magnitude fields from the graph signals, zero if already in that form. This auxiliary conversion has polynomial cost. Put

```math
   b_-=2g+E+3R+md(3+4N+\sigma).
```

Let $Z$ be the vertices of $P$ winning on a relatively open subset of $X$. The [normal cone argument of PRICE](../tp-price-shrink/opponent.md#the-normal-cones-on-open-winners) at `2b28e4f7a7b0aaeea6c11c023a97c758fbffbcaf` gives

```math
          N_P(z)\subseteq K\quad(z\in Z),\qquad
          P\text{ full dimensional}.                               \qquad (1)
```

Indeed a strict winning price in the relative interior of $X$ may avoid all the finitely many nonzero facet forms of $K$. Each form has a weak sign on the **whole** normal cone by [the original argument extended to all directions](local.md#2-a-fixed-replacement-for-every-vertex). Thus the cone is inside $K$. No line fits in the pointed cone $K$, proving full dimension. In particular $P$ is admissible for the [facet shrink comparison](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#definitions) at `24cfbd204aaf82581923ec9ffea2e5de8a640bff`.

For any finite list $`Y\subset\mathbb R^d\setminus W`$ and prescribed positive numbers $`r_y`$ put $`A_{yz}=h_P(y)-y^\top z`$ for $`z\in Z`$. Then at one common $`\eta\gt0`$,

```math
          \mathrm{rank}_+(A-\eta(r_y)_y\mathbf1^\top)\le b_-+1.      \qquad (2)
```

In particular take the actual facet normals with a negative reading on at least one word, with the designer's facet scalings and all $`r_y=1`$. For the entire facet table with a common decrease on just these rows write $`\rho(P)`$ for the minimum nonnegative rank over positive decreases. With $`p=\mathrm{xc}(P)`$ we get

```math
    B(n)\le p+\rho(P),\qquad
    \rho(P)\le p+b_-+1,\qquad
    p\le 2g,\qquad
    \sigma\le B(n)+4N.                                             \qquad (3)
```

The final bound uses [CHECK's sharpened grid comparison](../tp-check-grid/review.md) at `0229dcfad04f55ed1f5223e97474fc43c76e6d8e`. That review confirms the five stated grid comparisons. This outer argument and the results on prescribed weights are separate.

## 2. One reversed terminal test

Write $`U_+`$ for all binary strings decoding into $K$ and $`U_-`$ for all those decoding outside $W$. Every encoding is included. At a witnessing shift $`\epsilon\gt0`$, **transpose** the Hamming factorization. There are vectors $`f_u\ge0`$ of length $`\sigma`$ for $`u\in U_+`$ such that every $`v\in U_-`$ admits a $`c\ge0`$ with $`c^\top f_u=D(v,u)-\epsilon`$ for all $`u\in U_+`$. Here $D$ is Hamming distance. Thus the scaled constraints

```math
 c\ge0,\qquad
 c^\top f_u=\sum_{j:u_j=0}z_j+\sum_{j:u_j=1}(\omega-z_j)-\epsilon\omega
                     \quad(u\in U_+)                               \qquad (4)
```

admit $`z=\omega v`$ for every such $v$ at $`\omega\ge0`$. At positive scale they **exclude** $`z=\omega u`$ by its own equation. No assumption on a fractional string is needed. Only $`\sigma`$ inequalities are used besides the bit links below.

We construct a polyhedral cone $C$ in the original epigraph $`t\ge h_P(y)`$. Include its original $`2g`$ inequalities with $t$ equal to the sum of the lifted maxima. The true signals give equality, and equality forces them all to be exact by monotonicity. Use the following two requirements in reverse order from the direct table transfer.

* Keep $`(y,h_P(y))`$ for every $`y\in Y`$.
* Exclude $`(y,h_P(y))`$ for **every nonzero** $`y\in K`$.

For clarity, here are the links and the simultaneous activation, with the quantitative cost above. Write $`s_i`$ for the residual norm before round $i$. For each input rounding digit $e$ at that scale take one $`d_e`$ with $`0\le d_e\le e`$ and $`d_e\le s_i-e`$. Share these variables across lengths in the copy. The magnitude bits $b$ of the integer vectors are in $`[0,s_i]`$ at exact signals. If needed implement the conversion in auxiliary variables by the scaled Boolean inequalities of [the grid proof](grid.md#2-why-the-grid-can-be-fixed-before-seeing-the-witness). At true signals even nonendpoint inputs admit a choice in the scale interval, for example by the minimum for AND. Endpoints force the intended outputs.

For **every** copy and possible last positive index $`1\le\ell\le d`$ use a separate (4), with

```math
   D_\ell=s_{\ell+1}+\sum_{e\ \mathrm{through}\ \ell}d_e,\qquad
   0\le\omega\le s_\ell,\qquad
   \omega\ge s_\ell-C_*D_\ell.
```

In each of the first $`\ell`$ blocks at scale $`s_i`$ link each bit of that system to the magnitude signal $b$ by

```math
    0\le z_j\le\omega,\qquad z_j\le b,\qquad
                  \omega-z_j\le s_i-b.                              \qquad (5)
```

Set every trailing block to zero by equations. This proves the budget $`b_-`$. Only systems forcing **termination** require a positive activation in the chosen witnesses.

At each listed $y$ use exact signals and $`d_e=\min(e,s_i-e)`$. Whenever $`D_\ell\gt0`$ use $`\omega=0`$ and zero variables in (4)–(5), choosing $`C_*`$ to dominate the finitely many ratios $`s_\ell/D_\ell`$. A zero last scale uses zero too. Otherwise the rounding digits are endpoints through termination and all earlier scales are at least $`s_\ell\gt0`$. At $`\omega=s_\ell`$ use the scaled packed code with zero suffix. This lies in the scaled $`U_-`$ by [preservation of the word signs](grid.md#2-why-the-grid-can-be-fixed-before-seeing-the-witness), hence (4) and (5) both hold. This applies separately to **all** activated systems, even for different termination lengths and duplicate encodings.

At a genuine nonzero contact of the projected cone the signals would be exact. Pick one successful copy and its last positive index. The input digit endpoints force every corresponding $`d_e=0`$ and termination forces $`D_\ell=0`$. Hence $`\omega=s_\ell\gt0`$. Now (5) forces the scaled code, and all trailing bits are zero. By [preservation of the facet signs of the genuine cone](grid.md#2-why-the-grid-can-be-fixed-before-seeing-the-witness) the code is in $`U_+`$. This contradicts (4). In particular no fractional choice after collapse of a scale can rescue that contact.

## 3. From a missing contact to a uniform numerical decrease

Choose $`p_0`$ in the interior of $P$. The linear function $`l(y,t)=t-y^\top p_0`$ is positive at every nonzero point of the epigraph. For every $`z\in Z`$, the function $`t-y^\top z`$ is **strictly positive** on $`C\setminus\{0\}`$. Indeed equality would require a graph point with $`y\in N_P(z)\subseteq K`$ by (1), and the only remaining one has $`y=t=0`$.

Since $C$ is polyhedral, choose $`\mu\gt0`$ so that $`t-y^\top z\ge\mu l(y,t)`$ on $C$ simultaneously for all $`z\in Z`$. Take the minimum of the positive ratios over its nonzero generators and the finite list of vertices. Empty row lists are trivial. Homogeneous duality on the lift of $C$ now gives width $`b_-`$ on $Y$ for

```math
          A_{yz}-\mu l(y,h_P(y)) .
```

There is no constant term. Take one $`\eta\gt0`$ with $`\eta r_y\le\mu l(y,h_P(y))`$ for every listed row. Add the difference as **one** nonnegative product with constant right side. This proves (2), also allowing repeated rows and arbitrary relative scales. Finiteness is used for the activation constants and this last margin. There is no assertion of a uniform positive subtraction over all unsafe rays as they approach a genuine ray.

For (3) use at most $p$ additional terms on unmarked rows by ordinary supporting slacks. For the first inequality recall the [physical conversion](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column). The shifted factorization gives an intermediate polytope of cost at most $`\rho(P)`$ inside the shrunken facets and containing $Z$, so its support agrees on every real mixture by continuity. One large dilation puts all its word translates in the dilated $P$, paying the entire joint table by the $p$ outer slacks at every price. The intermediate polytope is the resulting negative body in this implication. [The original grid direction](grid.md#3-one-cone-for-all-losing-values) separately allows the same $P$ itself on the negative side, up to dilation.

## 4. Consequences for fixed tests

By [PRICE's support comparison](../tp-price-shrink/supports.md) at `2ff1bdec9ff5e0174e8fdce593b8e7b7ea14078b` and [gate comparison](../tp-price-shrink/gate.md) at `5a5b53d018223b85aba43807c22c47d54577c76b`, fix any width-$`p'`$ factorization of the original facet table on $Z$ with $`p'`$ polynomial. Let $`\lambda`$ be the simultaneous signed decrease price including nonnegative excess and $G$ the max-right gate size on its two prescribed support lists, counting rows plus columns. Those comparisons give

```math
 \rho(P)-p'\le\lambda\le p'+\rho(P),\qquad
 \lambda\le G+2p'+1,\qquad G\le5\lambda+2 .
```

Thus at polynomial budgets a lower bound on **this one original lift's** gate that excludes every polynomial would already survive full redesign for $B$. The affirmative implication also holds. [The separate augmented comparison](../../reports/2027-01-01-patches.md) gives the same qualitative conclusion for its $H$. No construction or lower bound for either actual gate is supplied here.

Equation (2) also permits arbitrary finite perturbations on the listed rows. Take $`r_y=1`$ and let $U$ be a signed table there of ordinary rank $s$. At sufficiently small common $`\theta\gt0`$ both $`A\pm\theta U`$ share width at most $`b_-+s+2`$. Use (2) and pay $`\eta\mathbf1\mathbf1^\top\pm\theta U`$ with $`s+1`$ terms by [the box simplex](local.md#1-the-finite-test-and-its-exact-absorption-cost). The same reasoning handles several tables together with $s$ the rank of their concatenation. In reverse, even constant decrease on the marked facets alone retains the polynomial question by (3). The hypothesis of a common positive margin explains why this argument does not apply to prescribed residuals at genuine ties as in [the obstruction](rigidity.md).

These deductions use one-copy exact costs. The polynomial overhead does not yield counting order. Neither a polynomial bound for $`B(n)`$ nor an upper bound for $`V(C_n)`$ follows. The role of the [earlier independent review](../tp-check-grid/review.md) is confined to the grid comparisons. The reversed cone, quantitative costs here and unrestricted price remain for independent challenge.
