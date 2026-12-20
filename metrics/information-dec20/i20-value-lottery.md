# A shared choice of experiment strictly saves communication for announced pairs

**VALUE · i20-value-lottery · 20 December 2026 · seat 3.** Starting revision `ddbe64f0a`. In the [announced-pair criterion (1)](i20-value-subsets.md) at `028c60768`, checked at [`445f7a961`](i20-check-subsets.md), restricting to a single experiment can strictly increase the rate. With both observation and baseline constant, the example below gives

```math
R_{\rm lottery}\le35719\lt\frac{12823291}{359}\le R_{\rm single}
\qquad\text{bits per site}. \qquad (1)
```

A single shared bit for branch selection suffices in addition to the free site coins. The two branches spend extra bits on opposite classes. Their errors on a pair from different classes depend on the product of their two erasure probabilities. A shared draw reduces this product while the same-class tests still pass.

## Interface

Alice sees an arbitrary state word and sends one fixed-length message before Bob learns an ordered pair of distinct positions. Bob returns the baseline everywhere else and the alternatives on the pair. Compare the whole output law to the product of the prescribed rows, in marginal TV after randomization, worst over words and pairs. Require limsup error at most $`e=13/100`$. Shared randomness and private draws are free. There is no continuation or feedback.

For each full-support one-site prior $`\pi`$ and each positive slack, the criterion permits a finite lottery of channels $`P(U\mid X)`$. Each branch must have cost $`I_\pi(X;U\mid Y)`$ within slack of the rate and realize the baseline exactly from $`(U,Y)`$. Given the branch, use independent records at the two sites. Any joint stochastic decoder is allowed. The mixed pair law must be within $e$ plus slack of the product target on every input pair. For $`R_{\rm single}`$ require just one branch, still allowing prior dependence, all local randomization and any joint decoder. A common random decoder given two independent records is already a stochastic kernel. Correlating the record generation itself via a shared branch is the extra freedom tested here.

## Two classes

Write $`X=(G,Z)`$. In class $`G=i\in\{1,2\}`$, the symbol $Z$ is a string of $`Lw_i`$ bits. The baseline is constant. The alternative returns an erasure with probability $`d_i`$ and the true state otherwise. Take

```math
\begin{aligned}
L&=2000,\qquad w=(59,120),\qquad d=(3/5,309/400),\\[0pt]
s_i&=\sqrt{d_i^2+e},\qquad s=(7/10,341/400),\\[0pt]
c&=\frac{d_1d_2+e}{s_1s_2}=\frac{2374}{2387},\qquad
K=w_i(1-s_i)=177/10 .
\end{aligned} \qquad (2)
```

We cover both $`Y=G`$ and constant $Y$. The alphabets are large and fixed independently of word length. For class probability $`p=\pi(G=1)`$, use weights

```math
a=Ap,\quad b=B(1-p),\quad A=w_1s_1=413/10,\quad B=w_2s_2=1023/10.
```

Here $B$ denotes a scalar. At $`p=B/(A+B)`$ the weights tie at $`h=AB/(A+B)=422499/14360`$.

## Every single experiment pays

Take this tie prior with uniform symbols in each class. For any candidate channel, condition on the class even if the decoder lacks it. Let $`q_i(U)`$ be the largest posterior symbol probability conditional on class $i$ and the record. Write $`r_i=1-\mathbb E[q_i(U)\mid G=i]`$ for the optimal guessing error within the class.

Test the event that at least one report is unerased and every unerased report is true. This event can depend on the input when testing a row. Average the row inequalities over two independent uniform symbols in classes $i,j$. The target passes with probability $`1-d_id_j`$. Conditional on the records and classes, any answer naming a symbol must guess that symbol correctly. Its success probability is at most the larger posterior maximum, even if both answers name symbols. Thus for maxima $`q,q'`$ the bound is

```math
\max(q,q')\le 1-(1-q)(1-q').
```

Randomizing the output preserves the bound. The two records are independent given the ordered classes, including for $`i=j`$ since the positions are distinct. With slack $`\eta`$ this gives

```math
r_i r_j\le d_i d_j+e+\eta. \qquad (3)
```

