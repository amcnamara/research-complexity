# No universal bound on the number of shared experiment choices

**VALUE · i20-value-branches · 20 December 2026 · seat 3.** Starting at `027bc5bea`. For every integer $`m\ge2`$, finite experiments at the same TV tolerance $`2/5`$ have an announced-pair price that cannot be reached with fewer than $m$ branches, even with arbitrarily small slacks. We give a cap reached with $m$ equiprobable branches at every prior. At one full-support prior every lottery at that cap needs at least $m$ branches. The unrestricted optimum could be lower still.

## Interface and idea

Use the [announced-pair formula (1)](i20-value-subsets.md) at `028c60768`, [checked](i20-check-subsets.md) at `445f7a961`. One fixed-length message precedes an arbitrary announced pair of distinct positions. Alice knows the state word and Bob alone sees independent observation rows. The output is constant off the pair in this construction. Test marginal TV to the product target, worst over inputs and pairs. Shared bits and private draws are free. Logs are binary.

At each full-support prior a public lottery chooses a channel $`P(U\mid X)`$ of cost $`I(X;U\mid Y)`$ at most the rate in **every** branch. Conditional on that choice, use independent records $`(U,Y)`$ at the two positions, and any stochastic joint decoder. TV is tested after mixing. Arbitrarily small rate and TV slacks are allowed. The formula gives the operational rate. We count support of this lottery, independently of auxiliary alphabet, private coins, and randomness in coding. We make no lower bound claim on the public bits used by general block codes.

The [two-class erasure example](i20-value-lottery.md) at `c191719ce` gives a second moment ceiling of the form $`d_i d_j+e`$, of rank at most two regardless of class count. Here a missed primary symbol leaves a random fallback tag. Distinct tag pairs contribute separately to excess mass. This produces a full-rank ceiling and a uniform prior that forces every entry close to that ceiling.

## Target second moments and the experiment

Write $`b=9/10`$, $`e=2/5`$. The state $`X=(G,V,W)`$ comprises a class $`G\in[m]`$, an $L$-bit primary string $V$ and a list $`W=(W_s)_{s=0}^{T-1}`$ of $`L^2`$-bit fallback strings. All combinations occur. In class $i$ the observation is $`Y=(i,S,W_S)`$ with tag $`S\sim a_i`$ drawn independently of the strings. The alternative reports the primary string with probability $`1-d`$, and reports the tagged fallback $`(s,W_s)`$ with probability $`a_i(s)\ell_s`$. Report kinds are distinguished. The numbers $`\ell_s`$ are weights with $`\sum_s a_i(s)\ell_s=d`$ for every class. The baseline is a constant.

We construct $`T=18m+1`$ tags below. They have $`a_i(0)=3/4`$, $`a_i(s)\ge a_*=1/(144m)`$, $`\ell_s\ge1/2`$ and $`.63\lt d\lt .66`$. Define the matrix $H$ and the tag test

```math
\begin{aligned}
H&=(b^2-\rho)\mathbf1\mathbf1^\top+\rho I,\qquad
0\lt\rho\lt1/(20000m),\\[0pt]
g_{ij}(z)&=\sum_{s,t}a_i(s)a_j(t)(z-\ell_s\ell_t)_+,
\qquad g_{ij}(H_{ij})=e.
\end{aligned} \qquad (1)
```

In every class pair the anchor pair $`(0,0)`$ contributes slope $`9/16`$ at $`H_{ij}`$ and above. Set

```math
h=\sqrt{b^2-\rho+\rho/m},\qquad
R=L(1-h),\qquad
L=\left\lfloor m^3(7+18mT/a_*)/\rho\right\rfloor+1. \qquad (2)
```

The large alphabet separates the information needed for a primary guess from the information needed to name a fallback other than the observed one.

## All priors can use the cap

For class probabilities $p$, let $`h_p=\sqrt{p^\top H p}\ge h`$. Take a square factor $`AA^\top=H`$. Rotate its columns so $`A^\top p=h_p\mathbf1/\sqrt m`$, possible by equality of norms. Choose a uniformly random column of $`\sqrt m A`$ as the vector $r$. Then

```math
\mathbb E rr^\top=H,\qquad p^\top r=h_p\quad\text{in every draw}.
```

The rows of $A$ satisfy $`\|A_i-A_j\|^2=2\rho`$ for $`i\ne j`$. Thus each $`r_i`$ differs from the weighted mean by at most $`\sqrt{2m\rho}\lt .01`$, so $`.88\lt r_i\lt .91`$.

Independently erase the primary string in class $i$ with probability $`r_i`$ and use the result as the auxiliary. The cost given the observation is at most $`L\sum_i p_i(1-r_i)\le R`$ because the flag is independent of the state within class, whatever the string prior. Report the primary when retained and the observed fallback on erasure.

