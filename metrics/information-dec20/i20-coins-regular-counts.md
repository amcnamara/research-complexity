# Exact block probabilities from one-sided count bounds

**COINS · i20-coins-regular · 20 December 2026.** The closed exact-block region admits a test with **no block TV requirement**. Test independent inputs only. Use the expected counts of state-report pairs and an upper bound on the centered log moments of those counts. Take the log **before** averaging over the input and auxiliary. The number of count coordinates stays fixed while the block length grows. Smaller variances, even zero, are allowed.

This provides an exact probability repair under a tail hypothesis. It leaves open whether every operational rate pair admits witnesses satisfying that hypothesis and exact support. An example below has vanishing TV and correct first and second moments yet fails the tail hypothesis for that decoder.

## Model and criterion

Use [the conversion experiment](i20-coins-conversion.md) at `e42652db9`. Alice sees an input word. Bob has product observations from a finite channel $A$ given that word. Alice sends a single message without seeing any observations. The parties have an independent shared seed and private coins. Bob emits a reusable report before any later questions. Operational accuracy means vanishing worst-input TV to the product of a finite channel $B$, after averaging observations and coins. There is no joint test with the observations.

Let $`\mathcal E`$ denote the [closed union of exact block regions](i20-coins-regular-tests.md) at `1ee749ecd`. For each fixed length $n$ the region requires, at **every** prior on input words $X$, an auxiliary $U$ chosen given $X$ before the side observation $Y$ and a decoder producing $Z$ given $`U,Y`$. For each supported word the report law must equal the target product exactly. The two information bounds are

```math
I(X;U\mid Y)\le nR,\qquad I(X;U\mid Y)+I(Z;U\mid X)\le n(R+S).
```

Here $`R,S\ge0`$ are wire and seed rates in bits. All alphabets at each fixed length are finite. The exact-block region is operationally achievable by the conversion theorem. No promise on individual events is needed.

**Theorem.** Membership in $`\mathcal E`$ is equivalent to the following. For every single-site prior $`\pi`$ and every $`\epsilon\gt0`$, at arbitrarily large lengths $n$ take $`X\sim\pi^{\otimes n}`$, with observation and auxiliary timing as above. Require exact support, meaning $`B_{X_i}(Z_i)\gt0`$ almost surely for each $i$. Put $`h_B(\pi)=\sum_x\pi_x H(B_x)`$. Require

```math
\begin{aligned} I(X;U\mid Y)&\le n(R+\epsilon),\\ I(X;U\mid Y)+n h_B(\pi)-H(Z\mid X,U)&\le n(R+S+\epsilon). \end{aligned} \qquad (1)
```

Let $`C_{xz}`$ count the occurrences of $`(x,z)`$ in the word pair $`(X,Z)`$. Write $`C_x`$ for a row. Require

```math
\max_{x,z}\left|\mathbb E C_{xz}/n-\pi_xB_x(z)\right|\le\epsilon. \qquad (2)
```

For a vector $v$ of real cell weights define the single-letter centered log moment

```math
L_x(v)=\ln\sum_z B_x(z)e^{v_{xz}}-\sum_z B_x(z)v_{xz}.
```

Use natural logs in the moment estimates. Require for every $v$

```math
\boxed{\ \mathbb E\ln\mathbb E\left[\exp\left\{v\cdot(C-\mathbb E[C\mid X,U])\right\}\mid X,U\right] \le (1+\epsilon)n\sum_x\pi_x L_x(v).\ } \qquad (3)
```

The outer expectation averages the input and auxiliary. Only the observation and private decoder coins remain inside. Equivalently one may impose (3) just on allowed cells, omitting one reference cell per row, since row counts are fixed given $X$. Lengths and kernels can depend on the prior. In particular the theorem has no requirement of uniform convergence over priors.

**Necessity.** Repeat a fixed exact block with small rate slack independently on i.i.d. inputs. This gives (1), (2) and support. For (3), condition first on $X$ alone. Jensen applied to the log of the uncentered moment bounds the average conditional log moment over $U$ by the log moment under the exact product target. The linear centering term averages exactly. Average the input counts to get (3) even without its slack. Repetition gives arbitrarily large lengths.

