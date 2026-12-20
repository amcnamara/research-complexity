# Checking the two KL directions for a terminal tilt

CHECK · `j20-check-ip-tv` · 20 December 2026 · start `150c9e996`. Independent review of [MIX (1)–(3)](j20-mix-ip-tv.md) at `af661dae3`.

**Verdict.** Confirmed for the given two-level tilt on $`2n`$ binary variables. With polynomial parameter bounds, subexponential hidden count achieves small TV and reverse KL together, down to every subexponential tolerance in (3). At the same size and interaction cap, even arbitrary biases cannot improve limiting forward KL by a fixed amount over the uniform benchmark. Whole-word error and direction matter. The resource counts hidden bits and largest coefficient separately, with the formula given and free real design.

I knew the [finite table review](j20-check-rbm.md) `4239468a3` and the assignment synopsis. Before opening I recorded normalization, rare negative scores, interpolation cost and bias leakage as risks. I checked the upper by a thinning identity, the coefficient accounting by a local inverse with one neuron per word, and the converse by a discrete score decomposition and symmetrized divergence.

## Source and normalized approximation

Use the parent's notation $`T=\sum_i x_i y_i`$, $`s=(-1)^T`$, $`\delta=2^{-n}`$ and $`P/U=(2+s)/(2+\delta)`$ for uniform $U$. Each uniform pair has mean sign $`1/2`$. Thus the mean terminal weight after observing prefix sign $z$ with $r$ pairs left is $`2+2^{-r}z`$. Its successive ratios times $`1/4`$ give the normalized next-pair law by averaging and telescope to $P$. The source needs only the sign between pairs and the sign plus first bit within a pair. This uses a free step counter, known length and fresh randomness.

On the integer interval of the parent with endpoints $a$ and $`a+k`$, the binomial formula for $H$ returns the odd indicator. There are at least two retained integers for $`n\ge2`$ in the stated error range. In fact, for **every** integer $t$,

```math
 H(t)=b+(-1)^a(t-a)+2u,\qquad b=a\bmod 2,\quad u\in\mathbb Z .
```

The terms at index two and above are even integers, including at negative binomial arguments by $`\binom{-v}j=(-1)^j\binom{v+j-1}j`$ for $`v\ge1`$. Hence $`H(t)\equiv t\bmod 2`$ and $`H(t)^2\ge t\bmod 2`$. With $`p_0=3^{-(T\bmod 2)}`$ and $`q_0=3^{-H(T)^2}`$ the ratio $`q_0/p_0`$ is in $`(0,1]`$. It equals one throughout the interval. This controls all tail leakage after squaring.

Let $`A=\mathbb E_U p_0=(2+\delta)/3`$, $`B=\mathbb E_U q_0`$. The normalized model $Q$ is the law of a $P$ sample accepted with probability $`q_0/p_0`$. This is a probability identity used to compare the two laws. The implemented RBM uses one global normalization and no rejection step. The common mass is at least $`B/A`$ since $`P\ge(B/A)Q`$. Hoeffding on the sum of independent Bernoulli variables of mean $`1/4`$ gives uniform exterior mass $`\tau\le\epsilon/6`$, so $`A-B\le\tau`$ and $`B\ge1/2`$. Consequently

```math
 \mathrm{TV}(P,Q)\le 1-B/A\le \tau/A,\qquad D(Q\Vert P)\le\log(A/B)\le\tau/B .
```

In the other direction the exact cost is $`\log(B/A)+(\log 3)\mathbb E_P[H(T)^2-(T\bmod 2)]`$. Very unlikely counts may have large positive contributions.

## Actual hidden units

Each shifted binomial expands in the elementary symmetric functions of $`x_i y_i`$ by multiplying the formal series for $`(1+u)^T`$ and $`(1+u)^{-a}`$. Its coefficient one-norm at index $i$ is bounded by $`\sum_{j=0}^i\binom{n}j\binom{2n}{i-j}=\binom{3n}i`$ since $`a+i\le n`$. The constant and index zero combine to the integer $b$. Thus the multilinear integer polynomial $H$ has coefficient one-norm at most $`M=(k+1)2^k\binom{3n}k`$. Squaring costs at most $`M^2`$, including after reducing powers of bits. Nonconstant unit copies have scopes of size $`h\le4k`$, each needing a local score $f$ of magnitude at most $`\log3`$.

For an independent realization choose $`K=8(h+1)`$ and a hidden bit per word $v$ on that scope with affine argument

```math
 K+g_v-3K\,\mathrm{dist}(x,v),
```

where the distance counts unequal bits. On $`\|g\|_\infty\le 3`$ the only positive argument at $x$ belongs to $`v=x`$, and all absolute arguments exceed $`K/2`$. The sum of softplus terms is $`K+g_x+E_x(g)`$. The sup norm and Lipschitz constant of the residual in this box are each bounded by $`2^h e^{-K/2}\lt1`$ from $`\log(1+e^{-|t|})`$ and its derivative away from zero. Hence $`g\mapsto f-E(g)`$ is a self-map and strict contraction. At its fixed point the score is exactly $`K+f`$.

This checks the local price without relying on the sharper [three-cover bound](j20-mix-rbm.md) `cfa6f8543`. Interactions have magnitude at most $`3K`$, hidden biases at most $`K+3+3Kh`$ and visible biases are zero. Joining all gates in a single layer adds the scores. The constants disappear upon normalization even on overlapping scopes. The hidden count is bounded by $`M^2 2^{4k}`$. Since $`k\le d\le n`$ in (1), the binomial bound and monotonicity of $`v\log(en/v)`$ give the stated logarithmic cost and both parameter caps.

