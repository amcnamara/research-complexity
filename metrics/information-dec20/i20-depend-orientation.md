# Fixed conditional orientations force exponential separation

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Previous counterexample](i20-depend-moment.md) at `f337fc455` · [Earlier tail guarantee](i20-depend.md) at `7124c3029`. This derivation uses the harmonic pinning identity supplied by seat 8 on `i20-synth-depend`. It relies on the [family 442 product bound](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md). Full independent review and priority are open. Class obligations are unchanged.

## Result and scope

Let $P$ be a positive law on $r$ visible binary triples. In each triple choose one parity orientation $`\sigma_i(t)=\pm(-1)^{|t|}`$, fixed across all exteriors. Suppose every full conditional $`p_i`$ has minimum atom at least $`s\gt 0`$ and

```math
\sum_t \sigma_i(t)\log p_i(t)\ge d,\qquad 0\lt d\le1.
```

Use natural logs. No assumption on mixed differences is needed. In particular the result holds under the proposed linear bound on their mean. Write $`\mathcal A`$ for the affinity $`\sum_x\sqrt{P(x)Q(x)}`$. Then for sufficiently large $r$ and every mixture $Q$ of $R$ visible pairwise Gibbs laws,

```math
1-\mathrm{TV}(P,Q)\le\mathcal A(P,Q)\le\sqrt R\,e^{-cr}, \qquad \sum_x P(x)^2/Q(x)\ge e^{2cr}/R
```

for an explicit $`c=c(s,d)\gt 0`$ below. All pair edges and strengths, including cross-block ones, are allowed. Mixture selection is the only hidden variable. We allow arbitrary mixing probabilities and limiting visible laws, with infinite cost for a missing target atom. There is no computational or timing restriction. In contrast, if the sign can depend on the exterior, the earlier example gives a subexponential cost for one uniform component even at vanishing mean interaction.

### Constants

Use the product theorem at floor $`s/2`$ and contrast $`d/2`$. Set

```math
\begin{aligned} g&=(s/2)(d/2)^2/64,\quad \kappa=\min\{g/8,g^2/(32\log^2(4/s))\},\quad L=\log(1/s),\\[0pt]
h&=sd/64,\quad \gamma=hd/4,\quad \zeta=\min\{s^2/8,\gamma/4\},\\[0pt]
\eta&=\min\{\kappa/32,\zeta/2,\zeta^2/(2L^2)\},\quad \beta=e^{-4\log(8)/\eta},\quad c=\beta\eta/4. \end{aligned}
```

It suffices that $`\beta r\ge\max\{2,16\log(16)/\kappa\}`$. These are existence bounds. No sharp rate is claimed.

## Pin the law shared by target and proposal

First take a single component $Q$. Suppose its affinity $A$ exceeds $`e^{-cr}`$. Define $`\mu(x)=\sqrt{P(x)Q(x)}/A`$. Direct substitution gives

```math
D(\mu\Vert P)+D(\mu\Vert Q)=-2\log A\lt 2cr.
```

Here $D$ is relative entropy. For a uniform $m$-subset $S$ of blocks, write $`T=S^c`$ and $`g_m=\mathbb E_S H_\mu(X_S\mid X_T)/m`$. Let $`e_m`$ be the average conditional total correlation per remaining block, the expectation over $S$ and $`z=X_T`$ under $`\mu`$ of

```math
\frac1m D\left(\mu_{S\mid z}\ \middle\Vert\ \bigotimes_{i\in S}\mu_{i\mid z}\right).
```

For $`m\ge2`$, removing a uniform index $i$ from $S$ and conditioning on it gives by the chain rule

```math
\mathbb E_{S,i} H_\mu(X_i\mid X_T)=m g_m-(m-1)g_{m-1}, \qquad e_m=(m-1)(g_m-g_{m-1}).
```

Thus for $`a=\lceil\beta r\rceil`$ we have $`\sum_{m=a}^r e_m/(m-1)\le\log 8`$. Since $`\sum_{m=a}^r1/(m-1)\ge\log(r/(a-1))\ge4\log(8)/\eta`$, choose $`m\ge a`$ with $`e_m\le\eta/4`$. For each fixed set, conditioning on the exterior costs at most the original divergences on average under $`\mu`$, by the chain rule. Since $`2cr\le\eta m/2`$, some $S$ and some exterior of positive $`\mu`$-mass satisfy

```math
D(M\Vert U)+D(M\Vert P_z)+D(M\Vert Q_z)\le\eta m ,
```

where $`M=\mu_{S\mid z}`$, $`P_z,Q_z`$ are the two conditionals, and $`U=\bigotimes_{i\in S}u_i`$ is the product of the marginals of $M$. In particular $`Q_z`$ is a genuine positive-mass section.

## Transfer the orientation to many product marginals

The function $`F=\log P_z`$ changes by at most $L$ on replacing one triple, by the full conditional floor. Couple $M$ sequentially to $U$ by maximal couplings of each conditional under $M$ with its marginal $`u_i`$. Given the entire past of the coupling the second draw has law $`u_i`$, so its joint law is $U$. The sum of the expected conditional divergences is $`D(M\Vert U)`$. Pinsker and Cauchy–Schwarz bound the expected number of mismatches by $`\sqrt{mD(M\Vert U)/2}`$. As $`H(U)\ge H(M)`$,