## The count repair

We prove the probability estimate used for sufficiency. Keep finitely many active rows with positive integer lengths $`l_x`$. Let $T$ be their independent target multinomial counts with those lengths, restricted to supported cells. Drop one reference cell in each row and work in the resulting $d$ dimensions. Write $`\mu=\mathbb E T,\ \Sigma=\mathrm{Cov}(T)`$ and $`L(v)=\sum_x l_x L_x(v)`$. With $`d=0`$ there is only one count vector and the claim below is immediate. Otherwise $`\Sigma`$ is positive definite, since within each nonconstant row the reference value of the linear form is zero and all cells have positive probability.

Take finitely many core count laws $`C_j`$ with respective deterministic row lengths $`b_{jx}`$ and probabilities $`p_j\gt0`$ for the choice of law. All use allowed cells only. Assume

- Every full cell, **including the reference cell**, has strictly positive reserve mean $`l_x B_x(z)-\sum_j p_j\mathbb E C_{j,xz}`$.
- For some $`c\gt0`$, writing $`K_j(v)=\ln\mathbb E e^{v\cdot(C_j-\mathbb E C_j)}`$,

```math
\sum_j p_jK_j(v)\le(1-c)L(v)\qquad\text{for every }v. \qquad (4)
```

At repetition count $m$ take $`m_j=mp_j+O(1)`$ integers summing to $m$, and let $`S_m`$ be the independent sum of $`m_j`$ copies of each $`C_j`$. Put $`T_m`$ equal in law to the sum of $m$ independent copies of $T$. For any $`\delta\gt0`$ and all sufficiently large $m$, there is an independent reserve count $`D_m`$ with row lengths $`m l_x-\sum_jm_j b_{jx}`$ such that

```math
\Pr(S_m+D_m=k)\le (1+\delta)\Pr(T_m=k)\qquad\text{for every count vector }k. \qquad (5)
```

All statements about sums and moments below use the reduced coordinates. Full counts are recovered using the row lengths.

**Central counts.** Let $`V=\sum_jp_j\mathrm{Cov}(C_j)`$. Taking the second derivatives at zero along each direction in (4) gives $`G=\Sigma-V\succeq c\Sigma`$. Write $`\phi_G`$ for the centered normal density of covariance $G$. Choose a continuous nonnegative compactly supported density $f$ with $`f\le (1+\delta/2)\phi_G`$, by cutting off far enough and renormalizing. Put $`r_m=m\mu-\mathbb E S_m`$. On integer reserve vectors $r$ assign probabilities proportional to

```math
m^{-d/2}f((r-r_m)/\sqrt m).
```

The normalizer tends to one by Riemann sums, also for shifted grids. Every such vector with positive weight is feasible eventually. Indeed the expected deficits of the core are positive and linear in $m$ for all full cells, whereas the displacement in every cell is at most $`K\sqrt m`$ for a constant $K$. In reduced coordinates increase $K$ to bound the Euclidean displacement too.

Consider any sequence $k$ with $`(k-m\mu)/\sqrt m\to a`$. The centered core divided by $`\sqrt m`$ converges to the possibly singular normal law $`N(0,V)`$ by the ordinary multivariate central limit theorem applied separately to the finitely many independent groups. Uniform continuity of $f$ gives

```math
m^{d/2}\Pr(S_m+D_m=k)\longrightarrow \int f(a-w)\,dN(0,V)(w)\le (1+\delta/2)\phi_\Sigma(a).
```

Stirling's formula on the multinomial probabilities gives the corresponding limit $`\phi_\Sigma(a)\gt0`$ for the scaled target. Thus the desired bound holds eventually on any such sequence.

