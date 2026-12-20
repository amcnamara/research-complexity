# Exponentially accurate transport of all block observation counts

**COINS · j20-coins-wide · 20 December 2026.** Suppose block length $b$ satisfies $`b/\log n\to\infty`$ in an experiment of length $n. Alice can learn a copy of every block's observation counts and Bob can retain a corresponding full observation, with vanishing joint TV and one sublinear forward message. The copy includes the hidden input-observation correlations required by joint TV. Bob need not learn those correlations. The same conclusion allows adaptive disclosure to Alice of all observations in a sparse subset of blocks chosen from the counts and earlier disclosures.

In particular the [logarithmic-block separation](j20-coins-blocks.md) at `31e427a0e` cannot persist above that scale using **any** scheme of this form, even after changing the activation thresholds or the final reply and decoder. The new ingredient is exponential accuracy for a fixed arbitrarily small positive disclosure rate. The [previous count correction](../information-dec20/i20-coins-subfeedback.md) at `1b861fcba` gave vanishing TV for a fixed number of growing groups. Such an error need not sum to zero here.

## Statement and construction on one block

Take iid finite $`(X_i,Y_i)`$ with $`p(x,y)=\pi_x A_x(y)\gt0`$. Alice sees the inputs and Bob the observations, with independent shared seed and private randomness. Let $C$ denote the vector of total observation-letter counts. For every fixed $`0\lt\delta\lt1`$ there are constants $`c,C_0\gt0`$ and a one-way protocol using at most $`\lceil\delta b\rceil\lceil\log_2|\mathcal X|\rceil+O(\log b)`$ bits on a block of length $b$. It gives Alice $`C'`$ and Bob $`Y'`$ with

```math
\mathrm{TV}\big(\mathcal L(X^b,C',Y'),\mathcal L(X^b,C,Y^b)\big)\le C_0 e^{-cb}.\qquad (1)
```

Only the iid prior is claimed. One-letter alphabets are immediate by direct generation if the input is constant, or copying if the observation is constant.

Use a common uniform permutation on the block, undoing it on the result. Treat this randomness as separate from any seed scored or used by a later protocol. Take the first $`\lceil\delta b\rceil`$ permuted positions as reserve. Alice sends the reserve input letters and the counts of each input letter on the whole block. Independently of the real observation given the input, she draws $`C'`$ with the correct conditional law using the row counts and sends it too. Bob keeps the actual observations on the remaining core unchanged. He knows their totals $`C^0`$. Let $`R^0,R^1`$ be the input counts for the core and for the whole block, and put $`C^1=C'`$.

For a fixed margin pair $`R,C`$, let $`Q(R,C)`$ be the law of the table of independent multinomial rows of sizes $`R_x`$ and probabilities $`A_x`$, conditional on column sums $C$. Use retained entries omitting one fixed row and one fixed column, with dimension $`d=(|\mathcal X|-1)(|\mathcal Y|-1)`$. Restoring the rest of a table from the entries and margins is additive under addition of tables. We will show that for all sufficiently typical margins there is a probability $S$ on valid reserve tables with margins $`R^1-R^0,C^1-C^0`$ such that

```math
\mathrm{TV}\big(Q(R^0,C^0)*S,Q(R^1,C^1)\big)\le C_0 e^{-cb}.\qquad (2)
```

Here convolution uses just retained entries. Typical means that both margin pairs divided by $b$ lie in sufficiently small **fixed** neighborhoods of the margins of $`(1-\delta)p`$ and $p$, respectively. These are events of exponentially high probability by Hoeffding. The neighborhoods are chosen after fixing $`\delta`$.

Bob samples the reserve table independently of the actual core table given these margins and places its entries among the corresponding disclosed input rows. On a failed margin test he can use arbitrary output. Conditional on input, reserve locations and all four margins, the core table has law $`Q(R^0,C^0)`$. Thus the resulting full table approximates the desired conditional law. Averaging over the common permutation ensures uniformity within each input row at fixed input, $`C'`$ and joint table. The reference has the same uniformity. Consequently the comparison of the full joint laws costs only the table error and probability of failure. In particular this procedure never needs to identify the input letters inside the core.

