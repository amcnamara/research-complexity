# How many exceptions and translations can a cover afford?

Use the [row estimate](bound.md) with its selector term retained. This gives a sharper price for row shifts and a direct way to test a menu against the support function of the added body. All logarithms are natural unless marked otherwise.

## Optimal reference for a uniform shift bound

Within each group assume the disjoint entries are positive and constant on each row. Write $f_{Ag}$ for the score in (1). In particular, if a row has normalized support slacks $1+\delta_{Ag},\delta_{Ag}$ at intersection sizes zero and one, then

```math
 f_{Ag}=\frac{|A|}{2(1+\delta_{Ag})}.
```

One may instead use a singleton **mean** as in (1). For any reference $\rho\ge1$, define $\alpha=1/(2\rho)$ and $s\gt1$ by

```math
 2s-s^{-2}=e^\alpha,\qquad
 q=\frac{2s^3-1}{2(1+s^3)},\qquad
 v=\frac{s^3}{1+s^3}.
 \qquad (16)
```

The left function increases continuously from one at $s=1$ to infinity. Let $\pi$ include each coordinate in the row independently with probability $q$. The channel $K$ drawing selectors $W$ given $A$ is unchanged from the base experiment. Select the row side surely at each coordinate in $A$ and independently with probability $1/3$ elsewhere. Thus $K\pi$ is a product law with row-side probability $v$.

Draw any row and feasible group with joint law $\nu_{AG}$, then draw $W$ by $K$ given the row. Write $\pi(\cdot\mid W)$ for the posterior in the reference experiment. For group widths $b_g$,

```math
 \boxed{\displaystyle
 \mathbb E\ln b_G
 \ \ge\ k\ln s+\mathbb E(f_{AG}-\alpha|A|)
   -\mathbb E_{W,G}D_{\rm KL}\big(\nu(\cdot\mid W,G)\Vert\pi(\cdot\mid W)\big).}
 \qquad (17)
```

Both posteriors here are laws of the **row**. To prove this, first fix a group with row law $\mu$. Keeping the selector term in (7), as in (8), gives

```math
 \ln b_g\ge \mathbb E_\mu f_{Ag}
       -D_{\rm KL}(\mu\Vert p)+D_{\rm KL}(K\mu\Vert Kp).
```

On one coordinate the two reference weights, for a row bit of one and zero respectively, obey

```math
 \begin{aligned}
 \tfrac14 e^\alpha (2v)&=s q,\\[0pt]
 \tfrac34(2v)^{1/3}(2(1-v))^{2/3}&=s(1-q).
 \end{aligned}
```

These are the base row probabilities multiplied by the score exponential and the geometric mean of the selector likelihood ratio given the bit. Taking logarithms and adding over coordinates gives

```math
 \alpha|A|+\mathbb E_{W\mid A}\ln\frac{(K\pi)(W)}{(Kp)(W)}
      = k\ln s+\ln\frac{\pi(A)}{p(A)}.
```

Substitute in the last rank bound. The two remaining relative entropies combine by the chain rule because the conditional selector law is $K$ in both experiments. Averaging over groups proves (17). For the complete row set with score exactly $`\alpha|A|`$ this choice of reference gives the best rate attainable by optimizing the row law in that rank bound. The penalty is nonnegative and vanishes at $\mu=\pi$. This is a statement about the inequality only.

### Using the price

The last term of (17) is the sum of the selector-conditioned group information $I(A;G\mid W)$ and

```math
 D_{\rm KL}(\nu_A\Vert\pi)-D_{\rm KL}(K\nu_A\Vert K\pi).
```

Here $\nu_A$ denotes the marginal row law. The information is at most $\ln L$ for $L$ choices. A group chosen independently of the row pays zero information. Alternatively, apply (17) separately within each group, drop its nonnegative selector dividend $D_{\rm KL}(K\mu\Vert K\pi)$ and optimize $\mu$ as in (7). This gives

```math
 b_g\ge s^k\sum_{A\in\mathcal F_g}
          \pi(A)\exp(f_{Ag}-\alpha|A|).
 \qquad (18)
```

