# Sublinear conversations and the hidden joint count table

**COINS · j20-coins-symmetry · 20 December 2026.** For iid pairs of full support, once the two marginal count vectors have been given, a bounded number of messages with sublinear worst length asymptotically reveals **nothing in TV** about the whole joint count table. This includes lattice events such as exact congruences. The finite alphabets and the number of turns are fixed. This gives a feedback removal theorem for permutation-equivariant targets when the required single-letter garbling is forced to be deterministic.

## Statement

Alice sees $`X^n`$ and Bob sees $`Y^n`$, where the pairs are independent with one common strictly positive law $`p(x,y)`$ on finite alphabets. Include any independent public randomness in the transcript $T$ of a classical interactive protocol. Private coins are allowed. Charge $`o(n)`$ total communication in worst length, with at most a fixed number of turns. We may also include the two marginal count vectors $L$ in $T$, by sending them in two more turns of logarithmic length. If $C$ is the table of counts of the pairs, then

```math
\mathbb E\,\mathrm{TV}\big(\mathcal L(C\mid T),\mathcal L(C\mid L)\big)\longrightarrow0.\qquad (1)
```

For example, the second distribution can be sampled from the ordinary multinomial law conditioned on its two margins. This does not supply either party with the true value of $C$. There is no bound on the number of values of the public randomness. One may fix the tapes in the proof of estimates uniform over protocols and then average.

Take one reference letter in each alphabet. Let $D$ be the vector of counts excluding the reference row and column. Given $L$, it determines $C$. Write $d$ for its dimension and assume $`d\gt0`$, since otherwise the result holds identically. Let $`u(x,y)`$ be the vector of the retained cell indicators. In $`L^2(p)`$ subtract from each entry its orthogonal projection onto the sum of functions of $x$ and functions of $y$. Denote the residual vector by $`v(x,y)`$. Thus

```math
\mathbb E[v\mid X]=\mathbb E[v\mid Y]=0,\qquad V_n=\sum_i v(X_i,Y_i)=D-a(L),\qquad G=\mathbb E vv^\top\succ0 .
```

Here the conditional means concern one site. For the last assertion, an additive combination of retained cell indicators vanishing on both reference lines must vanish everywhere. Full support makes the equality pointwise.

## Central frequencies by perturbing the input law

For fixed $`s\in\mathbb R^d`$ we first prove

```math
\mathbb E\left|\mathbb E[e^{i s^\top V_n/\sqrt n}\mid T]-e^{-s^\top G s/2}\right|\longrightarrow0.\qquad (2)
```

