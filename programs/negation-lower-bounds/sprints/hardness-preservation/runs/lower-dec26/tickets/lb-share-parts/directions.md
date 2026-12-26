# The conditional count vector has a forced length and a forced mean

**Candidate necessary condition.** Use [the fixed K3 host](https://github.com/amcnamara/research-complexity/blob/743ffdc3573bceec9cc76133aa753cbc8a08cd14/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). A control is increasing on the whole cube. It can use the complete tree word and counts in any fixed number $d$ of disjoint classes partitioning the $`Q=\binom w2`$ graph positions. The partition is fixed before seeing inputs, with sizes $`N_i`$ that can vary with length. Require all remaining-weight counts for K3 after either pin of each named bit, simultaneously. Keep the ignored suffix. There is no complexity assumption.

Count zeros and rejections. Pass to any subsequence of increasing lengths with $`N_i/Q\to p_i`$. Write $`I=\{i:p_i\gt0\}`$ and $`a_i=\sqrt{p_i}`$ on $I$. Thus $a$ is a unit vector. The following test uses only the target to define a scalar $`\rho`$ for each bias. At suitable biases **every** matching table forces a probability distribution on
```math
v\in\mathbb R^I,\qquad v_i\ge0,\qquad \|v\|_2=1,\qquad
a\cdot v=\rho,\qquad \mathbb E v=\rho a. \qquad (1)
```
Here (1) holds in the subsequential limit, and $`\rho\le1-c_*`$ for a fixed $`c_*\gt0`$. The mean condition uses the common named edge pins. The plane condition uses information from more than one bias. Merely bounding entropy at the total graph count would miss the sphere in (1).

## 1. The target scale

Let $b$ be the minimum zeros defeating a seed and put $`t=jb`$, $`L=t\ln w`$, where $j$ is the fixed tree depth parameter. All logarithms here are natural. We have $`j=\Theta(\ln w)`$, $`m=\mathrm{polylog}(w)`$, $`1\le b\le m`$, $`L/\ln w\to\infty`$. For the missing graph of size $s$ let $`W_s`$ be its independence number on $w$ vertices. Let $`s_0`$ be the first $s$ with $`\mathbb E W_s\le \lceil w/2\rceil`$. Write
```math
x=\sqrt{s_0L},\quad q=(s_0-u x)/Q,\quad 0\lt u_0\le u\le1,\quad
\mu=Qq,\quad \mu_i=N_iq.
```
Use independent zero indicators of bias $q$. Let $`S_i`$ count zeros in class $i$, $`S=\sum_i S_i`$, $H$ the number of tree zeros, and $r$ the number of tree bits. Let $E$ be HALF-CLIQUE rejection, $`C=\Pr(E)`$ and $`g=-\ln C`$. Use the target quantities
```math
\Delta=\mathbb E[S\mid E]-\mu,\qquad
\rho_w(u)=\frac{\Delta}{\sqrt{2\mu g}}.
```
By [the prior graph estimates (14)–(17)](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/deviations.md), uniformly for each fixed $`u_0\gt0`$,
```math
w/4\le s_0\le8w,\qquad c u^2 L\le g\le(1/2-c)u^2L,\qquad
0\le\rho_w(u)\le1-c_* .\qquad (2)
```
Indeed use $`u^2L`$ as the prior scale, still polylogarithmic with ratio to $`\ln w`$ tending to infinity. The mean shift is at most $`\sqrt{2s_0(g-2\eta u^2 L)}+o(x)`$ with absolute $`\eta\gt0`$, and $`\mu/s_0\to1`$. Nonnegativity follows from monotonicity. The constants can be chosen independent of $`u_0`$ since the previous argument works on every such sequence with the same graph constants.

Write $F$ for control rejection, $`R=\Pr(F)`$ and $`\mathbb E_F`$ for conditioning on $F$. Use $`G_J`$ for the sum of pivotal probabilities on a set $J$ of bits and $T$ for all tree bits. By [the pin and branch calculations (19)–(24)](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/exclusion.md),
```math
\begin{aligned}
\ln(1/R)&=L+g+o(L), &
q\ln(1/q)G_T/R&\le L+o(L),\\[0pt]
\mathbb E_F S_i-\mu_i&=(N_i/Q)\,\Delta_F, &
\Delta_F&=\mathbb E_F S-\mu=(1+o(1))\Delta .
\end{aligned}\qquad (3)
```
For clarity, if $z$ denotes one branch rejection probability, $`R=z^2+2z(1-z)C`$ and $`\Delta_F=2z(1-z)C\Delta/R`$. Here $`z=\exp(-L+o(L))=o(C)`$. Individual graph pins agree by target edge transitivity. For any bit its mean shift under $F$ equals $`q(1-q)`$ times its pivotal probability divided by $R$. The full remaining-weight pins imply the equalities at every bias by mixing and subtracting the two pin values.

## 2. Conditioning on several counts

Allow all positions in classes $`N_i\lt w^{4/3}`$ to join the tree for this part of the test. Write $B$ for their union and $J$ for the indices of the retained classes. Even if the set of retained indices varies, the estimates are uniform. By (2)–(3),
```math
q\ln(1/q)G_B/R
=\frac{|B|}{Q}\frac{\ln(1/q)}{1-q}\Delta_F
=O_d(w^{-2/3}x\ln w)=o(1).
```
For a retained count vector $s$ let $`A_s`$ be the probability of $F$ given those counts. Invariance under all permutations within each retained class makes this probability the same for **each labeled assignment** at those counts. The remaining random bits are independent. Apply the [weak biased edge-isoperimetric inequality, Theorem 1.6](https://arxiv.org/pdf/1702.01675v2#page=4) to the increasing event on $`T\cup B`$ for each such assignment and average. For event probability $f$ and total pivotal probability $P$ it says $`f\ln(1/f)\le q\ln(1/q)P`$. Thus with $`S_J=(S_i)_{i\in J}`$,
```math
\mathbb E_F\ln(1/A_{S_J})\le L+o(L). \qquad (4)
```

On the box $`s_i\le 3\mu_i/2`$ for $`i\in J`$, we also have
```math
A_s\le\exp(-L+o(L)). \qquad (5)
```
Indeed raise every bias to $`32/w`$. With probability tending to one all new retained counts dominate $s$, since $`q\le(16+o(1))/w`$, each $`\mu_i=\Omega(w^{1/3})`$ and $d$ is fixed. Monotonicity including on the remaining bits gives (5) by the new total probability bound of twice the new branch probability. The complement of the box has conditional probability at most $`\exp(-\Omega(w^{1/3}))/R`$ by binomial tails. In particular (4)–(5) imply $`\ln(1/A_{S_J})=L+o_{\Pr_F}(L)`$. To see this, absorb the uniform lower error on the box and apply Markov's inequality to the nonnegative excess there, using nonnegativity outside.

## 3. The sphere

For $`i\in J`$ set
```math
V_i=\frac{S_i-\mu_i}{\sqrt{2\mu_i g}} .
```
All the following probability and moment assertions about these variables use the law given $F$. For a fixed sufficiently large constant $K$, except on a set of probability $`\exp(-\Omega(L))`$, we have $`|V_i|\le K`$ simultaneously. For example apply the ordinary two-sided binomial bound at $`K\sqrt{2\mu_i g}=o(\mu_i)`$, then divide by $R$ and use (2)–(3). This exceptional probability absorbs any fixed polynomial in $w$, so it can also be discarded in fixed moments.

On this compact region, uniformly for all count vectors with corresponding standardized values $v$,
```math
\ln\Pr(S_J=s)=-g\sum_{i\in J}v_i^2+o(L). \qquad (6)
```
Indeed the independent binomial log masses expand as in (17) of the graph estimate. The error per term is $`O(\ln w+L^{3/2}/\sqrt{\mu_i}+qL)=o(L)`$, using the retained size cutoff.

We have $`\Pr_F(S_J=s)=\Pr(S_J=s)A_s/R`$. The log of the left side divided by $L$ tends to zero in conditional probability, since there are at most $`(Q+1)^d`$ vectors and $`L\gg\ln w`$ with ratio tending to infinity. By (3)–(6),
```math
\sum_{i\in J}V_i^2\longrightarrow1
\quad\text{in conditional probability}.
```
Also $`\mathbb E_F(\mu_i-S_i)_+\le\sqrt{\mu_i}`$ since conditioning on an increasing event decreases the mean of a decreasing function of a count. Couple the uniform layers by adding bits, then use the covariance of oppositely ordered functions of one variable. Thus $`\mathbb E_F(V_i)_-=o(1)`$. By (3),
```math
\mathbb E_F V_i=\sqrt{N_i/Q}\,\rho_w(u)+o(1).
```
For retained indices with $`p_i=0`$ the expected absolute value tends to zero. Consequently they disappear in probability and in every fixed moment. Every weak limit on $I$ is supported on the nonnegative unit sphere, with mean $`\rho a`$ whenever $`\rho_w(u)\to\rho`$. These deductions hold for **all** sequences $`u\in[u_0,1]`$.

## 4. The plane at almost all biases

For a choice of $u$ outside a set of length $`O_{u_0}(L^{-1/2})`$ the plane in (1) also follows. This set can be chosen using K3 alone. Indeed put $`M=H+S`$ on the active cube. For any fixed event $F$, differentiating the conditional probability of each word, proportional to $`(q/(1-q))^M`$, gives
```math
\frac{d}{du}\mathbb E_F M=-\frac{x}{Qq(1-q)}\mathrm{Var}_F(M).
```
The whole function on the left before differentiation is pinned. It equals $`(r+Q)q+O(x)`$ by (3) and $`\mathbb E_F H-rq=q(1-q)G_T/R=O(t)=o(x)`$. Its total change over the interval is $`O(x)`$ by monotonicity and $`r\le2Q`$. Since $`Qq=O(w)`$, integrating gives
```math
\int_{u_0}^1\mathrm{Var}_F(M)\,du=O(w).
```
Outside the stated exceptional set the variance is at most $`w\sqrt L`$, so $`M-\mathbb E_F M=o_{\Pr_F}(x)`$. Also $`\mathbb E_F|H-rq|\le O(t)+2\sqrt{rq}=o(x)`$ by the same one-sided bound as above. Hence $`S-\mu=\Delta_F+o_{\Pr_F}(x)`$. The discarded small classes have total absolute centered deviation $`o_{\Pr_F}(x)`$ as well, by (3) and the one-sided bound. Dividing by $`\sqrt{2\mu g}=\Theta_{u_0}(x)`$ gives $`a\cdot V=\rho_w(u)+o_{\Pr_F}(1)`$ on $I$. Taking subsequences proves (1). Tightness and convergence of the required moments follow from the compact bound in section 3.
