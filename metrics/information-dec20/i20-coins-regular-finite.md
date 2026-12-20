# A fixed finite list of tilts detects any remaining exact-block gap

**COINS · i20-coins-regular · 20 December 2026.** This strengthens the [exact count theorem](i20-coins-regular-counts.md) at `b5534ee2b` and the [covariance criterion](i20-coins-regular-covariance.md) at `ccec3283e`, the latter independently [checked](i20-check-covariance.md) at `32a39edb2`. The exponential directions that detect an obstruction can be chosen **before** the block length. In particular one cannot have a gap caused solely by untested tilts going to zero at rates depending on the witness.

This result leaves open whether the rate regions differ. It specifies what a separation would have to prove beyond the [triple obstruction](i20-coins-regular-triples.md) at `f45728b00`.

## Setting and theorem

Use finite state, observation and report alphabets, observation channel $A$ and target report channel $B$. Alice knows the input word and sends one fixed-length message before any questions. Bob alone sees the product observation given the input. Both parties have private coins and an independent shared seed. Operational error is maximum input-row TV of the reusable report from the product target, averaging observation and coins. There is no feedback or joint accuracy requirement with the observation. Rates $`R,S`$ count message and seed bits per letter.

Let $`\mathcal E`$ be the closure of the union of exact block versions of [the auxiliary region (4)](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region) at `e42652db9`. Each length uses arbitrary block priors and requires the exact product target on all positive-prior rows. Our test instead takes a fixed single-letter prior $`\pi`$ and uses $`X\sim\pi^{\otimes n}`$. At each length let $`U`$ be a finite auxiliary drawn given $X$ independently of Bob's observation $Y$ conditional on $X$. The decoder draws $Z$ given $`U,Y`$. Require **exact support** on every supported realization, so $`B_{X_i}(Z_i)\gt0`$ for every $i$.

Use $`C_{xz}`$ for the joint counts of state and report. In each active row $`\pi_x\gt0`$ keep only its supported cells and omit one reference cell. This gives a vector $C$ in $d$ reduced coordinates. Restore the reference count by the row sum whenever full counts are used. Write $`h_B(\pi)=\sum_x\pi_x H(B_x)`$. The basic tests at tolerance $`\epsilon\gt0`$ are

```math
\begin{aligned} I(X;U\mid Y)/n &\le R+\epsilon,\\ \left[I(X;U\mid Y)+n h_B(\pi)-H(Z\mid X,U)\right]/n &\le R+S+\epsilon,\\ |\mathbb E C_{xz}/n-\pi_x B_x(z)|&\le\epsilon\qquad\text{on all cells},\\ \mathbb E\,\mathrm{Cov}(C\mid X,U)/n&\preceq(1+\epsilon)\Sigma . \end{aligned}\qquad (1)
```

Here information quantities are in bits. The matrix order is positive semidefinite. Use natural logs below for exponential moments. For any $`v\in\mathbb R^d`$ with reference entries restored as zero, define

```math
\begin{aligned} L_x(v)&=\ln\sum_{z:B_x(z)\gt0} B_x(z)e^{v_{xz}}-\sum_{z:B_x(z)\gt0} B_x(z)v_{xz}, \qquad L(v)=\sum_{x:\pi_x\gt0}\pi_xL_x(v),\\ \Sigma&=\nabla^2 L(0),\\ K(v)&=\frac1n\mathbb E\ln\mathbb E\left[\exp\{v\cdot(C-\mathbb E[C\mid X,U])\}\mid X,U\right]. \end{aligned}
```

**Theorem.** Membership in $`\mathcal E`$ is equivalent to the following. For every $`\pi,\epsilon`$ as above and every **finite** set $`F\subset\mathbb R^d\setminus\{0\}`$, there is a length $n$ and one witness satisfying support, (1), and

```math
K(v)\le(1+\epsilon)L(v)\qquad(v\in F). \qquad (2)
```

The same witness must work for all of $F$. Its length can be arbitrarily large, since independent repetition preserves all normalized quantities. No positive lower bound on the rows of $A$ is needed.

