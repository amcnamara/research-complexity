# When a cover of the requests is exactly optimal

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [the capacity classification](j20-timing-inclusion-endpoint.md) at `478d15366`

**One inequality on stochastic matrices characterizes the entire forward interval where a cover is optimal, for every finite report channel with a unique capacity-achieving input law.** Throughout that interval, dividing the receiver budgets by the required overlap gives feasible worst-path budgets even with vanishing wire error. The interval is all budgets for an open set of asymmetric perturbations on the ternary exclusion support. It is a proper interval for another family.

## Model and mark

Use [the two-message model and prior bounds](j20-timing-inclusion-scales.md#prices-and-quantifiers) at `ad90c5c00`. Bob sees a binary request word of prescribed weight fraction tending to $`0\lt\rho\lt1`$. Alice sees the input word. There is no preliminary header. Bob sends first, Alice replies once and Bob reports independent outputs of $K$ on requests and dummies elsewhere. Unlimited independent shared coins are free and private tapes are independent. Require limiting inferior overlap at least $`0\lt\beta\le1`$ at the worst pair of words, taking one minus whole-report TV after averaging the coins.

Here use **nats** for all information, entropy and length rates, multiplying bit counts by $`\ln 2`$. Rates bound limiting superior costs per site and are closed by diagonal choice. At forward rate $f$, $`w_\beta`$ is the least reverse rate on every path with all framing charged. Write $`b_\beta`$ for the least $r$ at receiver budgets $`(\beta r,\beta f)`$, reverse then forward. These price the information in the incoming word conditional on the fixed recipient input, own tape and seed, taking separate suprema over recipient values and sender priors.

Let $`C=\max_v I_v(K)\gt0`$ be channel capacity, with $`I_v`$ channel information under input law $v$. Restrict to $`\rho C\lt f\lt C`$. Put

```math
 a=\rho C/f,\qquad m=\rho/a,\qquad R=h(\rho)-m h(a),
 \qquad (1)
```

where $h$ is binary entropy. Mark every requested site and a fraction $`(m-\rho)/(1-\rho)`$ of the remaining sites. A marked site has request posterior $a$. Send $K$ on all marked sites at rate $`m C=f`$. Bob keeps precisely the requested outputs. Thus $`w_1\le R`$. For example use a fixed covering design with blocks of asymptotic fraction $m$, transmitting a containing block, then the ordinary common-randomness simulation of $K$ on the block. The log-volume bound plus logarithmic overhead follows by a union bound on independent random blocks, as in [the deterministic hint result](../information-dec20/i20-timing-hint.md#upper-bound-from-covering-designs). Compare [Gordon, Kuperberg and Patashnik, v1, §1](https://arxiv.org/pdf/math/9502238v1#page=1) for covering designs. The issue here is optimality when both words may be randomized and the second need only enable a stochastic report.

More generally, for single membership $`S\sim\mathrm{Bernoulli}(\rho)`$ take a signal from $S$ with posterior $q$ and associated potential report channel $D$ from the input. We use the following prior bounds and common coding rule, from [`7175416fc`](j20-timing-inclusion-posterior.md#common-coding-and-minimax) and [`ad90c5c00`](j20-timing-inclusion-scales.md#prices-and-quantifiers). The constraints are $`\mathbb E q=\rho`$ and $`\mathbb E q D=\rho K`$ on all rows. For $`p=(p_0,p_1)`$ the two input laws given membership define

```math
 \begin{aligned}
 A&=h(\rho)-\mathbb E h(q),\qquad
 F_p=\mathbb E[(1-q)I_{p_0}(D)+q I_{p_1}(D)],\\[0pt]
 \min_{F_{(\pi,\pi)}\le f} A
 &\le\min(w_\beta,b_\beta)\le\max(w_\beta,b_\beta)
 \le w_1\le\min_{\max_p F_p\le f} A.
 \qquad (2)
 \end{aligned}
```

The first bound holds for any fixed independent test law $`\pi`$, by retaining overlap in each word pair. The last implements a common signal and potential reply using two words with vanishing error. Public activation with probability $`\beta`$ proves the receiver upper bound. The mark corresponds to masses $m$ at $`(a,K)`$ and $`1-m`$ at $`(0,D_0)`$ with $`D_0`$ input-independent.

## Exact matrix criterion

Fix a maximizing $`\pi`$ and write $`Q=\pi K`$. Remove unused outputs so $Q$ is positive. For all channels $D$ supported on the rows of $K$ put

```math
 L(D)=\sum_{x,y}\pi_x(D_x(y)-K_x(y))\ln\frac{K_x(y)}{Q_y},
 \quad H_a=-\ln(1-a),\quad \lambda=C/H_a .
```

Omit zero summands. The test is

```math
 I_\pi(D)\ \ge\space
 \Psi_a(L(D))=\lambda\ln\left(1+\frac{a}{1-a}\space
                     \exp\left(\frac{L(D)}{a\lambda}\right)\right)
 \quad\text{for every supported }D.
 \qquad (3)
```

* If (3) holds at any maximizing law, all prices in (2) are $R$ at every overlap.
* If the maximizing law is unique and (3) fails, then even $`w_1\lt R`$ by a common scheme with strict slack in both directions. Thus in this case both models improve on the mark. This conclusion alone gives no comparison between them below $R$.
* For fixed $K$ and $`\pi`$, the values of $`0\lt a\lt1`$ passing (3) form a relatively closed upper interval, possibly empty. It is nonempty exactly when both conditions below hold.

First, the rows with $`\pi_x\gt0`$ have **no common output** of positive probability. Second, for every real output vector $z$,

```math
 \left[K_x z=0\text{ whenever }\pi_x\gt0\right]\quad\Longrightarrow\quad
 \sum_{x,y}\pi_x K_x(y)z_y\ln\frac{K_x(y)}{Q_y}=0 .
 \qquad (4)
```

Equivalently, a common infinitesimal reweighting of the output columns preserving all these row sums cannot change information to first order. If the rows carrying positive input mass span the output space, (4) holds automatically. For fixed density only the part $`a\gt\rho`$ is needed. An upper interval in $a$ is a lower interval in $f$. At $`f=C`$ a constant first message suffices. At $`f=\rho C`$ the mark rate $`h(\rho)`$ follows by continuity from any passing interior interval. No interior test is asserted necessary at either endpoint.

### Supporting inequality and its converse

Write $`d(q\Vert a)`$ for binary divergence. By maximizing a linear function minus binary divergence over $q$, (3) is equivalent to

```math
 I_\pi(D)-C-\frac q a L(D)+\lambda d(q\Vert a)\ge0
 \quad (0\le q\le1).
 \qquad (5)
```

Indeed the maximizer in the expression for the right-hand side of (3) has odds $`a\exp(L(D)/(a\lambda))/(1-a)`$. At $`q=0`$, (5) reduces to nonnegativity of information and also holds for unrestricted channels with the linear term omitted. All positive-posterior channels in (2) are supported almost surely. Average (5) using $`\mathbb E q L(D)=0`$ and

```math
 d(q\Vert a)=\frac q a h(a)-h(q)-\left(\frac q a-1\right)H_a .
```

This yields $`F_{(\pi,\pi)}-f+\lambda(A-R)\ge0`$, proving sufficiency.

Conversely suppose (5) is negative for some $`q,D`$ and $`\pi`$ is unique. Add probability $`\epsilon`$ at $`(q,D)`$ and replace the main mark mass and channel by

```math
 m-\epsilon q/a,\qquad
 D_*=\frac{\rho K-\epsilon qD}{\rho-\epsilon q}.
```

Leave the rest at $`(0,D_0)`$. Both moments are exact and all probabilities are valid for small enough positive $`\epsilon`$ by support. The derivatives at zero are

```math
 v=A'=(q/a)h(a)-h(q),\qquad
 u=(\max_p F_p)'=I_\pi(D)-(q/a)(C+L(D)).
 \qquad (6)
```

For the formula for $u$ in (6), the unique maximizing pair at zero is $`(\pi,\pi)`$ since $`0\lt a\lt1`$. Expansion is uniform in the priors, because $`D_*`$ changes each positive row entry by a bounded relative amount of order $`\epsilon`$. The same holds for every positive output marginal. Taylor expansion of $`x\ln x`$ has remainder $`O(x\epsilon^2)`$ for such changes and the linear coefficient is continuous including absent cells. Thus all maximizing pairs approach the original one and the derivative equals the derivative there.

Now $`u+\lambda v`$ is exactly the left side of (5). Also permit $a$ in the main mark to change by a constant times $`\epsilon`$, replacing $m$ by $`\rho/a`$ throughout the perturbed formula. Along the unperturbed curve $`R'(a)=\rho H_a/a^2\gt0`$ and $`f'(a)=-\lambda R'(a)`$. We may therefore add any vector $`(-\lambda w,w)`$ to $`(u,v)`$. Choosing $`u/\lambda\lt w\lt -v`$ strictly decreases both rates. This proves the converse using the common coding bound in (2). No decrease is inferred from a loss on one rare branch alone.

### Why the range has no holes

Set $`x=q/a`$. In (5) the penalty divided by $C$ is $`d(xa\Vert a)/H_a`$. For fixed $x$ this is increasing weakly in $a$ on $`0\lt a\lt1`$, $`xa\le1`$. Indeed its expansion is a weighted average with weights $`a^j/j`$ for integers $`j\ge1`$ and coefficients

```math
 c_1=1-x+x\ln x,\qquad
 c_j=1-x+x\frac{x^{j-1}-1}{j-1}\quad(j\ge2).
 \qquad (7)
```

Expand both logarithms for $`xa\lt1`$ and use continuity at the upper endpoint. For $`x\gt0`$ convexity of $`t\mapsto x^t`$ shows the slopes increase from the right derivative at zero. At $`x=0`$ all coefficients equal one. Increasing $a$ multiplies the weights by an increasing sequence, so cannot lower the average, by pairwise symmetrization on finite truncations and then convergence. The allowed interval for $x$ also shrinks. Thus (3) becomes weakly easier and closure follows directly. The same proof gives the useful sufficient test

```math
 I_\pi(D)\ge C\exp(L(D)/C)\quad\text{for every supported }D,
 \qquad (8)
```

by keeping just $`c_1`$ as a lower bound on the penalty ratio and maximizing $`x L(D)-C c_1`$ over $`x\ge0`$. This is necessary for passing (3) at every $a$, by sending $a$ to zero in (3).

### When some interior mark passes

If a common output exists, use it deterministically on the rows carrying positive input mass and leave the other rows at $K$. This supported $D$ has zero information while (3) demands a strictly positive amount. If (4) fails, reweight these rows by $`1+\epsilon z_y`$ on output $y$, again leaving the others unchanged. For small nonzero $`\epsilon`$ the resulting information is exactly $`C+L(D)`$, since the output marginal has the same reweighting and all likelihood ratios on the used cells stay unchanged. But $`L(D)\ne0`$ and $`\Psi_a`$ is strictly convex with tangent $`C+L`$ at zero.

Conversely suppose both conditions hold. On the compact set of supported channels, $`I_\pi(D)`$ has a strictly positive minimum because independence would require a common output. Also, with some fixed $`b\gt0`$,

```math
 B(D)=I_\pi(D)-C-L(D)\ge b L(D)^2.
 \qquad (9)
```

This is [the linear residual argument](j20-timing-inclusion-endpoint.md#what-a-saving-requires) at (7) there, restricted to the positive rows of $`\pi`$. Explicitly, $`B(D)`$ is the divergence of $`\pi_x D_x(y)`$ from $`\pi_x K_x(y)(\pi D)_y/Q_y`$. Their difference is linear in the perturbation $`D-K`$ with zero row sums. On its kernel the perturbation on positive rows has the form $`K_x(y)z_y`$ with $`K_x z=0`$. Thus $L$ vanishes there by (4). Finite-dimensional linear factorization and Pinsker prove (9).

As $`a\uparrow1`$, $`\Psi_a(L)`$ converges uniformly on bounded intervals to $`\max(0,C+L)`$, using the log of a sum of two exponentials. On $`|L|\ge C/2`$ this limit is strictly below $`I_\pi(D)`$ uniformly by (9) and the positive minimum. On $`|L|\le C/2`$, $`\Psi_a''(L)`$ tends uniformly to zero. Indeed the curvature is $`q(1-q)/(a^2\lambda)`$ for the optimizing posterior in (5), and the log odds there are at least $`\ln a+H_a(1-1/(2a))`$. The tangent at zero and (9) now prove (3) for all sufficiently large $a$.

## Asymmetric examples

### A neighborhood where the mark is optimal at all densities and budgets

Take the ternary exclusion channel $`K_0`$ with zero diagonal and all other entries one half. Keep the diagonal zero and allow every other entry to vary by at most $`\epsilon=10^{-4}`$, preserving row sums. Every such $K$ passes (8). The three row entropies can all differ, ruling out input transitivity.

Here are explicit bounds. Let $v$ be uniform and $`\pi`$ any maximizing law. The row divergences to $v$ lie between $`\ln(3/2)`$ and $`\ln(3/2)+4\epsilon^2`$ by the chi-squared bound applied on each row's two outputs. Also $`D_{\rm KL}(vK\Vert v)\le4\epsilon^2`$ since every column marginal shifts by at most $`2\epsilon/3`$. Comparing the information of $v$ and $`\pi`$ by expansion around output $v$ gives $`C\gt0.4`$ and $`D_{\rm KL}(Q\Vert v)\le8\epsilon^2`$. Hence $`\|Q-v\|_1\le4\epsilon`$. Since $`(\pi K_0)_i=(1-\pi_i)/2`$, each $`|\pi_i-1/3|\le10\epsilon`$. On every used cell the log likelihood ratio differs from $`\ln(3/2)`$ by at most $`20\epsilon`$, using the mean value theorem.

Let $d$ denote the sum of absolute differences of the two joint laws in the divergence for (9). Put $`z_y=(\pi D)_y/Q_y-1`$. Taking row sums gives $`\|Kz\|_\infty\le d/\min_i\pi_i`$. In the maximum row-sum norm, $`K_0^{-1}`$ has norm three since it is the all-ones matrix minus twice the identity. Thus $`\|z\|_\infty\le4\|Kz\|_\infty`$ by $`\|K-K_0\|_\infty\le2\epsilon`$. Consequently

```math
 \sum_x\pi_x\|D_x-K_x\|_1\le d+\|z\|_\infty\le15d,\qquad
 |L(D)|\le300\epsilon d,\qquad |L(D)|\le40\epsilon.
```

Since $`B(D)\ge d^2/2`$, Taylor's bound $`C\exp(L/C)\le C+L+2L^2`$ on this range gives (8). Thus the mark gives the exact reverse rate at every forward budget $`\rho C\le f\le C`$, every density and every positive overlap. This includes the endpoints by monotonicity and direct coding.

### A proper interval

Start with inputs $`(i,j)`$ of two bits. In mode one reveal $i$ exactly. In mode two reveal $j$ flipped with probability $`p_{ij}`$. The mode is part of the output. Put

```math
 w_{ij}=1/2+(-1)^{i+j}\delta,\qquad
 (1-w_{ij})h(p_{ij})=h(1/4)/2,\qquad 0\lt p_{ij}\lt1/2.
```

Mode one has probability $`w_{ij}`$. Its binary mode entropy is the same on every row because the probabilities are complementary. Thus the full row entropies coincide. For small $`\delta\gt0`$ the flip probabilities exist and depend continuously on $`\delta`$. Uniform input gives uniform output by simultaneously complementing the bits and averaging the mode probabilities. **Also include one extra bit in the input and report it exactly**, taking two disjoint copies of this four-row channel. Without the extra bit the second-mode outputs would be common to all rows.

The matrix is invertible for sufficiently small positive $`\delta`$. Within each copy, under simultaneous complementation the even two-dimensional output space maps via the two distinct mode weights to the two-dimensional even input space. On the odd space the two output contrasts map to the functions $`(-1)^i w_{ij}`$ and $`(-1)^j(1-w_{ij})(1-2p_{ij})`$. These are independent by their relative signs on the two parities. Hence uniform input is the unique maximizing law for the enlarged channel. There is no common output and (4) holds. So (3) passes for all $a$ sufficiently near one.

At $`\delta=0`$ the same uniform law maximizes. Reweight the two modes by $`1+\eta,1-\eta`$ respectively, for a fixed $`0\lt\eta\lt1`$. This preserves row sums and changes the information by $`\eta h(1/4)/2`$, since the mode informations excluding the extra bit differ by $`h(1/4)`$. This gives a strict violation of (3) at any fixed $`a\in(0,1)`$. For small positive $`\delta`$ the violating channel remains supported and the inequality stays strict by continuity. For any fixed density, taking $`a=(1+\rho)/2`$ and then fixing such a small positive $`\delta`$ yields a single finite example where marking passes on a nontrivial lower interval of forward rates and loses strictly at larger interior rates. This is a change of the optimal scheme, with no assertion of a change in the receiver-to-wire inclusion there.

## Evidence

[Python](j20-timing-inclusion-mark.py) checks 1,024 ternary perturbations, 12,900 scaled divergences in (7), the distinction between four and eight rows, and nine mean-preserving exchanges testing (6) at the maximizing prior. At $`\delta=10^{-4}`$ the numerical violation of (3) at $`a=3/4`$ with $`\eta=1/2`$ exceeds $0.0039$ nats. The strict all-prior improvement uses the handwritten derivative argument. [Lean](j20-timing-inclusion-mark.lean) checks the first variation, simultaneous improvement and weighted coefficient comparisons, using only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The entropy, geometric and coding arguments are handwritten. Independent verification and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-mark"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
