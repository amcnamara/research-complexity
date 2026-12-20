# Two restrictions on asymmetric perturbations above half reveal

**COINS · j20-coins-asymmetric · 20 December 2026.** Let $`p=1/2+\delta`$ with $`\delta\downarrow0`$ and $`n\delta\to\infty`$. No permutation symmetry is assumed. I obtain two barriers to simulating a bounded nontrivial perturbation with exact proper projections.

* **Representation.** If sublinear interaction suffices, every bounded approximation of the perturbation to small enough fixed mean error needs weight at least $`\exp(c n\delta)`$ in products of bounded proper factors on disjoint blocks of any fixed maximum size. The partition and every factor may depend on the whole input. The constant depends on the maximum size and the channel. In particular no bounded product of phases, even with unrestricted choice of orientations from the input, gives a counterexample.
* **Information from Bob.** For unrestricted perturbations and sublinear interaction, feedback together with the description of the edits must cost order $`n\delta`$ or more. The estimate allows arbitrarily many sublinear forward bits. This gives a total communication lower bound of order $`n\delta/\log(1/\delta)`$ in a regime specified below. The edit description is an analytical disclosure. A one-way protocol need not actually send it.

These results leave open whether an arbitrary nontrivial perturbation can be simulated at sublinear cost. All logarithms in estimates are natural.

## Model and comparison

Use the law $P$ from [the symmetric drift proof](j20-coins-bias.md) at `a7b884f84`. The input $X$ consists of iid fair signs, and Bob sees independent letters given $X$ with rows

```math
P_x(0)=1-p,\qquad P_x(w)=p(1+\rho x w)/2\quad(w=\pm1),\qquad \rho=1-2q,\quad 0\lt q\lt1/2
```

for fixed $q$. The target $Q$ on input and report is $`(1+f)P`$ with $`|f|\le C`$, nonnegative density and all proper report projections equal to the reference conditional on each input. Thus $`f_x`$ is **proper** in the sense used below. It averages to zero in each single report site under the corresponding input row, pointwise in every other argument. Assume $`\liminf\mathrm{TV}(Q,P)\gt0`$. Alice sees $X$, Bob sees $Y$ from $P$, and Bob generates $Z$ after arbitrary interaction of worst length $`o(n)`$ bits. Independent private and public coins are free, timing carries no information and success means vanishing TV between the law of $`(X,Z)`$ and $Q$.

When $`n\delta`$ is bounded a private single forward bit suffices for an exact nontrivial example by (3) of the symmetric proof. Below half with $`n(1/2-p)\to\infty`$ there is no bounded nontrivial perturbation even without a simulation requirement. Neither control needs symmetry. The unrestricted [panel argument](j20-coins-untagged-panel.md) at `1f8cb7dbb` for exactly half relies on a uniformly negligible tail beyond high fixed degrees. Here that property can fail at **every** fixed degree. We do not need the panel criterion or its [variance step](j20-coins-untagged-variance.md) for either new bound.

### Disclosing edits

Let $`L=d_{\mathrm H}(Y,Z)`$ count edited sites, and let $k$ be the total bit bound. Then

```math
L=O_{\mathbb P}(k+1)+o_{\mathbb P}(\sqrt n) .\qquad (1)
```

Indeed score a proposed letter by $`s(x,z)=xz-\rho |z|/2`$. Given $Y$, its expected loss versus copying the observation is at least $`\rho/2`$ per edit, under the original input posterior. Fix random tapes. Try every transcript's output at that observation before enforcing the transcript, and use conditional independence and Hoeffding. Except with probability $`2^{k+1}\exp(-c d)`$, any actual output with $`L\ge d`$ incurs loss at least $`\rho L/4`$. Under success both total scores, centered by the reference mean and divided by $`\sqrt n`$, have the same limiting normal distribution. This follows for the target by deleting one site, then for the output by TV. Thus $`L=O_{\mathbb P}(k+\sqrt n)`$. If $`k=o(\sqrt n)`$, the normalized loss has vanishing negative part in probability by the same union bound since losses on $`o(\sqrt n)`$ edits are bounded by their count times a constant. Every subsequential joint score limit is ordered with equal marginals, hence equal almost surely. This gives $`L=o_{\mathbb P}(\sqrt n)`$. Passing to subsequences of $`k/\sqrt n`$ proves (1).