It prices overlap once per group and uses every column in each group. The [original row bound (2)](bound.md) is recovered in the limit $\alpha\downarrow0$. Either bound allows summing the separate costs with any nonnegative weights. For instance, if weights $c_g$ cover every retained row to weight at least one by groups with $`f_{Ag}\ge\alpha|A|`$, then

```math
 \sum_g c_g b_g\ \ge\ s^k\eta,\qquad
 \eta=\pi\{\text{retained rows}\}.
 \qquad (19)
```

Other feasible rows may contribute as well. This permits fractional covers. When every group costs at most $b$, an integral menu yields $Lb\ge s^k\eta$. Equivalently take $\nu_A$ equal to $\pi$ conditioned on the retained set in (17) and use its actual conditional information. A deterministic choice of a new group on each cell lacks this guarantee.

For $\rho=2$ one has $\log_2 s\gt13/125$. At $x=2687/2500$, direct integer comparisons give

```math
 2x-x^{-2}\lt1+\tfrac14+\tfrac1{32}+\tfrac1{384}+\tfrac1{6144}\lt e^{1/4},
 \qquad x^{125}\gt2^{13}.
```

Therefore, for sufficiently large $n$, any of these hypotheses with residuals at most one gives $b\ge D^{3/2}$.

| $k$ | Upper bound on total cover weight | Lower bound on retained $\pi$ mass |
| --- | --- | --- |
| $\lceil15\log_2 D\rceil$ | $1$ | All nonempty rows, mass $1-(1-q)^k$ |
| $\lceil24\log_2 D\rceil$ | $D^{1/2}$ | $D^{-1/4}$ |
| $\lceil25\log_2 D\rceil$ | $D$ | $D^{-1/10}$ |

These are consequences of $k\log_2s+\log_2\eta-\log_2(\sum_g c_g)\ge(3/2)\log_2 D$. The mass of an exceptional family must be measured under the specified biased law. No artificial empty row or padding factor was used.

The two likelihood identities also apply separately on each coordinate. With references $\rho_j$ and corresponding $\alpha_j,s_j,q_j$ one can use the product law of rates $q_j$, replace $k\ln s$ by $\sum_j\ln s_j$ and replace the linear score by $\sum_{j\in A}\alpha_j$ throughout (17)–(19). This allows the residual estimates to concentrate on specified coordinates.

## Best translations in two numerical tests

These formulas evaluate exactly the strongest right sides of two particular inequalities. They use only support values and finite-dimensional variational expressions. They supply no claim about the computational cost of the optimizations.

Take one group with fixed embedding, scales $\lambda_A\gt0$ and normalized prices $u_A=w_A/\lambda_A$. Use the **original** support of $C_n+Q$. For nonnegative weights $z_A$ set

```math
 J_Q(z)=\sum_A z_A h_Q(u_A)-h_Q\left(\sum_A z_Au_A\right)
       =\min_{x\in Q}\sum_A z_A\Delta_A(x),\qquad
 \Delta_A(x)=h_Q(u_A)-u_A\cdot x .
```

This support difference is additive under Minkowski addition for fixed weights and prices. It vanishes precisely when all positive-weight prices have a common optimizer. A minimizing translation may be chosen at a vertex. Fix the choices before evaluating the rows.

### A single translation within a group

For a nonempty family $\mathcal F$ of retained nonempty rows, write $`d_A=|A|/2`$ and $`P_A^*=s^k \pi(A)e^{-\alpha|A|}`$. These are positive weights, without renormalization. The logarithm of the best bound (18) over all common translations is

```math
 \begin{aligned}
 &\max_{x\in Q}\ln\sum_{A\in\mathcal F}
       P_A^* \exp\big(d_A/(1+\Delta_A(x))\big)\\[0pt]
 &\quad=\max_{\mu,\ 0\le t_A\le1}
  \left\{\sum_{A\in\mathcal F}\mu_A
      \left[d_A(2t_A-t_A^2)-\ln\frac{\mu_A}{P_A^*}\right]
          -J_Q\big((\mu_A d_A t_A^2)_A\big)\right\}.
 \end{aligned}
 \qquad (20)
```

