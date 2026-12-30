# A full-box lower bound from the variation left on a fiber

Use [the full balanced model and fiber lemma](fiber.md). No prices are removed. Fix any nonempty added polytope $Q$, any exact physical table of width $r$ in [equation (1)](split.md) and any linear observation $P_0$ of rank at most $cn^2$ for sufficiently small fixed $c$. All these choices can be made before the test. No bound is imposed on the number of vertices or the lift cost of $Q$.

**Author theorem.** On one fiber of $P_0$ there is a finite experiment with simultaneous changes of the core and both wings, with the following conclusion. Fix any translation separately for every tested selector and omitted right label, and offsets admissible as in (19) of [the parent](../common-certificates/weak.md), constant throughout the fiber. Let $d$ be the mean clipped payment at the true unshifted ties specified below. Then
```math
             r(1+d\log^3 n)\ \ge\ c_1 n^3/\log^3 n .                 \qquad (26)
```
The fiber and experiment do not depend on the chosen translations or offsets. They depend on $P_0$ and the split. The direction of the numerical test can be chosen after seeing the system.

In particular put
```math
 \Delta_Q(P_0)=\sup_{y\in P_0K}\ \min_{z\in Q}\space
   \ \max_{\substack{w\in K\\ P_0w=y}}\big(h_Q(w)-w\cdot z\big).
                                                                         \qquad (27)
```
The same bound holds with $d$ replaced by $\Delta_Q(P_0)$. At width $O(D\log D)$ **every** such observation leaves at least $\Omega(n/\log^7 n)$ error on some fiber, even when the translation is optimized after being given its value. A uniform error $o(n/\log^7 n)$ forces a gain over counting. A bounded error gives $\Omega(n^3/\log^6 n)$ width.

If the direction space of the addition, restricted to the price differences, has rank at most $cn^2$, take $P_0$ to read a basis of these directions on price differences. On each fiber all differences of added evaluations are then constant, including ties, so there is a common optimizer. This proves
```math
               r=\Omega(n^3/\log^3 n) .                              \qquad (28)
```
It applies to every redesign meeting this rank bound regardless of scaling. More generally, if all points of $Q$ are within distance $b$ of one affine space of dimension at most this rank, in the seminorm $`\|v\|=\sup_{w,w'\in K}|(w-w')\cdot v|`$, then $\Delta_Q(P_0)\le2b$ for the observation of its directions. Indeed take an optimizer at any one price of a fiber and compare it with any competitor at another. The change of their difference is at most $2b$. Neither the coordinates nor the diameter inside the affine space need be bounded across designs.

## The experiment and the precise residual

Choose the blocks and the common cell $E$ in (21), uniformly sampled, independent of the selector symbols. At each of the $T=\Theta(n)$ retained selectors choose $A_i$ empty with probability one half, otherwise a uniform subset of the $s$ active left labels. Pay each active edge to the right on rows of $A_i$ and left elsewhere. Use any of the simultaneous completions from (25), once per price. Repeated prices can use the same row vector. For each selector use the word with just that selector and payload $S$ in its active left set and all its active rights except $j$. Denote its actual fixed column at the chosen translation $`z_{ij}`$ by $g(i,S,j)$. Require $g(i,S,j)\ge o(i,j)\ge0$ simultaneously on at least three quarters of the subsets for each pair. Define
```math
 \begin{aligned}
 b_\ell(i,S,j)&=(g_\ell(i,S,j)-o_\ell(i,j))_+ ,\\[0pt]
 R_{ij}&=\sum_\ell f_\ell b_\ell(i,A_i,j),\qquad\space
 d=\mathbb E\frac1{Ts}\sum_{i,j}R_{ij}.
 \end{aligned}
```
The **original** word loss is zero at $S=A_i$ at all pairs, including empty choices. Consequently $`R_{ij}\le h_Q(w)-w\cdot z_{ij}`$. For the shift $`D_{ij}=h_Q(w)-w\cdot z_{ij}-f\cdot o(i,j)`$ one also has $`D_{ij}\le R_{ij}`$. These give (27)'s implication from (26). We use the actual hit payment even at the empty choice, the convention of [the binary mean test (25)](../dense-mixtures/mean.md). With zero offsets and a common translation it equals the added gap. With arbitrary offsets the version using $`(D_{ij})_+`$ instead at the special half of empty choices also works by using [the adaptive upper sets](../common-certificates/weak.md) as explained below.