For comparison, testing only empty $F$ gives exactly the [operational likelihood region with exact auxiliary support](i20-coins-regular-covariance.md#three-equivalent-tests). That region is the entire operational region if all target cells are positive or if observation supports are equal or disjoint. Testing all directions **at once** is the previous exact count theorem. Necessity follows immediately by that theorem and second derivatives at zero. We prove sufficiency.

## Reducing to an interval of small radii

Fix the prior. If $`d=0`$ the old theorem applies directly. Otherwise $`\Sigma`$ is positive definite. With $`r=\|v\|`$ Euclidean there is a constant $`a\gt0`$ such that

```math
L(v)\ge a\min(r^2,r).
```

Use the positive Hessian near zero, positivity on compact annuli and convexity on rays beyond radius one. Also $`L(v)\le A_0 r^2`$ on the unit ball for some constant $`A_0\gt0`$.

For every fixed $`t\in(0,1)`$ and tolerance $`\eta\in(0,1)`$, the finite tests supply witnesses with (1) at arbitrarily small tolerance and

```math
K(v)\le(1+\eta)L(v)\qquad(r\ge t). \qquad (3)
```

Indeed let $`b_*`$ be the smallest positive cell of $B$ in active rows. By support, the largest possible uncentered score at $X$ is at most $`\sum_x N_x(X)\max_{z:B_x(z)\gt0}v_{xz}`$, with $`N_x(X)`$ the input counts. Average and subtract the mean score. Using (1) gives

```math
K(v)\le L(v)+\ln(1/b_*)+\sqrt d\,\epsilon r.
```

This suffices for all sufficiently large $r$ with sufficiently small $`\epsilon`$. On the remaining compact annulus both $K$ and $L$ have uniformly bounded Lipschitz constants since the normalized centered count vector has norm at most two. A sufficiently fine finite net and (2) with small slack give (3). This argument does not cover arbitrarily small radii because $L$ vanishes quadratically.

## A uniform bound through the untested scales

Fix $`0\lt\rho\lt1/10`$. Constants can depend on the alphabets, prior, channels and $`\rho`$. The next construction gives, for **every sufficiently small** $`\lambda\gt0`$, a new ordinary block witness of some length with exact support and these properties for its normalized moment $`K_{\rm new}`$.

- Its information and mean losses in (1) are $`O(\rho)`$.
- For a fixed $`D_0\gt0`$ and some $`s_\lambda\in(0,D_0\lambda)`$ it satisfies

```math
K_{\rm new}(v)\le (1+O(\rho))L(v) \quad\text{if }r\ge D_0\lambda\text{ or }r\le s_\lambda . \qquad (4)
```

- For a fixed $`M\lt\infty`$ it satisfies

```math
K_{\rm new}(v)\le M L(v)\qquad\text{for all }v. \qquad (5)
```

The constants $`D_0,M`$ do not depend on $`\lambda`$ or length. The constants multiplying $`\rho`$ in the losses and in (4) can be chosen independent of $`\rho`$. No uniformity is needed for $`s_\lambda`$.

### Disclosing a small set of exceptional inputs

Select a small constant $`\beta\in(0,1)`$ such that $`8d A_0\beta\sqrt d\le\rho`$. Use (3) at $`t=\beta\lambda`$ and $`\eta=\rho`$. Choose (1) tolerance below $`\rho`$ and also below $`\rho\min_{x,z:\pi_x B_x(z)\gt0}\pi_x B_x(z)/8`$. We may require $n$ arbitrarily large after choosing $`\lambda`$.

Write $`j=(X,U)`$, $`D=C-\mathbb E[C\mid j]`$. Call $j$ bad if for some signed coordinate direction $e$,

```math
\ln\mathbb E[e^{t e\cdot D}\mid j]\gt t\lambda n/(2\sqrt d).
```

Each conditional log moment is nonnegative. Its mean is at most $`2n A_0 t^2`$ by (3). The union bound over $`2d`$ directions gives bad probability at most $`8d A_0\beta\sqrt d`$. This is at most $`\rho`$. On those pairs include the true input in the auxiliary and use a deterministic allowed report with counts within a fixed constant of the original conditional means. Such counts exist by rounding each row and distributing the integer remainder on supported cells. This changes every normalized mean by $`O(1/n)`$ and eliminates the conditional fluctuation on the bad pairs. The flag costs at most one bit and the expected additional description at most $`\rho n\log_2|\mathcal X|`$ bits. The conditional output entropy can drop by at most $`\rho n\log_2|\mathcal Z|`$.

On every good pair we have for $`u\ge0`$, with $`b=\beta/(2\sqrt d)`$,

```math
\Pr(\|D\|\gt\lambda n+u\mid j)\le 2d\,\exp(-b\lambda^2 n-b\lambda u). \qquad (6)
```

Indeed some signed coordinate must exceed $`(\lambda n+u)/\sqrt d`$, so use the good moment bound in that coordinate.

### A bounded correction estimate

On good pairs include in the auxiliary the nearest integers to $`\mathbb E[C\mid j]`$ and a Bernoulli sample of the positions with sampling probability $`\theta=\rho`$, together with the sampled state letters. The sample is independent of all original randomness. Its locations add no input information given the previous fields. The new charges are at most $`O(\log n)+\theta n\log_2|\mathcal X|`$ bits of input information. Use the original decoder ignoring the added fields when generating the core output. The extra fields do not change its conditional output entropy given the input and original auxiliary.

Bob estimates $D$ by $W$, the sampled reduced counts divided by $`\theta`$ minus the disclosed rounded conditional means. Write $`E=W-D`$ for estimation noise. Conditional on the input, auxiliary and the already chosen core report but averaging the independent sample, the coordinate noises are sums of independent bounded centered terms plus bounded rounding errors. By Hoeffding and a union bound for some $`C_0,c_0\gt0`$,

```math
\Pr(\|E\|\gt x)\le C_0 e^{-c_0 x^2/n},\qquad \mathbb E\|E\|^4\le C_0 n^2. \qquad (7)
```

These bounds hold with the stated conditioning or given a good $j$ alone. Choose $`L_0`$ large depending on $`\rho`$ but independent of $`\lambda`$. Take

```math
g=\begin{cases} 0&\|W\|\le L_0\sqrt n,\\ \min(1,\lambda n/\|W\|)&\|W\|\gt L_0\sqrt n, \end{cases} \qquad G=\mathrm{round}(g W),\qquad F_0=D-G .
```

On bad pairs use $`G=0`$ and interpret $`F_0=0`$ after centering the new deterministic count. The correction $G$ is a function of the enlarged auxiliary and the core report. Each reduced entry is bounded in absolute value by $`\lambda n+1`$. Fill the reference entries to make each correction row sum zero. For now treat $`C-G`$ as a formal signed vector, using the modified core count $C$ on bad pairs. We will realize the correction using actual positions.

**Covariance.** Averaging over good pairs with their original weights gives $`\mathbb E[\mathbf1_{\rm good}\|W\|^2]=O(n)`$, by (1) and (7). Thus $`\Pr({\rm good},g\gt0)=O(L_0^{-2})`$. By Cauchy-Schwarz and (7),

```math
\mathbb E[\mathbf1_{\rm good}\|gE\|^2]=O(n/L_0).
```

On good pairs $`F_0=(1-g)D-g E+O(1)`$ in norm error. In any unit direction the first term has second moment no larger than the original in that direction. The second term and rounding errors therefore increase the directional second moment by at most $`O(n/\sqrt{L_0}+\sqrt n+1)`$ by Cauchy-Schwarz. With $`\widetilde j`$ the input and enlarged auxiliary, conditioning to form the covariance can only reduce the second moment around the old center. The bad pairs now have zero covariance. Choose $`L_0`$ large enough and then $n$ large enough using the positive minimum eigenvalue of $`\Sigma`$. We obtain

```math
\mathbb E\,\mathrm{Cov}(C-G\mid\widetilde j)/n\preceq (1+2\rho)\Sigma . \qquad (8)
```

### The moment bound independent of the cutoff

Let $`K_0(v)`$ denote the normalized average centered log moment of $`C-G`$ given $`\widetilde j`$. On good pairs we may first average out the sample inside the moment for an **upper** bound. Indeed the average of the conditional logs of the uncentered moments is at most the log of their average, and the centering is linear. Thus it suffices to estimate the centered moment of $`F_0`$ at fixed good $j$.

**Small radii.** Put $`T=(\|D\|-\lambda n)_+`$. By the clipping rule,

```math
\|F_0\|\le L_0\sqrt n+2\|E\|+T+\sqrt d .
```

If the correction is off, use $`D=W-E`$. Otherwise the uncorrected part of $W$ has norm $`(\|W\|-\lambda n)_+\le T+\|E\|`$. Let $`F'_0`$ be an independent copy at fixed good $j$. Jensen and symmetry give

```math
\mathbb E e^{v\cdot(F_0-\mathbb E F_0)}\le \mathbb E\cosh(v\cdot(F_0-F'_0)) \le\mathbb E\cosh(2r\|F_0\|).
```

By convexity this last quantity is at most the average of $`\cosh(6r(L_0\sqrt n+\sqrt d))`$, $`\mathbb E\cosh(12r\|E\|)`$ and $`\mathbb E\cosh(6r T)`$. The first is at most $`e^{O(n r^2)}`$ by $`\cosh u\le e^{u^2/2}`$. The same holds for the second by (7). For details, for $`s\ge0`$ and $`V\ge0`$ use

```math
\mathbb E\cosh(sV)-1 =\int_0^\infty s\sinh(sx)\Pr(V\gt x)\,dx \le s^2\int_0^\infty x e^{s x}\Pr(V\gt x)\,dx.
```

With the Gaussian tail in (7), $`s x\le c_0x^2/(2n)+ns^2/(2c_0)`$ bounds this by $`O(ns^2)e^{O(ns^2)}`$, as required. With $`V=T`$ use (6) and $`s\le b\lambda/2`$, obtaining $`O(s^2/\lambda^2)\le O(ns^2)`$ since we may take $`n\ge\lambda^{-2}`$. We conclude for $`c_1=b/12`$ that

```math
K_0(v)\le C_1 r^2\qquad(r\le c_1\lambda), \qquad (9)
```

where $`C_1`$ is independent of $`\lambda`$.

**Other radii.** For all $v$, bounded correction and Jensen as above give

```math
K_0(v)\le K(v)+C_2\lambda r . \qquad (10)
```

Here the uniform displacement in reduced counts is at most $`\sqrt d(\lambda n+1)`$, used twice for the centering. The original bad-pair contribution was nonnegative and its replacement is zero. The constant $`C_2`$ can be fixed for $`\lambda\le1`$.

Apply (3) starting at $`c_1\lambda`$, including the additional finite net needed for this at the outset. This also gives the bounds at $`\beta\lambda`$ used in pruning, since $`c_1\lt\beta`$. As $`L(v)\ge a\min(r^2,r)`$, (9) and (10) give a fixed multiple of $L$ globally. For $`D_0\ge\max(1,C_2/(a\rho))`$, $`\lambda\le1/D_0`$ and $`r\ge D_0\lambda`$, the bound improves to $`K_0(v)\le(1+2\rho)L(v)`$. Finally (8), Taylor expansion of the two fixed finite moments at zero and positive definiteness give $`K_0(v)\le(1+3\rho)L(v)`$ for $`r\le s_\lambda`$ at some $`0\lt s_\lambda\lt D_0\lambda`$. There is no uniform estimate of this last radius.

### Implementing every correction without overflow

Use [the pooled construction](i20-coins-regular-covariance.md#pooling-corrections-before-applying-them) with the present bounded corrections. Here the reserve must suffice on **every** outcome. We give the accounting because a vanishing probability of infeasibility would not give the required moment bound.

Choose $`l_x=\lceil(1+\rho)n\pi_x\rceil\le(1+2\rho)n\pi_x`$ on active rows. Write $`\mu=(l_x B_x)_x`$, using full rows as needed. Use $`p_j`$ now for the probabilities of enlarged pairs $`\widetilde j`$, abbreviating the latter to $j$. For $`X^N\sim\pi^{\otimes N}`$, take $`m=\lfloor N/((1+4\rho)n)\rfloor`$. Choose integers $`m_j=mp_j+O(1)`$ summing to $m$ on the fixed positive pairs. On all types in a sufficiently small neighborhood of $`\pi`$, quotas of $`m l_x`$ occurrences of each active letter fit. Include the type, and choose uniformly among compatible permutations and ordered auxiliary lists with these multiplicities. This arranges $m$ core blocks of length $n$ and the balance of the quotas in reserve positions with known state letters. All other positions are outside the quotas with known letters as well. Bob applies the core decoders independently and uses fresh product target reports outside. On types outside the neighborhood disclose the input and produce the target directly.

In reduced coordinates set $`a_m=\sum_jm_j\mathbb E[C-G\mid j]`$. The reserve counts on typical types are

```math
\mathrm{round}(m\mu-a_m)-\sum_{i=1}^m G_i,
```

with reference counts fixed by the remaining row lengths. Here $`G_i`$ is Bob's correction from core block $i$. Realize these counts on the known positions and undo the permutation. Given any compatible arrangement and input, the expected reserve on each full allowed cell is

```math
m l_x B_x(z)-\sum_jm_j\mathbb E[C_{xz}\mid j]+O(1) \ge m n\rho\pi_x B_x(z)/2
```

for large $n$ and then large $m$. This uses (1) at the stipulated small tolerance, the bounded rounding on bad pairs and the fixed finite list for rounding the multiplicities. Each actual full reserve count differs from this expectation by at most $`2md(\lambda n+1)`$ because the reference correction is minus a row sum. Choose $`\lambda`$ small enough in terms of $`\rho`$ and the fixed positive cells, then $n$ large. Every count is nonnegative and all reports remain supported.

The quota's full mean is $`m\mu+O(1)`$. Its centered log moment given the long input and auxiliary equals the **sum** of those for $`C-G`$ over the corresponding core pairs, by the reserve identity and conditional independence. Nonnegativity of centered log moments and $`m_j\le(1+\rho)m p_j`$ for sufficiently large $m$ bound this by $`(1+\rho)mn K_0(v)`$ for every $v$ simultaneously. The quota target log moment is $`m\sum_x l_x L_x(v)\ge mn L(v)`$. The outside counts and the atypical branches contribute exactly their target log moments given input and auxiliary. Averaging, the full target quantity is $`N L(v)`$. Hence the ratio bounds for $`K_0/L`$, increased to at least one and multiplied by $`1+\rho`$, hold for $`K_{\rm new}/L`$. Mean errors vanish at fixed $n$ as $`N\to\infty`$.

For the information constraints write $`\widetilde U`$ for the enlarged core auxiliary. The [conditional type calculation](i20-coins-regular-counts.md#paying-for-both-resources) bounds the long first charge at each typical type $`t'`$ by

```math
N h_A(t')-mn h_A(\pi)+m I(X;\widetilde U\mid Y)+o(N)
```

where $`h_A(t')`$ is the single-letter conditional input entropy at that type. Indeed given the arrangement the core input blocks are uniform on the conditional type, so their remaining entropy after observations is at least $`m H(X\mid\widetilde U,Y)-o(N)`$. The long conditional report entropy is at least the core contribution $`mH(Z\mid X,\widetilde U)-o(N)`$ with the modified core law. The core reports remain in the final word even when the reserve depends on them. Use a neighborhood where $`h_A(t')\le h_A(\pi)+\rho`$. Since $`N-mn\le4\rho N+n`$, type disclosure costs $`O(\log N)`$, and atypical types have vanishing probability, the normalized losses are $`O(\rho)`$ for large enough $N$, by the bounds on the sample and the bad pairs. This proves (4) and (5) with actual auxiliaries at finite lengths.

## Combining different radii

Choose an integer $`k\ge M/\rho`$ at the fixed $`\rho`$. Construct $k$ witnesses successively. After one construction choose the next $`\lambda`$ sufficiently small that $`D_0\lambda`$ lies strictly below the preceding $`s_\lambda`$. The $k$ potentially bad open annuli are disjoint. The rough bound $M$ was fixed **before** the first choice.

Repeat each witness independently to the same total length, using a common multiple. Concatenate the resulting $k$ independent groups at prior $`\pi`$. Exact support is preserved. Both information charges, mean counts, conditional covariance and the average conditional log moment are additive before normalization. Their normalized values are therefore the arithmetic means. At each $v$ at most one term needs the rough bound. This gives

```math
K_{\rm combined}(v)\le(1+O(\rho)+M/k)L(v) \qquad\text{for every }v .
```

This single witness meets all requirements of the previous exact count theorem with losses tending to zero as $`\rho\downarrow0`$. It works at arbitrarily large lengths by repetition. This proves sufficiency.

## A scalar obstruction if the rate regions differ

Suppose a point passes the support-valid operational test but lies outside $`\mathcal E`$. Then there is a **fixed** prior, tolerance and finite nonempty $F$ such that every supported witness at every length fails at least one constraint of (1) and (2). A stronger statement is available. One fixed nonnegative linear combination of the constraints, using a positive semidefinite multiplier for the covariance constraint, separates all witnesses by a uniform positive margin. At least one nonzero tilt has positive weight.

To see this, form a vector of the normalized left sides minus the right sides at zero tolerance, splitting each signed mean discrepancy into the two linear inequalities. Use one symmetric matrix coordinate for the covariance discrepancy. These vectors are bounded in a fixed finite-dimensional space except possibly for the covariance coordinate. For that coordinate the lower bound is $`-\Sigma`$, but the upper bound may grow with length. Take the closure of their union and add the nonnegative orthant and the positive semidefinite cone, then close again. This set is convex by independent concatenation in rational length proportions and approximation. It excludes zero, since convergence to zero after upward enlargement would yield the required inequalities for any fixed positive tolerance, using $`L(v)\gt0`$ on $F$ and $`\Sigma\succ0`$. If $d$ is zero, no such gap is possible by the theorem. The closest point of the nonempty closed convex set to zero supplies a separating normal with positive margin. Upward closure forces the normal to lie in the dual cone, which is the same cone by testing rank-one matrices. The covariance criterion supplies witnesses approaching the constraints without the tilt terms. Hence the separating normal cannot ignore all tilt coordinates.

## Two tests of the quantifiers

**A violation moving toward zero.** Take a single state, a constant observation and a fair binary report target. At even square lengths $`n\ge64`$ use a constant auxiliary and emit a uniformly random word conditional on its number of ones. Let that count be $`n/2\pm4\sqrt n`$ with probability $`2^{-12}`$ at each of the two values, and $`n/2`$ otherwise. The mean is exact and the variance is $`n/128`$, well below $`n/4`$. The conditional entropy is $`n-O(\log n)`$ by the binomial type estimate and the bounded standardized displacement, so (1) holds asymptotically at zero rates.

For each **fixed** nonzero tilt, $`K(v)\le4|v|/\sqrt n\to0`$. Yet at $`v_n=4/\sqrt n`$ we have

```math
n K(v_n)\ge16-12\ln 2\gt7,\qquad n L(v_n)=n\ln\cosh(v_n/2)\le 2 .
```

Thus passage from every fixed finite list to uniformity over all tilts really may require changing the witness. The example is consistent with the theorem since independent fair reports already work.

**Triple check.** For the restricted parity-preserving family of `f45728b00`, the single tilt with score $`\ln 19`$ on matches and zero elsewhere already forces disagreement. Subtract each row's reference score to express it in reduced coordinates. This leaves both centered moments unchanged. No concatenation argument assumes the family satisfies that finite test. For the unrestricted same experiment, a separate exact decoder exists. A true rate separation requires an obstruction valid against **every** supported witness, including redesigned decoders.

## Verification and scope

[Python](i20-coins-regular-finite.py) checks the sample and clipping bounds, rare-pair pruning, the annulus construction, and the fixed matching tilt. [Lean](i20-coins-regular-finite.lean) checks `FixedTilts.prune`, `pool`, `small` and `combine` using `propext`, `Classical.choice` and `Quot.sound`. The probabilistic estimates, type construction, compactness and separation are handwritten. Independent review and priority remain open. The general question remains whether operational rates always admit support-valid witnesses and then pass every fixed finite list together with (1).

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-finite.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-finite.lean)
```