Use probability laws $\mu$ on $\mathcal F$, interpreting zero masses by continuity. Indeed, variational log-sum-exp is the row optimization in (7), and

```math
 (1+\Delta)^{-1}=\max_{0\le t\le1}\big(2t-(1+\Delta)t^2\big)
```

by completing a square at $t=(1+\Delta)^{-1}$. The optimizations are all maxima. For fixed $\mu,t$ maximize the remaining linear objective over **one** $x$ to obtain (20). In particular a maximizer of the weighted price sum attains the test for optimal $\mu,t$. This observation would fail if each row could maximize its own price at no cost.

For a supplied family of jointly tightened witnesses with shifts $\delta_A$, the same calculation replaces $J_Q(z)$ by the infimum of $\sum_A z_A\delta_A$ over that family, using suprema throughout. Every shift there must come from the **same** columns, lifted representatives, bounds and body. Independent rowwise infima are insufficient. The support difference for the untightened pair only gives an upper bound on this infimum when tightening at every translation is allowed.

### One translation per column with large disjoint entries

Use [the fixed-size bound (9)](caps.md) on the full row and column sizes $u,v$ there, renaming its size probability $\pi$ as $\pi_0$. Let $\mathcal F$ be the retained rows, $\sigma$ the uniform probability on **all** rows of size $u$, and $b\ge1$ a common upper bound on the width. For any $\mu$ on $\mathcal F$, let

```math
 z_{AB}=\mu_A\Pr(B\mid A,\ |A\cap B|=1)
```

using a uniform column of size $v$ before conditioning. Normalize the slack by $\lambda_A$. Each disjoint entry is at least one. The single-hit entry is $\Delta_A(x_B)$, with $x_B\in Q$ chosen once for the column. The smallest capped, $\mu$-weighted single-hit mean over all choices is

```math
 H_b(\mu)=\sum_B\min_{I\subseteq\mathcal F}
       \left[b\sum_{A\notin I}z_{AB}
              +J_Q\big((z_{AB}1_{A\in I})_A\big)\right].
 \qquad (21)
```

Indeed, for each column first write the sum of the minima with $b$ as a minimum over subsets where the uncapped term is used. Exchange this minimum with the minimum over $x_B$. Optimize **one** weighted price in that column on the retained subset. Every row is still tested on all columns. The subset records which losses are charged at the cap. Without clipping use $I=\mathcal F$.

Since $h_A=1$ on retained rows and all others can be set to zero, the best log bound from (9) using cap $b$ is exactly

```math
 \ln b\ \ge\ \ln(\pi_0/C_k)+\Gamma+
      \max_{\mu}\left[-D_{\rm KL}(\mu\Vert\sigma)-\Lambda H_b(\mu)\right].
 \qquad (22)
```

Here relative entropy includes the restriction penalty against the full $\sigma$. The formula follows by the same log-sum-exp substitution and maximizing over all column choices. For an assumed budget $b$ use that budget in (21), including for any factor padding. The test can refute the budget. It does not allow one to charge only distinct numerical columns across separately tested bodies.

The earlier [column criterion](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/expanded-probes/columns.md) at `b451c37bac18107506ca3dea39042eb10964c802` already optimizes one translation per column using support differences. Equations (20)–(22) combine the optimized row weights with the reciprocal price for a common translation or the capped price of single hits. Any count of groups must still include the entire positive factor budget for each use. With a single common factorization shared by multiple groups a stronger application may be possible, but requires that very factorization.

## Reproduction

Run `python3 -B menu.py` here. It checks the rational cutoff, enumerates 20,148 positive joint atoms in small correlated group examples, and evaluates (17) via both posterior distributions and the original entropy difference. It compares (20) on 199 retained rows and the two versions of (21)–(22) on 7,776 joint column choices for asymmetric three-point hulls. It checks 2,144 subset masks with 70 strict improvements over charging all losses uncapped. The integer comparisons and rational probability identities are exact. The entropy, exponential and floating weight comparisons use absolute tolerance $10^{-10}$. These tests audit the numerical identities independently of whether a small width exists in any example.