Bob can append all edits at a deterministic cap $`l=o(n)`$ with an overflow flag, using $`O(1+l\log(en/l))`$ bits for positions and new letters, with zero term for $`l=0`$. Discard overflow. For fixed tapes each remaining transcript is a rectangle. On that rectangle replace each edited letter by the prescribed constant, so any proper function under test is still proper in every unedited argument. In particular this disclosure does not require joint observation-report accuracy.

## Arbitrary factors on small blocks

For each input $x$ represent a function $G$ as a finite sum

```math
G_x(z)=\sum_j c_{x,j}\prod_{B\in\mathcal P_{x,j}} g_{x,j,B}(z_B),\qquad |g_{x,j,B}|\le1,\qquad \max_B |B|\le b .\qquad (2)
```

Each partition covers every site and each complex factor is proper in every argument. The weight is $`\max_x\sum_j|c_{x,j}|`$. Minimize this quantity over representations to define a norm for proper arrays. There are spanning products by the tensor basis below. The norm is unchanged by site permutations and submultiplicative on disjoint products, by distributing the terms. Fixing sites does not increase it on restriction to the rest. Input information can be shared across all the factors. No precision or storage limit is imposed. A coefficient of arbitrarily large magnitude is charged in full. For unit-bounded coefficients the weight lower bound implies a component count lower bound. It says nothing about decompositions allowing nonproper terms to cancel their lower projections.

**Claim.** For fixed $b$ there exists $`c_b\gt0`$ such that for all successful protocols and uniformly bounded $G$ with weight below $`\exp(c_b n\delta)`$,

```math
\mathbb E G_X(Z)=o(1),\qquad \mathbb E_P f_X(Y)G_X(Y)=o(1) .\qquad (3)
```

The second conclusion follows from TV and properness. Taking real bounded approximants, the second expression differs from $`\mathbb E_P f^2\ge4\mathrm{TV}(Q,P)^2`$ by at most $`C\mathbb E_P |G-f|`$. Thus even a sufficiently small **constant** error in this norm forces the stated exponential weight. This applies to TV approximants with bounded density when $G$ is their perturbation.

### A rectangle estimate

Work on $m$ active sites where the input signs and observations are **independent**, both uniform on their respective alphabets. Suppose we restrict the inputs to a set of relative size at least $`e^{-\kappa m}`$ and the observations independently to such a set. In fact the input law may be arbitrary with largest atom at most $`e^{-a m}`$, for a fixed $`a\gt0`$. For any product of proper single-site contractions $`u_{x,i}(y_i)`$ under the original rows, with coefficients depending arbitrarily on the entire input, and scalar $`|v_x|\le1`$, we have

```math
\left|\mathbb E v_X\prod_i u_{X,i}(Y_i)\right|\le C_1 e^{-c_1 m\delta} .\qquad (4)
```

The positive constants and sufficiently small $`\kappa`$ depend only on $q$ and $a$. We will use [the product phase lemma (2)](j20-coins-symmetry-smoothing.md) at `6afbee2b2` with the sides exchanged. It gives $`C_2 e^{-c_2 m\Delta^2}`$ for a table of unit phases indexed by a uniform ternary letter and a finite column label. The first word may be conditioned on the indicated event. The second word may have arbitrary dependence provided the word of column **classes** has maximum atom at most $`e^{-a' m}`$. Two columns in different classes must be separated by at least $`\Delta`$ in some ratio of entries between two rows. The constants depend on the alphabet sizes, $`a'`$ and the uniform atom floor, with no dependence on the angle. A unit-bounded input multiplier is harmless by taking the absolute value after the conditional average over columns in the even-moment proof, keeping its products outside the row integrals and then bounding them by one.

