# Exact one-letter cost and the gain from two sites

**CHECK · i20-check-pair · 20 December 2026.** Independent review of [COINS](i20-coins-seed-region.md) at `8f3c7999a` against [region (4)](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region) at `e42652db9`. I get a strict separation and an exact formula for the one-letter minimum sum. In bits per site,

```math
0.02806812\lt\min_{(R,S)\text{ in (4)}}(R+S)\lt0.02806813,\qquad (R,S)=(0.025,0)\text{ is achievable with pairs}.
```

The minimum is attained at zero seed within the sufficient region. The operational minimum remains open. Before reading the proof I recorded four possible failures on the ticket, covering rare posteriors, joint accuracy, unpaid seed and tailored word tests. I had previously checked other COINS erasure arguments.

## Experiment and timing

Write $`x=(s,i)`$ for a sign and one of three indices. Bob alone sees the state with probability one half and a blank otherwise, independently per site. The report row $`B_x(t)`$ assigns $t$ to the wrong sign, $`1-t-e`$ to the correct sign, zero to $i$ and $`e/2`$ to each other index. Use

```math
w=1/4,\quad \theta=1/5,\quad \delta=3/50,\quad p=w-\theta\delta=119/500,\quad e=6/125,\qquad B_x=B_x(p).
```

Any function of one report with values in the unit interval has expectations $`b_x`$ of range at most one half, since every pair of rows overlaps by at least $`2p+e/2=1/2`$. Replace the function by a function of the observation with value $`a=\max(0,2\max b_x-1)`$ on a blank and $`2b_x-a`$ on reveals. Both lie in the unit interval and the expectation agrees at every input. Starting with any event on a word, perform this substitution on each coordinate section, fixing the other arguments. Independence and iterated expectation preserve every row. This protocol requires the event beforehand. The cost comparison below requires one common report before questions arrive, with vanishing maximum input-word TV after averaging the observation and all coins.

## A dual bound valid on every posterior

Work in nats. Let $h$ be binary entropy and write $`\ell(t)=\ln(t/(1-t))`$. Under uniform input $X$, each one-letter choice draws $U$ from $X$ and $Z$ from the observation $Y$ and $U$. The blank is independent of the input and auxiliary. The required sum in (4) is

```math
I(X;U\mid Y)+I(Z;U\mid X)=\tfrac12\ln 6+H(B_x)-\mathbb E_U\left[\tfrac12 H(X\mid U=u)+\mathbb E_{X\mid u} H(Z\mid X=x,U=u)\right].
```

Fix a used auxiliary value. At every positive posterior cell the excluded index stays impossible by nonnegativity. Let $t$ be wrong-sign mass, $v$ total index mass and $r$ a reference conditional index fraction. For arbitrary $L$ define

```math
C=1/(1-r),\quad \rho=\ln(2(1-r)/r),\quad \lambda=L-\ln C,\quad f(t)=h(t)-Lt.
```

Nonnegative relative entropy of the conditional remainder against $`(1-r,r/2,r/2)`$ gives

```math
H(Z\mid x,u)-\lambda t-\rho v\le f(t)+\ln C.
```

Equality holds with that conditional remainder. Include $`t=1`$ by continuity. The averages of $t,v$ are prescribed as $p,e$.

Let $P$ be the input posterior. A missing index gives $`H(P)\le\ln4`$, so the score $`H(P)/2+\mathbb E_P f(t)`$ is strictly below $`\ln(6)/2+f(w)`$ whenever

```math
\ln(1+\exp(-L))-h(w)+Lw\lt\tfrac12\ln(3/2). \qquad (A)
```

In the optimization below $x$ denotes a scalar distance. Subscripts on report rows still denote states. With all three indices present the blank output can only be a sign. Its contributions to wrong-sign mass for the two signs are $`a=w-x,\ b=w+x`$ in some order, with $`0\le x\le w`$. They are lower bounds on the respective total wrong probabilities. Put $`t_0=1/(1+\exp L)`$. For $`t_0\lt w`$ the best relaxed score uses $`\max(a,t_0)`$ and $b$, since $f$ decreases beyond its mode. Replacing $`x\gt w-t_0`$ by $`w-t_0`$ can only help. For the rest, conditional entropy of the index is at most $`\ln3`$. Optimizing the sign weights gives the upper envelope

```math
\tfrac12\ln3+\tfrac12\ln J(x),\qquad J(x)=\exp(2f(a))+\exp(2f(b)),\quad 0\le x\le w-t_0 .
```

This follows by subtracting half the divergence of the sign weights from the normalized exponential weights. It includes a missing sign and posteriors with different sets of indices at the two signs.

### Separate check of the parent's comparison

At $`L=\ln3+8/5`$, (A) follows from $`\exp(8/5)\gt4`$ by the cubic Taylor lower bound, $`\ln(4/3)\gt2/7`$ and $`\ln(3/2)\gt2/5`$ by integrating the reciprocal about the midpoint. The gain is below $`1/12-2/7+2/5\lt1/5`$.