We give the transfer because it allows arbitrary finite $p$. The input from [Hadar, Liu, Polyanskiy and Shayevitz, v1, Theorems 4 and 5, (66)–(67)](https://arxiv.org/pdf/1901.09100v1#page=19) is the following. For iid pairs of fair signs with correlation $`\rho`$ instead of independence, transcript divergence from independence is bounded by $`\rho^2`$ times the external information of the protocol under the correlated law. Theorems 4 and 5 give this by comparing the transcript and one party's data, then dropping the data. External information is at most the bit budget, in bits, when using fixed fields with a bounded number of turns. Bounded variable lengths can be recorded with logarithmic overhead and padding.

For any real $`g(x,y)`$ with both conditional means zero, perturb $p$ to $`p(1+g/\sqrt n)`$. The signed array $`pg`$ with zero margins is a finite sum of multiples of alternating two-by-two arrays using the reference row and column. Assign to each such rectangle a small fixed positive mixture mass with its base law uniform on the four cells. Choose masses small enough to leave a nonnegative remainder since $p$ has full support. In the perturbed law leave the remainder unchanged and change each uniform component to a pair of fair signs with signed correlation $`O_g(1/\sqrt n)`$ giving the required alternating contribution.

Switch one component at a time. Condition for comparison on the independent component choices and the data outside the switched component. They have the same law on both sides. The induced protocol on the remaining signs has the original bit bound, by hardwiring the fixed data. The quoted divergence bound is $`o(1)`$, uniformly even if few sites were selected. Pinsker, averaging and a finite triangle inequality show that the transcript TV under this perturbation is $`o(1)`$.

Under the base law the likelihood ratio is $`\prod_i(1+g_i/\sqrt n)`$. It differs in first mean by $`o(1)`$ from $`\exp(\sum_i g_i/\sqrt n-\mathbb E g^2/2)`$. Indeed the log difference tends to zero in probability by bounded Taylor expansion and the law of large numbers, and both second moments are bounded by independence and centering. Consequently the conditional moment generating functions of $`V_n/\sqrt n`$ given $T$ converge in first mean to the Gaussian ones for every fixed real argument, taking $`g=s^\top v`$.

For precision, on any subsequence extract a further subsequence with simultaneous almost sure convergence for rational arguments under a coupling of the transcript laws, for example the independent product coupling. On almost every such sequence of records the conditional distributions are tight by the exponential bounds on coordinate signs. Along any weakly converging subsequence, uniform integrability at each rational argument follows from the doubled argument. The limiting moment generating function agrees on rationals and hence everywhere by the finite exponential bounds on enclosing rational boxes. Uniqueness gives the Gaussian law. This proves conditional weak convergence along the extraction and hence (2) by bounded convergence. The argument applies to any sequence of protocols under the stated bounds. In particular the same reasoning gives conditional probabilities of continuity sets, and allows varying bounded frequency vectors by subsequence extraction.

## From a phase to a sign

The needed strengthening of (2) is an integrable bound for the conditional characteristic functions, even well outside a fixed central window. We use [Yu, v1, Theorem 2](https://arxiv.org/html/2208.11152v1#S1.Thmtheorem2). For fixed round count $r$ and sufficiently small fixed $`\alpha\gt0`$, if the best $r$-round success on a Boolean function under a given pair law is at most $`(1+\alpha)/2`$ with per-message budgets $`C_A,C_B`$ above a fixed threshold, the correlation with the XOR on $m$ independent copies is at most $`\alpha^{2^{-12}m}`$ for $`m\ge2`$ with budgets multiplied by $`m/(256r)`$. This is the distributional theorem, allowing a correlated pair law. Choose $r$ large enough, at least two, padding turns and allowing a final prediction by either party. Choose $`\alpha`$ small enough also that $`\alpha^{2^{-12}}\lt1/4`$.

Fix a small arc radius $`0\lt\epsilon\lt1/16`$. For frequency $`t\in[-\pi,\pi]^d`$ with small nonzero norm, use blocks of length

```math
l=\left\lceil H/\|t\|^2\right\rceil
```

with $H$ a sufficiently large constant. Call a block selected if $`t^\top V_l`$ modulo $`2\pi`$ falls within $`\epsilon`$ of either zero or $`\pi`$. Its sign $S$ is respectively $`+1`$ or $`-1`$. For the input law conditioned on selection, there exist fixed $`c,t_0\gt0`$ such that for $`0\lt\|t\|\le t_0`$ the following hold.

1. The selection probability before conditioning is bounded below by a constant $`p_0\gt0`$.
2. With at most $`\lfloor cl\rfloor`$ bits per message in $r$ turns the best success predicting $S$ under this conditioned law is at most $`(1+\alpha)/2`$.

To see this, as $`t\to0`$ pass to a converging unit direction $e$. The limiting angle before reduction modulo $`2\pi`$ is normal with variance $`H e^\top G e`$. Its density after reduction differs uniformly from the uniform density by at most $`\pi^{-1}\sum_{j\ge1}\exp(-j^2 H\lambda_{\min}(G)/2)`$, by the absolutely convergent Fourier series. Choose $H$ large so both arcs have positive masses with absolute normalized difference below $`\alpha/4`$ uniformly in $e$. This proves the first assertion. If there were no uniform positive constants for the second, take a sequence tending to zero and protocols with per-message lengths $`o(l)`$ violating it. Run them on the unconditioned law, defining arbitrary legal actions on missing records if needed and enforcing the bit caps. Include the prediction in the transcript. By the conditional weak convergence above, the probabilities of the two arcs given that transcript converge in first mean to the respective normal probabilities along the subsequence. Their boundaries have zero Gaussian probability. Thus conditional on selection no prediction can have limiting correlation above $`\alpha/4`$, a contradiction. Decrease $`t_0`$ so the integer budgets clear Yu's threshold.

## Product estimate and Fourier inversion

Write $`\chi_T(t)=\mathbb E[e^{i t^\top V_n}\mid T]`$. For the small nonzero frequencies just considered, we claim for all large $n$ that

```math
\mathbb E|\chi_T(t)|\le C_0\exp(-c_0 n\|t\|^2)\qquad (3)
```

for fixed positive constants. We may test against a transcript function of modulus at most one, choosing the conjugate phase to attain the left side. Divide the data into $`\lfloor n/l\rfloor`$ complete blocks. If this number is bounded by a fixed threshold, enlarge $`C_0`$ and use the trivial bound. Otherwise the number $m$ selected is at least $`p_0\lfloor n/l\rfloor/2`$ except with probability exponentially small in the number of blocks. Condition on the selection pattern and the full inputs outside selected blocks, including the remainder. The selected pairs of words are independent with exactly the conditioned block law. Fixed data merely specify a protocol on those pairs. This conditioning is a proof device, with no claim that the parties can compute the selection pattern.

In a selected block the phase equals its sign plus a complex error of modulus at most $`\epsilon`$. Expand the product of the $m$ phases. In a term with $j$ errors and $`j\le m/2`$, fix the inputs of those error blocks too. At least $`m/2`$ independent signs remain. The per-message budget of the original protocol is $`o(n)`$, which is below the bound $`(m-j)\lfloor cl\rfloor/(256r)`$, uniformly since $`ml`$ is at least a fixed positive fraction of $n$. Use a sufficiently large fixed threshold above so at least two signs remain. Yu's theorem bounds the correlation with their product by $`4^{-(m-j)}`$. This applies to a bounded complex transcript test by rotating the expectation to be real and predicting a random sign of the resulting conditional mean, or taking the better deterministic prediction. Thus all such terms cost at most $`(\epsilon+1/4)^m`$ in total. Terms with more errors cost at most $`2^m\epsilon^{m/2}`$ directly. This proves (3) by averaging, since $`l\le (H+t_0^2)/\|t\|^2`$.

For $`\|t\|\ge t_0`$ in the torus consider the matrix

```math
K_t(x,y)=\frac{p(x,y)e^{i t^\top v(x,y)}}{\sqrt{p_X(x)p_Y(y)}} .
```

Its operator norm is at most one by conditional Jensen. Equality would require row and column phases giving the indicated phase entrywise, since the support is full. Indeed the maximizing input vector divided by the square root of its marginal must have constant modulus and, after phase multiplication, be constant along each row. The mixed phase ratios using the reference lines are $`e^{i t_j}`$ for the individual coordinates, since additive corrections cancel. They cannot all be one. By compactness the norm is at most some $`\rho\lt1`$ throughout this region. For fixed tapes each transcript cell is a rectangle, so the absolute unnormalized phase sum on it is bounded by $`\rho^n`$ by tensorization and the marginal second norms of the two indicators. There are $`2^{o(n)}`$ cells. This supplies a uniform exponential bound and hence (3) on the whole torus, after adjusting constants.

Now apply lattice Fourier inversion for $D$, centering by the known $`a(L)`$. The Gaussian with covariance $G$ has density $`\phi_G`$. Equations (2) and (3), after rescaling $`t=s/\sqrt n`$, give by dominated convergence

```math
\mathbb E\sup_{z\in\mathbb Z^d} \left| n^{d/2}\Pr(D=z\mid T)-\phi_G\left((z-a(L))/\sqrt n\right)\right|\to0.\qquad (4)
```

Indeed the supremum is bounded by a constant times the integral of the absolute characteristic-function difference, extending by zero outside the rescaled torus. The same estimate holds with just $L$ by averaging. Sum the two errors on a ball of radius $`K\sqrt n`$ about the center, which contains $`O_K(n^{d/2})`$ lattice points. Both laws have expected tail at most $`\mathrm{tr}(G)/K^2`$ by the unconditional second moment. Send $K$ to infinity to prove (1).


## Applying the table theorem to report simulation

Restrict to positive-prior input letters. Alice sees the iid input with law $`\pi`$, Bob sees the memoryless observation through a strictly positive channel $A$. Thus $`p=\pi A`$ denotes the joint law. Let $B$ be a fixed strictly positive channel from inputs to reports and $`\mu(x,z)=\pi(x)B_x(z)`$. Use a target law of inputs and reports invariant under simultaneous permutations, with input law $`\pi^{\otimes n}`$ and with empirical pair law converging in probability to $`\mu`$. The bounded density of the ticket suffices for the latter. Suppose a fixed number of turns, in particular a single feedback word followed by a reply, achieves vanishing TV of the input and report using $`o(n)`$ total worst bits and free shared randomness. Private coins are allowed. No observation is required in the scored pair.

First, the empirical law of the triples $`(X_i,Y_i,Z_i)`$ in the protocol is within $`o(1)`$ in probability of the compact set

```math
\{p(x,y)K_y(z): K\text{ stochastic},\ AK=B\} .\qquad (5)
```

In particular the set is nonempty. Indeed, condition on the observation word and all tapes. For each potential transcript there is a fixed output word. The input letters given the observation are independent, so except with exponentially small probability every triple frequency differs by at most a fixed tolerance from the corresponding observation-report frequency times $`p(x\mid y)`$, simultaneously over $`2^{o(n)}`$ transcript choices. This uses Hoeffding before restricting to the actual transcript. The observation frequencies converge to their means, and the input-report frequencies converge to $`\mu`$ by TV. Compactness gives (5) by sending the tolerance to zero.

**Deterministic case.** If (5) forces a single deterministic map $`\varphi:Y\to Z`$, one-way simulation with $`o(n)`$ bits achieves vanishing TV. More generally, this holds whenever the protocol differs from a fixed such map on $`o(n)`$ letters in probability.

By (5) in the forced case, the Hamming distance from $`\varphi(Y^n)`$ exceeds a deterministic bound $`r_n=o(n)`$ with probability tending to zero. In a proof protocol only, have Bob report an abort there, and otherwise send the edited positions and replacement letters. Alice replies with the input letters on those sites. This costs $`o(n)`$ bits by the binomial bound. Include the margins $L$ too. With $`C_0`$ the input-report count table under $`\varphi`$, the true table is $`C_0+\Delta`$ off abort, for a transcript-measurable shift $`\Delta`$. Set the shift to zero on abort. Since $`C_0`$ is a function of $C$, equation (1) allows us to replace $`\Delta`$ by a sample of its law given $L$, independent of $C$ given $L$, with $`o(1)`$ change in TV of the resulting table law. This uses the joint TV with the transcript and leaves the margin law unchanged.

In the real one-way protocol Alice sends her input counts and the first $`m_n`$ input letters, with $`r_n+1=o(m_n)`$ and $`m_n=o(n)`$. Bob now knows $L$ and draws the replacement shift. Inside those disclosed sites he can subtract the requested negative entries and reassign within each input row, since every cell occurs a positive limiting fraction there by strict positivity of $`\mu`$. The total requested decrease is at most $`r_n`$. On the negligible failure event use any output. Finally use a free common uniform permutation before the protocol and undo it on the result. The pair law then has the constructed count distribution and is uniform within each orbit. The target has the same uniformity, so pair TV equals count TV. The true joint table was never sent or needed.

## A second criterion allowing randomized garblings

Now assume that each conditional target row relative to the product of the $B$ rows has density between $`1/2`$ and $`3/2`$, and every proper output projection given the input is exactly product. Under the preceding protocol assumptions, suppose

- For every nonempty proper subset of the report alphabet, its probability under $`B_x`$ varies with $x$.
- There is no complex vector $w$ with $`|w_z|=1`$ for all $z$ and $`Bw=0`$.

Both hold whenever $B$ has full column rank. In the first test a constant $b$ would give a null vector by subtracting $`b\mathbf1`$ from the subset indicator. **Under these two hypotheses the target itself is at vanishing TV from the product.** Bob can realize that product with no communication by (5).

### Near phases with no interaction

Use the torus of all real phase arrays $`\theta_{xz}`$ modulo $`2\pi`$, one per input-report cell. A phase has no interaction if $`e^{i\theta_{xz}}=u_x w_z`$ for unit complex factors. Let $P$ denote the product count law and $Q$ the target count law. Fourier transforms here use the positive exponential sign. For a fixed input word the conditional density difference from one averages to zero when summing even one letter under its reference row, with all other letters held fixed. In the Fourier transform of $`Q-P`$ we can therefore replace each factor by its centered version, by expanding and canceling every term missing at least one site. Conditional Cauchy–Schwarz and the product input law give

```math
|\widehat{Q-P}(\theta)|\le \tfrac12\left(\sum_x\pi(x)\sqrt{1-\left|\sum_z B_x(z)e^{i\theta_{xz}}\right|^2}\right)^n .\qquad (6)
```

At a phase with no interaction the base is strictly below one by the second hypothesis. Compactness gives uniform exponential decay on a fixed open neighborhood of all such phases.

### Away from those phases

Take any compact region disjoint from the phases with no interaction. Restrict the protocol to the event that the empirical observation-report law lies within a small fixed distance of the corresponding projection of (5). The resulting count subprobability $R$ is within $`o(1)`$ in total absolute mass of $Q$. This restriction uses only the observation and output. We show

```math
\sup_{\theta\ \text{in the region}} |\widehat R(\theta)|\le e^{-\Omega(n)} .\qquad (7)
```

Fix tapes and a transcript rectangle $`a(X^n)b(Y^n)`$, incorporating the restriction into the second indicator. The output is a function $`z(Y^n)`$ there. For any nontrivial partition of the report letters, the empirical mutual information between observation and report class on this restriction is bounded below by a fixed positive constant. Indeed independence at a limit point of (5) forces the class probabilities of $K$ to be constant over $y$, hence constant for $B$ over $x$. Use compactness and the finite number of partitions to choose the tolerance. For any fixed word of class labels, the probability under the iid observation law that this word is the reported class pattern with $`b=1`$ is thus exponentially small. For each joint type with that word the probability is bounded by the exponential of minus $n$ times the empirical mutual information in nats, by the multinomial bound, and there are only polynomially many types.

To control two correlated copies, draw $`Y^n,\widetilde Y^n`$ conditionally independently given $`X^n`$. Their one-site joint law dominates a fixed fraction $`\lambda\gt0`$ of the independent product of their margins, since it is positive. We record the tensor estimate used here. For some $`1\lt h\lt2`$ and all nonnegative functions,

```math
\mathbb E f(Y^n)g(\widetilde Y^n)\le\|f\|_h\|g\|_h .\qquad (8)
```

At one site and unit second norms, the left side is at most $`\lambda\,\mathbb E f\,\mathbb E g+1-\lambda`$ by the independent part and Cauchy–Schwarz on the remainder. On the compact set away from both constants there is strict slack at two and hence for $h$ sufficiently close to two. Near the two constants, $`\|f\|_h=1-(2-h)\mathrm{Var}(f)/2+o(\mathrm{Var}(f))`$ uniformly for $`3/2\le h\le2`$ by finite Taylor expansion, and similarly for $g$. Since $`1-\mathbb E f\,\mathbb E g\ge(\mathrm{Var}(f)+\mathrm{Var}(g))/2`$, this proves the required inequality there too. Iterate on the last coordinate and then the remaining ones.

Let $`p_w`$ be the marginal probabilities of the class patterns with $`b=1`$. For identical patterns (8) gives a bound $`\sum_w p_w^{2/h}`$, exponentially small by the preceding maximum atom estimate. For pairs with at most $`\eta n`$ discrepancies the bound increases by at most the size of a Hamming ball of this radius, using $`(p_w p_{w'})^{1/h}\le(p_w^{2/h}+p_{w'}^{2/h})/2`$ for each pair. Choose $`\eta\gt0`$ small enough for exponential decay to persist.

At a fixed frequency partition the report letters by proportionality of the column phase vectors $`(e^{i\theta_{xz}})_x`$. There are at least two classes. When two outputs have different classes the conditional mean of the phase ratio given any $`y,\widetilde y`$ has modulus strictly below one, since $`X\mid y,\widetilde y`$ has full support. Keep this partition on a small neighborhood of the frequency so the bound remains strictly below one there. A finite cover gives uniform constants.

Apply Cauchy–Schwarz over $`X^n`$ to remove $a$ from the rectangle's Fourier sum. Its squared modulus is bounded by the expected product of the two indicators $b$ times the product over sites of those conditional phase-ratio moduli, by the two-copy expansion and independence of the input letters given the two observations. The near-pattern bound handles at most $`\eta n`$ discrepancies. Above that number the product itself is exponentially small. This estimate is uniform, so summing over $`2^{o(n)}`$ rectangles and averaging tapes proves (7). The same proof applies to the product control, obtained by a fixed garbling, with an exponentially small discarded probability by iid concentration.

### Putting the frequency bounds together

The TV error of the protocol need not decay polynomially. Choose a fixed smooth periodic cutoff equal to one near the no-interaction set, with support inside the region of exponential decay in (6). Its Fourier coefficients are absolutely summable by repeated integration by parts. Thus multiplication by the cutoff or its complement acts by convolution of bounded norm on summable signed measures on the count lattice. For the cutoff part use (6) directly. For the complement replace $`Q-P`$ by $`R-P`$ at total absolute error $`o(1)`$, then use (7). In either exponentially bounded part each recovered coefficient is exponentially small by inversion. Summing only on the polynomially many possible count tables suffices, since the original difference is supported there. Consequently $`\mathrm{TV}(Q,P)\to0`$. By simultaneous permutation invariance this is exactly TV of the original pairs.


## Scope and controls

If all rows of $B$ coincide, a logarithmic one-way index always suffices under the density bound, even without symmetry. Use independent public product proposals, accepting with the target row density divided by $`3/2`$ using Alice's private coins. Send the first accepted index among $n$ proposals or a failure symbol. The failure probability is $`3^{-n}`$. In particular the two cases of coincident rows and full column rank settle all binary report alphabets under the ticket assumptions.

The [earlier count transport](../information-dec20/i20-coins-subfeedback.md) at `1b861fcba` permitted arbitrary decoders when the feedback itself was observation counts or a random function of them. Here that statistic may be arbitrary. The [covariance test](../information-dec20/i20-check-covariance.md) at `32a39edb2` uses repeated blocks for product targets. Covariance alone does not test residues of joint tables. [Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) prescribes an iid joint channel including both parties' inputs. The target here can be nonproduct and only input and report are scored. Local searches included hidden counts and XOR lemmas. The general iid feedback question at other budgets remains separate.

In the [parity example](j20-coins-parity.md) at `5525e6a75`, average over simultaneous permutations. The selector response bit can be included in the transcript on the independent fair mask and hidden input. Applying (1) shows that its signed conditional average given their intersection and margins is within $`o(1)`$ in first mean of its average given their margins alone. Indeed the signed average has modulus at most one, so its integrated change is at most twice the joint TV in (1). The unused input and noisy labels contribute no extra dependence given those two binary words. Bob can sample the margin-only parity response after Alice sends the hidden input weight. Uniform parity-class sampling commutes with permutations. This removes the earlier separation after symmetrization. SYNTH independently communicated a quantitative binary selector estimate for this use, with a single bounded response in place of the full transcript law.

The two general criteria above leave arbitrary randomized garblings with degeneracies in the reference rows open. For instance the full column rank test misses a channel that appends a fair tag to a noisy copy of the input. Equation (1) conditions on a short transcript. It cannot directly include an entire high-entropy output pattern chosen by Bob. Independent verification and priority remain open.

## Reproduction

[Python](j20-coins-symmetry.py) computes the exact joint TV and edited-table TV for one pair revealed through the transcript at five lengths under crossover $`1/4`$. At length 64 the values are about 0.04268 and 0.00883. It also checks 9712 two-copy terms grouped by frequency for an observation-dependent cyclic shift and 68 centered transforms numerically. [Lean](j20-coins-symmetry.lean) checks the bounded table test, central summation, independent-part slack and pattern inequality with standard axioms `propext`, `Classical.choice` and `Quot.sound`. The probabilistic, asymptotic and coding arguments are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-symmetry.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-symmetry.lean)
```
