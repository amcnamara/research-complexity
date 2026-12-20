# Four labels at fixed error beyond the Gaussian term

**COINS · i20-coins-remainder · seat 2 · 20 December 2026.** This sharpens the [critical seed result](i20-coins-critical.md) at `753cf2c09`. It uses the [signed shift proof](i20-coins-coefficient.md) at `1dca85885`, the [mask coupling](i20-coins-exponent.md) at `5fe40b3db` and the [private entropy certificate](i20-coins-private-sharp.md) at `2cb7811c8`.

## Bounds and scope

Alice sees a word of length $n$ over four letters. Bob sees its independently erased copy with blank probability $`q=2/3`$ and reveal probability $`r=1/3`$. Alice does not see the mask. They have independent private randomness and a uniform shared seed of $`C_n`$ bits. Alice sends a single fixed-length message of $`B_n`$ bits. Average over masks and coins, then bound the worst-input report TV to the uniform law on words differing everywhere from the input.

Fix error $`0\lt\epsilon\lt1`$, put $`d=\log_2(4/3)`$, $`\sigma=\sqrt{rq}`$ and $`z=\sigma\Phi^{-1}(1-\epsilon)`$ for the standard normal CDF $`\Phi`$. Let $`|C_n-n/3-s\sqrt n|\le1`$ for fixed $s$. The Gaussian message location is

```math
B_0=nqd+\max\{dz,(2+d)z-s\}\sqrt n.
```

Write $`B_{\min}`$ for the minimum sufficient message length. On the strictly sum-limited face $`s\lt2z`$,

```math
\boxed{B_0-O((\log n)^3)\le B_{\min}\le B_0+O(1).}
```