Write $`f(w+y)=f(w)-(8/5)y-D(w+y\Vert w)`$ with binary divergence. The curvature $`k(t)=1/t+1/(1-t)`$ is decreasing and convex up to one half. Integrating twice gives larger divergence on the left at distance $x$, and mean divergence at least $`k(w)x^2/2=8x^2/3`$. Assign the larger sign mass $`1/2+u`$ to the left, which has the larger $f$. Half the sign entropy loss is at least $`u^2`$ by curvature at least four. Thus the gain over the symmetric point is at most

```math
-(u-8x/5)^2-(8/75)x^2 .
```

The symmetric point is feasible for the relaxed bound, with fair blank, uniform posterior and no wrong signs on reveal. Taking $`r=e/(1-w)`$ gives the parent's lower bound $`(8/5)(w-p)-D(B_x(p)\Vert B_x(w))`$. This certifies the comparison. For the constrained minimum the desired wrong mass is smaller than $w$.

## Calibrating the exact optimum

For $`x\in[0.0604180808,0.0604180810]`$ set

```math
q(x)=\tfrac12+\frac{w-p}{2x},\qquad L(x)=\frac{\ell(q(x))}{4x}+\frac{h(b)-h(a)}{2x}.
```

Then $`qa+(1-q)b=p`$ and $`\ell(q)=2(f(a)-f(b))`$ at this level. Take a root $`x_*`$ in the interval of

```math
q(x)(L(x)+\ell(a))-(1-q(x))(L(x)+\ell(b))=0. \qquad (B)
```

The [rational check](i20-check-pair.py) gives positive and negative endpoint signs respectively. Continuity gives existence. Throughout this interval $`2.77\lt L(x)\lt2.78`$, $`a\gt t_0`$, and (A) holds. For the level enclosure the first term decreases, the second increases as the centered average of the convex function $`h'`$ on this range. For (A) use $`\exp(2.77)\gt15`$ by eight Taylor terms beyond the constant.

**Global comparison.** Fix $`L=L(x_*)`$ and vary the blank split $x$ with this level held fixed. Put $`s(t)=L+\ell(t)`$, positive for $`t\gt t_0`$. On the interior the derivative of $J$ has the opposite sign to

```math
G(x)=\ln s(b)-\ln s(a)-2(f(a)-f(b)).
```

Indeed $`J'(x)/2=s(a)\exp(2f(a))-s(b)\exp(2f(b))`$. Both $`G(0)`$ and $`G(x_*)`$ vanish, the latter by (B) and the sign weights. Now

```math
G'(x)=F(a)+F(b),\qquad F(t)=k(t)/s(t)-2s(t),\qquad s^3 F''=k''s^2-3kk's+2k^3-2k's^3\gt0 .
```

Here $`s'=k`$ and $`k'\le0`$ below one half. Hence $`G''(x)=F'(b)-F'(a)\gt0`$ for positive interior $x$. Strict convexity forces $G$ negative between its zeros and positive beyond. Thus $`x_*`$ maximizes $J$, including endpoints by continuity. The missing-index case was strictly worse even than the symmetric split.

**Equality.** Set $`r=e/(1-p)`$, and use $`a,b,q`$ at the root. Alice's binary auxiliary agrees with the state sign with probability $q$. On a blank output the auxiliary sign with probability $`1-2a`$, and its opposite otherwise. At a reveal the decoder knows whether the auxiliary agreed. With $t$ equal to $a$ on agreement and $b$ otherwise, output a uniform allowed index with probability $`2r(1-t)\lt1`$, and otherwise the correct sign. Each state then has wrong mass $p$ and index mass $e$ after averaging. At uniform prior, signs given the auxiliary have the optimizing weights and indices are uniform. Every dual bound is tight. At any prior, $`I(X;U\mid Y)\le(\ln2-h(q))/2`$, with the report cost unchanged since both conditional row entropies and their weights are state independent. Thus the minimum sum in nats, attained by paying the whole sum as message rate, is

```math
\frac{\ln2-h(q)}2+h(p)-q h(a)-(1-q)h(b). \qquad (C)
```

The common conditional remainder cancels in the entropy difference. Time sharing cannot evade the bound. For approximate target closures at uniform prior preserve the joint input-report law and the two conditional entropies averaged over the auxiliary. These use at most 29 independent probabilities and two scalars. Carathéodory gives at most 32 auxiliary values and compactness then gives an exact limit law.

## Joint check of the pair construction