## Conditional generating functions

We prove (2). Write $`a=R/b`$, $`u=C/b`$ where $u$ drops its last column. For complex $z$ indexed by retained cells and $w$ indexed by retained columns, fill reference entries by zero. Put

```math
F(z,w)=\sum_x a_x\log\sum_y A_x(y)\exp(z_{xy}+w_y)-u^\top w .
```

Use the analytic log near zero. At either central pair of margins, $`F_w(0,0)=0`$ and the full Hessian is positive definite. Its quadratic form is the weighted sum over rows of the variance of $`z_{xy}+w_y`$ for real directions. Vanishing implies that each such sum is constant in its row. The reference column makes each constant zero and the reference row then forces $w$ zero, and hence $z$ zero. The analytic implicit function theorem gives $`w(z)`$ solving $`F_w=0`$ on a fixed small complex polydisc for both sets of nearby margins. Define

```math
f(z)=F(z,w(z))-F(0,w(0)).
```

Its Hessian at zero is the positive Schur complement of the column block, by differentiation. At the two central pairs the matrices differ by exactly a factor $`1-\delta`$, with the core smaller. Its gradient at zero consists of the retained entries of the corresponding central table there.

Let $`P(z)`$ be the moment generating function of $`Q(R,C)`$. Uniformly for typical margins we have on a fixed smaller complex polydisc

```math
P(z)=e^{bf(z)}h_b(z),\qquad h_b(z)=\frac{\sqrt{\det F_{ww}(0,w(0))}}{\sqrt{\det F_{ww}(z,w(z))}}+o(1).\qquad (3)
```

The analytic square root is positive at real arguments, and $`h_b`$ is analytic. The error in this **factorization** need only tend to zero, since below we divide the exact analytic functions.

For completeness take the column coefficient in the unconditioned moment generating polynomial for the retained table. Integrate over $`w(z)+it`$ for $`t\in[-\pi,\pi]^{|\mathcal Y|-1}`$ with normalized Lebesgue measure. Shifting by a complex constant still extracts the coefficient, by integer powers. On a small central box the integrand is $`\exp(b F(z,w(z)+it))`$. Outside the box use the product of integer powers and the column factor, without any choice of log. Relative to the saddle value, the modulus there is exponentially small uniformly. At zero with central margins this follows from strict triangle inequality in each full-support row away from zero, with the reference phase one. The ratio at the level of the $b$-th root is continuous, including zeros of the numerator since the row proportions are bounded below. Shrinking the neighborhoods preserves the strict inequality. Locally the linear term vanishes and the real part of the quadratic term is uniformly negative definite along the imaginary directions. Rescaling by $`\sqrt b`$ gives the Gaussian integral with the indicated determinant by uniform Taylor bounds and Gaussian domination, using analytic continuation for the complex Hessian near the positive matrix. Divide by the coefficient at zero to obtain (3). The same argument with $z$ purely imaginary outside any fixed neighborhood of zero on its torus gives

```math
\sup_{t\text{ outside that neighborhood}} |P(it)|\le C_0 e^{-cb} .\qquad (4)
```

For this last estimate use the **real** column saddle $`w(0)`$ in the integral, irrespective of $t$. Simultaneous equality in row moduli requires all combined phases constant within each row. The reference column and row force every phase to be one. Compactness and the polynomial denominator prefactor suffice.

