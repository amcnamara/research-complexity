# A residual bound with adaptive weak orders

This strengthens the information test for **fixed physical columns**. It builds on [the clipped comparison (25)–(27)](../dense-mixtures/mean.md) at `663628d156324a360a8616f0441af114a80999f9`. That result uses losing translations chosen before the signs and the logarithm of the number of possible weak orders. Here costs are conditional entropies. The translation can change with the weights and tuple. We charge that freedom and use the same threshold across cells of different sizes. No count or width hypothesis is imposed on the negative polytope.

## Permitted readings

Take [the fractional experiment (8)](entropy.md) in [one physical table (2)](features.md) of width $r$. In particular $r\ge pq$ on these tests. Use one fixed translation, take all stars, and subtract the column for $S=\varnothing$ from the singleton columns at one selector. By (8) the resulting functions are the independent entries of $X$ plus constants, linearly independent by variation on the product. If the physical witness is a lift, choose one fixed preimage per column.

Select a finite label $\Gamma$ at each sampled price. Each label specifies, separately for every $i,j$, a translation $z$ and offsets $o_\ell\ge0$ independent of $S$. Let $g_\ell(i,S,j,z)$ denote the fixed column entry for the corresponding word at this translation. Require $g_\ell\ge o_\ell$ simultaneously for all rows on at least three quarters of the subsets $S$ for this pair. Set
```math
 b_\ell(i,S,j)=(g_\ell(i,S,j,z)-o_\ell)_+,\qquad\space
 G_\ell(i,S)=\max_j b_\ell(i,S,j).
```
These quantities depend on the label. Let $W_\ell$ be the weak order with ties of the entire array $G_\ell$. No zero reference is required. For the common price row $f$ put
```math
 \begin{aligned}
  D_{ij}&=h_Q(w)-w\cdot z-\sum_\ell f_\ell o_\ell,\\[0pt]
  R_{ij}&=\begin{cases}
       (D_{ij})_+ & A_i=\star,\\[0pt]
       \sum_\ell f_\ell b_\ell(i,A_i,j)&A_i\ne\star ,
       \end{cases}\\[0pt]
  d&=\mathbb E\frac1{tq}\sum_{ij} R_{ij}.
 \end{aligned}
```
The residual is bounded by the actual added deficit. For a nonstar this follows from the true zero at $A_i$ and the entrywise decrease by clipping after nonnegative offsets. At a star a negative common shift causes no problem. On the specified three quarters of queries the clipped sum equals $`L_{i,S,j}+D_{ij}`$, by the actual fixed columns. A separately paid addition can be stripped when its entries are independent of $S$. At a common winning translation with zero offsets one has $d=0$. Taking a label that reveals the entire matrix can also be expensive.

Write
```math
 \begin{aligned}
 h&=pq,\qquad H=\mathcal H(\Gamma\mid A),\qquad a_0=(H+\ln2)/h,\\[0pt]
 R_{\rm w}&=r+\sum_\ell\mathcal I(A;W_\ell\mid X),\qquad\space
 K=\ln(2^{20}rp(2+tq)L/\delta).
 \end{aligned}
```

**Author bound.** On the $L$-level distribution in [the joint estimate](entropy.md), or the continuous uniform experiment there with any auxiliary $L\ge2$,
```math
 R_{\rm w}+C\frac{t r K^3 d}{p\delta^3} e^{3a_0}
   \ \ge\ c\frac{\delta^2 t h}{K^3}
              \left(e^{-2a_0}-C e^{-t/18}-C/L^2\right).               \qquad (19)
```
Here and below $c,C$ can be adjusted by absolute constant factors. On the continuum assume measurable labels and residuals. In particular for balanced tested sizes of order $s$, polynomial $r$, fixed contrast, $H=O(h)$ and continuous weights or a growing polynomial grid,
```math
           R_{\rm w}+O(r d\log^3 s)=\Omega(s^3/\log^3 s).             \qquad (20)
```
In [the low-cost family](control.md), $r=O(s^\omega\log s)$ implies $`d=\Omega(s^{3-\omega}/\log^7 s)`$ for any such readings with $`R_{\rm w}=o(s^3/\log^3 s)`$. For example translations and admissible offsets fixed by pair across **all** tuples and weights have $H=0$ and $`R_{\rm w}=r`$. This conclusion holds for every eligible refactorization. In contrast the physical translations in [the separated control](fixed.md) give zero residual and zero conditional weak order information by spending the weight entropy. The old binary sign estimate remains useful at two levels when the error term in (19) is too large.