**Tail counts.** The cap on any reserve atom is $`C_0m^{-d/2}`$ for a constant $`C_0`$. Since each $`K_j\ge0`$ and the list of positive $`p_j`$ is fixed, rounding preserves (4) with $`c/2`$ instead of $c$ for all large $m$. For $`u=k/m`$ and any fixed or varying $v$, an exponential bound therefore gives

```math
\Pr(S_m+D_m=k) \le C_0m^{-d/2}\exp\!\left(-m[v\cdot(u-\mu)-L(v)]-\tfrac c2 m L(v)+K\sqrt m\,\|v\|\right). \qquad (6)
```

Indeed a contributing core value must have centered projection at least $`m v\cdot(u-\mu)-K\sqrt m\,\|v\|`$. Bound the probability of this event and multiply by the reserve atom cap. The cap avoids a polynomial loss near the center.

On the compact product of count simplices define

```math
I(u)=\sum_x l_x D(u_x/l_x\Vert B_x)=\sup_v [v\cdot(u-\mu)-L(v)]
```

using natural relative entropy and restoring the reference cell in each row. This follows by taking log ratios of the proportions against $B_x$ and subtracting their reference value. At zero cells take positive approximations, and the upper bound follows from nonnegativity of relative entropy against the tilted row. The function $I$ is continuous on these simplices. The multinomial type estimate gives $`\Pr(T_m=k)\ge m^{-O(1)}e^{-m I(u)}`$ for large $m$ throughout. In a fixed small neighborhood of $`\mu`$, Stirling gives the sharper lower bound $`C_1m^{-d/2}e^{-m I(u)}`$ for some $`C_1\gt0`$, since all full cell proportions stay positive there.

Consider a subsequence with $`\sqrt m\,\|u-\mu\|\to\infty`$ and $`u\to u_*`$.

- If $`u_*=\mu`$, use the exact maximizing vector $`v=v(u)`$ with reference coordinates zero. The log ratio formula gives $`v\to0`$. Here $`u-\mu=\nabla L(v)`$, so $`\|u-\mu\|\le C_2\|v\|`$, and $`L(v)\ge C_3\|v\|^2`$ for positive constants by the positive definite Hessian at zero. Dividing (6) by the sharper lower bound yields a ratio tending to zero.
- If $`u_*\ne\mu`$, choose a **finite** vector $v$ such that $`v\cdot(u_*-\mu)-L(v)+(c/2)L(v)\gt I(u_*)`$. This is possible since an optimizing sequence for $`I(u_*)\gt0`$ stays away from zero, and $L$ is bounded below by a positive constant away from zero. The latter follows from strict positivity on any fixed sphere and convexity along rays. By continuity the strict gain persists nearby. Now (6) beats even the polynomial lower bound exponentially.

A sequence violating (5) would have a subsequence covered by the central argument or one of the tail arguments, proving (5).

## Building the exact auxiliary

Fix a small $`0\lt\rho\lt1/10`$ and a prior $`\pi`$. Select a test witness of length $n$ with $`\epsilon\lt\rho`$, small enough that $`\epsilon\lt\rho\pi_x B_x(z)`$ for every positive cell. Take $n$ large enough that for all active rows $`\pi_x\gt0`$ the integers

```math
l_x=\lceil(1+\rho)n\pi_x\rceil \quad\text{satisfy}\quad l_x\le(1+2\rho)n\pi_x.
```

Put $`l_x=0`$ on inactive rows. Use the positive pairs $`j=(X,U)`$ of this witness as the prototypes with probabilities $`p_j`$. Here the core law is the law of the count vector conditional on that pair, obtained by Bob's original observation and decoder kernel. Its row lengths are the input letter counts of that prototype. By (2) all reserve means are strictly positive on active allowed cells. By (3) the count lemma applies with $`1-c=(1+\epsilon)/(1+\rho)`$. Use $`\delta=\rho`$.

For a long word of length $N$ let $t$ be its input type. Take

```math
m=\left\lfloor\frac{N}{(1+4\rho)n}\right\rfloor .
```

