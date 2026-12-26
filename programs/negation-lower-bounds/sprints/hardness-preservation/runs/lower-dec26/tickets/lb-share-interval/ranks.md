# A sharper test by conditioning on one active rank

Fix $`s_0,x,L`$ as in [the band construction](band.md). Let $`\beta=r/Q`$, $`\gamma=1+1/\beta`$. Take any sequence of bounded nonnegative real $u$, choose a nearest integer
```math
v\approx(1+\beta)(s_0-u x),\qquad \mu=v/(1+\beta),
```
and sample a uniform set of $v$ active zeros. Write $`\Pr_v`$ and $`\mathbb E_v`$ for this law, $`S=i+l`$ for the graph count and $`H=v-S`$. The target graph rejection probability and its conditional displacement are
```math
P_v=\sum_s\frac{\binom Qs\binom r{v-s}}{\binom{Q+r}v}p_s,\qquad
I_v=-\frac{\ln P_v}{L},\qquad
D_v=\frac{\mathbb E_v[(S-\mu)p_S]}{x P_v}.
```
These quantities use only the graph fractions and the actual lengths. In this note $`I_v`$ is a scaled cost.

**Necessary test.** A full match requires
```math
D_v\ \ge\ \sqrt{\frac{2 I_v}{\gamma(1+\gamma)}}-o(1)
\qquad\text{whenever}\quad 0\le I_v\le1-\epsilon \qquad (31)
```
for any fixed $`\epsilon\gt0`$. Even the sum of graph incidences suffices in place of the individual pin requirements. The conclusion concerns each such rank, including sequences of ranks selected after seeing the profile. We give a [contributing-count version](rates.md) and show how the rank test can see obstructions lost in the independent-bias test.

## 1. The tree loss at fixed total