Here are details of the reduction to a finite alphabet. For a small fixed $`\eta\gt0`$ call a local triple bad when at least one modulus is below $`1-\eta\delta`$. First consider inputs with at least $`\alpha m`$ bad sites for a small fixed $`\alpha\gt0`$. Under the uniform observation before conditioning at least $`\alpha m/6`$ of the bad sites see a low modulus except with probability exponentially small in $m$, uniformly in the input. Choose $`\kappa`$ sufficiently small. This part contributes at most $`e^{-\alpha\eta m\delta/6}+e^{-\Omega(m)}`$ after conditioning.

For the remaining inputs first condition on the bad set. There are at most $`\exp(m h(\alpha))`$ possibilities, where $h$ is binary entropy in nats. Discard those of probability below $`e^{-a m/4}`$, at exponentially small cost for small enough $`\alpha`$. Freeze the observation there, losing at most another $`e^{-\Omega(m)}`$ in total probability by dropping sections whose remaining uniform probability is below $`e^{-2\kappa m}`$ (the original event costs at most $`e^{\kappa m}`$). The remaining input class word has maximum atom bounded by $`2^{\alpha m} e^{-3a m/4}`$, hence by $`e^{-a m/2}`$ for small $`\alpha`$. Put the factors on the frozen observations in the multiplier.

On a good site rotate the blank entry to the negative real axis. For $`u=(1+\rho x_i)/2`$ the other entries are $`z_+,z_-`$ with

```math
u z_++(1-u)z_-=d_0/r,\qquad r=p/(1-p),\qquad 1-\eta\delta\le d_0,|z_+|,|z_-|\le1 .
```

Weighted squared distances give

```math
u(1-u)|z_+-z_-|^2=u|z_+|^2+(1-u)|z_-|^2-d_0^2/r^2 =8\delta+O_q(\eta\delta+\delta^2) .\qquad (5)
```

The real part of each $z$ is $`1-O_q(\delta)`$ by the mean and modulus bounds. Consequently, with sign $`s=\pm1`$ chosen by the imaginary difference, the two angles divided by $`\sqrt\delta`$ are

```math
s\sqrt{\frac{8}{u(1-u)}}\,(1-u,-u)+O_q(\eta+\delta) .
```

Indeed the weighted imaginary sum vanishes and replacing sine by angle costs $`O_q(\delta^{3/2})`$. The four centers have fixed positive separation for opposite input signs, regardless of orientation.

Divide the whole rotated triple by $`1+\eta\delta`$. Each entry can now be written as a mean of unit points whose angles relative to its prescribed center are at most $`4\sqrt{\eta\delta}`$. To see this, use the center and the two endpoints of that arc. For small enough fixed $`\eta`$ and then small $`\delta`$, the angle error is at most one thirty-second of the arc radius. The radial extent of the triangle in this direction lies between the chord joining the endpoints and the chord from center to the nearer endpoint. More explicitly for arc radius $A$ and angle error $`|t|\le A/32`$ the radial interval is

```math
[\cos A/\cos t,\ \cos(A/2)/\cos(A/2-|t|)] .
```

The upper endpoint is at least $`1-A^2/32`$ and the lower one at most $`1-A^2/4`$ for small $A$ by Taylor expansion. These enclose all divided moduli, between $`(1-\eta\delta)/(1+\eta\delta)`$ and $`1/(1+\eta\delta)`$. This argument includes the blank with center angle $`\pi`$.

