# The single-proposal cost across interaction budgets

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Capped tilt](i20-depend-sparse.md) at `0d358e498` · [Smooth construction](i20-depend-smooth.md) at `6b4203b03` · [Variance bound](i20-depend-mean.md) at `35b213265`. Author derivation with partial formal checks. Priority and independent verification are open. Class obligations are unchanged.

## Uniform rate

Let $P$ be positive on $r$ disjoint visible binary triples. Use natural logs. Require that for every triple and every exterior the full conditional $`p_i`$ satisfies

```math
\min_u p_i(u)\ge s,\qquad |\Delta_i|\ge d,\qquad \Delta_i=\sum_u\pi(u)\log p_i(u),\qquad \pi(u)=(-1)^{|u|},\qquad s=1/28,\quad d=\log(25/16).
```

Here $`|u|`$ counts ones. The contrast sign may change. At $x$ define $`w_{ij}(x)`$ as the largest absolute mixed difference of $`\log P`$ over two alternatives in each of triples $`i,j`$ with the other triples fixed at their actual values. Write $`W=\sum_{i\lt j}w_{ij}`$ and impose $`\mathbb E_P W\le B`$. The proposal $Q$ is a **single** visible Gibbs law with any unary and pair factors of the bits. There is no label, bound on strengths, graph restriction, running-time cost or representation limit.

Uniformly for $`0\le B\le r`$, with the logarithm interpreted as infinity at zero, define

```math
\ell=\log(e r/B),\qquad D(r,B)=\min\{r,\sqrt{r\ell}\}.
```

Then for all sufficiently large $r$ the two optimal log costs satisfy

```math
\boxed{\displaystyle \inf_{P,Q}\log\sum_x P(x)^2/Q(x)=\Theta(D(r,B)),\qquad \inf_{P,Q}\log\max_x P(x)/Q(x)=\Theta(D(r,B)).}
```

The constants do not depend on the budget sequence. Both statements remain true with $Q$ restricted to uniform. For example, $`B=r/\log r`$ gives order $`\sqrt{r\log\log r}`$, while $`B=e^{-\sqrt r}`$ gives order $`r^{3/4}`$. Budgets at most $`e^{-c r}`$ for fixed $`c\gt 0`$ give linear cost. The lower bound works for arbitrary fixed positive $`s,d`$ whenever admissible laws exist. The matching constructions use the displayed numerical requirements.

## Lower bound by adjusting the cap

Use $`b=1/s`$ and $`F=\log(P/Q)`$, $`L=\log\mathbb E_P e^F`$. A zero of $Q$ gives infinite cost. For a small constant $`\kappa\in(0,1)`$ to be fixed, let

```math
h=\min(\ell,\kappa r),\qquad R=\sqrt{rh},\qquad A=e^{h/4},\qquad \tau=\frac1{8b}\sqrt{h/r}.
```