## Why the cell still gives a numerical bound

We spell out the changes to [dense contrasts (20)–(24)](../dense-mixtures/contrast.md) and [the mean estimate (25)–(27)](../dense-mixtures/mean.md) at `663628d156324a360a8616f0441af114a80999f9`. The earlier proofs use the same ordinary block at all selectors and exact signs. Here the ordinary blocks differ, the weight cell is common, the entries have constant-sized errors and arbitrary complementary totals can be different at every sample.

Assume $r\le n^3$ and $d\le s/64$, since $r=\Omega(n^2)$ already follows from the full box by [the counting argument](../common-certificates/control.md). Write $\delta_0=\delta/2$ and $`K_0=\ln(2^{20}rs(2+Ts)/\delta_0)`$. Keep tuples with conditional mean residual at most $s/2$, omitting probability at most $2d/s$. At a kept tuple take the signs in $E$ where $`\sum_{ij}R_{ij}\le Ts^2`$. Their conditional probability is at least one half. Use the uniform law there. This retained sign set has entropy at least $h-0.005s^2-1$ **bits**. The $s^2$ signs in each ordinary block therefore have entropy at least $0.99s^2$ by subtracting at most $h-s^2$ for the others. No independence within the cell is needed.

At a special empty selector $i$ and on the specified unclipped subsets, the identity is
```math
 \sum_\ell f_\ell b_\ell(i,S,j)\space
    =\sum_{a\in S}(1+\delta_0\sigma_{aj}+e_{aj})+D_{ij}.              \qquad (29)
```
Only its own block appears. Index its sign positions in column order. Use the centered innovations $`\xi_u=\sigma_u-\mathbb E(\sigma_u\mid\text{preceding block signs})`$. Their correlations with earlier signs vanish. As in the contrast proof, the diagonal entries of $\mathbb E[\xi\sigma^\top]$ are at least $1/2$ except at fewer than $s^2/16$ positions by the binary entropy deficit bound. At least half the columns have at most $s/8$ bad positions. The reverse conditioning exponential moment proof still gives
```math
     \left\|\mathbb E(f_\ell\xi)/m_\ell\right\|^2\le 2K_0
```
for rows whose mean $m_\ell$ on this cell is at least $`e^{-K_0}`$ times their positive maximum. This works for each selector separately even if $f_\ell$ depends on every sign and completion. Call these rows heavy. All means and maxima are on the **same cell for the entire tuple**, in particular the unnormalized $m_\ell$ is shared by every selector.

Take $`\tau=\delta_0/(65536\sqrt{K_0})`$, $J_0=2K_0/\tau^2$, $L_0=4rJ_0/s$ and $`\gamma=\delta_0/(2^{18}K_0L_0)`$. An informative row is heavy with norm at least $\tau$ on that sign column. For a fixed selector a row is informative at most $J_0$ times by the squared norm bound. At least $s/4$ columns have both a good diagonal count and at most $L_0$ informative rows. Restrict further to pairs with mean $`R_{ij}\le s`$ in the cell. In expectation there are $\Omega(Ts)$ such special empty pairs, since before omissions there are $Ts/2$ special pairs in expectation, and the lower estimate after omissions is
```math
          (T/2-2Td/s)s/4-2Tsd/s .
```

Here is the subset count at each retained pair. Normalize each nonzero row by its maximum. Divide (29) by $s$. Positivity bounds its rescaled coefficients by $2+Ts$ and the total mass by three, where masses are $`\beta_{\ell,S,j}=m_\ell b_\ell(i,S,j)/s`$ using the original means. Correlating with the $s$ innovations of column $j$ and subtracting the shift independent of $S$ gives the upper triangular response of (24) of the contrast proof, plus a perturbation. Entrywise control alone on an arbitrary query would be too weak at the fixed scale of (21). We control it on most queries as follows.