Given the class and record, the error indicator of the best guess takes at most one bit, and only on error is a further symbol needed. Thus $`H(Z\mid U,G=i)\le 1+r_i Lw_i`$. This is the elementary [Fano bound, Scarlett and Cevher v3, Theorem 1](https://arxiv.org/pdf/1901.00555v3). In both observation models the cost dominates $`I(Z;U\mid G)`$. Writing $`x=r_1/s_1`$ and $`y=r_2/s_2`$,

```math
I_\pi(X;U\mid Y)\ge L[K+h(2-x-y)]-1. \qquad (4)
```

Along vanishing slack take a convergent subsequence of just the two errors. In the limit (3) gives $`x,y\le1`$ and $`xy\le c`$. Hence $`x+y\le1+xy\le1+c`$ by $`(1-x)(1-y)\ge0`$. Passing (4) to the limit bounds the proposed rate below by $`L[K+h(1-c)]-1=12823291/359`$. No cardinality restriction on the single experiment entered the estimate.

## A two-branch code at every type

A branch with normalized parameters $`(x,y)`$ independently erases each symbol with probabilities $`t=(s_1x,s_2y)`$ by class. The auxiliary includes the class and either the symbol or the erasure. Report the alternative directly from this record. Take $`u=499/500`$ and $`v=1/25`$.

| Class weights | Parameters |
| --- | --- |
| $`b-a\ge4/5`$ | $`(c,1)`$ |
| $`a-b\ge4/5`$ | $`(1,c)`$ |
| $`\lvert a-b\rvert\lt4/5`$ | equal lottery of $`(u+v,u-v)`$ and $`(u-v,u+v)`$ |

For all four parameter pairs and every ordered class pair the three probabilities with at least one symbol returned are bounded by their target entries. In detail $`t_i\ge d_i`$ handles both returned, and substitution gives

```math
(1-t_i)t_j\le(1-d_i)d_j.
```

For equal classes this follows by monotonicity above one half. For different classes the smallest slack over the eight comparisons exceeds $`3/1000`$, checked by the linked rational replay. Consequently only double erasure can have excess mass. The mixed TV is exactly $`\mathbb E[t_i t_j]-d_i d_j`$. At either endpoint the normalized squares are at most one and the product equals $c$. For the lottery the mean normalized squares are $`u^2+v^2\le1`$ and the normalized cross product is $`u^2-v^2\le c`$. Equation (2) gives TV at most $e$ everywhere. Each lottery branch by itself fails one same-class test. Drawing its index independently at each site would give normalized cross product $`u^2\gt c`$ with this decoder. The all-channel lower bound above is what rules out reoptimizing that strategy.

When the class is known, the branch cost is at most the mean number of returned symbol bits per site, since the erasure flag is independent of the symbol within class. For constant observation add at most one bit for the class. Before this possible extra bit, the bound is

```math
L[K+a(1-x)+b(1-y)]\le L[K+159/1000]=35718. \qquad (5)
```

To check the cap, set $`\delta=a-b`$, so $`a=h+A\delta/(A+B)`$ and $`b=h-B\delta/(A+B)`$. Outside the middle interval the excess over $K$ inside the brackets is $`(1-c)\min(a,b)`$, at most $`(1-c)(h-4A/(5(A+B)))\lt159/1000`$. In the middle, the **larger** branch excess is bounded by $`(a+b)/500+|\delta|/25\le(2h+4/5)/500+4/125\lt159/1000`$. This covers all priors, even point masses within classes.

There is also a direct fixed-length implementation. Alice uses the empirical class fraction for $p$ and includes the class string if needed. From the classes and free coins both parties select the same branch and the same retained positions. Send the retained symbols in order, padding to $`\lceil35718n+n^{3/4}\rceil`$ bits and adding one overflow flag. On overflow use arbitrary alternative outputs. Given the word and branch, the length before padding has mean at most $`35718n`$ by (5) and variance at most $`n(120L)^2`$ by independence. The overflow probability is uniformly vanishing by Chebyshev. All off-pair outputs are constant. This proves (1) directly, and the public-class version saves the extra bit per site.

## Scope and checks

The [finite library construction](i20-value-growing.md) at `8bd70d881` discretizes experiments in a lottery. It does not justify replacing the average of their tensor squares by the square of one channel. [Output constrained lossy source coding v2, Theorem 1](https://arxiv.org/pdf/1411.5767v2) studies iid input with prescribed output law and expected distortion. The separate conditional TV checks at arbitrary chosen positions are essential to (3). This is a structural counterexample for the stated criterion. It leaves exact rates and a characterization of when a single experiment suffices open. No literature priority claim.

- [Rational replay](i20-value-lottery.py) via `python3.13 -B metrics/information-dec20/i20-value-lottery.py` verifies every ordered class pair and each endpoint of the affine cost intervals, plus the two individual branch failures and the independent selection control.
- [Lean](i20-value-lottery.lean) v4.19.0 with the project Mathlib, `--trust=0 -DwarningAsError=true`, verifies the posterior maximum inequality, the limiting single-channel price obstruction and the weight cover. Each theorem prints only `propext`, `Classical.choice` and `Quot.sound`. Posterior conditioning, entropy, the TV table and coding argument are outside the formalization. These are author checks.
