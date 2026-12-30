# A common baseline, net rank and separated winners

These proofs concern the three statements about independent prices in [paired-chains](../paired-chains/reuse.md).

Take $`B\ge2`$ and $`m,h,p\ge1`$ integral. Block $`s=2,\ldots,B`$ has $`k_s=(s-1)m`$ modes. Let $`M=\sum_s k_s`$, $`T=hp^2`$ and $`L=(B-1)T`$. The output is

```math
 f(w)=\max\left(0,\max_\alpha\left[
 b_\alpha+\sum_{e=1}^h\max_{0\le i,j\le p}
 (X_{\alpha e i}+Y_{\alpha e j}+C_{s(\alpha)eij})\right]\right).
```

All real entries with positive indices are independent. A private entry at zero and a table entry on either axis are fixed at zero. All modes of a block see the **same** table for each $e$.

## (i) Common open cells and the switched matrix

**Bias removal.** Fix any direction $w$ and scale the original inputs to $`tw`$ with $`t\gt0`$. Divide every value by $t$. The raw linear terms remain unchanged, and each bias becomes its original value divided by $t$. Induction along the physical graph gives convergence to the evaluation with biases removed, since positive part commutes with positive scaling and is continuous. The output differs from $`f(w)`$ by at most $`K/t`$ after division, using positive homogeneity and the all-input absolute error bound $K$. This proves exactness with the original gate labels. Every branch claim below concerns the resulting graph.

**Fixed translations.** Start in the open box of radius $`1/4`$ in each coordinate about $`b=-1`$, $`X=Y=-3`$, $`C=0`$. At the baseline every inner winner is the zero pair, and the outer zero wins strictly. For each $`v=(\alpha,e,i,j)`$ with positive indices add exactly $5$ to the two indicated private entries. The desired joint score exceeds $`13/4`$. A single raised entry on an axis scores below $`9/4`$. Pairing a raised entry with an unraised one scores below $`-1/4`$. The selected mode wins even after its offset. Every other mode and pair index still chooses both zeros. The change of the table gradient is the positive coordinate row indexed by $`(s(\alpha),e,i,j)`$.

Scale the whole box and **all** translations by the same sufficiently small positive factor. For every physical gap and every translation including zero, compose the continuous gap with the translation on the baseline box. Process this finite list by successively shrinking the current nonempty open set. If the next function takes a positive value there, intersect with its positive set. Otherwise do the same with its negative set if possible. If neither is possible, the function vanishes throughout. All earlier choices persist. This gives an open set of simultaneous baselines, even when no choice avoids every zero. Each translate is open in the full input space. Select any point of the final set and use its translates. A gap identically zero locally has zero derivative. Choose a fixed bit for each baseline tie and copy the baseline bit at every persistent probe tie.

**One dual evaluation.** Write $`s'=Uw+Nh'`$, $`h'=[s']_+`$, $`f=l^\top w+o^\top h'`$ with $N$ strictly lower triangular in physical order. Fix one table direction. Write $d$ for its direct gap input vector and $c$ for its direct output derivative. Let $`D_z`$ denote diagonal multiplication by $z$. For one probe write $`u=u^v`$ and solve the triangular system $`a=o+N^\top D_u a`$ backwards. For any proposed vector $y$ of hinge slopes, substitution gives

```math
 c+o^\top y
 = c + a^\top D_u d + a^\top\bigl(y-D_u(d+Ny)\bigr).
```

Use this same identity twice. At the probe the last term vanishes. At the baseline $`d+Ny`$ is the gap slope $`Sx`$ in the chosen table direction $x$, and $`y=D_t Sx`$ for baseline bits $t$. Subtracting gives

```math
 J_{v,*}x=(a^v)^\top (D_{u^v}-D_t)Sx,\qquad
 Z_{vg}=a^v_g(u^v_g-t_g),\qquad J=ZS.
```

All shared paths use one signed adjoint per physical gate. Direct input skips appear in $d$ and $c$. A baseline tie has zero row in $S$, and a probe tie contributes zero by the bit convention.

## (ii) Incidences and asymptotic dimension