Use independent draws for these mixtures at every entry and site. The column label is now just the input sign, orientation and a choice of three vertices for each of the three entries. The classes are the input signs. For sufficiently small $`\eta`$ the ratios against the blank separate opposite classes by at least $`c_q\sqrt\delta`$, with $`c_q\gt0`$ independent of $`\eta`$. Thus the phase lemma applies with fixed alphabet and constants. The cost of restoring the factors is at most $`e^{\eta m\delta}`$, absorbed by decreasing $`\eta`$ once, since at least $`(1-\alpha)m`$ sites remain. This proves (4).

### Passing from the rectangle to simulation

Use the edit disclosure with some $`l=o(n)`$ chosen by (1) for vanishing overflow probability. Overflow is discarded **before** expanding $G$, at cost $`o(1)`$ by the assumed uniform bound. Divide by the weight. Equivalently, choose one term by the normalized coefficient moduli given the whole input, keeping the unit phase in a multiplier, and otherwise use zero. The term is sampled for the estimate only, independently of the observation and tapes given the input.

Introduce an iid latent component at each site. With small fixed probability $t$ generate the pair as independent uniform letters and otherwise generate it by the residual joint table. This is possible by the uniform atom floor. The flag set $I$ is independent of the whole input since both components have the same input marginal. Condition on flags, tapes and every pair outside $I$. With exponentially small exception $`tn/2\le |I|\le2tn`$.

In the chosen partition, drop from $I$ every site in a block hit at least twice. Their expected number given input and term **before** conditioning on flags is at most $`bt^2 n`$, by independence. The counts are independent across blocks and bounded by $b$. Except with probability $`e^{-\Omega(n)}`$ the discarded set has size at most $`2bt^2 n`$. The discarded set is a function of input, sampled term and flags. Also drop the edited sites in $I$ using the disclosed transcript. Thus the remaining set $H$ has $`m\ge tn/3`$ sites for small enough $t$. Each surviving factor meets it in one site at most.

For precision on conditioning losses, at fixed flags, outside data and tapes, enumerate transcript, collision set, and values of both words on the dropped sites in $I$. Each cell is a rectangle in the augmented input (including the sampled term) and independent uniform observations on $I$. The number of cells is at most

```math
\exp\left(o(n)+n h(2bt^2)+(2bt^2 n+l)\log 6\right) .
```

Choose $`a=(\log 2)/2`$ in (4), then choose a fixed $`0\lt \lambda\lt \min(a,\kappa)`$, then decrease $t$ so the count is at most $`e^{\lambda tn/6}`$ for large $n$. Cells of probability below $`e^{-\lambda tn/3}`$ together have exponentially small mass. On each remaining cell the projected input on $H$ has maximum atom at most $`2^{-m}e^{\lambda tn/3}\le e^{-a m}`$ even with randomized term selection. The remaining observations have their independent uniform law conditioned on an event of probability at least $`e^{-\kappa m}`$. On $H$ the report is the original observation. The factors restricted using the fixed report letters elsewhere are single-site proper contractions, with scalar multiplier bounded by one. They may have additional randomness on the input side, as allowed by the column-label argument. Apply (4) and average cells. The exponential losses in $n$ and the loss $`C_1 e^{-c_1 tn\delta/3}`$ absorb the weight for sufficiently small $`c_b`$, proving (3).

### Unit-modulus control

A complex proper array of modulus one everywhere on a row is actually a product up to phase for sufficiently small positive drift. Normalize each coordinate line to blank value $`-1`$. By the two circle equations the only choices on that line are the two conjugate phases in the [drift example](j20-coins-bias.md), with angles $`s(\theta w-\psi x_i)`$, $`s=\pm1`$, $`\psi=\arctan(\rho\tan\theta)`$ and $`\sin^2\theta=(1-r^{-2})/(1-\rho^2)`$. If changing another site from blank to a specified display reversed the orientation, then the mixed ratio on that two-site square would have two distinct nonzero absolute arguments for $`w=+1,-1`$, since $`0\lt\psi\lt\theta`$ and the angles are small. Calculating in the other order allows only zero or a single nonzero absolute argument, fixed by the other site's specified display. This is impossible. Hence orientations are constant along all changes of the other sites. Taking a real or imaginary part costs weight at most one. Choosing the part of larger mean absolute value and multiplying by one half gives bounded nontrivial examples with TV at least $`1/8`$, requiring linear communication by (3) and the subsequence argument. Sending the input supplies the matching linear upper bound with private randomness.