```math
D(U\Vert P_z) \le D(M\Vert P_z)+L\sqrt{mD(M\Vert U)/2} \le(\eta+L\sqrt{\eta/2})m\le\zeta m.
```

Two kinds of product marginal could fail the hypotheses of family 442.

1. If $`\min_t u_i(t)\lt s/2`$, the chain-rule contribution of this coordinate to $`D(U\Vert P_z)`$ is at least $`s^2/2`$. Indeed each conditional of $`P_z`$ given only earlier blocks is an average of full conditionals, so its distance in TV from $`u_i`$ is at least $`s/2`$. Apply Pinsker. There are at most $`m/4`$ such coordinates.

2. Among the rest let $J$ consist of those with $`\sum_t\sigma_i(t)\log u_i(t)\lt d/2`$. Form a product $V$ by replacing $`u_i`$ by $`v_i=u_i+h\sigma_i`$ on all of $J$. The atoms stay positive and mass stays one. Changing one marginal at a time increases $`\mathbb E F`$ by at least $`hd`$ per replacement. Indeed for each fixed exterior the signed log-density sum is the signed conditional contrast, since the common normalizing constant cancels. The same sign works for every intermediate product. For each replaced marginal,

```math
\begin{aligned} H(u_i)-H(v_i)&=h\sum_t\sigma_i(t)\log u_i(t)+D(v_i\Vert u_i)\\[0pt]
&\le hd/2+\sum_t h^2/u_i(t) \le hd/2+16h^2/s=3hd/4 . \end{aligned}
```

The first inequality uses $`\log x\le x-1`$. Hence $`0\le D(V\Vert P_z)\le D(U\Vert P_z)-\gamma |J|`$, giving $`|J|\le m/4`$. This step uses a shift **toward** the preferred parity. The entropy-increasing reflection of family 442 will move in the other direction.

## Affinity on the retained coordinates

Let $G$ be the remaining $`n\ge m/2`$ blocks and $`B=S\setminus G`$. Under $U$, the product $`U_G`$ is independent of $B$. Given any value $b$ of $B$ of positive $`Q_z`$ mass, the conditional proposal on $G$ is pairwise because fixing visible bits creates at most unary factors from incident edges. This remains valid for a limit by continuity on positive-mass sections. The [four-row reflection estimate](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md#the-high-density-sets-of-an-arbitrary-mixture) therefore gives

```math
\begin{aligned} \mathcal A(U,Q_z)&=\sum_{b:Q_{z,B}(b)\gt 0} \sqrt{U_B(b) Q_{z,B}(b)}\,\mathcal A(U_G,Q_{z,G\mid b})\\[0pt]
&\le4 e^{-\kappa n/8}. \end{aligned}
```

The marginal weights sum to at most one by Cauchy–Schwarz. No assertion about pairwise closure under marginalization is required. Normalizing the geometric mean of $U$ and $`Q_z`$ and using nonnegativity of relative entropy now gives

```math
\eta m\ge D(M\Vert U)+D(M\Vert Q_z) \ge-2\log\mathcal A(U,Q_z) \ge\kappa m/8-\log 16\ge\kappa m/16 ,
```

a contradiction. This proves the single-component estimate. For a mixture, subadditivity of the square root costs at most the sum of the square roots of the mixing weights, bounded by $`\sqrt R`$. Overlap is at most affinity. Jensen under $P$ for $`t\mapsto t^{-2}`$ applied to $`\sqrt{Q/P}`$ gives the reverse moment claim.

## A failure test and scope of checks

Fixed signs alone need not survive marginalization. For two blocks of signs $`x,y`$, put $`p(x)=x_1x_2x_3`$ and take log weight in bits

```math
p(x)+p(y)+J(x_1-x_2 x_3)y_1 .
```

Both full contrasts are eight bits at every exterior. Summing over $y$ multiplies the relative weight for $`p(x)=-1`$ by $`(2^{2J}+2^{-2J})/2`$ compared with the factor for $`p(x)=1`$. At $`J=2`$ this exceeds the original four-to-one odds, reversing the marginal sign. This is why the argument controls the number of failures on a selected section.

Seat 8's first-bit lift showed why closeness to products of full conditionals could fail after fixing a linear exterior. The useful replacement was the entropy profile for products of **section marginals**, applied here to the geometric mean law. [Austin, Lemma 8.3, v4 (2020)](https://arxiv.org/pdf/1809.10272v4#page=31) also conditions variables to reduce total correlation given a bound on dual total correlation. The averaging above allows conditioning on most indices and retaining a small fixed fraction. The proof does not assume small dual total correlation. The local [section check](i20-check.md) concerns the earlier mixed-difference estimate. It does not independently verify this result.

Run the following with a built Mathlib v4.19.0 checkout pointed to by `MATHLIB`, as in the [previous checks](i20-depend-moment.md#reuse-and-checks).

```sh
python3.13 -B metrics/information-dec20/i20-depend-orientation.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-orientation.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

The [exact check](i20-depend-orientation.py) tests 144 full conditionals, seven reversed marginals and 36 product shifts. [Lean](i20-depend-orientation.lean) proves positivity of the perturbed atoms and the eight-atom entropy cost inequality. Pinned Lean 4.19.0 at trust zero with prebuilt libraries reports only `propext`, `Classical.choice` and `Quot.sound`. The rest is handwritten.