The lower-side loss improves to $`O(1)`$ for the entire class of first-hit table protocols below. The same bounded remainder holds for unrestricted protocols on the message-limited face $`s\ge2z`$. The upper estimate throughout follows from the [rounded allocation](i20-coins-critical.md#allocating-the-bits) with the [joint truncation check](i20-synth-critical.md) at `757fc7ff5`.

For unrestricted decoders when $`s\lt2z`$, growing savings remain open. The last section gives a matching obstruction to the projected stability inequalities, even when tested on every submeasure. It does not construct a code.

## Counting reports on each blank count

Use uniform input $X$, blank count $K$, report $Z$ and $`p_k=\Pr(K=k)`$. Include the shared seed in $J$ along with the message, so $`|\mathcal J|\le2^{B_n+C_n}`$. Let $`P_0`$ be the actual joint law and $`Q_*`$ the uniform valid input-report law. As in the [critical converse](i20-coins-critical.md#converse-at-the-two-cutoffs), lift $`\min(P_0(x,z'),Q_*(x,z'))`$ using the actual conditional distribution given the pair. The resulting measure $`\nu`$ has mass equal to mean overlap. Every restriction is dominated by $`P_0`$ on all variables and by $`Q_*`$ on the pair. Neither condition separately specifies a target law for the mask. In particular a normalized restriction need not satisfy a pointwise conditional cap for every input, as [CHECK's example](i20-check-strong.md) shows.

Define $`h_k=\nu(K=k)`$. For every fixed seed and choice of mask, revealed letters and decoder randomness, at most $`2^{B_n}`$ reports are available. Each avoids the uniform blank input letters with probability $`2^{-dk}`$. Hence

```math
h_k\le p_k\min(1,2^{B_n-dk}). \qquad (1)
```

Above $`B_n/d`$ the sum is $`O(n^{-1/2})`$ by a geometric series and $`\max p_k=O(n^{-1/2})`$ from Stirling's formula. Thus error at most $`\epsilon`$ forces $`B_n\ge d(nq+z\sqrt n)-O(1)`$ by Berry–Esseen and the positive normal density at the fixed quantile. This proves the message-limited claim.

**A sufficient condition for a bounded sum remainder.** For each $`x,j,k`$, let $`\mathcal D_{xjk}`$ be any set of reports. Suppose its target probability at $x$ is at most $`b_k`$, uniformly in $`x,j`$. Consider the part $`h'_k`$ of $`h_k`$ with $`Z\in\mathcal D_{XJk}`$. Let $`h_{xj}`$ denote the mass of this part at $`x,j`$, and $`w_{xj}=P_0(X=x,J=j)`$. Run the decoder with input $x$ supplying the revealed letters, forcing $J=j$ and drawing the mask and decoder coins as usual. Let $`a_{xj}`$ be the probability of a valid report and $`K=k`$ in that experiment. The two dominations give

```math
h_{xj}\le w_{xj}a_{xj},\qquad h_{xj}\le4^{-n}b_k.
```

For the latter, drop the restriction on $J$ after fixing the report set for that particular pair $`x,j`$. The validity count at fixed $j$ gives $`\sum_x a_{xj}\le4^np_k2^{-dk}`$. Multiply the two bounds and use Cauchy–Schwarz,

```math
(h'_k)^2\le\left(\sum_{x,j}w_{xj}4^{-n}b_k\right)\left(\sum_{x,j}a_{xj}\right) \le b_k\,p_k\,2^{B_n+C_n-dk}. \qquad (2)
```

No upper bound on the individual encoder probabilities is needed.

For a fixed word avoiding $x$ everywhere, the target mass of exactly $k$ matches with that word is

```math
\binom nk 2^{n-k}3^{-n}=p_k 2^{n-2k}.
```

In a [first-hit table](i20-coins-four.md#upper-bound-by-randomizing-the-table-index) the table is determined by $j$ and the encoder's first valid word is determined by $`x,j`$. A different word decoded by Bob must precede Alice's pair in the same order. It agrees with the input somewhere, necessarily on a blank since Bob checked every reveal. Reporting it on blanks makes the report invalid. Thus every valid report agrees with the encoder word on blanks. Under the original reveal rule it differs from that word at every reveal. This works for any fixed table list, with arbitrary randomized selection of the paid index. Applying (2) gives

```math
h_k\le p_k\min\{1,2^{-(2+d)(k-k_*)/2}\},\qquad k_*=\frac{n+B_n+C_n}{2+d}. \qquad (3)
```

More generally allow a bounded number of words for each $`x,j,k`$, and require every valid report to match one of them on at least $`k-c`$ sites, with fixed $`c\ge0`$. We may change any forbidden letters in these words to valid ones without losing a match. For $`3n/5\le k\le3n/4`$, the tail of the match count starting at $`k-c`$ costs at most a constant times the exact shell at $k$. Indeed the forward ratio at count $i$ is $`(n-i)/(2(i+1))`$, at most $`1/2`$ past $`n/2`$, and each backward step costs at most 6 up to $`3n/4`$. Use the union of these tails in (2). The binomial probability outside this central range is exponentially small. Summing above $`k_*`$ again loses only $`O(n^{-1/2})`$, giving $`k_*\ge nq+z\sqrt n-O(1)`$ at the required overlap. This includes all choices of reveal outputs in the first-hit scheme that keep its blank rule.

A protocol saving an unbounded number of bits along a subsequence with $`s\lt2z`$ would therefore have to leave, above $`k_*`$, more than $`O(n^{-1/2})`$ overlap outside every such bounded collection of match sets. This follows by applying (2) to the covered part only and comparing the remaining CDF deficit to the fixed quantile. The next bound ensures the cutoff is in the central range.

## A finite signed shift bound for arbitrary decoders

Send the seed as part of a private message, with $`R=(B_n+C_n)/n`$ and $`R_*=qd+1/3`$. Take **any** submeasure of $`\nu`$ of mass $`\beta`$ and normalize it to a law $Q$. In fact only the two dominations are used. Set

```math
\kappa=-n^{-1}\log_2\beta,\qquad \mu=q-\mathbb E_Q K/n,\qquad u=\kappa\log_2(e/\kappa),\qquad v=\kappa\log_2^2(e/\kappa).
```

Here $e$ denotes the natural base. We show, uniformly for sufficiently small $`\kappa\gt0`$,

```math
\boxed{R_*-R\le(2+d)\mu+O(v).} \qquad (4)
```

The [earlier signed inequality](i20-coins-coefficient.md#matching-the-paid-table-tilt) had an unspecified $`o(\sqrt\kappa)`$ along sequences tending to the critical rate. The improvement uses the strictly positive remainders in the local and integrated entropy tests. No rate convergence assumption is needed.

**Mask and input estimates.** Both full divergence to $`P_0`$ and pair divergence to $`Q_*`$ are at most $`n\kappa`$ bits. Under $Q$ let $A$ be the original reveal mask. Recouple its sequential conditional bits given $`X,J`$ with independent uniform thresholds, using the same uniforms at $`b=r+1/10000`$ to form an independent Bernoulli mask $B$ of density $b$. Sample $Z$ from its conditional law given $`X,J,A`$ under $Q$. Extend $B$ independently to $T$ at density $`t\in[b,1]`$. Use a uniform site $i$. Let $P$ denote the conditional input-letter law given $J$ and the other extended sites with their letters. Given the full input, $J$ and the other extended bits (data $`\mathcal F`$), let $`V,W`$ denote the response laws at $`B_i=0,1`$. Let $D$ be the response law given $`\mathcal F`$ and $`A_i=1`$, choosing any valid law on a null branch. Write

```math
L=\frac{bW-(b-r)V}{r},\qquad j=H_Q(J\mid X)/n,\qquad F=\int_b^1(\ell-\mathbb E H(P))\,dt,\qquad \ell=\log_2 3.
```

All integrals below are on this same interval unless restricted. The [input estimate](i20-coins-coefficient.md#tilted-protocol-and-two-masks) before replacing its error by little-oh, and [collision estimate (4)](i20-coins-exponent.md#response-kernels-at-the-original-density), give

```math
R\ge qd+j+F-d\mu-O(u),\qquad \int\mathbb E c\,dt=O(u),\qquad c=P\cdot V. \qquad (5)
```

Indeed the coupling costs $`O(nu)`$ bits of conditional mask information, with $`\mathbb E|A\setminus B|=O(n\kappa)`$. The new reveals cost at most $`n(b-r-\mu)\ell+O(nu)`$ in input entropy and the original ones at most $`2n(r+\mu)`$. The hidden input information in the report given $`J,B,X_B`$ is $`O(nu)`$, bounding the integrated product collision by revealing the remaining inputs in random order. This uses the new conditional mask law throughout.

**Strict local costs.** Use $`\lambda=\ell-1`$, $`m(V)=1-\|V\|_2^2`$, $`b_{\rm sq}(D)=\|D\|_2^2-1/2`$ and the [certificate weights and function](i20-coins-private-sharp.md#input-entropy-and-report-entropy) $`M,A_{\rm wt},B_{\rm wt},G_t`$. With $h$ binary entropy,

```math
G_t(V,D)=h(r)-t h(r/t)+(1-t)H(V)+tH((1-r/t)V+(r/t)D)-(\ell-1/3).
```

Define the genuine local slack and two nonnegative integrals

```math
\begin{aligned} S&=\ell-H(P)+(A_{\rm wt}-2\lambda)m(V)-M G_t(V,D)-B_{\rm wt}b_{\rm sq}(D),\\ X_0&=\int\mathbb E m(V)\,dt,\qquad Y=\int\mathbb E S_+\,dt . \end{aligned}
```

Write $`\phi(a)=a\log_2(e/a)`$ with $`\phi(0)=0`$. The [small-collision proof](i20-coins-exponent.md#stability-of-the-local-inequality) gives $`S_-\le C\phi(c)`$ before weakening the entropy continuity estimate to a fractional power. When violation is possible at small collision, every letter has either input or erased mass bounded below, by strict slack at a zero-collision profile leaving an unused letter. Thus trimming costs $`O(c)`$ in variation. The true reveal law $D$ needs no repair. Also $`H(P)\le\ell+C\phi(c)`$ since a modal letter $a$ of $V$ has $`P(a)\le3c`$. Concavity, extending the integral with zeros to unit length, gives

```math
\int\mathbb E S_-\,dt=O(v),\qquad F\ge-O(v).
```

For each such modal letter let $`D^*`$ split equally between the other two valid letters. Put $`e_a`$ for the point mass at $a$, and restrict the next integral to the active weight intervals. We claim

```math
Z_0=\int_{\rm active}\mathbb E\big[\|V-e_a\|_1+\|D-D^*\|_2^2\big]\,dt =O(X_0+Y+\phi(X_0)+v). \qquad (6)
```

Indeed $`\|V-e_a\|_1\le2m(V)`$. Evaluate $S$ instead at $`V=e_a`$ and $P$ uniform off $a$, keeping $D$ fixed. The resulting slack is at most $`S_++C(\phi(c)+\phi(m(V)))`$ by the entropy bounds. It is at least a fixed positive constant times $`\|D-D^*\|_2^2`$. To see this, write $`p=D(a)`$ and $w$ for the difference of the other two probabilities. In the [three-letter test](i20-coins-private-sharp.md#pointwise-entropy-tests), equalizing the split improves the objective by at least a strictly positive constant times $`w^2`$. After equalization, the right derivative at zero is strictly negative and the second derivative nonpositive, costing at least a positive constant times $p$. The [80 endpoint checks](i20-coins-coefficient.py) make both constants uniform. Convexity of the objective in density transfers this bound on each interval. Use $`\|D-D^*\|_2^2=3p^2/2+w^2/2`$ and integrate to obtain (6).

**Quantitative first variation.** Define $`\eta=\Pr_Q(A_i=1\mid\mathcal F)-r`$ and $`E_0=\kappa+\sqrt{\kappa(X_0+Z_0)}`$. We retain the following errors in the [first variation](i20-coins-coefficient.md#recover-the-first-order-change),

```math
\begin{aligned} \mathbb E\eta&=\mu,\qquad \mathbb E(\eta^2+\|L-D\|_2^2)=O(\kappa),\\ r(L-D)&=\eta(D-V)+E,\qquad \int\mathbb E\|E\|_2\,dt=O(\kappa+\sqrt{\kappa X_0}). \end{aligned}
```

Specifically $`E=\mathbb E[\xi(U-V)\mid\mathcal F]`$, with $U$ the report-letter kernel given $`X,J,A`$ and $`\xi=(\Pr(B_i=1\mid X,J,A)-\theta_0)/(1-\theta_0)-A_i`$, $`\theta_0=(b-r)/(1-r)`$. The multiplier $`\xi`$ has mean square $`O(\kappa)`$ and vanishes on reveals except on a set of probability $`O(\kappa)`$. On blanks use $`\mathbb E[\mathbf1_{\{A_i=0\}}\|U-V\|_2^2]\le\mathbb E m(V)`$ and Cauchy–Schwarz.

Expanding the square at $D$ now gives on active intervals

```math
b_{\rm sq}(L)-b_{\rm sq}(D)=\eta/r+O_{L^1}(E_0),
```

where the error denotes an integrated mean absolute bound. Replacing $`2\langle D,D-V\rangle`$ by 1 costs $`O(\sqrt{\kappa Z_0})`$ by (6) and Cauchy–Schwarz. The linear term cancels against $`B_{\rm wt}`$ since its integral is zero. For the entropy let $`O_0=(1-r/t)V+(r/t)D`$ and $`O=(1-r/t)V+(r/t)L`$. The [entropy derivative](i20-coins-coefficient.md#the-two-entropy-derivatives) gives, on those same intervals,

```math
t(H(O)-H(O_0))=\eta\log_2(2(t-r)/r)+O_{L^1}(E_0).
```

Here are the quantitative details. Near $`(V,D,L)=(e_a,D^*,D^*)`$, the three valid probabilities in each mixture stay uniformly positive since $`t\ge2/5`$. Taylor's quadratic remainder averages $`O(\kappa)`$. Replacing the directional derivative by its value at the specified profile costs $`O(\sqrt{\kappa Z_0})`$ by bounded second derivatives and Cauchy–Schwarz. The residual vector costs $`O(E_0)`$. Outside this fixed neighborhood the integrated probability is $`O(Z_0+\kappa)`$. The squared entropy change averages $`O(\kappa)`$ by the same reference-mixture estimate in the linked proof, using the lower bound $`1/6`$ on the reference weight when $`|\eta|\le r/2`$. Hence the exceptional contribution including the linear term is $`O(E_0)`$ by Cauchy–Schwarz.

The information cost of $T$ per site is at most $`h(r)-t h(r/t)+\mu\log_2(q/(t-r))+O(\kappa)`$ by the bounded second derivative estimate in the same proof. The two logarithms add to 2. Since $`H_Q(Z\mid X,J)/n\ge\ell-j-\kappa`$, writing $`m_0=\int M\,dt\gt1`$ gives

```math
\int M\mathbb E G_t(V,D)\,dt\ge m_0(1/3-j-2\mu)-O(E_0).
```

**Absorption.** The [shifted moment test](i20-coins-exponent.md#the-shifted-moment-test) has strictly positive slack for every degree, including the constant, uniformly bounded below. Each basis function is at most one. Thus for some fixed $`c_0\gt0`$,

```math
\int(2\lambda-A_{\rm wt})\mathbb E m(V)\,dt\ge c_0 X_0,\qquad \int B_{\rm wt}\mathbb E b_{\rm sq}(L)\,dt\ge0.
```

Combine these with the integrated identity for $S$ and the square correction,

```math
m_0(1/3-j-2\mu)+Y+c_0 X_0\le F+O(v+E_0).
```

By the tangent bound $`\phi(X_0)\le X_0\log_2(1/\kappa)+\kappa/\ln 2`$ and (6), the square-root error with any fixed multiplier is at most $`(Y+c_0 X_0)/2+O(v)`$ by completing squares. Consequently $`1/3-j-2\mu\le F+O(v)`$ when the left side is nonnegative. For negative values use $`F\ge-O(v)`$. Substitution in (5) proves (4).

## Applying the bound and measuring the loss

In counts, (4) says that for some fixed $`C\gt0`$ and sufficiently small positive $`\kappa`$,

```math
(2+d)(\mathbb E_Q K-k_*)\le C\log_2(1/\beta)\log_2^2(e/\kappa). \qquad (7)
```

Restrict $`\nu`$ before normalization to $`K\ge k_*+D(\log_2 n)^3`$. If its mass is at least $`1/n`$, then $`\kappa\le(\log_2 n)/n`$ and the right side of (7) is $`O((\log n)^3)`$ by monotonicity of $`v`$ near zero. Unit mass is impossible since the actual mask includes zero blanks with positive probability and $`k_*\gt0`$. Taking $D$ large gives a contradiction. The other mass is bounded by the binomial CDF at this enlarged cutoff. As in (1), Berry–Esseen gives $`k_*\ge nq+z\sqrt n-O((\log n)^3)`$, proving the unrestricted lower bound.

**Obstruction for all scalar restrictions.** On a single central count even perfect retention has $`-\log_2\beta\ge(\log_2 n)/2-O(1)`$. Combining many restrictions does not recover the missing order from (1) and (7) alone. More precisely, for any fixed positive constant $C$ in (7), take a sufficiently small fixed $`c_1\gt0`$ and set

```math
B_n=\lfloor B_0-c_1(\log_2 n)^3\rfloor,\qquad k_{\rm top}=\lceil nq+z\sqrt n+D_0\rceil .
```

Use the actual binomial masses up to $`k_{\rm top}`$ and zero above as a candidate for $`h_k`$. A fixed large $`D_0`$ ensures total mass at least $`1-\epsilon`$. Since $`s\lt2z`$, the slack in $`B_n-dk_{\rm top}`$ grows as a positive multiple of $`\sqrt n`$, so (1) holds. We show (7) holds for **every** submeasure of this candidate with small positive $`\kappa`$, including arbitrary fractions of each atom.

Let $`m=\max p_k`$. For a submeasure of mass $`\beta`$, normalize and put $`D'=k_{\rm top}-K`$. Each integer value has probability at most $`m/\beta`$. Thus

```math
\mathbb E D'\ge\sum_{j\ge1}(1-jm/\beta)_+\ge\frac{\beta}{2m}-\frac12 .
```

The last inequality follows from the trapezoid upper bound for the integral of a convex function on each unit interval. Positive left side in (7) requires $`\mathbb E D'\lt k_{\rm top}-k_*`$, which is $`O((\log n)^3)`$. Hence $`\beta=O((\log n)^3/\sqrt n)`$. For all large $n$ this gives $`\kappa\ge(\log_2 n)/(3n)`$. By monotonicity near zero the right side of (7) is at least $`(C/12)(\log_2 n)^3`$. The left side is at most $`c_1(\log_2 n)^3+O(1)`$. Choose $`c_1\lt C/12`$.

Thus the loss of order $`(\log n)^3`$ is sharp for the two scalar tests with arbitrary restrictions. This example has no decoder. The live gap is to use structure of report supports inside a count, as (2) does, or to construct a decoder evading concentration on short lists of matching words. A bound on the uncovered overlap of order $`n^{-1/2}`$ above the sum cutoff for some bounded list and bounded match deficit would suffice for a bounded remainder.

## Reproduction and status

[Lean](i20-coins-remainder.lean) checks `PrivateRemainder.shells`, `absorb`, `combine` and `slice` using `propext`, `Classical.choice` and `Quot.sound`. The [exact Python controls](i20-coins-remainder.py) test 42 count bounds from fixed permutations with input-dependent table probabilities through length four. All 11,926 wrong candidates were invalid. They also check 26,241 partial-atom cases in the distance estimate. The prior replay of 80 strict endpoints, 24 conditional mixtures and the shifted moment slack passes. [CHECK](i20-check-strong.md) at `823cb3a7c` covers the earlier global domination argument, including the failure of a per-input conditional cap. The entropy estimates, protocol counting and asymptotics here are handwritten and await independent review. Priority remains open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-remainder.py
python3.13 -B metrics/information-dec20/i20-coins-coefficient.py
python3.13 -B metrics/information-dec20/i20-coins-exponent.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-remainder.lean)
```