Use the [parent decoder](i20-coins-seed-region.md#a-pair-of-sites) and draw a binary auxiliary with $`T=U s_1s_2`$ of mean $`\theta`$. Reveals independently give a uniform allowed index with probability $`2e`$, else the correct sign. On one blank the probability of using $U$ times the revealed sign is one half plus $`2\delta`$ after a revealed index, or one half plus $`4\delta(1-e)/(1-2e)`$ after a sign. On two blanks each sign pair has probability $`(1+cUz_1z_2)/4`$ with $`c=-8\delta+16\theta\delta^2`$.

Let $`d_j`$ move signed mass $`\delta`$ from the correct to the wrong sign. Write $`B_j=B_{x_j}(p)`$. I find the entire report law given the inputs and $`T=t`$ is

```math
D_t=(B_1+(\theta-t)d_1)\otimes(B_2+(\theta-t)d_2)-(1-t\theta)d_1\otimes d_2.
```

Indeed the mean single-blank bias is $`4\delta`$, giving wrong probability $`w-t\delta`$ at either site. Each allowed index has mass $`e/2`$, with joint mass $`(e/2)(w-t\delta)`$ against the opposite wrong sign and $`e^2/4`$ against each opposite allowed index. The two-wrong cell is $`w^2+tc/16`$ from the two blanks. Subtracting the product of conditional marginals leaves $`-(1-t\theta)\delta^2`$ there, fixing the other sign cells by zero row and column sums. Averaging kills the correction since $`\mathbb E(\theta-T)^2=1-\theta^2=\mathbb E(1-T\theta)`$. This checks the full product including forbidden cells.

## Paying the random choices without shared seed

There is a single proposal $`Q_y`$ valid for all input pairs. Use the actual auxiliary law on a double reveal, uniform otherwise. Let $P$ denote the encoder law conditioned on the input and $B$ the target product row. The means of $`\ln(P(U)/Q_Y(U))`$ and $`\ln(D_T(Z)/B(Z))`$ are the following constants for **every** input pair,

```math
A=\tfrac34(\ln2-h((1+\theta)/2)),\qquad C_2=\sum_{t=\pm1}\frac{1+t\theta}{2}D(D_t\Vert B).
```

The second value is invariant under relabeling, with no mass outside the target support. For $N$ independent pairs and any fixed input word the two log ratios add, each with variance at most a constant times $N$ by finite support. Use bits $`b_j=\lceil(Nc_j+N^{3/4})/\ln2\rceil`$ with $`(c_1,c_2)=(A,C_2)`$. Chebyshev bounds the probability of either ratio exceeding its respective bit budget by $`O(N^{-1/2})`$ uniformly.

Here is the direct fixed-allocation version of [the finite race](i20-coins-conversion.md#sufficiency). [Li and Anantharam v2, Theorem 3](https://arxiv.org/pdf/1812.03616v2#page=5) addresses excess distortion. We use the race estimate and separately control the entire report law.

1. Put $`g=\lceil\log_2(N+1)\rceil`$ and $`M=2^{b_1+g}`$. In a random table take independent unit exponential clocks for every auxiliary word and label in a set of size $M$. Alice minimizes clock divided by product encoder probability and sends the label. At that label Bob minimizes clock divided by product proposal probability and uses the associated decoder. Averaged over the table, the winning word has the desired law and the winning ratio is independent of the winner with mean $`1/M`$. Given the winner and ratio $v$, memorylessness bounds disagreement by $`v P(U)/Q_Y(U)`$, summing the competitor residual hazards at that label. Here probabilities refer to entire words. Thus disagreement on the first test costs at most $`2^{-g}`$.
2. For one table retain only report mass $`R(z)`$ passing both tests with agreement. For a fixed table and input the encoder winner is fixed before observations. Hence $`R(z)\le2^{b_2}B(z)`$ by the second test on the observation-averaged decoder row. Its expectation $`\mu`$ is dominated by $B$ and loses only $`o(1)`$ mass by the preceding bounds. Average $`2^{b_2+2g}`$ independent tables using a **paid** uniform index. Coordinate variances of the retained average are at most $`2^{-2g}B(z)\mu(z)`$, so Cauchy–Schwarz gives expected absolute errors summing to at most $`2^{-g}`$. The actual report dominates the retained mass. Its expected TV is therefore uniformly $`o(1)`$.
3. Draw $`N^2`$ independent such lists. For each input at least half the list distribution has error at most twice the uniform expectation bound by Markov. Since $`36^N 2^{-N^2}\to0`$, fix lists simultaneously covering every input. Alice sends the best list index for her input in $`O(\log N)`$ bits. The tables are now fixed maps, and both the table index and label are charged. An odd remaining state is sent directly.

Consequently $`(A+C_2)/(2\ln2)\lt0.0249`$ bits per site suffice as a limiting rate. No type header or shared randomness is needed. This proof addresses report accuracy alone. The joint observation-report distribution is unconstrained.

## Verification boundary

[Python](i20-check-pair.py) verifies the root bracket, (A), (C), both parent bounds, 98 decoder distributions, 1,800 conditional entries, 900 product cells and 3,492 rows of nonrectangular event tests. It encloses logarithms by taking 50 successive square roots rounded outwards on the $`2^{-100}`$ grid and applying $`1-1/y\le\ln y\le y-1`$ before rescaling. Only diagnostics use floating point. [Lean](i20-check-pair.lean) checks the centered loss, curvature numerator and entrywise covariance cancellation under their displayed premises, with `propext`, `Classical.choice` and `Quot.sound`. The calculus, information inequalities and coding proof are handwritten. The parent Python and Lean checks also replayed. No priority or general regularization claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-pair.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-pair.lean)
```