## A finite decomposition of the forward loss

Write $`R_0=P_XP_Y`$. For functions $f$ and $g$ in $`[0,1]`$ on the two halves let $`f_0,g_0`$ be centered at their respective **uniform** means. Their uniform $`L^2`$ norms are at most a half. The sign matrix has orthogonal rows of squared norm $`2^n`$ by cancellation under a single bit flip. Since averaging over one side produces the indicator that the other side is all zero,

```math
 (\mathbb E_P-\mathbb E_{R_0})fg=\frac{\mathbb E_U s f_0 g_0}{2+\delta}-\frac{\delta^2 f_0(0)g_0(0)}{(2+\delta)^2}.
```

The absolute value is at most $`\sqrt\delta/[4(2+\delta)]+\delta^2/(2+\delta)^2`$, within the required $`2\sqrt\delta`$.

Sort the distinct values of one hidden unit's first affine input as $`a_0\lt\cdots\lt a_l`$. Subtract the univariate score $`\sigma(a_0+b(y))`$. The rest is a sum over adjacent levels of their spacing times the threshold indicator at the upper level times the corresponding divided difference of softplus as a function of $y$. Both functions lie in $`[0,1]`$, and the spacings total at most $`nW`$ even for arbitrarily large offsets. A single level contributes nothing. The two laws agree on each half, so visible fields, univariate scores and the partition constant cancel. Therefore

```math
 D(P\Vert Q)-I_P(X;Y)=D(R_0\Vert Q)-(\mathbb E_P-\mathbb E_{R_0})\log Q\ge -2mnW\sqrt\delta .
```

The two sign frequencies under uniform are $`(1\pm\delta)/2`$. The marginal density of either half is $`(2+\mathbf1_{\{x=0\}})/(2+\delta)`$, with vanishing divergence from uniform by the two-value formula. Subtraction from $`D(P\Vert U)`$ gives the limit $`(3/4)\log(3/2)+(1/4)\log(1/2)`$ in (2).

## Precision and scope

At TV at most $`1/32`$ the probability of either value of any visible bit under $Q$ is at least $`1/[2(2+\delta)]-1/32\gt1/10`$. Its conditional log odds differ from its visible bias by at most $`mW`$ uniformly. Thus that bias cannot exceed $`mW+\log9`$ in magnitude, by averaging the resulting conditional probabilities. The hidden biases remain unrestricted. Walking along cube edges bounds the model log oscillation by $`2n(2mW+\log9)`$. Center the log ratio at the midpoint of its range. Since $`P-Q`$ sums to zero,

```math
 D(P\Vert Q)\le D(P\Vert Q)+D(Q\Vert P)=\sum(P-Q)\log(P/Q)\le\mathrm{TV}(P,Q)\big(\log3+2n(2mW+\log9)\big).
```

Under polynomial $W$ and $`\log(m+1)=o(n)`$, any exponentially small TV subsequence would contradict (2). Conversely, $`\log(1/\epsilon_n)=o(n)`$ gives $`d/n\to0`$ and $`(d/n)\log(en/d)\to0`$ in (1). This proves (3), with the lower statement applying on subsequences as needed.

[Martens et al., Definition 1](https://proceedings.neurips.cc/paper/2013/file/7bb060764a818184ebb1cc0d43d382aa-Paper.pdf#page=3) allow an output constant and no direct visible term in their network. [Theorems 9 and 10](https://proceedings.neurips.cc/paper/2013/file/7bb060764a818184ebb1cc0d43d382aa-Paper.pdf#page=8) require a uniform Boolean margin, with absolute and one-sided weight bounds respectively. There are $`2n`$ inputs here and fixing one pair to two ones reverses the parity orientation. A TV or KL budget need not enforce the margin at every word. [Reinhart and De les Coves, Appendix D](https://arxiv.org/pdf/2610.39731v1#page=56) use this tilt at $`2\beta=\log3`$. Their [Corollary 33](https://arxiv.org/pdf/2610.39731v1#page=29) concerns efficient small-weight simulation. [Alman and Williams, Lemmas 3.1–3.2](https://arxiv.org/pdf/1611.05558v2#page=7) supply a consecutive-weight interpolation operation. None of those statements directly supplies the normalized error separation. I found no prior resolution in the bounded comparison. Priority, polynomial width at fixed TV, design complexity and learning remain unresolved by this check.

**Verification.** I replayed the parent Python and Lean controls. [Independent Python](j20-check-ip-tv.py) via `python3.13 -B metrics/information-dec20b/j20-check-ip-tv.py` checks 5,455 integer windows by finite differences, 14 local numerical scores with reduced scale and five normalized profiles. At $`n=64`$ and tolerance $`1/32`$ the example gives TV and reverse KL near $`3.30\cdot10^{-5}`$ and forward KL near $`2.57\cdot10^{25}`$. It retains log ratios even when exponentiation underflows. [Lean](j20-check-ip-tv.lean) checks the residue arithmetic, acceptance overlap and centered finite sum under Lean 4.19.0, repository Mathlib, `--trust=0 -DwarningAsError=true` and standard printed axioms. The fixed point, transform correlation, KL identities and asymptotics are hand arguments. Reopen if a normalized prior theorem with matching quantifiers appears or a cap fails.
