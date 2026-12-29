# Where the logarithms disappear

Use [the fixed comparison and count receiver](order.md), [the hard grid](spread.md) with all three lower premises and [the matching restriction](tiles.md). Consider the continuum of real charges indexed by fixed $`\alpha\ge0`$,

```math
 F(t)=1+t(1+\log_2(1+t))^\alpha,\qquad
               D(x)\ge F(b(x)/M),\quad D(y)=0. \qquad (1)
```

The charge includes the requested integer bound. It also tests how little extra growth suffices to avoid a selector loss. First comes a sufficient law condition on the full problem. Then we determine the sharp order of the number of settings one slot must serve under (1). The latter is a matched result on a restriction and a necessary condition on the full problem.

## Convex charges with a physical budget

Put $G=16g$. Use [the positive trials and their prices](toll.md#test-class-and-quantifiers) including the shared DAG and the zero trial. Take any nondecreasing convex $`\Phi\ge1`$ on $[0,G]$ with bounded one-sided derivatives. For (1) take $`\Phi(t)=F(1+4t)`$. Convexity follows by differentiation. For $`\alpha\gt 0`$ the sign of the second derivative of the nonconstant term of $F$ at $`t\gt 0`$ is the sign of $`(2+t)(\ln 2+\ln(1+t))+(\alpha-1)t`$, positive since $`(2+t)\ln(1+t)\ge t`$. Put

```math
 \beta(u)=\min_{0\le t\le G}(\Phi(t)-ut),
 \qquad 0\le u\le \Phi'_-(G).
```

For each pair of laws $`\mu,\nu`$ on the two signs and **every** choice of slopes $`u_x`$ in this interval require a trial satisfying

```math
 P(\mu D_i-2\nu D_i)-G\mu(u B_i)\ge c_i\mu(\beta(u)). \qquad (2)
```

Exactly as in [the quadratic conversion](toll.md#one-common-mixture), this is equivalent to one mixture of the thinned trials satisfying

```math
           P(p_x-2p_y)\ge\Phi(Gq_x)
                   \quad\text{for all }x\in X,\ y\in Y. \qquad (3)
```

Indeed use the same minimax proof with coordinates $(x,y,u)$ and subtract the affine minorant $`\beta(u)+uG B_i(x)/c_i`$ from the thinned hit payoff. The function $`\beta`$ is concave as a minimum of affine functions. Replacing slopes by their conditional means given $x$ increases the expected required intercept, so (2) suffices. Each point of the graph has a supporting slope from the allowed interval, including at the endpoints. This proves (3). The converse follows by averaging the minorants. When the mean intercept is nonpositive use the null trial. Otherwise least-cost representatives suffice as before.

The [same sampling and two counters](toll.md#compress-the-sampled-list-to-linear-length) give $T=16P$, price $`o(P^8)`$, equality on negatives and

```math
 b/M\le1+4Gq_x,\qquad D\ge4\Phi(Gq_x)-1 .
```

This proves (1) for the indicated choice. All laws and slopes must be handled with the same shared DAG and size bounds, though the added gates and trial can vary. These are sufficient conditions and remain unproved for all residual laws.

## Level count

Let $`J_g=\lceil\log_2 g\rceil`$. In the dyadic band $`[2^j M,2^{j+1} M)`$, disjoint conflict intervals from a bank satisfying (1) have successive left endpoints separated by at least $`2^j(1+j)^\alpha`$. Indeed each begins at a positive veto count and ends at a negative count at least the positive upper count. With the $M$ earlier endpoints this gives

```math
 O_\alpha\left(M \sum_{j=1}^{J_g}j^{-\alpha}\right)
       = O_\alpha\left(M\left(1+\int_0^g\frac{dt}{F(t)}\right)\right). \qquad (4)
```

There are only $`O(1+J_g)`$ additive rounding errors when $T=O(P)$. Integrating over dyadic bands gives the equivalence. Thus the [single fused selector](order.md#full-decision-at-the-literal-price), including $`m_0`$ regional levels at $`k_0`$ original NOTs, takes at most

```math
 \ell-\log_2 g+
 \begin{cases}
  (1-\alpha)\log_2\log_2 g & 0\le\alpha\lt 1,\\[0pt]
  \log_2\log_2\log_2 g & \alpha=1,\\[0pt]
  0 & \alpha\gt 1
 \end{cases}
 + O_\alpha(1)
```

NOTs. In particular **any fixed** $`\alpha\gt 1`$ suffices for the endpoint at $`g=\ell`$ and the midpoint at $`g=\sqrt\ell`$. At $`\alpha=1`$ multiply $`\sqrt\ell`$ by $`\log_2 L`$ for the midpoint. At $`\alpha\lt 1`$ the corresponding factor is $`L^{1-\alpha}`$. Every divergent $g$ gives an unbounded conditional gain. The fixed degree, subsequence and raw-access qualifications are the same as for [the original charge](toll.md#compress-the-sampled-list-to-linear-length). The grid statements below concern (1) itself and need no law assumption (2).

## A second scale imposed by the data path

Let $`h=\Theta(P/\ell)`$, $`R=\prod_{i=1}^d r_i`$, $k=d+1$ as in [the grid bound](spread.md#quantifiers-and-bounds), with $`d\ge1`$ fixed. Take $`h\le M`$. Define

```math
 J=\begin{cases}
 J_g & 0\le\alpha\le1,\\[0pt]
 \min\{J_g,\lceil(M/h)^{1/(\alpha-1)}\rceil\} & \alpha\gt 1,
 \end{cases}
 \qquad W_j=\sum_{i=1}^j i^{-\alpha/k}.
```

With probability $1-o(1)$ on that path, at least $`\Omega_{\alpha,k}(h)`$ slots of any polynomial-size bank with $O(P)$ slots satisfying (1) must each hit at some data setting on at least

```math
                  \Omega_{\alpha,k}\left(\frac{Rh}{M W_J^k}\right) \qquad (5)
```

control vectors. Take the block constant for the fixed polynomial degree. Constants in (5) can also depend on fixed size constants. There is a matching upper bound for **all** slots on the stated restriction. At $`g=\ell`$ the fraction in (5) stays bounded away from zero for every $`\alpha\gt 1`$, even when $`\sum_i i^{-\alpha/k}`$ diverges. Ignoring the data direction in the calculation would miss that fact.

To see the extra cutoff, work on [the simultaneous event](spread.md#a-hard-product-inside-the-controls) of at most one hit per slot per control vector. In the increasing data direction every upper already one must be a veto at the next setting. Otherwise it would have hit twice since the veto is increasing. Hence $`b_{t+1}\ge a_t`$ and

```math
                   a_{t+1}\ge a_t+F(a_t/M).
```

Here and below subscripts on $a,b$ label data steps. Over the **first half** of this direction we have $`\log_2(1+a/M)=O_\alpha(J)`$ uniformly. The cap $T=O(P)$ gives the $`J_g`$ bound. When $`\alpha\gt 1`$, starting at $`a/M\ge 2^j`$ with $`j\ge1`$, reaching $`2^{j+1}`$ takes at most $`1+M/(1+j)^\alpha`$ steps if that many remain. The sum through the first dyadic level exceeding $T/M$ is at most $`O(1+J_g)+M j^{1-\alpha}/(\alpha-1)`$. For $j$ above a large fixed multiple of $`(M/h)^{1/(\alpha-1)}`$ this is less than half the path, impossible. The additive rounding is harmless since $h$ grows faster than $`J_g`$.

## Place boxes of different lengths

Restrict the grid to that first half, with side counts $`n_i`$ and volume $`N=R\lfloor h/2\rfloor`$. The $m$ exceptional slots from [the rectangle charge](spread.md#the-rectangle-charge) contaminate at most $mR$ cells. Take $`s=\lceil C J\rceil`$ for a constant so large that $`2^s`$ exceeds the uniform bound on $a/M$. We can take $C$ independent of the saving. Put

```math
           \delta_j=j^{-\alpha/k}/(16 W_s),\qquad j=1,\ldots,s .
```

Each box $j$ has side lengths $`\lfloor\delta_j n_i\rfloor\ge\delta_j n_i/2`$ for large orders, since the smallest $`\delta_j`$ is at least an inverse power of $`1+J_g`$.

We need the boxes strictly increasing in every direction and each at least half good. Call a possible integer start poor if some box of these sizes starting there lies inside the grid and has more than half bad cells. Greedily keep disjoint such witness boxes, largest first. Each skipped box meets one kept with every side at least as long, so its start is covered by the latter enlarged by one side length at each end in all directions. The number of poor starts is at most $`2\cdot 3^k mR`$.

Choose independently a uniform integer $`z_i`$ below $`\lfloor n_i/4\rfloor`$ in each direction. Along

```math
         (z_i+\lfloor t n_i\rfloor)_i,\qquad 0\le t\le1/2,
```

each fixed $t$ has probability at most $`2\cdot 3^k5^k mR/N`$ of a poor start, by injection. Thus for $`m\le c_k h`$ with sufficiently small constant, some translation has at least $1/4$ length of good starts. Greedily use the earliest good start, then continue at least $`\delta_j`$ farther along the line after placing box $j$. The starts are constant on finitely many half-open intervals. Each move consumes at most $`\delta_j`$ of good length, and their sum is $1/16$. All boxes fit, lie strictly before the grid maximum and are ordered as required. In particular one does not need a separate allowance of exceptional slots for each scale.

## Lower estimate

Suppose all remaining slots have at most $K$ hits. If $`D\ge v`$ on box $j$, [the double count](spread.md#the-rectangle-charge) gives

```math
             b/M\ \ge\ \frac{N v}{2^{k+1}M K}\delta_j^k
```

on the next box and at the grid maximum. Here we can write $b$ in place of $a$ since the data coordinate strictly increases, and the veto at the next data step dominates the preceding upper, also after increasing controls.

Start with $`D\ge1`$. Induct with $`v=2^{j-1}j^\alpha`$ in box $j$. If $`N/(M K)\ge 2^{k+2}16^k W_s^k`$, this forces $`b/M\ge 2^j`$ next, whence $`D\ge2^j(1+j)^\alpha`$. At the maximum it contradicts the choice of $s$. Since $`W_s=O_{\alpha,k}(W_J)`$, removing the slots above a sufficiently small constant times (5) proves (5).

## Matching all the scales with one set of guards

Use [the same switched predicates and lower orthants](tiles.md#let-incomparable-cells-stay-off) with $`H=\Theta(h)`$ scores. Shrink the fixed small fraction and the selected weight budget if necessary to make $M/H$ exceed any required constant. Reducing these fractions retains $`H=\Theta(P/\ell)`$ and all lower statements at any fixed degree. Replace $h$ by $H$ in the definition of $J$, first dropping ceilings and using $`\log_2 g`$. Divide this real cutoff by a sufficiently large constant $`A\ge 2`$ and round down to get $s$. For sufficiently large orders $`s\ge1`$, $`s=\Theta(J)`$ and $`W_s=\Theta(W_J)`$. All constants in what follows depend only on fixed parameters.

Use $q$ bands on each control, with

```math
 q=\left\lfloor\left(\epsilon (M/H) W_s^k\right)^{1/d}\right\rfloor,\qquad
          \Delta_i=i^{-\alpha/k}/W_s,\quad 1\le i\le s .
```

Take $`\epsilon\gt 0`$ sufficiently small as specified below, then $A$ and the minimum of $M/H$ sufficiently large. With side lengths $`n_1=\cdots=n_d=q`$, $`n_k=H`$, we have $`n_j\Delta_s\ge1`$ throughout. Indeed $H$ grows faster than any fixed power of $`1+J_g`$. Before rounding, the $d$-th power of $`q\Delta_s`$ is

```math
           \epsilon (M/H) W_s s^{-\alpha d/k}
              \ge \epsilon (M/H) s^{1-\alpha}.
```

This can exceed $`2^d`$ by the choices just made, using the second cutoff when $`\alpha\gt 1`$. This inequality identifies the effect of discrete control bands at the end of the range.

Use zero-based cells $u$ as before. Partition $[0,1)$ into consecutive half-open intervals of lengths $`\Delta_1,\ldots,\Delta_s`$. If $`\sum_j u_j/(k n_j)`$ lies in interval $i$, assign that cell multiplicity $`w_i=2^i\lceil i^\alpha\rceil`$. This needs no arithmetic on the input. Fix any cell $v$ in interval $j$. Among $`u\le v`$ in interval $`i\le j`$, the distance in each direction $l$ is at most $`k n_l (j-i+1)\Delta_i`$ by summing the intervening lengths. Including both ends, there are at most

```math
           (k+1)^k H q^d (j-i+1)^k \Delta_i^k
```

such cells. Multiplying by $`w_i`$ and summing, the total weight at or below $v$ is bounded by

```math
   C_k\, H q^d\, 2^j/W_s^k \le C_k \epsilon M 2^j,\qquad
   C_k=2(k+1)^k\sum_{r\ge0}(r+1)^k2^{-r}.
```

Take $`C_k\epsilon\le 2^{-\alpha-1}`$. Thus $`\log_2(1+b/M)\le j`$, and $`F(b/M)\le1+2^{j-1}j^\alpha\le w_j`$ at every positive. At the maximum $`T\le M2^s\le M\sqrt g`$. All slots obey

```math
            K_i\le\prod_{l=1}^d\lceil r_l/q\rceil
                   =O_{\alpha,k}\left(\frac{Rh}{M W_J^k}\right).
```

The shared gate price remains [the one already counted](tiles.md#shared-gates-and-two-receivers), since $`q^d`$ is at most polynomial in $`\ell`$ and repeated slots use fan-out. All positive guard formulas, including rejection of every negative, are unchanged. Only the covered positive restriction is claimed. For $`0\lt \alpha\lt k`$ one has $`W_J^k=\Theta(J^{k-\alpha})`$, at $`\alpha=k`$ it is $`\Theta((1+\log_2 J)^k)`$ and beyond it stays bounded. The first cutoff alone gives an incorrect matching prediction when the second one is much smaller and this sum diverges.