We have $`B\le er e^{-h}`$ and $`\sqrt\kappa\,D(r,B)\le R\le D(r,B)`$. Bounded $h$ is handled by the [variance inequality](i20-depend-mean.md#a-finite-inequality), giving $`L\ge c_1\sqrt r`$ for large $r$ since $`B\le r`$. We now treat all $h$ above a sufficiently large fixed constant. When using $`o(1)`$ in this part we mean a quantity tending uniformly to zero as $h$ tends to infinity under $`h\le\kappa r`$.

### Uniform control of products

Use the [capped derivative identities](i20-depend-sparse.md#derivative-and-omitted-factors) for $`0\le t\le\tau`$,

```math
S_i=\mathrm{sign}(\Delta_i)\pi(x_i)/p_i(x_i),\quad T_t=\prod_i(1+tS_i),\quad U_i=\prod_{j\ne i}(1+tS_j),\quad h_A(u)=\frac{Au}{A+u},\quad k_A(u)=\frac{A^2u}{(A+u)^2}.
```

Write $`K_i`$ for $`k_A(U_i)`$ evaluated with $`x_i`$ replaced by $`000`$ and all scores recomputed there. The cancellation identities are $`\mathbb E_i S_i=0`$ and $`\mathbb E_i(S_i F)=|\Delta_i|`$ since the pairwise terms omit at least one bit. The estimates before putting any bound on $W$ read

```math
\frac{d}{dt}h_A(T_t)=\sum_i S_i k_A(U_i)-\sum_i D_i,\quad 0\le D_i\le12tb^2 h_A(T_t)^2/A,\qquad \sum_i|k_A(U_i)-K_i|\le C A t W .
```

Here $C$ and other implicit constants can depend on $`s,d`$. The first estimate follows by subtracting the exact derivative term and using $`1/2\le T_t/U_i\le 2`$. The second follows from the log-input Lipschitz constant $A$ and the change bound $`b(1+4/d)w_{ij}`$ for $`S_i`$ when varying $j$. The same argument holds up to $`2\tau`$.

The derivative upper estimate, after freezing the multipliers and integrating at cap $`A^2`$, gives

```math
\mathbb E h_{A^2}(T_{2t})\le 1+O(A^2t^2 B) \le 1+O(h e^{-h/2}).
```

The [doubling estimate](i20-depend-sparse.md#doubling-time-controls-the-cap-loss) uses $`(1+tS_i)^2/(1+2tS_i)\le1+2t^2b^2`$. Hence $`T_t^2\le e^{h/32}T_{2t}`$ and $`\mathbb E h_A(T_t)^2\le 2e^{h/32}`$. Writing the derivative as $`\sum_i S_i K_i+E_t`$ yields

```math
\mathbb E|E_t|\le O(AtB+rt e^{h/32}/A)=O(rt e^{-7h/32}),\qquad |E_t|\le3brA.
```

The pointwise bound uses $`U_i\le2T_t`$ in the exact derivative. Integrating the expectation and using $`h_A(1)=1-O(1/A)`$ now gives $`\mathbb E h_A(T_t)=1+o(1)`$, uniformly over the time interval. Since $`k_A(T_t)=h_A(T_t)-h_A(T_t)^2/A`$, also $`\mathbb E k_A(T_t)=1+o(1)`$.

An absolute $`O(At)`$ comparison on removing one factor can grow exponentially. Instead, whenever $`U_i/2\le T_t\le2U_i`$,

```math
k_A(U_i)\ge\tfrac12 k_A(T_t).
```

Indeed $`2U_i(A+T_t)^2-T_t(A+U_i)^2=(2U_i-T_t)A^2+2AU_iT_t+U_iT_t(2T_t-U_i)\ge0`$. The freezing error divided by $r$ is at most $`O(At B/r)=o(1)`$. Thus $`\sum_i\mathbb E K_i\ge r/3`$.

### Pay for likelihood tails even at exponential caps

Assume $`L\le R`$, the other case being immediate. From $`\mathbb E e^{-F}=1`$ and $`\mathbb E e^F=e^L`$, taking $`m=L+h/2+6\log r`$ yields

```math
\mathbb E[|F|\mathbf1_{|F|\gt m}]\le2(m+1)e^{-h/2}r^{-6}.
```

Since $`m=O(R)`$ and $`R\tau=h/(8b)`$, the two bounds on $`E_t`$ imply

```math
|\mathbb E F E_t|\le O(mrt e^{-7h/32})+6brA(m+1)e^{-h/2}r^{-6}=o(r).
```

Here and below expectations of products include both factors. The row identity now gives

```math
\frac{d}{dt}\mathbb E[F h_A(T_t)]
=\sum_i\mathbb E[K_i|\Delta_i|]+\mathbb E[F E_t]\ge dr/4
```

for large $h$. The initial value is nonnegative and the terminal value is at most $`2m+o(1)`$ by the cap mean and the tail estimate. Therefore

```math
2L+h+12\log r+o(1)\ge dr\tau/4=\frac{d}{32b}R .
```

Choose $`\sqrt\kappa\le d/(128b)`$, so $`h/R\le\sqrt\kappa`$. The log term is $`o(R)`$ uniformly as $r$ grows. This proves the lower bound with constants independent of $B$, including $`B=0`$. For the complementary bounded range of $h$ the earlier variance argument costs only a fixed factor.

## Upper bound by moving curvature into the tail

Write $`a=5/3`$, $`b_*=11/3`$, $`\nu=(1/2)\log a+(11/40)\log b_*`$ and $`\gamma=\nu-\log a\gt 0`$. Reduce $`\kappa`$ further so $`6\cdot1024\sqrt\kappa\le\gamma/2`$. If $`\ell\ge\kappa r`$, then $`D(r,B)\ge\sqrt\kappa\,r`$. Use independent triple rows with probability $`(1+\pi(u)/4)/8`$, giving $`W=0`$, floor $`3/32`$, absolute contrast $`4\log(5/3)`$ and log maximum ratio $`r\log(5/4)`$ against uniform.

For $`1\le\ell\lt \kappa r`$, put $`H=1024\sqrt{r\ell}`$. Use the [balanced rows and rounded cap](i20-depend-smooth.md#the-fixed-target-and-the-exceptional-set). A center designates an odd word at every triple. Raw weights are $a$ on even words, $`b_*`$ on the designated odd word and one on the other odd words. The row sum is $`8a`$. The raw log score of center $j$ is $`F_j=k\log a+m_j\log b_*`$, with $k$ the even count and $`m_j`$ its match count. Under its own normalized raw product it has mean $`u=r\nu`$.

### Flat center and uniform control of errors

Use the modified taper and score

```math
T(z)=\max\left\{\frac{1024}{H},1-\left(\frac{(|z|-H)_+}{H}\right)^2\right\},\qquad \phi(f)=f+2\log T(f-u)-\frac{(|f-u|-2H)_+}{256}.
```

The taper is $`2/H`$-Lipschitz, since the nonconstant portion extends at most $H$ beyond the flat center. The correction $`\phi(f)-f`$ is nonpositive and $`1/128`$-Lipschitz. In particular $`\phi`$ is increasing. Under the raw product, the variance is at most $r$ and $`T=1`$ for $`|F_j-u|\le H`$. Thus the common tilted normalizer $`Z_*=\sum_x e^{\phi(F_j(x))}`$ is at least $`(8a)^r/2`$, and under the tilted row the probability of $`|F_j-u|\gt 4H`$ is at most $`2e^{-H/128}`$.

Set

```math
K=e^{u+4H+4},\qquad M=\lfloor e^{u-r\log a-6H-8}\rfloor, \qquad f(x)=k\log a+(\log b_*)\min\left\{\max_j m_j,\left\lfloor\frac{\log K-k\log a}{\log b_*}\right\rfloor\right\}.
```

Here $K$ is a weight cap and $M$ counts centers of the target table. The proposal is uniform. The choice of $`\kappa`$ ensures $`M\ge e^{\gamma r/2-8}/2`$ for large $r$. Define $`w=e^{\phi(f)}`$ and $`P=w/Z`$. Before applying $`\phi`$, a row after common scaling has even entries $a$ and odd entries one or $`b_*`$, including ties and clipping, by the [rounded row calculation](i20-depend-scale.md#the-target-and-its-conditional-constraints). The smallest absolute contrast is at least $`\log(1089/625)`$, the atom floor is at least $`3/64`$, and the correction changes the row log range by at most $`1/64`$. Thus the contrast changes by at most $`1/16`$ and the floor drops by a factor at worst $`e^{-1/64}`$. These bounds ensure the required $`s,d`$, and $`w_{ij}\le4`$ everywhere.

Sample independent centers with uniform odd letters. Draw from the tilted row of a uniform index. Require its score within $`4H`$ of $u$ and all competitors below $`u-4H-8`$. Each competitor has conditional expected raw weight $`a^r`$, so by the union bound the expected failure is at most

```math
\epsilon=2e^{-H/128}+e^{-2H}.
```

Fix a list meeting this bound. Every successful output identifies its unique center throughout its two-triple neighborhood, with inactive cap, since each score changes by less than four. Call these outputs good. Their total weight is at least $`(1-\epsilon)M Z_*`$. Everywhere $`w\le\sum_j e^{\phi(F_j)}`$, so $`Z\le M Z_*`$ and $`P(\mathrm{bad})\le2\epsilon`$. Because $`w\le K`$ the log maximum ratio against uniform is at most $`10H+O(1)`$.

### Charge only the active part of the taper

For a good word with winning center $j$ write $`z=F_j-u`$, $`T=T(z)`$. If $`|z|\le H-4`$, all two-block corners lie in the flat part and every mixed difference vanishes. In general, for any pair $`i,l`$,

```math
T^2 w_{il}(x)\le \frac{C_0}{H^2}\,\mathbf1_{|z|\gt H-4},\qquad C_0=4\cdot1032^2 . \qquad (1)
```

If $`T\le1032/H`$ the bound of four suffices. Otherwise all corners have taper strictly above the floor and at least $`T/2`$. They are in the range without outer penalty. The function before imposing the floor is continuously differentiable across the flat edges, with derivative $`2/H^2`$-Lipschitz. For a rectangle of additive log scores with increments of magnitude at most two, write $`a_0,b_0,c_0,d_0`$ for the four taper values, ordered along the two increments. All intermediate scores in the interval between the extreme corners are also above the taper floor. By integrating the derivative difference,

```math
|d_0-b_0-c_0+a_0|\le8/H^2,\qquad |b_0-a_0|,|c_0-a_0|\le4/H .
```

Thus $`|a_0d_0-b_0c_0|\le24/H^2`$ by subtracting the product of the two first differences from $`a_0(d_0-b_0-c_0+a_0)`$. Both products are at least $`T^2/4`$. The mixed difference of the log correction has magnitude at most $`192/(H^2T^2)`$. This proves (1), including rectangles straddling the flat boundary.

On the good set $`w\le e^{F_j}T^2`$. Sum (1) with this weight, enlarge to all raw words for each sender and use $`Z\ge M(8a)^r/4`$. The relevant raw tail obeys

```math
\Pr_{\mathrm{raw}}(|F_j-u|\gt H-4)\le 2e^{-H^2/(8r)}
```

by Hoeffding since the summands have range below two and $`H-4\ge H/2`$. Summing over pairs, including bad words at cost at most four per pair, gives

```math
\mathbb E_P W\le 4 C_0\frac{r^2}{H^2}\exp(-H^2/(8r))+4r^2\epsilon.
```

The first term is at most $`B/2`$ by $`H^2=1024^2r\ell`$, $`\ell\ge1`$ and $`B=er e^{-\ell}`$. For the second term, $`H/128=8\sqrt{r\ell}\ge4\sqrt r+4\ell`$ because $`1\le\ell\le r`$. Consequently $`4r^2\epsilon=o(B)`$ uniformly. This verifies the actual budget without hiding a budget-dependent constant. Together with the maximum ratio bound and the lower argument it proves both orders.

## Checks

The cap proof uses the [previous derivative and comparison checks](i20-depend-sparse.md#scope-and-checks) directly. The tail estimate is the independent bounded-sum form of [Hoeffding’s inequality](https://arxiv.org/pdf/1309.4029#page=2), applied to raw product rows before damping. [Lean](i20-depend-budget.lean) checks the multiplicative comparison for removing a factor and the rectangle determinant estimate given the three difference bounds. Pinned Lean 4.19.0 at trust zero reports standard axioms only. [Exact tests](i20-depend-budget.py) include 14,688 rectangles across flat edges, 2,090 anchors near the floor and 175 cap comparisons up to powers of two with exponent 8,192. The probability bounds, budget choices and asymptotics are handwritten. Rearranging the list for other local constraints or obtaining sharp constants would require additional arguments.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-budget.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-budget.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