## Adaptive upper sets

For an arbitrary weak order of $(i,S)$, take any upper level set $B$, allowing the empty set. Its mass and hit count are
```math
       U(B)=\sum_i\Pr_S[(i,S)\in B],\qquad\space
       J(B,A)=\#\{i:A_i\ne\star,\ (i,A_i)\in B\},
```
where the mass uses a uniform subset at each selector. For that **fixed** order put $T(A)=\max_B(U(B)/8-J(B,A))$. For $x\ge0$ the event $T\gt x$ with a maximizing set having $j$ hits implies at most $j$ hits on the smallest upper set of mass greater than $8(x+j)$, by nesting. Skip this case if no such set exists. Against the prior of independent selector choices a fixed set of mass $u$ has $`\mathbb E e^{-J}\le\exp(-(1-e^{-1})u/2)`$ by independence. Thus
```math
       \Pr[T\gt x]\le\sum_{j\ge0} e^{j-4(1-e^{-1})(x+j)}
                     \le 2e^{-2x},\qquad \mathbb E e^T\le3 .
```
Now allow the order $W$ and the level to adapt to the entire observation. Condition on $X$ and the order. Relative entropy from the prior on $A$ bounds the posterior expectation of $T$ minus $\ln3$, by nonnegativity of relative entropy to the prior tilted proportionally to $e^T$. Average to obtain
```math
   \mathbb E U(B)\le 8\mathbb E J(B,A)+8\mathcal I(A;W\mid X)+8\ln3 .  \qquad (21)
```
The threshold may depend on information beyond the weak order. Its possible numerical values are not counted.

## Cells with a common clipped shift

First use a finite grid. Append the bit $`\mathbf1\{\sum R_{ij}\le tqp\}`$ to the label and call its one-cells kept. The probability of dropping a sample is at most $d/p$. At fixed tuple the cells partition the grid. Their surprise per entry $`a_E=\ln(L^h/|E|)/h`$ has mean at most $a_0$ over the sampled cells, including dropped ones. Work on a kept cell with the uniform law. At a star pair $i,j$ use the subset argument if $`\mathbb E_E R_{ij}\le p`$. Such a pair will be called eligible.

On the three quarters of unclipped subsets divide the identity by $p$ as in (8). After normalizing each active row function to have maximum one on the cell, coefficients are bounded by $2+tq$ pointwise by evaluation at a maximum, and their sum weighted by the means is at most three for eligible pairs. The triangular correlation calculation gains only the vector $`\mathbb E_E[D_{ij}\xi]/p`$ independent of $S$. Subtract that vector in the recovery count. In the original units a single term's mass is $`\beta_{\ell,S,j}=m_\ell b_\ell(i,S,j)/p`$ with $m_\ell=\mathbb E_E f_\ell$ the **original** mean.

For each column $j$ use exactly the maximizing rank $k_j$, kept positions and $\gamma_j$ of the [cell estimate (11)](entropy.md), skipping columns there with insufficient entropy. Use the new $K$ above, with normalized means for the heavy cutoff $`e^{-K}`$. An informative row is heavy with selected norm at least $\gamma_j/(65536\sqrt K)$. If $N_j$ is their count, the full norm bound gives
```math
                   \sum_j N_j\gamma_j^2\le 2^{33}rK^2 .                \qquad (22)
```
Use the **same** mass threshold on every cell,
```math
             \theta=2^{-100}\frac{q\delta^3 e^{-3a_0}}{rK^3}.
```
Discard a column if $`N_j\theta\gt2^{-18}\gamma_j/K`$. On the discarded columns (22) gives $`\sum\gamma_j^3\le 2^{-49}q\delta^3 e^{-3a_0}`$. Hölder therefore bounds the loss in $\sum k_j\gamma_j^2$ by $`2^{-32} h\delta^2 e^{-2a_0}`$. For comparison the geometric mean estimate in (11) before this discard is at least
```math
     h\delta^2\left(\frac{e^{-2a_E}}{16\mathrm e^5}
                         -\frac{1}{16L^2}\right).
```
The common threshold avoids any assumption about where high residuals occur relative to small cells.