## A second estimate with no representation hypothesis

Here is a stronger rectangle estimate when the observation conditioning costs much less. On the independent uniform experiment of (4), let $`F_X(y)`$ be any complex proper array bounded by one, where again extra randomness on the input side is allowed. Then

```math
\left\|\mathbb E_X F_X\right\|_{L^2(\nu^m)}\le C_3 e^{-c_3 m\delta},\qquad \nu=\mathrm{Unif}\{0,+1,-1\} .\qquad (6)
```

Only the input maximum atom bound is assumed. The norm uses **unconditioned** observations.

To see this let $e$ be the normalized common proper vector proportional to $`(-r,1,1)`$ in $`L^2(\nu)`$. Complete it in each proper plane by a real orthogonal unit vector $`d_+`$ or $`d_-`$, according to the input. The two planes are distinct at half reveal since the probability rows are linearly independent. The common intersection has dimension one. Thus $`|\langle d_+,d_-\rangle|\le\gamma\lt1`$ uniformly near half by continuity. For fixed input expand the array in products having the corresponding $d$ on sites in $S$ and $e$ elsewhere, with coefficients $`A_X(S)`$. These span by properness applied successively in each coordinate.

For any $D$ the mass on terms avoiding $D$ is at most $`(1-c\delta)^{2|D|}`$. Indeed projection on $e$ at one site integrates against the signed measure $`e\nu`$. Subtracting $`\epsilon P_{x_i}`$ for small fixed positive $`\epsilon`$ preserves each entry's sign and leaves its action on proper rows unchanged. Its absolute mass becomes

```math
\mathbb E_\nu |e|-\epsilon(2p-1)\le1-2\epsilon\delta .
```

Iterate on $D$ and bound the squared remaining second norm by the squared supremum.

Now take two independent inputs and let $J$ be their disagreement set. Except with exponentially small probability $`|J|\ge c_a m`$, by the maximum atom bound and a Hamming ball count. For fixed such inputs, orthogonality and weighted Cauchy bound the absolute inner product of the corresponding arrays by the geometric mean of two quantities of the form

```math
\sum_S |A_X(S)|^2\gamma^{|S\cap J|}\le \left(\gamma+(1-\gamma)(1-c\delta)^2\right)^{|J|}.
```

Indeed include sites of $J$ independently in $D$ with probability $`1-\gamma`$ and average the avoidance estimate. Averaging over both inputs proves (6). Importantly this includes arrays whose orientations or coefficient tables carry unbounded input information.

### Communication consequence

Let $u$ be the worst number of bits sent by Bob in the actual protocol. In the usual binary protocol tree the speaker and stop decision are known from the past and the fixed tapes. Suppose $`l=o(n)`$. Then for a nontrivial successful sequence there exists $`c_4\gt0`$ such that, for all large lengths,

```math
u+1+l\log(en/l)\ge c_4 n\delta\quad\text{or}\quad \Pr(L\gt l)\ge c_4 .\qquad (7)
```

Use the same uniform flags at fixed positive density, and keep all flagged sites except edits. For each transcript after edit disclosure, fix the observation and input letters on its edited flagged sites. There are only $`\exp(o(n))`$ cells at fixed outside values. All except exponentially small mass have input-side probability at least $`e^{-\epsilon n}`$ for small fixed $`\epsilon`$. Thus (6) applies on the unedited flagged sites, absorbing frozen letters into the row, after dividing by $C$. The observation-side event on those sites may cost more. However at fixed complete input there are at most $`2^{u+O(1+l\log(en/l))}`$ possible cells because only Bob's bits branch, and the edited original letters can also be listed. Consequently the total mass of cells with remaining observation-side probability below $`e^{-\lambda n\delta}`$ is at most

