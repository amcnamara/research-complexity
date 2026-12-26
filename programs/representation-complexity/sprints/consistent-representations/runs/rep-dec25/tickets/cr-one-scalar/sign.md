# A sign test on actual positive inputs

RANK · `cr-one-scalar` · candidate hand proof · 26 December 2026 UTC

Keep [the ten-letter source](windows.md#a-fixed-stationary-instrument) at $`d=4`$. Suppose a real chronological scalar $f$ of arbitrary polylogarithmic width induces a normalized $`Q=f^2`$ with $`\delta=\mathrm{TV}(P,Q)\le 1/100`$. There is no assumption on $`Q/P`$. Use exactly the [trials and alternating split](screen.md#the-test). On the **plus** inputs alone, any randomized two-party protocol predicting the sign of the actual $f$ with at most $`\lfloor\log_2 m\rfloor-1`$ bits of worst-case communication has average error at least

```math
 \frac{1-8/(3\pi)}2-\delta-o(1)\ \gt\ 0.065
 \qquad (1)
```

for large $N$. This is an $`\Omega(s_N)`$ cost for error below $`6.5\%`$. Allow arbitrary local computation and public randomness, with both parties given the entire exterior, trial index, horizon, probe $G$, **direction $u$** and proposed function for free. Each party receives its own whole encoded rotation slots. Use either sign convention at zero. Only the average error under the specified displaced test is charged. Each such tested word has positive target probability. No accuracy on the center inputs is required.

This is different from the one-sided screening implication. The [nullity control](nullity.md) has constant sign throughout. The earlier [root comparison](../cr-thinning/root.md#where-the-phases-enter) at `55b92a2ef3ef1df628bbaee79c61c25d397ae61e` addresses exact phase correction or linear overlap on full words. Here even a two-sided guess at the phase, with free side information, has a local cost.

## A bounded response with polylogarithmic range

We first record a version of the [unweighted regression](segments.md#fitting-a-linear-response-before-quantizing) with two different scales. Write $`x=Ge`$, $`y=G(e\cos h+(0,u)\sin h)`$ as in [the test](screen.md#the-test). Retain its $`T,b,m,h,s`$. Draw Haar rotations given either endpoint and use the same subprobability measure on trials and exteriors. Write $`X=f(z,w)/\sqrt{\rho P_{-j}(z)s^2}`$ at displacement, where $w$ is the program in the trial. On this sample $`|X|^2=R(1+o(1))`$ with uniform relative factor and $`R=Q/P`$.

For each trial, exterior and frame there is a single column $B$ of the rotations $`g_0,\ldots,g_T`$ and a row $`D_u`$ linear in $u$. The scalar

```math
                              V=D_u B
```

on the whole encoded table, for each fixed $u$, has polylogarithmic sup norm and polylogarithmic chronological width in the rotation slots. Its alternating rank is thus also polylogarithmic. It may be set to zero on a discarded set of triples independent of $u$. On a set of plus samples of mass $`1-o(1)`$ we have

```math
 \int |X-V|^2=o(1),\qquad
 \mathbb E_+ |V|^2\le1+o(1),\qquad
 \mathbb E_0 |V|^2\le1+o(1).
 \qquad (2)
```

The last two bounds include the entire respective sample spaces.

Here are details on the scale change. Use [windows (6)](windows.md#rank-before-observations) with $`R_0=W^2`$, $`W\ge\lceil\log N\rceil`$ and $`K=(2R_0)^{20}`$. Set

```math
                         l=(2R_0)^{100(T+2)} .
```

This is polylogarithmic and every fixed power of $l$ is $`o(m)`$. Column failures set $B$ to zero at cost $`o(1)`$ in sample mass. The initial and step choices use the trial but are independent of $G,u$. The conditional covariance of $B$ has the [exact three-derivative version](segments.md#fitting-a-linear-response-before-quantizing) with $l$ in place of the local truncation degree and $`R_0`$ in place of the rank there. Indeed the same harmonic tail sum works with the larger fixed $T$ here. Its inverse ridge is set using $`l^{-120}`$. Select the derivatives by the circle argument and exclude outer readout norm exceeding $`l^2`$, costing $`o(1)`$ by the bound integrated over exteriors in windows (6). This gives $`\|D_u\|\le l^{162}`$ on retained triples and $`\|B\|\le R_0^{T+1}`$ everywhere. On excluded triples use the zero row.

The symmetric Taylor computation with the **exact** covariance gives integrated square error on included triples for the column-truncated $X$ bounded by

```math
 O\left( (2^{-2b}+3N^{-1/5}/\rho)/s^2+l^{-40}+h l^{400}\right)=o(1).
```

In particular $`s^{-2}`$ dominates every fixed power of $l$, the center energy is charged by the first term using [windows (4)](windows.md#simultaneous-empirical-control), and the truncation error selecting the derivatives is never divided by $`s^2`$. This proves the first estimate of (2) off the dropped triples and column failures. Since $V$ vanishes on both, the second follows from $`\mathbb E_+|X|^2\le1+o(1)`$. The third follows by [the alternating split estimate (3)](screen.md#an-alternating-split-estimate) on $`V^2`$ with $`h=m^{-100000}`$, uniformly even at fixed conditioning values. All entries of the column product and readout are polynomially bounded in $l$.

## Cost of a sign guess

Fix the coins and write $`B_*`$ for the sign guess table at a fixed trial, exterior, frame and direction. The final answer may be transmitted in one further bit. The leaf rectangles give ordinary rank at most $m$ and $`|B_*|\le1`$. Even a protocol promised only the plus inputs can be truncated at that depth and completed arbitrarily at each unfinished transcript, giving a bounded full table of the same cost. Use the same table for the center experiment. By [the alternating split estimate](screen.md#an-alternating-split-estimate) for $`V B_*`$, then by conditioning on the center column before $u$,

```math
 \mathbb E_+ V B_* = \mathbb E_0 V B_* +o(1)
 \le \mathbb E_0 |V|+o(1)\le \frac{8}{3\pi}+o(1).
 \qquad (3)
```

Indeed a fixed linear form on $`S^3`$ has mean absolute value $`8/(3\pi)`$ times its root mean square. Integrate the first-coordinate density $`2\sqrt{1-t^2}/\pi`$ and use (2) with Cauchy–Schwarz. The transfer is uniform, so average over the coins. We can use $X$ on the left instead by (2), since its first absolute moment on excluded inputs is $`o(1)`$ by Cauchy–Schwarz and $`\mathbb E_+|X|^2\le1+o(1)`$. We can also replace $X$ by $`\mathrm{sign}(f)\sqrt R`$ there by uniform relative accuracy.

If $k$ is the conditional probability of a wrong sign at a plus sample, then

```math
 \sqrt R(1-2k)\ \ge\ \min(1,R)-2k-(R-1)_+ .
```

For $`R\le1`$ use $`R\le\sqrt R\le1`$. For $`R\ge1`$ use $`\sqrt R-1\le R-1`$. The empirical bounds [windows (3)–(5)](windows.md#simultaneous-empirical-control) give $`\mathbb E_+\min(1,R)\ge 1-\delta-o(1)`$ and $`\mathbb E_+(R-1)_+\le\delta+o(1)`$. These hold at each fixed displaced program after averaging over trial and exterior. Combining with (3) proves (1).

## A smaller unresolved test

Success would also imply the following for every sufficiently large $N$. Take **one** fixed trial, exterior, probe and direction and two input laws $`\nu_+,\nu_0`$ on its rotation table, from independent Haar slots conditioned on the respective endpoints $y,x$. There must be a real chronological scalar $A$ of polylogarithmic slot widths and polylogarithmic sup norm on the entire table with

```math
 \begin{aligned}
 \mathbb E_{\nu_+} A^2&\le10,\qquad \mathbb E_{\nu_0} A^2\le 10+o(1),\\[0pt]
 \mathbb E_{\nu_+}\min(1,A^2)-\mathbb E_{\nu_0}\min(1,A^2)&\gt0.30 .
 \end{aligned}
 \qquad (4)
```

Take $`A=V`$ from (2). The plus clip averages at least $`0.99-o(1)`$ by (2), the 2-Lipschitz property and the empirical overlap. By [the independent direction inequality](tails.md) and (2) the center clip averages at most

```math
 1-c_{1,4}+o(1)=1-\frac{3\sqrt3}{4\pi}+o(1)\lt0.587
```

for large $N$. Integrate $`(1-4t^2)_+`$ against the first-coordinate density using $`t=\sin\theta`$. Dropping tuples with conditional plus second moment above ten loses at most $`0.1+o(1)`$ by Markov. Thus some remaining tuple has the required clip gap. The conditional center second moment follows by (3) in [the split estimate](screen.md#an-alternating-split-estimate). The labels of the slots use exactly the gate encodings in [windows](windows.md).

For **any** full real matrix $F$ approximating the clipped score in mean absolute error at most $`1/10`$ under *each* of these two laws, that same estimate gives

```math
 \sqrt{\mathrm{rank}_{\mathbb R} F}\ \|F\|_{L^2(\mathrm{independent\ slots})}
 \ \ge\ \frac{1}{10 C_T h}.
 \qquad (5)
```

In particular even a bounded-error approximation by a bounded real table costs rank $`\exp(\Omega(s_N))`$. Meanwhile every fixed moment of $A$ transfers with $`o(1)`$ error since a fixed power still has polylogarithmic rank and sup norm. Equation (4) isolates a single finite nonlinear comparison that would suffice to rule out the unrestricted scalar if shown impossible at these scales. Constructing such a table alone would not solve the word problem. A scalar would have to realize compatible answers on the whole family.

[Sign.lean](Sign.lean) checks the probability inequality, assembly of the error bound and the slack for extracting one table. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true` prints only `propext`, `Classical.choice` and `Quot.sound`. The [alternating tensor tests](screen.py) apply to the shared estimate. The regression, angular integrals, asymptotic representation and communication claims remain hand proofs.