On a neighborhood of $`\pi`$ we have $`N t_x\ge m l_x`$ for every active row, by the strict slack. Shrink that neighborhood so that $`h_A(t)\le h_A(\pi)+\rho`$ and $`h_B(t)\le h_B(\pi)+\rho`$, where $`h_A(t)=H_t(X_1\mid Y_1)`$ is the single-letter conditional input entropy. This is possible by continuity. A finite collection of these relative open neighborhoods covers the prior simplex. Choose a covering member by type, using a fixed rule. Thus there are finitely many prototypes and block lengths to handle as $N$ tends to infinity. Every selected $m$ becomes arbitrarily large.

Perform the following randomization in the **auxiliary**, before seeing the observation.

1. Include the input type $t$. In a quota of $`m l_x`$ positions of each active row $x$, use $m$ core blocks of length $n$ with joint prototype multiplicities $`m_j`$ chosen by rounding as in the lemma. Reserve the other quota positions. All remaining positions are outside the quota. The required numbers of each state letter in the reserve and outside are determined and nonnegative for large $N$.
2. Choose a uniform permutation of the input positions into this arrangement and an ordered list of the $m$ auxiliary letters, **uniform jointly** among all pairs satisfying those prototype counts. For definiteness put the core blocks first, then reserve and outside positions each in sorted state order. Include the permutation and auxiliary list. No list of core input words is supplied. Bob applies the permutation to his observations, decodes each core block using its auxiliary and independent coins, and draws the reserve counts from the count lemma independently. Realize them in any fixed allowed order by row. Use fresh product target reports on the known outside positions. Undo the permutation.
3. Conditional on any original input word the report is invariant under permutations preserving that word. Within the quota its count law is that of $`S_m+D_m`$ because the multiset of prototypes is fixed and observations are independent given the input. Outside counts have the independent target law. Thus the full counts are dominated by $`1+\rho`$ times the target counts, by convolution of (5). The orbits under these permutations are exactly the count classes, so the same pointwise domination holds on **words**.

Write $P$ for this report row and $Q$ for the desired row. Use the preceding auxiliary with probability $`1/(1+\rho)`$. Otherwise include the full input, with a flag distinguishing the branches, and generate the probability row

```math
[(1+\rho)Q-P]/\rho .
```

This is a valid kernel by domination. The resulting marginal equals $Q$ on every input. The flag is sampled independently before observing the side information.

## Paying for both resources

Use bits again. In this section $`X^N,Y^N,Z^N`$ refer to the long word, and $`X,Y,Z,U`$ to the witness of length $n$ selected by its type. The completed auxiliary contains the type, flag, and the fields in the selected branch. Denote it by $W$. The type costs at most $`|\mathcal X|\log_2(N+1)`$ bits. Given a type the flag is independent. On the exceptional branch the first information cost is at most $`N\log_2|\mathcal X|`$ and the second conditional report information is zero. Its weight is below $`\rho`$.

Fix a type and the main branch. We bound the first charge at the uniform prior on that type. It is maximal there since $`I(X^N;W\mid Y^N)=H(W\mid Y^N)-H(W\mid X^N)`$ is concave in the input prior at fixed auxiliary kernel, and relabeling positions preserves the charge by relabeling both the observation and permutation. Alternatively this follows by symmetrizing the prior over all position permutations.

Under this uniform prior, given the permutation and ordered auxiliary list the permuted input is uniform among all compatible assignments of the input blocks to that list. Indeed the number of choices in Step 2 is the same at every original word in the type class by transitivity. With $`p^{(m)}_j=m_j/m`$ the conditional number of assignments is the product, over auxiliary letters, of the multinomial coefficients for the input blocks of that letter. Thus

```math
H(X^N\mid W)\ge m H_{p^{(m)}}(X\mid U)-O(\log m).
```

The constants may depend on the fixed prototypes. The noncore input is determined. For each list, by conditional subadditivity, the observation can reduce this entropy by at most $`m I_{p^{(m)}}(X;Y\mid U)`$. To see this, the input of a core block given the list and permutation has the empirical conditional distribution for its auxiliary. Bound the joint observation entropy by the sum over blocks, and subtract the exact sum of the conditional observation entropies given the input, using independence. The noncore observations cancel. Consequently