Let $\xi^j$ denote the innovation vector on this column. For each active left label put $`u_a=\mathbb E[e_{aj}\xi^j]`$ on the cell. Since these innovations are orthogonal and have second moments at most one, $`\|u_a\|_2\le 2^{-20}\delta`$ by Bessel's inequality, even for errors depending on the whole sign matrix. Write the perturbation as its constant part $`(2s)^{-1}\sum_a u_a`$, which we subtract together with the other shift, plus
```math
        D(S)=s^{-1}\sum_a(\mathbf1\{a\in S\}-1/2)u_a,\qquad\space
        \mathbb E_S\|D(S)\|_2^2\le 2^{-40}\delta^2/(4s).             \qquad (30)
```
Independence here is only that of a fresh uniform **query** $S$. By Markov the norm exceeds $\delta_0/(1024\sqrt s)$ on at most $`2^{-20}`$ of the subsets. Thus the numerical perturbation remains affordable on more than half the subsets simultaneously with the clipping requirement.

As in the mean estimate take $k_0=\lfloor s/(256K_0)\rfloor$. If at most $k_0$ informative coefficients have mass at least $\gamma$, record those masses rounded down in steps of $`\delta_0/(4096s^2\sqrt{2K_0})`$. Drop light rows at error at most $`2r(2+Ts)e^{-K_0}\sqrt s`$. Approximate the other heavy, noninformative terms by three times a mean of $k_0$ samples with zero available, at error at most $`3\tau/\sqrt{k_0}`$. Approximate the remaining informative terms by a second such mean scaled by $L_0\gamma$, at error at most $`L_0\gamma\sqrt{2K_0/k_0}`$. These sample estimates follow by expanding the mean squared error. Here $k_0\ge s/(512K_0)$ for large $n$. Including rounding and the new perturbation the error is below $\delta_0/(64\sqrt s)$. The rounded list and both sample lists have at most $\exp(7K_0k_0)$ possibilities by [the alphabet count](../dense-mixtures/mean.md#retain-coefficients-above-a-common-threshold).

Specify also the bits at the bad diagonal positions and the positions and bits of the at most $s/256$ errors of magnitude at least $\delta_0/(4s)$. As in the reverse triangular count this gives at most $`2^{s/4}`$ further choices. Later bits determine the two predictions at each remaining position, separated by at least $\delta_0/(2s)$. Thus at most $`2^{s/2}`$ subsets admit the short description. Since the identity holds on three quarters and the perturbation removes at most another $`2^{-20}`$ fraction, uniform $S$ requires an expected $\Omega(s/K_0)$ informative terms of mass at least $\gamma$.

## One charge across selectors

For every row use the fixed weak order of $\max_j b_\ell(i,S,j)$ on all tested selectors and their subsets. At a kept tuple take its upper level set
```math
        B_\ell=\{(i,S):m_\ell\max_j b_\ell(i,S,j)\ge s\gamma\},
```
empty on omitted tuples. The threshold is the same for all selectors. For each row let $U_\ell$ be the sum of the subset probabilities over selectors and let $J_\ell$ count hits at $A_i$ only at the nonspecial choices. Divide the subset count by $J_0$ for reuse across right labels at each selector. The resulting estimates are
```math
 \sum_\ell\mathbb E U_\ell\ge c_2 T s^2/K_0^3,\qquad\space
 \sum_\ell\mathbb E J_\ell\le 2Tsd/(s\gamma).
```
The second inequality adds hit masses at the true ties, using the cell probability at least one half. For the first, the norm accounting did not divide by the number of selectors. Reuse there is bounded instead by [the fixed-order case of (21)](../common-certificates/weak.md#adaptive-upper-sets), giving $\mathbb E U_\ell\le8\mathbb E J_\ell+8\ln3$ even though the threshold depends on the tuple. This uses independent prior symbols, including the special empty indicator, and counts every physical row just once. Since $1/\gamma=O(rK_0^3/s)$, the estimates prove (26). Using only the positive shift at the special choices works throughout, because (29) needs only an upper bound there and hits were counted exclusively at nonspecial choices.
