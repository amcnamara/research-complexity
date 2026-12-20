# A Walsh spectrum obstruction from sign prediction

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Bounded log test](i20-depend-sign.md#the-information-in-the-probabilities-after-deleting-one-triple) at `374071721`, [weighted shifts](i20-depend-sign-groups.md) at `4db1c82a6` checked at `61f97b33f` and [unrelated fields](i20-depend-sign-fields.md) at `d0cb848c2`. Author argument with partial checks. Independent review and priority open. No class obligation changes.

## A conclusion for arbitrary proposals

Use the [sign assumptions](i20-depend-sign.md#sign-without-the-whole-conditional-row). A positive target $P$ on $r$ binary triples has full conditional atom floor $`s\gt 0`$ and absolute alternating conditional log contrast at least $`d\gt 0`$ everywhere. The mean sign disagreement $`\eta`$ of two conditionally independent completions tends to zero at some fixed free probability $`p\gt 0`$. All logs are natural.

Let $Q$ be **any** law on the same words with $`1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$. For some bounded real $u$, a positive fraction of the squared Walsh spectrum of $`Q^{1/2+iu}`$ lies outside **every** set of $`\exp(c_0 r)`$ characters, with $`c_0\gt 0`$. The constants including the range of $u$ depend only on the fixed parameters. The frequency $u$ may vary with $r$. In particular at least one such unit vector has Shannon entropy $`\Omega(r)`$ of its squared Walsh coefficients. At zero density define every complex power used here as zero.

This is a condition on the proposal, with no interaction hypothesis on either law. It gives exponential component cost for the following class, including unrelated directions even at the same site.

* Mix $K$ uniform laws on affine solution sets over $`\mathbb F_2`$, on all the visible bits. Equations within a component may overlap arbitrarily. Use arbitrary mixing probabilities. If the components have disjoint supports, fixed positive overlap requires $`\log K=\Omega(r)`$. The same holds with bounded multiplicity.
* Balanced overlap between components suffices even with unbounded multiplicity, as specified below. An arbitrary number of equations is allowed. A component described by $k$ binary parity checks expands into at most $`(3r+1)^k`$ real count slices, each attainable in the limit by a visible pairwise law using squared affine penalties. This expansion has subexponential cost if $`k\log r=o(r)`$. The binary result itself counts unexpanded components and requires no such bound.

These implications concern representational cost at fixed TV. The mixture label is the only auxiliary variable charged, and the sampling procedure is unrestricted. General visible pairwise components can have large Walsh spectra, for example a concentrated product of biased bits. This does not yet prove the unrestricted sign conjecture.

## A version with separate scales

Write $`Q=\sum_j q_j`$, with each nonnegative term including its mixing mass, and choose numbers $`m_j\gt 0`$. Assume fixed $`B,c,\beta\gt 0`$ satisfy

```math
\left\|\sum_j \sqrt{q_j/m_j}\right\|_2\le B,\qquad \sum_{x,j} q_j(x)\mathbf1_{\{P(x)\ge c m_j q_j(x)\}}\ge\beta. \qquad (1)
```

All norms of functions on words use counting measure. Set

```math
F_u(x)=\sum_j m_j^{-1/2+iu}q_j(x)^{1/2+iu}.
```

Then for some bounded $u$, the squared Walsh coefficients of $`F_u`$ outside every set of $`\exp(c_0 r)`$ characters have sum at least a constant $`b_0\gt 0`$. Constants can now also depend on (1). This gives the first assertion by taking just $`q_1=Q`$, $`m_1=1`$ and $`c=\beta=a_0/2`$, since words with $`P\lt c Q`$ contribute at most $c$ to the overlap. For the entropy assertion take the largest $`\lfloor\exp(c_0r)\rfloor`$ coefficients in modulus. Each squared coefficient outside has negative log at least $`c_0 r`$.

For a concrete sufficient balance condition, suppose at each word of positive $Q$ the nonzero fractions $`q_j(x)/Q(x)`$ are between $`1/(C m_j)`$ and $`C/m_j`$ with a fixed $C$. Then $`\sum_j\sqrt{q_j/m_j}\le\sqrt{C Q}`$ pointwise, and the second part of (1) follows as above with $`c=a_0/(2C)`$. For bounded multiplicity $b$, take $`m_j=1`$ and use Cauchy–Schwarz with $`B=\sqrt b`$, requiring no lower bound on a positive fraction. All-disjoint mixtures qualify.

To deduce the binary affine claim, drop components of codimension $`k\gt \epsilon r`$, keeping their original masses. Under $P$ their union has probability at most $`K(1-s)^{\epsilon r}`$. Indeed each affine system fixes $k$ pivot bits given the rest, and each bit still has both probabilities at least $s$ under partial conditioning. So along any subsequence with $`\log K=o(r)`$, the overlap on the retained components stays positive. Normalize them, which can only increase that overlap. For bounded multiplicity this preserves the hypotheses. For the balance condition, on words outside the dropped union the old fractions still apply and the retained sum in the norm is bounded by the old sum divided by the square root of the retained mass. More explicitly, the retained mass is at least $`a_0/2`$ and the original overlap outside the union on $`P\ge(a_0/4)Q`$ is at least $`a_0/2`$ for large $r$. Thus constants in (1) can be fixed independently of $`\epsilon`$.

The indicator of a codimension $k$ affine solution set is a sum of at most $`2^k`$ Walsh characters. Expand the product of $k$ factors $`(1\pm\chi)/2`$ for independent equations. Each term in $`F_u`$ is constant on its solution set and zero outside, so the total support has at most $`K 2^{\epsilon r}`$ characters. Choosing $`\epsilon\log 2\lt c_0`$ gives the contradiction.

## Detecting the contrast by one signed average

Let $`\pi(t)=(-1)^{|t|}`$, $`L=\log(1/s)`$ and $D$ a large fixed constant. Define

```math
\phi'(h)=\min(1,\max(0,1+h/D)),\quad \phi(h)=\int_{-\infty}^h\phi'(v)\,dv,\quad f(h)=e^{-h/2}\phi(h).
```

The last function is bounded, integrable and Lipschitz. Choose a free set $S$ by independent retention with probability $p$, write $`T=S^c`$, and let $`\tau_i(X_T)`$ be the majority prediction of the sign for $`i\in S`$. The expected number of wrong predictions under $P$ is at most $`pr\eta`$ by the conditional disagreement formula.

For a fixed tested $i$, write words as $`(t,z)`$ with $t$ at $i$ and $z$ the exterior. At each alternative letter $v$ and term $j$ use $`w=q_j(v,z)`$ and $`h_t=\log(P(t,z)/(m_j w))`$, omitting $`w=0`$. Consider

```math
A=\frac1{pr}\mathbb E_S\sum_{i\in S}\sum_z\tau_i \frac18\sum_{v,j} w\sum_t\pi(t)\phi(h_t).
```

On a correct exterior, Taylor's theorem at $`h_v`$, using $`|h_t-h_v|\le L`$ and the $`1/D`$ Lipschitz constant of $`\phi'`$, gives

```math
\tau_i \sum_t\pi(t)\phi(h_t)\ge d\,\phi'(h_v)-4L^2/D.
```

Where $`P(v,z)\ge c m_j w`$, we have $`\phi'(h_v)\ge1/2`$ for $D$ sufficiently large. For any test letter $t$ the absolute weighted summand is

```math
w|\phi(h_t)|=\sqrt{P(t,z)}\sqrt{q_j(v,z)/m_j}\,|f(h_t)|.
```

The total absolute cost on wrong exteriors in $A$ is at most $`B\|f\|_\infty\sqrt\eta`$. Indeed first sum in $j$, then write $`v=t+g`$ using binary addition and average over all eight $g$. Each shift is a permutation and Cauchy–Schwarz uses the first part of (1) and the target error probability. Average over masks and tested positions by Jensen. Likewise the mass in the second part of (1) lost on wrong exteriors is at most $`B\sqrt{\eta/c}`$, using $`w\le\sqrt{P(v,z)}\sqrt{w/m_j}/\sqrt c`$ on this event. Consequently

```math
A\ge\frac18\left(\frac d2(\beta-B\sqrt{\eta/c})-4L^2/D\right) -B\|f\|_\infty\sqrt\eta .
```

Fixing $D$ large enough then sending $r$ to infinity gives $`A\ge\delta\gt 0`$.

## Separating the two phases

Uniformly approximate $f$ by an integral $`\int_{-U}^U b(u)e^{-iu h}\,du`$ with $`\int |b|\le C_1`$, to accuracy $`\delta/(2B)`$. For instance convolve $f$ with a centered Gaussian of small standard deviation $`\sigma`$. The error is at most the Lipschitz constant times $`\sigma`$. By the Gaussian integral the resulting function has this representation over the whole real axis with

```math
b(u)=(2\pi)^{-1}e^{-\sigma^2 u^2/2}\int f(y)e^{iu y}\,dy.
```

Absolute integrability permits exchanging the integrals and then discarding the two tails uniformly. All choices are independent of $r$.

Let $`E_i`$ be uniform averaging over the eight letters at $i$ and define the linear operator

```math
R_S G(x)=\sum_{i\in S}\tau_i(x_T)\pi(x_i) (E_i G)(x).
```

Insert the approximation into the weighted summand above. The error after averaging is at most $`\delta/2`$ by the same Cauchy–Schwarz estimate without the wrong-sign indicator. As $`e^{-iu h_t}=P(t,z)^{-iu}(m_j w)^{iu}`$, the resulting quantity is

```math
\int_{-U}^U b(u)\,\frac1{pr}\mathbb E_S \left\langle P^{1/2+iu}, R_S F_u\right\rangle \,du
```

with the first argument conjugated. Hence for some $`|u|\le U`$,

```math
\frac1r\mathbb E_S \|R_S F_u\|_2\ge p\delta/(4C_1)=:\gamma\gt 0 . \qquad (2)
```

This step handles zero proposal terms and does not require the phases to have comparable sizes at neighboring words.

## A sparse Walsh input cannot have this response

Suppose $G$ has Walsh support of size at most $`k\ge1`$. For each fixed mask and each fixed value of its pins, restrict to the free bits. The Walsh support still has at most $k$ entries, because each original character restricts to a signed character. On that section the signs $`\tau_i`$ are constants.

Use the orthonormal Walsh basis. Averaging $`E_i`$ erases coefficients with a nonzero frequency in triple $i$, then multiplication by $`\pi(x_i)`$ shifts the surviving frequencies by the all-one triple there. If $V$ is the restricted function and $`V^+`$ replaces its Walsh coefficients by their absolute values, every output coefficient is bounded in modulus by the corresponding coefficient of

```math
Z V^+,\qquad Z=\sum_{i\in S}\pi(x_i).
```

This just drops the erasures and signs after taking absolute values. Also $`\|V^+\|_2=\|V\|_2`$ and $`|V^+(x)|^2\le k \|V\|_2^2/8^{|S|}`$ by Cauchy–Schwarz. Under the uniform law the summands of $Z$ are independent fair signs. For $`a^2=2r\log(2rk)`$ the probability of $`|Z|\gt a`$ is at most $`1/(rk)`$, by the exponential bound using $`\cosh t\le e^{t^2/2}`$. Split the squared norm at this threshold, using $`|Z|\le r`$ on the tail. By Parseval and summation over sections this yields

```math
\|R_S G\|_2^2\le (2r\log(2rk)+r)\|G\|_2^2.
```

For general $`F_u`$, project onto any $k$ characters and call the result $G$. Its norm is at most $B$ by (1), and $`\|R_S\|\le r`$ on the remainder by triangle inequality. Taking $`k=\lfloor\exp(c_0r)\rfloor`$ with $`c_0`$ sufficiently small, (2) forces $`\|F_u-G\|_2\ge\gamma/2`$. This proves the claimed tail bound.

## Scope of the balance assumption

A uniform overlap number is not automatic for linear checks. For example, on $`2l`$ visible bits write a word as $`(a,b)`$ and use all $`2^l`$ graph subspaces $`b=t a`$ in a field of size $`2^l`$, each with equal weight. Extra visible bits may be left uniform. Their common intersection at the zero pair has probability $`2^{-l}`$ under the mixture, while every pair with $`a\ne0`$ belongs to exactly one component. To see an unbounded norm loss at a common intersection, instead take **all** linear maps $`b=T a`$ over binary vectors with output dimension $l$ and input dimension $h$ much smaller than $l$. There are $`K=2^{lh}`$ labels. At $`(0,0)`$ all labels contribute, with total mass $`2^{-h}`$. At a nonzero $a$ each word receives $`K/2^l`$ equal contributions. Scaling all $`m_j=K/2^l`$ for the latter words makes the squared norm in (1) at least $`2^{l-h}`$. The first example shows why a common intersection by itself need not cause this problem. The second shows why one cannot assume the typical multiplicity gives the needed control. Neither is a counterexample to the sign conclusion. Both have small shared coordinate descriptions when $`l+h=o(r)`$.

A product of independent biased bits with one-probability $`b\ne1/2`$ illustrates a second limitation. At $`u=0`$ each single-bit amplitude has squared Walsh coefficients $`(1\pm2\sqrt{b(1-b)})/2`$. For $`0\lt b\lt 1`$ the product has exponentially small maximum squared coefficient despite being a single visible component. Thus sparsity of the amplitude cannot follow from component count alone. The earlier [conditional field argument](i20-depend-sign-fields.md) covers this case by different means.

## Checks

[Lean](i20-depend-sign-walsh.lean) checks the finite summation of the spectral split and the root-mass comparison with standard axioms at trust zero under Lean 4.19.0. The earlier [Taylor sum](i20-depend-sign.lean) verifies the scalar eight-term comparison. The [finite replay](i20-depend-sign-walsh.py) checks an overlapping affine example with four different complex multipliers, 21 Walsh frequencies, 729 sections and 13,824 signed outputs. Exact incidence counts for three linear-map mixtures give spike contributions 128, 16 and 4 at typical multiplicity. Phase approximation, error costs, spectral domination and deduction of the count bound are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-walsh.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-walsh.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