Write $`R_v`$ for the rejection probability of the control at this total. Let $`B_v`$ be the conditional mean, given rejection, of the number of **tree zeros** whose removal loses rejection. This is fixed by the observations. Indeed if $`N_v`$ counts all rejecting words and $`T_v`$ counts their tree-zero incidences, then
```math
N_v B_v=T_v-\big(r N_{v-1}-T_{v-1}\big).
```
Every tree extension of a rejecting word of size $`v-1`$ still rejects. Each $`T_v`$ is the total $`vN_v`$ less the sum of graph incidences. By [the padding identity](layers.md#1-three-integer-observations) all these quantities are available on the active cube.

On the target K3 they give
```math
R_v=e^{-(1+I_v)L+o(L)},\qquad
B_v\le(1+o(1))t,\qquad
\mathbb E_v[(S-\mu)/x\mid F]=D_v+o(1), \qquad (32)
```
where $F$ denotes control rejection. Here are details for the conditioning in this estimate. Put $`y=(S-\mu)/x`$, $`z=(i-l)/x`$. For each fixed large constant $K$ the probability of $`|y|+|z|\gt K`$ is at most $`e^{-cK^2L}`$ for large lengths, by bounded differences for the sample. This absorbs any required fixed exponential in $L$ by choice of $K$. On the remaining box $`H=\beta\mu+O_K(x)=\Theta(w)`$. By the [witness estimate (4)](layers.md#growth-of-the-tree-probabilities) and its proof,
```math
u_H\le e^{-2L+o(L)},\qquad
d_H=(1+o(1))d_{\lfloor\beta\mu\rfloor}=e^{-L+o(L)}.
```
In the relative estimate use the sum of inclusion probabilities up to size $`5t`$ with relative error $`o(1)`$. Shifting the rank by $`O_K(x)`$ changes any of these probabilities by a factor $`\exp(O_K(tx/w))=1+o(1)`$. Thus $`R_v=(1+o(1))d_{\lfloor\beta\mu\rfloor}P_v`$, since simultaneous failure is negligible for $`I_v\le1-\epsilon`$. The bounded $y$ on the box and the same tail estimate give the last identity from the pinned first moment.

On a word with one failed branch and a rejecting graph, the indispensable tree zeros are contained in **any** minimal failure witness in that branch. For every fixed $`\eta\gt0`$ the probability at the indicated tree ranks of a witness longer than $`(1+\eta)t`$ is at most $`e^{-(1+\eta)L+o(L)}`$, by the geometric bound on witness counts. On the single-failure contribution this bound is still multiplied by $`p_S`$ before averaging. Both this exceptional part and double failures allow a trivial bound $`100w`$ on the loss. Their conditional contributions vanish. Taking $`\eta`$ arbitrarily small proves the middle estimate of (32).

## 2. A cost sphere for the hypergeometric law

For each split $`(i,l)`$ write $`a_h(i,l)`$ for the fraction of rejecting tree words at rank $h$, and $`a=a_{v-i-l}(i,l)`$. We can use the [lexicographic compression](layers.md#1-three-integer-observations) because $`B_v`$ depends only on the preserved sizes. On every fixed box as above,
```math
a\le e^{-L+o(L)}.
```
At independent bias $`32/w`$ the three counts dominate their specified values with probability tending to one. The mean tree count is asymptotic to $`16\beta w`$, and $`s_0\le8w`$. The independent rejection probability is at most twice the branch probability plus exponentially small truncation error, by [the prefix argument](persist.md#1-bias-identities-on-the-tested-prefix). This gives the bound by monotonicity of all three rank fractions.

Suppose $`a\le\binom{r-k}{h-k}/\binom rh`$ for an integer $`k\le h`$. The compressed segment then consists only of sets containing the first $k$ positions. All these $k$ positions are indispensable. If a word obtained by deleting one still rejected then one could extend it by another position and violate that containment. Thus the loss on this split is at least $k$. On the box for any $`k=O(t)`$ the logarithm of that threshold is $`-k\ln w+O(k)`$. Consequently on the box the loss is at least $`(1-o(1))t`$, and it is at least $`(1+\eta/2)t`$ up to rounding if $`a\le e^{-(1+\eta)L}`$, for every fixed $`\eta\gt0`$. The budget (32) forces
```math
-\ln a/L=1+o_{\Pr}(1)\quad\text{conditional on }F.
```

Let $`\pi(i,l)=\binom Ai\binom Bl\binom r{v-i-l}/\binom{Q+r}v`$. Uniformly on the box,
```math
-\ln\pi(i,l)/L=(\gamma y^2+z^2)/2+o(1).
```
To verify the expansion, replacing the falling factorials of the three populations by powers costs $`O(1)`$ in the logarithm, since all sample sizes are $`O(w)`$ and populations $`\Theta(w^2)`$. Expand the multinomial mass around its means $`A\mu/Q,B\mu/Q,\beta\mu`$ by Stirling. The quadratic term is the sum of the three squared displacements divided by twice their means. The errors are $`O(\ln w+x^3/w^2)=o(L)`$ and the effect of unequal halves is negligible.

The conditional split mass is $`\pi(i,l)a/R_v`$. With conditional probability tending to one its negative logarithm is $`o(L)`$, since there are only polynomially many splits. We obtain
```math
\gamma y^2+z^2=2I_v+o_{\Pr}(1)\quad\text{conditional on }F. \qquad (33)
```

## 3. The sign constraints use exchanges, not independent bits

Under the same conditional law,
```math
\gamma y+z\ge -o_{\Pr}(1),\qquad
\gamma y-z\ge -o_{\Pr}(1). \qquad (34)
```
We prove this for the first expression. At a split in the box write $`h=v-i-l`$, $`e=a_h(i,l)-a_{h-1}(i,l)`$. Increasingness gives $`e\ge0`$ and
```math
a_{h-1}(i+1,l)\ge a-e,\qquad
\sum_{i,l:\,h\ge1}\pi(i,l)\,h e=R_v B_v . \qquad (35)
```
The equality counts the same pivotal removals as (32), by deleting a uniform zero in the tree. The exact next-mass ratio obeys
```math
\frac{\pi(i+1,l)}{\pi(i,l)}
=\frac{(A-i)h}{(i+1)(r-h+1)}
=1-(\gamma y+z)\frac{x}{s_0}+o(x/w).
```
The expansion is uniform on fixed boxes from $`i=(\mu+(y+z)x)/2`$ and $`h=\beta\mu-yx`$. Reflect the two classes for the other sign.

Fix $`\delta\gt0`$. Choose a nonnegative Lipschitz function $f$ of $`y,z`$, at most one, supported in the box of radius $`K+1`$ where $`\gamma y+z\le-\delta`$, equal to one in the box of radius $K$ where $`\gamma y+z\le-2\delta`$. For instance multiply the two piecewise linear cutoffs. Write $`f_{i,l}`$ for its values, changing by $`O_\delta(1/x)`$ per step. On its support the ratio is at least $`1+c_\delta x/w`$ and at most two. Multiply (35)'s inequality by $`f_{i,l}\pi(i+1,l)`$ and sum. Relabel the left side by its receiving split, bounding it above by $`\sum f_{i,l}\pi(i,l)a+O_\delta(R_v/x)`$. The error from $e$ is at most $`O(R_v B_v/w)`$ by (35) since $`h=\Theta(w)`$ on the support. This gives
```math
\mathbb E_v[f\mid F]\le O_\delta\big(w/x^2+B_v/x\big)=o(1).
```
The tails outside the large box are negligible. This proves (34). It would be insufficient to assert nonnegative shifts of each count around its own mean under fixed-total sampling.

Finally (34) gives $`|z|\le\gamma y+o_{\Pr}(1)`$. With (33) this requires $`y\ge\sqrt{2I_v/(\gamma(1+\gamma))}-o_{\Pr}(1)`$. Tails are negligible also in first moments. Take expectations in (32) to obtain (31).
