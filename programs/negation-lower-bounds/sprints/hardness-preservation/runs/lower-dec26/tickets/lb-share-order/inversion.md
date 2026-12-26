# Recovering a window of the graph profile from total-weight pins

Take the [fixed K3 family](https://github.com/amcnamara/research-complexity/blob/42c23ef09e55d30f115151fb014e1d084c22e6c4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). Count zeros and rejections. Write $Y$ for the subset of the $`r=2m(2^j-1)`$ tree bits that are zero and $s$ for the number of missing edges. Write $`Q=\binom w2`$. Throughout $`r=\Theta(w^2)`$ and $`m,j`$ are polylogarithmic in $w$. We use a deterministic rule rejecting exactly for
```math
s\ge b(Y),\qquad b(Y)\in\{0,\ldots,Q+1\},\qquad Y\subseteq Y'\ \Longrightarrow\ b(Y)\ge b(Y').
```
In the original orientation $`b(Y)=Q+1-\tau([r]\setminus Y)`$. Require exact agreement with the named pins of K3 at every remaining weight for both values. The suffix is ignored. In generating functions in the total zero count its contribution is a common power of $`1+x`$ and cancels for active pins. Switching to rejections and reflected indices preserves the data.

Let $`p_s`$ and $`s_0`$ be as in the [graph estimate](layers.md). Set
```math
q=s_0/Q,\qquad B_s(t)=\binom Qs t^s(1-t)^{Q-s}.
```
Use independent tree zeros of probability $t$. Let $`a(t)`$ be one K3 branch's rejection probability, $`D(t)=2a(t)(1-a(t))`$, and abbreviate $`D=D(q)`$. Compare the two conditional rejection probabilities given exactly $s$ missing edges, uniform on that graph layer.
```math
A_s(t)=\Pr_t(b(Y)\le s),\qquad T_s(t)=a(t)^2+D(t)p_s .
```
The second formula uses independent branches and the majority gate at the root. Both families increase in $s$ and in the tree bits in the zero convention.

**Recovery claim.** For each fixed $`A\gt0`$ and uniformly over all the proposed tables,
```math
\max_{|s-s_0|\le A\sqrt w}\left| A_s(q)-T_s(q)\right|=O_A(D/\sqrt{\ln w}).\qquad (2)
```
The factor $D$ matters. It is smaller than every inverse polynomial.

## 1. What is given on the diagonal

The pins imply both the total probabilities and the sums of the partial derivatives in the tree bits at every common bias. For the first assertion mix the two pins of a position, for the second subtract them before mixing at each position. The latter sum holds also for any named subset of tree bits. In particular
```math
\sum_{s=0}^Q B_s(t)(A_s(t)-T_s(t))=0,\qquad
\sum_{s=0}^Q B_s(t)A'_s(t)=\sum_{s=0}^Q B_s(t)T'_s(t)=G(t).\qquad (3)
```
Here primes within each sum differentiate only the tree bias. These are polynomial identities, also at complex arguments. They do not give the individual summands.

We use the [branch estimate, `2](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/intervals.md#2-how-much-tree-movement-the-pins-allow). In our range $`1/(16w)\le t\le32/w`$,
```math
a(t)=w^{-\omega(1)},\qquad 0\le ta'(t)/a(t)=O(jm),\qquad
qG(q)=O(jmD). \qquad (4)
```
Indeed a failing seed needs a zero on each of $`\lfloor m/l\rfloor`$ disjoint translates of the identity witness of length $`l=\Theta(\sqrt m)`$. Its failure probability $u$ is at most $`(lt)^{\lfloor m/l\rfloor}`$ and its relative derivative $`tu'/u`$ is at most $m$ by the positive word expansion. Each recursive step sends child probability $x$ to $`2xu+x^2(1-2u)`$. The first resulting probability is at most $`3u^2`$ and later ones do not increase. The factors on the child's and seed's relative derivatives are respectively at most $`1+x/u`$ and one by substitution. The child factors therefore have bounded product. This gives the middle bound. Since $`0\le T'_s\le 2a'`$, (3) gives the last one.

## 2. A frequency bound with the right normalization

Put $`E_s(t)=A_s(t)-T_s(t)`$ and
```math
L(\theta)=\sum_{s=0}^Q e^{is\theta}B_s(q) E_s(q),\qquad
d=1-q+qe^{i\theta},\qquad z=qe^{i\theta}/d .
```
Then $`d^Q B_s(z)=e^{is\theta} B_s(q)`$. By the first identity in (3),
```math
L(\theta)=\sum_{s=0}^Q e^{is\theta}B_s(q)(E_s(q)-E_s(z)). \qquad (5)
```

For each of $`F=A_s,T_s`$ we have
```math
F'(t)=\sum_{h=0}^{r-1} c_h t^h(1-t)^{r-1-h},\qquad c_h\ge0.
```
Indeed sum the individual pivotal differences over tree positions and assignments to the others, averaging over the uniform graph layer for K3. This uses order in the tree bits. On the straight segment from $q$ to $z$, $`|t|\le q/|d|`$ and $`|1-t|\le (1-q)/|d|`$ by convexity of the norm. Therefore $`|F'(t)|\le |d|^{1-r}F'(q)`$. Integrate along the segment and sum (5). By (3) and (4),
```math
|L(\theta)|\le 2 |z-q|\, |d|^{1-r}G(q)
\le O(jmD |\theta|)\exp(O(w\theta^2))\qquad (|\theta|\le1). \qquad (6)
```
Here $`|z-q|\le 2q|\theta|`$ and $`|d|^2=1-2q(1-q)(1-\cos\theta)\ge 1-q\theta^2`$. Choose a sufficiently small absolute $`c\gt0`$ and set $`\delta=c\sqrt{\ln w/w}`$, $`H=1/\delta`$. On $`|\theta|\le4\delta`$ we get $`|L(\theta)|\le D w^{-1/3}`$ eventually, since $`jm`$ is polylogarithmic.

## 3. Smoothing and removing the graph weights

For integer $v$ use
```math
K(v)=\left(\frac{\sin(\delta v)}{\delta v}\right)^4,\qquad K(0)=1,\qquad Z=\sum_{v\in\mathbb Z}K(v).
```
This is the average of $`\exp(iv\theta)`$ where $`\theta`$ is the sum of four independent uniform variables in $`[-\delta,\delta]`$, by integrating each factor. It is bounded below by a positive constant for $`|v|\le H`$ and bounded above by $`\min(1,(H/|v|)^4)`$ off zero. Hence $`Z=\Theta(H)`$, $`\sum |v|K(v)=O(H^2)`$. Averaging (6) after a phase shift gives, for every integer $u$,
```math
\left|\sum_{s=0}^Q K(s-u)B_s(q) E_s(q)\right|\le D w^{-1/3}. \qquad (7)
```

In what follows allow the fixed central radius $A$ to increase by any fixed constant. Throughout $`|s-s_0|\le (A+5)\sqrt w`$,
```math
B_s(q)=\Theta_A(1/\sqrt w),\quad |B_{s+1}(q)-B_s(q)|=O_A(1/w),\quad
0\le A_s(q),T_s(q)\le O_A(D).
```
The first two follow from Stirling at the mean and the ratio $`(Q-s)q/((s+1)(1-q))`$. For the last, $`T_s(q)\le a(q)^2+D`$, and $`\sum B_s(q)A_s(q)\le a(q)^2+D`$. Use monotonicity and the binomial mass in the next $`\lfloor\sqrt w\rfloor`$ positions, bounded below by a positive constant depending only on $A$.

Clip each sequence $`A_s(q),T_s(q)`$ at the two ends of this interval, rounding inwards and extending by the endpoint values to all of $`\mathbb Z`$. Write $`U_s,V_s`$ for these two bounded nondecreasing sequences and $`\overline U_u=\sum_v K(v)U_{u+v}/Z`$, and similarly for $V$. For $`|u-s_0|\le(A+3)\sqrt w`$, restricting (7) to the clipping interval costs $`O_A(D H^4/w^2)`$ by the pointwise tail bound on $K$ and the global bounds on the two weighted sums. Inside, replacing $`B_s(q)`$ by $`B_u(q)`$ costs $`O_A(DH^2/w)`$ by the first absolute moment of $K$. Restoring the clipped tails with this constant weight costs at most the same, since $`\sum_{|v|\ge\sqrt w}K(v)=O(H^2/\sqrt w)`$. Divide by $`Z B_u(q)=\Theta_A(H/\sqrt w)`$. We obtain
```math
|\overline U_u-\overline V_u|\le O_A(DH/\sqrt w).
```
By the upper half of [the graph estimate](layers.md), adjacent differences of $V$ are $`O(D/\sqrt w)`$ everywhere. Thus $`|\overline V_u-V_u|\le O(DH/\sqrt w)`$ also.

## 4. Returning to points

Let $`h=\lfloor H\rfloor`$. For $`|u-s_0|\le (A+2)\sqrt w`$,
```math
\frac{\sum_{|v|\le h}K(v)}{Z}(U_{u+h}-U_{u-h})
\le \overline U_{u+2h}-\overline U_{u-2h}\le O_A(DH/\sqrt w).
```
For the first inequality use the same offset in the two averages. Every difference is nonnegative and those with $`|v|\le h`$ span the displayed interval. For the second use the two approximation bounds and the adjacent differences of $V$. The prefactor is bounded below. Covering successive intervals of length $h$ gives
```math
|U_{u+v}-U_u|\le O_A(DH/\sqrt w)(1+|v|/H)
```
for $`|u-s_0|\le A\sqrt w`$, $`|v|\le\sqrt w`$. For larger $`|v|`$ the global bound on the clipped sequence suffices for this same inequality. Average over $v$ to recover $`|U_u-\overline U_u|\le O_A(DH/\sqrt w)`$. This proves (2).

The argument handles exponentially small absolute masses by keeping $D$ in (6), (7) and the clipping error. The diagonal alone fixes only a binomial mixture. Order controls the cost of changing the bias of just one group, then turns the recovered averages into pointwise constraints.

[Tilt.lean](Tilt.lean) verifies the Bernstein majorant, the resulting bound along a segment, diagonal cancellation with a movement bound, and the finite sum inequality for returning from averages to variation. For the last step take increasing finite intervals of offsets and use absolute convergence. The probability interpretation, Fourier averaging, asymptotic bounds and graph argument are hand deductions.