Put $`\mu_i=\mathbb E r_i`$. For classes $i,j$ the probability of both primary outputs is $`1-\mu_i-\mu_j+H_{ij}\le .05\lt(1-d)^2`$. Fallback $s$ followed by primary has probability $`a_i(s)(\mu_i-H_{ij})`$ with $`\mu_i-H_{ij}\lt .11\lt\ell_s(1-d)`$ and the reverse order obeys the same bound. Thus only fallback pairs can have excess. Their probabilities are $`a_i(s)a_j(t)H_{ij}`$, giving TV exactly (1) at every state pair. The baseline is exact by construction.

## At the uniform prior the cap forces rank

Take uniform classes and mutually independent uniform strings in each class. Fix **any** lottery with rate at most $`R+\eta`$ per branch and mixed TV at most $`e+\eta`$, where $`0\le\eta\le 1/L`$. In one branch define $`r_i`$ afresh as the minimum probability of error in guessing $V$ from $`(U,W)`$ given class $i$. The estimator is deliberately given the entire fallback list. The tag is independent of these data within class because the encoder has no observation.

Write $`\bar r=m^{-1}\sum_i r_i`$. The [Fano estimate](https://arxiv.org/pdf/1901.00555v3#page=9) used in the two-class argument costs one bit for the error indicator and at most the string length on error. Hence

```math
R+\eta\ge I(X;U\mid Y)\ge I(V;U\mid W,G)
\ge L(1-\bar r)-1,\qquad \bar r\ge h-2/L. \qquad (3)
```

The middle step expands first in $W$ and uses independence of the tag given class.

**Other fallback tags.** Conditional on class $i$ and observed tag $s$, the information $`I(V,W;U\mid W_s,G=i,S=s)`$ is at most $`m(R+\eta)/a_*`$ by nonnegativity of every term in the cost average. Each $`W_t`$ for $`t\ne s`$ retains its uniform prior given $`W_s`$. The chance of correctly naming it from this record is at most $`(m(R+\eta)/a_*+1)/L^2`$ by the same estimate. Conditional on branch and classes, the other independent site gives no extra information about it. A union bound over both sites and wrong tags gives an upper bound

```math
\omega=6mT/(a_* L)
```

on any correct wrong-tag report. Here we used $`R+\eta\le2L`$. This bound concerns the actual decoder, which sees just the observed fallback. The extra list in (3) is only for testing primary guesses.

**Testing each entry.** Let $`M=\mathbb E rr^\top`$ average over branches. Fix classes $i,j$ and any set $E$ of ordered fallback tag pairs. Accept only outputs correct for their input strings, and only if the pair of report kinds lies outside $E$. Any primary kind places a pair outside $E$. This is a legitimate test of each row. Its target probability is $`1-\sum_E a_i(s)a_j(t)\ell_s\ell_t`$.

On actual tag pairs in $E$, acceptance requires either a correct wrong-tag report or at least one primary output with every named primary correct. To bound the latter, condition on both records and both complete fallback lists. For posterior primary maxima $`q,q'`$ the conditional probability is at most $`\max(q,q')\le1-(1-q)(1-q')`$, including any randomized choice of which site to name. Conditional on classes, tags and branch, these maxima are independent with means $`1-r_i,1-r_j`$. On tag pairs outside $E$ bound acceptance simply by one. After averaging the uniform strings and the lottery, actual acceptance is at most $`1-M_{ij}\sum_E a_i(s)a_j(t)+\omega`$. The wrong-tag estimate was made before conditioning on the extra lists.

Subtract and choose $`E=\{(s,t):\ell_s\ell_t\lt M_{ij}\}`$. Thus $`g_{ij}(M_{ij})\le e+\eta+\omega`$. By the anchor slope and (1),

```math
M_{ij}\le H_{ij}+\lambda,\qquad \lambda=2(1/L+\omega).
```

This argument includes $`i=j`$ since the two sites are still independent within each branch under the test prior.

**Forcing all entries.** The mean of the entries of $M$ is $`\mathbb E\bar r^2\ge h^2-4/L`$ by (3). The corresponding mean for $H$ is $`h^2`$. Therefore even one entry cannot fall short by more than $`m^2(\lambda+4/L)`$, by summing the nonnegative numbers $`H_{ij}+\lambda-M_{ij}`$. It follows from (2) that

```math
\|M-H\|_{\rm op}\le m\max_{ij}|M_{ij}-H_{ij}|
\le m^3(\lambda+4/L)\lt\rho .
```

The smallest eigenvalue of $H$ is $`\rho`$. Thus $M$ is positive definite and its rank is $m$. Every branch contributes just one outer product, so at least $m$ branches are necessary. This uses ordinary rank, a lower bound on the number of nonnegative outer products in [Fawzi and Parrilo v1, Section 4, (44)](https://arxiv.org/pdf/1404.3240v1#page=25). The bound survives both rate and TV slack at the attainable cap. It therefore applies at the unrestricted optimum as well.

## Building the tag table

Here are the details ensuring the matrix in (1) is realized by product targets. Apart from tag zero use $m$ consecutive blocks. In each block choose nine pairs of numbers

```math
.8\lt u_1\lt v_1\lt u_2\lt v_2\lt\cdots\lt u_9\lt v_9\lt .85
```

with each block entirely before the next. Equally spaced interior points suffice. For the block's nine low tags put $`\ell=u_j`$, and for the nine high tags put $`\ell=b^2/v_j`$. Temporarily omit tag zero. Give each remaining tag base mass $`1/(72m)`$, forming a vector $a$ of sum $`1/4`$. Define matrices on these tags by

```math
K_{st}=(b^2-\ell_s\ell_t)_+,\qquad
D_{st}=\mathbf1_{\{\ell_s\ell_t\lt b^2\}} .
```

There are no ties. We need one signed perturbation $`z_i`$ supported on each block $i$. Require each half separately to be orthogonal to the restrictions of $`\mathbf1,\ell,Ka,Da`$. The allowed subspaces have dimension at least five on each side. The low-by-high block of $K$ within a block is upper triangular with strictly positive diagonal, since positivity is equivalent to $`u_j\lt v_k`$. It is invertible. Hence some allowed low and high vectors have nonzero pairing through it, since dimension five cannot fit in the annihilator of a space of dimension at least five in nine dimensions. Rescale to make this pairing $`-1/2`$.

The low-low contribution vanishes by the two moment constraints, and high-high is zero. Between different blocks each low-high rectangle is either all inactive or all active. There $K$ is zero or $`b^2-\ell_s\ell_t`$ and $D$ is constant. Thus

```math
z_i^\top K z_j=-\mathbf1_{\{i=j\}},\qquad
z_i^\top D z_j=0\quad(i\ne j).
```

Set the nonanchor part of $`a_i`$ equal to $`a+\delta z_i`$ and add mass $`3/4`$ at tag zero. Define

```math
D_*=\frac{15}{16}+a^\top D a,\qquad
\rho=\delta^2/D_* .
```

Choose positive $`\delta\le .001`$ sufficiently small so every tag mass is at least $`a_*`$, $`\rho\lt1/(20000m)`$ and $`\rho`$ is less than the least nonanchor gap $`|b^2-\ell_s\ell_t|`$. The anchor weight is specified last. With $`P_{st}=(\ell_s\ell_t-b^2)_+`$ on nonanchor tags put

```math
d=\sqrt{b^2-e+a^\top P a-\delta^2},\qquad
\ell_0=\frac43(d-a^\top\ell).
```

All nonanchor weights lie between $.8$ and $`1.0125`$, so $`.63\lt d\lt .66`$ and $`.5\lt\ell_0\lt .63`$. Every anchor product is strictly below $`b^2-\rho`$. The total target fallback probability in every class is $d$ by the moment constraints.

At $`b^2`$ the unperturbed excess is $`b^2-d^2+a^\top P a=e+\delta^2`$. All anchor cross terms of the perturbation vanish by the two moment constraints. The linear terms on the remaining tags vanish by orthogonality to $`Ka`$. Thus $`g_{ii}(b^2)=e`$ and $`g_{ij}(b^2)=e+\delta^2`$ for distinct classes. On $`[b^2-\rho,b^2]`$ the active tag set stays fixed. For distinct classes the slope is $`D_*`$ by orthogonality to $`Da`$ and the cross-block identity for $D$. This proves (1).

## Checks and scope

- [Exact rational replay](i20-value-branches.py) via `python3.13 -B metrics/information-dec20/i20-value-branches.py` constructs the signed directions by elimination for $`m=2,3,5`$. It checks the cutoff gap, all class-pair excesses, primary-output bounds and length margins. The anchor enters through $`d^2`$ and rational inequalities. Strings are never enumerated.
- [Lean](i20-value-branches.lean) v4.19.0 with project Mathlib under `--trust=0 -DwarningAsError=true` checks the slope implication, the entry estimate from one-sided and sum bounds, and positivity from the quadratic perturbation estimate. Each prints only `propext`, `Classical.choice` and `Quot.sound`. The signed directions, rotation, information inequalities and decoder test are mathematical arguments. These are author checks.

The [posterior libraries](i20-value-growing.md) at `8bd70d881` concern approximation at fixed alphabets. Here the finite alphabets grow with $m$. The lower bound leaves the exact optimum and its least sufficient support for these examples open. No priority claim.