```math
H(X^N\mid W,Y^N)\ge m H(X\mid Y,U)-o(N).
```

At the uniform type prior $`H(X^N\mid Y^N)\le N h_A(t)`$ by subadditivity. Subtracting yields a bound on the first charge, valid for any prior on this type,

```math
N h_A(t)-mn h_A(\pi)+m I(X;U\mid Y)+o(N). \qquad (7)
```

Here we used the independent input law of the witness. This calculation charges the type-conditioned permutation through the conditional input information it discloses.

For any prior on that type the core decoder gives, on the main branch,

```math
H(Z^N\mid X^N,W)\ge\sum_j m_j H(Z\mid (X,U)=j)=mH(Z\mid X,U)-o(N).
```

The undoing of the known permutation does not change this entropy. On the completed channel $`H(Z^N\mid X^N)=N h_B(t)`$ by exactness on each word. Thus the report information is bounded by

```math
N h_B(t)-m H(Z\mid X,U)+\rho N\log_2|\mathcal Z|+o(N).
```

The type itself is determined by the input. Combining this estimate and (7), including the rare branch and averaging over types, gives by (1)

```math
\begin{aligned} N^{-1}I(X^N;W\mid Y^N)&\le R+O(\rho)+o(1),\\ N^{-1}\left[I(X^N;W\mid Y^N)+I(Z^N;W\mid X^N)\right]&\le R+S+O(\rho)+o(1). \end{aligned}
```

Indeed $`0\le N-mn\le4\rho N+n`$ and both single-letter entropies differ in the required direction by at most $`\rho`$ on their respective neighborhoods. The linear error constants depend only on the original alphabet sizes. For each fixed $`\rho`$ the little-oh terms are uniform by the finite cover. Take the length limit first, then $`\rho\downarrow0`$. This proves the theorem. No permutation is supplied as free operational seed. The construction produces exact auxiliary witnesses to which the paid coding theorem applies.

## Separation of the hypotheses

With one input state, no observation and a fair binary target, use even lengths and a constant auxiliary. The decoder can emit a uniform word with exactly half ones. The count is deterministic, so (2) and (3) hold with zero slack. The second charge in (1) is $`n-\log_2\binom n{n/2}=O(\log n)`$. The word TV tends to **one**. The count theorem accepts this witness at zero rates.

Conversely, in this same experiment mix the target with weight $`1-1/n`$ and an exceptional distribution with weight $`1/n`$. The latter draws the all-zero or all-one word each with probability $`1/(2n)`$ and otherwise draws a uniform balanced word. The resulting TV tends to zero. The mean count is $`n/2`$ and its variance is exactly $`n/4`$, since this holds in both mixture components. Yet the log moment per site for any fixed positive weight $v$ on ones tends to $`v/2`$, by the probability at least $`1/(2n^2)`$ of all ones. This strictly exceeds $`\ln\cosh(v/2)`$. Thus even exact covariance and vanishing TV do not give (3) for the supplied decoder. This example admits a different trivial decoder, and gives no operational separation.

The theorem isolates a remaining step for the general problem. An operational sequence supplies (1) and (2) by entropy continuity, using message and seed as $U$. It supplies neither exact support nor (3) directly. Even the [support repair](i20-coins-regular-audit.md) at `25fd12e7e` does not establish (3). A converse using this test can redesign the witnesses and needs only one-sided control after averaging the **logs**. It can discard all fluctuations in conditional means across input and auxiliary pairs.

## Verification

[Python](i20-coins-regular-counts.py) checks conditional type assignments, permutation costs and word domination under an exact toy repair. It also checks both moment controls above. [Lean](i20-coins-regular-counts.lean) checks `CountRepair.slack`, `tail`, `residual` and `budget` using `propext`, `Classical.choice` and `Quot.sound`. The probability argument, limiting estimates and information proof are handwritten. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-counts.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-counts.lean)
```