**All gate subsets.** Fix any choices satisfying (i), then any gate set $H$. Use the row space $`U_H`$ of the actual product $`Z_{*,H}S_{H,*}`$. Let $`E_s`$ be the coordinate space on the $T$ table columns of block $s$. For mode $`\alpha`$ of this block let $`F_\alpha`$ consist of gates outside $H$ for which $`Z_{vg}S_{g,*}\ne0`$ on at least one of its probes. Write $`V_\alpha`$ for the span of their baseline rows. The identity in (i) expresses every coordinate basis vector of $`E_s`$ as an element of $`U_H+V_\alpha`$. Therefore

```math
 T-\dim(U_H\cap E_s)
 = \dim(U_H+E_s)-\dim U_H
 \le \dim V_\alpha \le \lvert F_\alpha\rvert.
```

Sum over modes. Each gate outside $H$ occurs once per contributing mode, exactly $`d_g`$ times. This proves

```math
 \sum_{s=2}^B k_s\bigl(T-\dim(U_H\cap E_s)\bigr)\le\sum_{g\notin H}d_g .
```

Using the span of all individual rows inside $H$ in place of the product could hide cancellation and weaken this test.

**A finite bound for loss on the smallest blocks.** Put $`q=B-1`$, $`x_j=T-\dim(U_H\cap E_{j+1})`$ and $`R_j=\sum_{i=1}^j x_i`$, starting at $`R_0=0`$. The increment of the quadratic $`R(R+T)`$ is bounded by

```math
 R_j(R_j+T)-R_{j-1}(R_{j-1}+T)
 =x_j(2R_{j-1}+x_j+T)\le 2jT x_j .
```

Here $`R_{j-1}\le(j-1)T`$ and $`x_j\le T`$. Equality holds throughout if the missing dimensions fill an initial segment of whole blocks and vanish elsewhere. Summing and using $`k_{j+1}=jm`$ gives, for $`H=\{g:d_g\gt r\}`$ with any real $`r\ge0`$,

```math
 mR_q(R_q+T)\le 2T\sum_{g\notin H}d_g\le 2TGr,\qquad
 \left(\frac{R_q}{L}\right)^2\le\frac{2Gr}{m q^2 T}.
```

With $`B=\ell=\lceil\log_2 n\rceil`$, $`m=\Theta(n/\ell)`$, $`h=\Theta(\ell^3)`$ and $`p=\Theta(n/\ell^5)`$ we have $`T=\Theta(n^2/\ell^7)`$ and $`m q^2 T=\Theta(n^3/\ell^6)`$. For $`G=O(n^2\log n)`$ and every nonnegative $`r=o(n/\ell^7)`$, the numerator is $`o(n^3/\ell^6)`$. Thus

```math
 \sum_s\dim(U_H\cap E_s)=L-R_q=(1-o(1))L .
```

At zero threshold the deficit vanishes exactly. The estimate allows the choices of circuit, cells and threshold to vary with $n$.

## (iii) Terminal reduction

Set $`h=1`$ and every offset to zero. For each $`v=(\alpha,i,j)`$ put one entry of height $`\delta\gt0`$ in each group at $`(\alpha,i)`$, $`(\alpha,j)`$ and $`(s(\alpha),i,j)`$, respectively. All other entries are zero. Choose one scale small enough that the full finite grid of single markers is in the exact neighborhood. At each compatible triple the value is $`3\delta`$. Every incompatible triple has value at most $`2\delta`$ since even one axis choice misses the table marker.

If two compatible triples differ in their first group, exchange that group. Each remaining private marker identifies its mode and the table marker specifies the required first index, so both new triples are incompatible. If the first groups coincide, the second groups differ. Exchange those instead. The first marker and the table determine the required second marker. This covers different modes sharing **the very same table entry**.

A reachable alternative $`A_j(X)+B_j(Y)+R_j(C)`$ is bounded above by the output at every grid point. The sum of its two evaluations is invariant under either exchange. Attainment at both original points would require a sum of $`6\delta`$ but the crossed sum is at most $`4\delta`$. Choose an attaining alternative for each original point, possible for a finite maximum. These choices are injective, even allowing arbitrary functions and ties. Hence at least $`Mp^2`$ distinct alternatives occur.

Retain only vertices reaching the root of the terminal maximum graph. With $a$ alternatives and $g$ physical binary maxima, the root and the two input slots of each maximum together name every vertex at least once. Thus $`a+g\le1+2g`$ and $`g\ge Mp^2-1`$. Fan-out, repeated children and a root that is a single leaf are allowed. This proof uses the terminal maximum structure to bound every alternative on every crossed input. Signed combinations after joint maxima lack that guarantee.