Compare [Bender and Richmond, 1999, Theorem 2.1](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_6/PDF/v6i1r8.pdf#page=3), on coefficients of products of large powers near a real positive saddle. Here we need the column coefficient uniformly under nearby complex cell weights and then the inverse transform of an exact quotient. An asymptotic local estimate of the original probabilities alone would not give exponential TV accuracy.


## An exponentially accurate positive convolution factor

Index (3) by $0$ for core and $1$ for whole. On a fixed small polydisc take

```math
P_1(z)/P_0(z)=e^{b g(z)} H_b(z),\qquad g=f_1-f_0,\quad H_b=h_{1,b}/h_{0,b}.
```

All ratios are analytic there by (3). The factors $`H_b`$ are uniformly bounded above in modulus and bounded below by a positive constant on real arguments. Their fixed-order derivatives are uniformly bounded on smaller polydiscs by Cauchy estimates. At the central margins $`g''(0)`$ is $`\delta`$ times the whole-table Schur complement. Thus for typical margins it is uniformly positive definite. With $`v=g'(0)`$, all real tables with retained entries sufficiently close to $v$ and the prescribed normalized reserve margins have entries bounded below by a positive constant. Indeed at the center the completed table is $`\delta p`$.

Use a real even smooth cutoff $`\chi`$ equal to one on the cube $`[-r,r]^d`$ and supported in $`(-2r,2r)^d`$ for a small fixed $r$. The periodic function

```math
T(t)=\chi(t)e^{bg(it)}H_b(it)
```

has real, absolutely summable inverse coefficients $`w_j`$, $`j\in\mathbb Z^d`$, of sum one, by conjugate symmetry and smoothness. We claim the coefficients on $`\|j/b-v\|_\infty\le\eta`$ are positive for all large $b$, and the sum of absolute values outside is exponentially small. Choose $`\eta\gt0`$ sufficiently small including for table validity.

In the inversion integral the part outside the inner cube costs $`O(e^{-cb})`$ per coefficient. Indeed for small real $s,t$,

```math
\Re g(s+it)\le g(s)-c_1\|t\|^2,\qquad g(s)\le v^\top s+C_1\|s\|^2.\qquad (5)
```

These follow from uniform positive curvature and Taylor bounds, using $`g(0)=0`$. For a central coefficient set $`a=j/b`$ and solve $`g'(s)=a`$ at a small real $`s=O(\eta)`$. This is possible uniformly by the inverse function theorem. Shift the inner cube by this real vector in the argument $`it`$, one coordinate at a time. Connecting faces have some imaginary coordinate of modulus $r$, with intermediate real parts $`s'`$ of norm at most $`\|s\|`$. By (5) the real exponent divided by $b$ on these faces is at most $`O(\eta^2)-c_1r^2`$. Choose $`\eta`$ small after $r$ to keep a fixed negative upper bound. On the shifted cube the same Gaussian integration as for (3) gives

```math
w_j= \frac{\exp(b(g(s)-a^\top s))}{(2\pi b)^{d/2}} \left(\frac{H_b(s)}{\sqrt{\det g''(s)}}+o(1)\right)+O(e^{-cb}).
```

The real exponent divided by $b$ is bounded below by $`-O(\eta^2)`$. Shrinking $`\eta`$ again, this term dominates both face and outer errors. The leading factor in parentheses is positive uniformly. This proves the positivity claim.

For an exterior coefficient select a coordinate where $`|a_i-v_i|\gt\eta`$. Shift in that one coordinate by a small fixed amount in the sign of $`a_i-v_i`$. At an intermediate shift of size $u$ the exponent divided by $b$ is at most $`-\eta u+C_1u^2-c_1\|t\|^2`$. Taking the final size less than $`\eta/(2C_1)`$ gives uniform exponential smallness for the shifted integral and its connecting faces. This proves a per-coefficient bound $`C_2 e^{-c_2 b}`$ for all exterior indices. Sum it up to $`\|j\|_\infty\le\exp(c_2 b/(2d))`$. For the rest integrate by parts $`d+2`$ times in a maximal coordinate, bounding the derivatives of $T$ by $`O(b^{d+2})`$ using (5) on its support. This gives a summable tail of exponentially small total size.

Retain only the central coefficients and normalize. They give an actual reserve distribution $S$ whose transform differs uniformly from $T$ by exponentially little. Multiplication by $`P_0(it)`$ recovers $`P_1(it)`$ to that accuracy throughout the inner cube by the exact quotient, and outside by (4). Each coefficient error is therefore exponentially small, and only polynomially many entries are possible in the two resulting table laws. This proves (2). All constants can depend on $`\delta,p`$ and the fixed alphabets.

## Many blocks and sparse observation requests

Use independent constructions in $`n/b`$ disjoint blocks. Under $`b/\log n\to\infty`$ the sum of the errors in (1) vanishes for every fixed $`\delta\gt0`$. The extra wire per letter is bounded by $`\delta\lceil\log_2|\mathcal X|\rceil+O(\log b/b)`$. Send $`\delta`$ to zero sufficiently slowly by diagonalization. All public samplers can use independent seed bits. They are finite at fixed length and can be approximated at arbitrarily small total TV cost.

Allow any feedback word computed as follows. Given the old shared seed and all block observation counts, inspect the observation words inside selected blocks. The choice of the next block and of when to stop may also use private randomness and all earlier inspections. Require the total inspected length to be $`o(n)`$ in worst case, or with probability tending to one using a deterministic sublinear cap and abort on overflow. There is no bound on computation. The old feedback word can be any stochastic function of these records of sublinear worst length. After the reply Bob may still need **all** block observations, including data outside the inspection.

Alice simulates the inspection given the counts she drew. For each inspected block she draws its entire observation conditional on its input and requested counts. She transmits the indices and observations of all inspected blocks, the simulated feedback and her usual reply. The index cost is at most a constant times $`n/b+\log(n+1)`$ using a set indicator if no order is needed, or $`O((n/b)\log(n+1))`$ with a list of distinct first visits, either sublinear. Bob uses those observed words in place of the corresponding constructed blocks. This is valid by first applying the replacement to the **ideal** law in (1). Given inputs and counts the block words are then independent, and the adaptive inspections by repeated conditional sampling have exactly the desired joint law with all uninspected words. By contraction the actual implementation has vanishing extra TV. Bob may regenerate any old private feedback coins needed later from the conditional law given the observation, original shared seed and feedback. Those coins are conditionally independent of the input and of the reply given those data. This proves the one-way transfer without any accuracy condition on the old protocol or symmetry assumption on its report kernel.

For the sparse parity rule of `31e427a0e` the counts determine all active groups. Only the selected bodies are inspected, and their total length obeys the stated high-probability cap. Thus even the actual mask positions in those bodies can be used with no feedback at vanishing normalized cost in this regime. The [binary selector estimate](j20-synth-blockorbit.md) at `523a44e40` suppresses projections involving a positive fraction of blocks, but its sparse example retains joint signal despite sublinear information. The present mechanism handles sparse selection from counts regardless of the size of that signal.

This does not yet remove a word depending on unrestricted positional information throughout the observation. A permutation-equivariant target allows implementations whose transcripts are highly order-dependent. The omitted implication is a reduction to a count and sparse inspection protocol or another replacement preserving the residual hidden interactions. Local searches included conditional multinomial and saddlepoint arguments. Priority and independent verification are open.

## Reproduction

[Python](j20-coins-wide.py) checks 27 scalar Schur complement comparisons exactly. It uses a finite Fourier grid with a cosine taper as a numerical diagnostic on two-row conditional tables at crossover $`1/4`$. At block length 1024 and a half reserve the normalized positive factor gave TV about $`2.6\cdot10^{-6}`$ compared with about 0.0024 for an independently conditioned reserve. At length 128 the latter performed better. The finite taper and grid do not certify asymptotic rates. [Lean](j20-coins-wide.lean) checks the curvature gap, connecting-face comparison, exterior shift estimate and normalization cost with `propext`, `Classical.choice` and `Quot.sound`. The analytic inversion, probability estimates and simulation proof remain handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-wide.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-wide.lean)
```