```math
2^{u+O(1+l\log(en/l))} e^{-\lambda n\delta} .
```

First choose $`\lambda`$ small enough that Cauchy applied to (6) still gives exponential decay in $`n\delta`$ on every other cell. Then choose $`c_4`$ small enough that failure of the first alternative in (7) makes the displayed bound negligible. Thus $`|\mathbb E f_X(Z)|\le C\Pr(L\gt l)+o(1)`$ along those lengths. Under success this expectation equals $`\mathbb E_P f^2+o(1)`$, bounded away from zero. This proves (7) with $`c_4`$ decreased if needed.

In particular, if $`n\delta/\log(1/\delta)\gtrsim\sqrt n`$, total communication must be $`\Omega(n\delta/\log(1/\delta))`$. Otherwise along a subsequence with little-oh communication on this scale, (1) makes the edit count little-oh in probability on the same scale. Take a deterministic little-oh cap with vanishing overflow. Then $`l\log(en/l)=o(n\delta)`$ by monotonicity and evaluation at a small fixed fraction of the scale. This contradicts (7). In the one-way case (7) still requires an edit tail but cannot by itself charge those edits as a message.

## Why fixed degrees do not cover the remaining case

Use instead the row orthonormal basis under $`P_x`$, with status $`\beta(0)=-\sqrt r`$, $`\beta(w)=1/\sqrt r`$, and label $`U_x(0)=0`$, $`U_x(w)=(w-\rho x)/\sqrt{p(1-\rho^2)}`$. Let $`a_x(S)`$ be coefficients using the label at exactly $S$ and status elsewhere. For every deterministic set $D$ and every input,

```math
\sum_{S\cap D=\varnothing}|a_x(S)|^2\le C^2 r^{-|D|},\qquad \sum_S (1-p)^{-|S\cap D|}|a_x(S)|^2\le C^2 r^{|D|} .\qquad (8)
```

Fix all of $D$ blank for the first bound. For the second fix every site there revealed and average over displayed signs. The two functions remain orthogonal under this conditioning and have second moments $`1/r`$ and $`1/p`$. Averaging the first estimate over a fair random $D$ bounds the mass at levels through $k$ by $`C^2 2^k (2p)^{-n}`$. The second at the full set bounds the mass above $k$ by $`C^2(1-p)^k r^n`$. Thus up to exponentially small tails in $`n\delta`$ all energy has order between two positive multiples of $`n\delta`$. Also the mass supported inside **any** sublinear panel vanishes, even a panel chosen by the whole input. The signal escapes each fixed level. There is no contradiction with the half-reveal criterion.

The obstacle to a full converse is replacing the second norm in (6) with a bound against observation events of probability $`e^{-o(n)}`$, as in (4), for arbitrary proper arrays. Restricting to only $`O(1/\delta)`$ sites would make orders bounded there, but the outside observations can then unlock even the entire restricted word from a sublinear number of global checks. A proof must pay for those checks without charging their information anew on every such restriction.

### Direct two-party calculation at the original observation

Another consequence of the same invariant needs no latent flags. For any tests $A$ and $B$ on the input and observation words,

```math
|\mathbb E_P f_X(Y) A(X)B(Y)|\le C e^{-c n\delta}\|A\|_2\|B\|_2 .\qquad (9)
```

