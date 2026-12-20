# A square-root log cost with linear mean interaction

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Lower inequality](i20-depend-mean.md) at `35b213265` · [Earlier upper example](i20-depend-moment.md) at `f337fc455` · [Damped channel](i20-depend-scale.md) at `67cb0bd8e`. Author proof with partial formal checks. Independent verification and priority are open. Class obligations are unchanged.

## Matching orders

Use natural logs. Let $P$ be positive on $r$ binary triples. Every full conditional has minimum atom at least $`s=1/28`$ and absolute alternating log odds at least $`d=\log(25/16)`$. The contrast is the sum of log atom probabilities on even triples minus the sum on odd triples. Its sign may change. At each $x$ use the [actual exterior](i20-depend-mean.md#a-finite-inequality) to measure $`w_{ij}(x)`$, the maximum absolute mixed difference of $`\log P`$ over two alternatives in each of blocks $`i,j`$, keeping all other blocks fixed at their values in $x$. Write $`W=\sum_{i\lt j}w_{ij}`$.

For **any fixed** $`C\gt 0`$ impose $`\mathbb E_P W\le Cr`$. The optimal log costs over admissible $P$ and a single visible pairwise Gibbs law $Q$ satisfy

```math
\inf_{P,Q}\log\sum_x P(x)^2/Q(x)=\Theta_C(\sqrt r),\qquad \inf_{P,Q}\log\max_x P(x)/Q(x)=\Theta_C(\sqrt r).
```

The same orders hold with $Q$ restricted to uniform. The [signed score argument](i20-depend-mean.md) gives the lower bound even for unrestricted visible pair edges. Here we construct a matching example against **uniform**. There are no auxiliary variables in the proposal. A random list establishes existence of a deterministic target table, without a restriction on its description length. The construction also has simultaneous orientation failure probability at most $`e^{-\Omega_C(\sqrt r)}`$ under $P$. The claim does not extend the lower bound to mixtures.

## Replace the sharp corner near the mean

Use the balanced channel with $`a=5/3`$ and $`b=11/3`$. Each center letter designates one odd triple. Raw weights are $a$ on each even triple, $b$ on the designated odd triple and one on the other odd triples. The row sum is $`8a`$ and a uniform random odd center gives mean weight $a$ at every output letter. For center word $j$ let $`F_j(x)=k\log a+m_j\log b`$, where $k$ counts even triples and $`m_j`$ counts matches. Under the raw product row the mean score is $`u=r\nu`$ with $`\nu=(1/2)\log a+(11/40)\log b\gt \log a`$ by strict relative entropy against uniform.

Fix $`A\ge4`$ and put $`R=A\sqrt r`$. Assume $`R\gt 1032`$. For score deviation $z$ set

```math
T(z)=\max\{1024/R,\ 1-(z/R)^2\},\qquad \phi(f)=f+2\log T(f-u)-\frac{(|f-u|-R)_+}{256}.
```

The correction $`\phi(f)-f`$ is nonpositive and $`1/128`$-Lipschitz. Indeed $T$ is $`2/R`$-Lipschitz and at least $`1024/R`$, so $`2\log T`$ has Lipschitz constant at most $`1/256`$. The outer penalty contributes another $`1/256`$. In particular $`\phi`$ is increasing. The outer corners will be handled by their weight, without differentiability assumptions.

Let $`D_j`$ have weights $`e^{\phi(F_j)}`$ and common normalizer $`Z_*`$. The raw summands have range below two and variance at most one. By Chebyshev, with raw probability at least $`3/4`$ we have $`|F_j-u|\le 2\sqrt r\le R/2`$. On this event $`T\ge3/4`$ and the outer penalty vanishes. Consequently

```math
Z_*\ge c_0(8a)^r,\qquad c_0=27/64,\qquad D_j\{|F_j-u|\gt 2R\}\le c_0^{-1}e^{-R/256}.
```

## The fixed target and the exceptional set

Put $`K=e^{u+2R+4}`$ and $`M=\lfloor e^{u-r\log a-3R-8}\rfloor`$. For large $r$ the list length grows exponentially and $`K\gt a^r`$. Use the same rounded cap as in the earlier construction,

```math
f(x)=k\log a+(\log b)\min\left\{\max_j m_j,\left\lfloor \frac{\log K-k\log a}{\log b}\right\rfloor\right\}, \qquad w(x)=e^{\phi(f(x))},\quad P(x)=w(x)/Z.
```

The [conditional row proof](i20-depend-scale.md#the-target-and-its-conditional-constraints) requires only the correction's Lipschitz constant. Before applying $`\phi`$, an eight-entry row after common scaling has even weights $a$ and odd weights each one or $b$. Indeed from a fixed exterior the best match count changes by at most one, and the rounded cap at an even completion equals the odd cap or one less. If the exterior best count meets the odd cap then the odd exponent equals that cap. Otherwise the even exponent equals the exterior best count. Either way each odd exponent is equal to the even one or one higher. This includes ties.

With $j$ enhanced odd entries, the original signed log contrast is $`4\log a-j\log b`$. Its absolute value is at least $`\log(1089/625)`$. The correction ranges by less than $`1/64`$ across a row, so the contrast changes by at most $`1/16`$. The remaining gap exceeds $d$. The atom floor remains at least $`(3/64)e^{-1/64}\gt s`$. Every one-block log increment has magnitude below two, so $`w_{ij}(x)\le4`$ everywhere.

Sample centers independently with independent uniform odd letters. Choose a uniform sending index and draw from $`D_j`$. Require $`|F_j-u|\le2R`$ and every other score strictly below $`u-2R-8`$. Given the sender and output, a competitor still has mean **raw** weight $`a^r`$. Markov and the union bound give competition probability at most $`(M-1)a^r e^{-u+2R+8}\le e^{-R}`$. Fix a list with failure probability at most

```math
\epsilon=c_0^{-1}e^{-R/256}+e^{-R}.
```

Call outputs of successful pairs good. Each identifies a unique sender. Replacing up to two triples changes any raw score by less than four. Thus throughout the entire two-block neighborhood of a good output the same sender wins and the cap is inactive. In particular all contrasts at the original output have the preferred positive sign. On the good set the target weight equals the damped sending weight. Everywhere $`w\le\sum_j e^{\phi(F_j)}`$ by monotonicity. Summation gives

```math
(1-\epsilon)M Z_*\le \sum_{x\text{ good}} w(x)\le Z\le M Z_*, \qquad P(\mathrm{bad})\le 2\epsilon
```

eventually. Because $`w\le K`$, uniform $Q$ satisfies

```math
\max_x P(x)/Q(x)\le\frac{2\cdot8^r K}{M Z_*} \le(4/c_0)e^{5R+12}.
```

## Actual mixed differences at the sampled exterior

Fix a good $x$ with sender $j$, let $`z=F_j(x)-u`$ and write $`T=T(z)`$. We show, with $`B=4\cdot1032^2`$, that

```math
T^2 w_{i\ell}(x)\le B/R^2
```

for **every** distinct pair $`i,\ell`$. The maximum may use four configurations different from $x$.

If $`T\le1032/R`$, the uniform bound of four suffices. Otherwise each corner obtained by varying two triples has taper at least $`T-8/R\gt T/2`$ and strictly above $`1024/R`$, by the Lipschitz bound and score range. All four corners use the quadratic formula and have zero outer penalty. Their normalized centered scores are of the form $`v,v+p,v+q,v+p+q`$ since the raw score is additive. Each is in $`[-1,1]`$ and $`|p|,|q|\le2/R`$.

For $`g(v)=1-v^2`$ let $`U=g(v)g(v+p+q)`$ and $`V=g(v+p)g(v+q)`$. Expanding gives

```math
U-V=-pq\big(2+v(v+p+q)+(v+p)(v+q)\big).
```

Thus $`|U-V|\le16/R^2`$ and both products are at least $`T^2/4`$. The mixed difference of the raw log score vanishes. That of the correction has absolute value $`2|\log U-\log V|\le128/(R^2 T^2)`$, proving the claim. This is a discrete estimate on the actual four corners.

At a good word, $`w(x)\le e^{F_j(x)}T^2`$. Multiplication therefore cancels the potentially large factor $`1/T^2`$. Summing first over good words, using the unique sender and then enlarging to all raw words for each center, gives

```math
\mathbb E_P w_{i\ell}\le \frac{M(8a)^r B}{Z R^2}+8\epsilon \le\frac{2B}{c_0 R^2}+8\epsilon.
```

The second term includes all center competitions, clipping and atypical scores outside the good set. Summing over pairs yields

```math
\mathbb E_P W\le \frac{B}{c_0 A^2}\,r+4r^2\epsilon .
```

Choose $A$ so $`B/(c_0 A^2)\le C/2`$. The second term is eventually below $`Cr/2`$, proving the claimed mean bound. At this fixed $A$ the maximum log ratio is $`O_C(\sqrt r)`$ and bounds the log reverse moment above.

## Checks and prior steps

The [earlier interval](i20-depend-mean.md#a-finite-inequality) had a square-root logarithmic loss in its upper example. Here the list estimate uses only the independent competitor conditioning familiar from [Polyanskiy, Poor and Verdú, Theorem 16 (2010)](https://web.mit.edu/~medard/www/Itpaperaward/Channel%20Coding%20Rate.pdf#page=6). The concentration and normalization are for the explicitly reweighted output. A decoding estimate alone would leave the weighted mixed differences unbounded in this proof.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout as in the [preceding verification](i20-depend-mean.md#verification-and-related-work).

```sh
python3.13 -B metrics/information-dec20/i20-depend-smooth.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-smooth.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Lean](i20-depend-smooth.lean) checks the real four-corner determinant estimate and the weighted log conversion. Pinned Lean 4.19.0 at trust zero with prebuilt libraries reports only standard axioms. [Exact tests](i20-depend-smooth.py) cover 233,567 interior rectangles and 2,132 edge anchors on integer score grids. These tests probe the inequalities, without sampling the list or the target. Normalization, probability and the remaining analytic steps are handwritten.