## Large masses at the eligible pairs

Fix an eligible pair on a surviving column. For uniform $S$ at least $\Omega(k_j/K)$ informative rows in expectation have $`\beta_{\ell,S,j}\ge\theta`$. Here are details for the threshold change in [the parent recovery count](../dense-mixtures/mean.md). Write $k=k_j$, $\gamma=\gamma_j$, $k_0=\lfloor k/(256K)\rfloor$.

* Light rows cost at most $`(2+tq)r e^{-K}\sqrt k`$ in norm. If at most $k_0$ large informative terms occur, round their masses in $[0,3]$ down to multiples of $`\gamma/(4096k^2\sqrt{2K})`$. This costs at most $\gamma/(4096\sqrt k)$.
* The other heavy noninformative terms have total mass at most three and norm per vector below $\gamma/(65536\sqrt K)$. Approximate their contribution by three times the mean of $k_0$ samples, with zero available. The informative terms below threshold have total mass at most $`2^{-18}\gamma/K`$ and norm per vector at most $`\sqrt{2K}`$. Use a second such list with multiplier $`2^{-18}\gamma/K`$. For a convex combination of vectors of norm at most $M$, the expected squared error of the sample mean is at most $M^2/k_0$ by expansion. Since $k_0\ge k/(512K)$ when positive, suitable lists have respective errors at most $\gamma/(512\sqrt k)$ and $\gamma/(8192\sqrt k)$. When $k_0=0$ use zero in both estimates, with $k\lt256K$.
* Total norm error is below $\gamma/(64\sqrt k)$. The rounded alphabet per term is at most $`1+r(1+12288k^2\sqrt{2K}/\gamma)\le e^{5K}`$ and each sample alphabet has size at most $r+1\le e^K$. Condition on the subset bits outside the selected positions and subtract the known shifts. The same reverse recovery through the triangular matrix as in (11) permits at most $`e^{7Kk_0}2^{k/8}\le2^{k/2}`$ choices among $2^k$ for a short list. Averaging outside bits and removing the quarter where equality may fail still leaves a fraction at least $`3/4-2^{-1/2}\gt0`$ with more than $k_0$ large terms. This includes $k=1$.

On kept cells use $`B_\ell=\{(i,S):m_\ell G_\ell(i,S)\ge p\theta\}`$, empty on dropped cells. A large informative term charges its selected squared norm to an entry of this upper set. The charge per row at a fixed query within a selector is at most $2K$ across columns. Thus the mass sum is bounded below by an absolute constant times $`K^{-3}`$ times the expected sum of $k_j\gamma_j^2$ over surviving eligible star pairs. For that expectation use Jensen on $a_E$ and at least $t/3$ stars outside probability $`e^{-t/18}`$. Dropped samples cost probability at most $d/p$. On kept cells at most $tq d/p$ pairs in expectation fail the conditional mean test, with weight per pair at most $p\delta^2$. Using the preceding discard bound gives
```math
 \sum_\ell\mathbb E U(B_\ell)\ge c\frac{\delta^2th}{K^3}
      \left(e^{-2a_0}-C(e^{-t/18}+L^{-2}+d/p)\right).
```
Indeed the leading coefficient before absolute constant reduction can use $`1/(48\mathrm e^5)-2^{-32}\gt0`$ from the two estimates on the column sums.

Every nonstar hit requires mass at least $\theta$ for some $j$ at the corresponding tie. Summing those masses on kept cells gives
```math
                \sum_\ell\mathbb E J(B_\ell,A)\le t q d/(p\theta).
```
Now (21) proves (19), absorbing the $d/p$ error into the residual term by $r\ge pq$. For continuous uniform weights repeat the calculation conditional on fractional offsets in the grid intervals as after (12), keeping the **same global** $a_0$ in the mass threshold. Average before Jensen, since the mean surprise over all conditional experiments is still at most $a_0$. Only label and residual statistics require integration. This proves the claimed version.