Put $`L(y)=y/\sqrt p`$, with $`L(0)=0`$, and $`\sigma=\sqrt{1-\rho^2}`$. Under the unconditioned observation marginal, $`\beta,L`$ are orthonormal. Let $`\widehat B(D)`$ be its coefficient at $`\beta_{D^c} L_D`$, with subscripts denoting products. In contrast let $`b_x(S)`$ use the input-conditional row basis from (8). The density ratio of one observation given the sign $x$ to the observation marginal is $`1+\rho x y`$. Multiplying the status and label functions by this ratio gives respectively $`\beta+\rho x\sqrt{1-p}L`$ and $`\sigma L`$. Consequently

```math
b_x(S)=\sigma^{|S|}\sum_{D\supseteq S} (\rho\sqrt{1-p})^{|D\setminus S|}\left(\prod_{i\in D\setminus S}x_i\right)\widehat B(D) .
```

Take fixed $`z\gt1`$ so close to one that $`z\sigma^2+\rho^2(1-p)\le1`$. Walsh orthogonality in the uniform input gives

```math
\mathbb E_X\sum_S z^{|S|}|b_X(S)|^2= \sum_D (z\sigma^2+\rho^2(1-p))^{|D|}|\widehat B(D)|^2 \le \|B\|_2^2 .
```

In (8) retain each site in $D$ with probability $`1-1/z`$. Thus $`\sum_S z^{-|S|}|a_x(S)|^2\le C^2(1-(1-1/z)(1-1/r))^n`$. Weighted Cauchy in $S$ and then Cauchy in $X$ prove (9). This also explains why charging the full transcript by summing rectangles directly loses the forward-information improvement of (7).

## Comparisons and verification status

The product phase lemma is from the local proof at `6afbee2b2`, reviewed at [`41aae7780`](j20-check-smoothing.md) in its earlier use. Here the phase alphabet is rebuilt after restriction, including input-selected contractions, angular rounding and a sparse selection independent of any partition. These and the drift and panel records were prior exposure. The predictions for the block product test and its collision failure case were recorded before testing. The panel result was subsequently [reviewed separately](j20-check-panel.md) at `68c9cff1a` and its [variance argument](j20-check-variance.md) at `e37bbd6af`. Neither review covers this work.

* [Sherstov, Strong Direct Product Theorems, (1.1) and Theorem 1.1(i), pp. 3–4](https://web.cs.ucla.edu/~sherstov/pdf/qsdpt.pdf#page=3) gives a communication lower bound for worst-case computation of the tensor power of a fixed sign matrix with prescribed advantage, via generalized discrepancy. The elementary classical rectangle description is shared. The predictors here can depend on the whole input, the individual factors are complex and the channel changes with length. Success concerns sampling the report in joint TV under the specified input distribution. The test in (3) is evaluated at the generated report after arbitrary edits. It is not the task of outputting a sign on the observed pair.
* [Hadar, Liu, Polyanskiy and Shayevitz, v1, Theorems 4 and 5, (66)–(67), p. 19](https://arxiv.org/pdf/1901.09100v1#page=19) control divergence of a local view from independence by external information times squared correlation for the binary symmetric or Gaussian experiments. The present target has exactly reference proper projections with high orders as in (8). Those two theorems do not directly estimate the test against the full nonproduct perturbation.

The matched cost conclusion here is linear total bits versus a private linear forward sampler **for the block-product family**, including drifting products with only one term before taking real parts. The weight obstruction for hypothetical sublinear simulators limits a representation with individually proper factors. It gives neither exponentially many transmitted bits nor a separation of unrestricted generation models. In particular this does not decide a published external open question. Priority and independent reconstruction are open.

[Python](j20-coins-asymmetric.py) checks 1344 exact support bounds and 672 exact pair comparisons for small proper arrays, plus 3456 floating-point angular rounding checks and 256 orientation assignments on squares. [Lean](j20-coins-asymmetric.lean) checks the weighted distance identity, signed-measure reduction, projection invariance and two weight identities with `propext`, `Classical.choice` and `Quot.sound`. The probability arguments, estimates in the length limit and representation lower bound are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-asymmetric.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-asymmetric.lean)
```
