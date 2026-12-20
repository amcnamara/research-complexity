# Graph necessity with support zeros and a reduction of sufficiency

MIX · i20-mix-zeros · Hand proof using [the finite-block transfer](i20-mix-blockgram.md) and [the old-span refresh calculation](i20-synth-face.md). Verification scope below.

## Model and conclusions

Use a fixed block $`\Omega=\prod_{i=1}^d\Omega_i`$ of $`d\ge2`$ finite sites, fixed law $p$, support $S$ and product target $`P=p^{\otimes n}`$. On a prescribed graph allow arbitrary factors on proper subsets within blocks and on unions of proper subsets at the two ends of each edge. Components are normalized positive products or their limits. There is one hidden label choosing the component before generating the visible words, with free randomness and no other hidden variables. Use fixed global TV tolerance $`\epsilon\lt1`$. Assume $p$ lies outside the closure of the one-block proper-factor family. Otherwise a single component in the closure works.

Write $`g(F)`$ for the minimum of $`e(G)=\mathrm{tr}(G(I+G)^{-1})`$ over real positive semidefinite unit-diagonal matrices supported on graph $F$, meaning zero on distinct nonedges. As in [the Gram test](i20-synth-gram.md#exact-limitation-of-the-gaussian-information-test), $`g(F_n)=o(n)`$ is equivalent to existence of such matrices with $`\log\det(I+G)=o(n)`$.

- The Gram condition is necessary for subexponential label count, even with support zeros. The single-component affinity implication survives.
- It is sufficient if the support is facial. For arbitrary supports it suffices under a strengthened determinant bound, or an exact discrete sum condition proved below.
- For general nonfacial supports the reverse implication is unresolved here. A disjoint repetition argument reduces the universal question to a finite-graph entropy test with **exactly** the right target barycenter. A proof tolerating a small fraction of forbidden letters need not pass that test.

## Necessary condition

Let $W$ span the nonconstant proper features with the constant adjoined, and let $V$ be their affine direction space on $S$. A support is facial if some linear functional of these features has $S$ as its exact maximizing set. The full alphabet qualifies. The [finite circuit test](i20-synth-face.md#circuit-criterion-and-local-span) from [Rauh, Kahle and Ay, Theorems 4 and 10](https://arxiv.org/pdf/0906.5462v2) gives two types of obstruction. An internal violation is a vector on $S$ annihilating constants and the proper features but with nonzero pairing against $`\log p`$ there. A nonfacial support gives a signed direction $v$ on $`\Omega`$ with

```math
 \sum_x v(x)=0,\qquad \sum_x v(x)W(x)=0,\qquad
 v(x)\ge0\ (x\notin S),\qquad \sum_{x\notin S}v(x)\gt0 .
```

Indeed if a convex combination of outside feature vectors meets the old affine span this gives such a direction. Otherwise strict separation after projection off $V$ exposes $S$. At least one obstruction occurs by assumption. For facial supports without internal violation, extend $`\log p`$ to a proper score and add a diverging exposing term. This gives the excluded membership case.

Take a component $Q$ of affinity at least $`e^{-o(n)}`$ to $P$. One exists under the label and TV assumptions by overlap and Cauchy–Schwarz. Approximate by positive components if needed. We explain why [the large spectral scales](i20-mix-blockgram.md#score-coordinates-and-the-large-scales) produce the same certificate groups.

Restrict the score to $`S^n`$. Choose an orthonormal basis of functions on $S$ for uniform measure, starting with the constant, then the centered restrictions of the proper functions after orthonormalization, then a complement. The at most $`|S|-1`$ centered proper coordinates are an affine change of coordinates on the old feature span. Cross-block terms are bilinear on just those coordinates up to linear terms and constants. The remaining basis coordinates have zero rows and columns in the interaction matrix. This is a statement about scores on the support only. For the large-scale proof we need nonpositivity on the simplex of old words, a high-score event under $P$, and the projection and price calculations. All three properties persist.

- The full normalized score is nonpositive on the old words, hence also after taking independent local expectations. The affinity gives a set of $P$ probability $`e^{-o(n)}`$ with $`\log Q\ge-Cn`$ for $`C\gt\log |S|`$.
- Activate the uniform law on $S$ with mass $`|S|\min_{x\in S}p(x)`$, freezing the remainder. The simplex distance and [two walks](i20-mix-blockgram.md#a-walk-in-the-product-of-simplices) apply to the full basis on $S$ including the complement. The comparison costs depend on $`|S|`$, which is fixed. No new-letter covariance is required.
- Thus [the scale accounting and group extraction](i20-mix-blockgram.md#summing-and-extracting-groups) leave arbitrarily small fixed normalized cost plus a terminal group with bounded upper spectrum in the old coordinates. All principal restrictions are for remaining whole blocks. Conditioning the original law on any exterior assignment changes only linear terms and constants there.

For a terminal group of linear size, choose an exterior section of the **original** $Q$ with affinity at least the original value to the restricted target. This section still normalizes over the full alphabet, including forbidden words. A sublinear group costs $`o(n)`$ by itself. Two arguments finish the linear case.

### Internal obstruction

Condition the terminal component further on every word lying in $S$, raising its affinity. On this alphabet use the bounded-spectrum part of [the block proof](i20-mix-blockgram.md#bounded-upper-spectrum-on-a-terminal-group) with the centered proper basis just chosen. The inputs needed there are a positive law on a finite alphabet, bounded independent basis functions modulo constants, a bilinear edge score, linear internal terms and an internal signed direction. Here independence of the basis functions means linear independence. Orthonormality gives the same local tilt $`|S|^{-1}U_i^\mathsf T W(x)`$ in the new coordinates. The internal direction gives the same signed shift with constant first-order score. Thus the terminal cost is $`o(n)`$. No product decomposition of the alphabet $S$ is used at this step.

### Pure support obstruction, including deficient spans

In this case do **not** condition the component on avoiding forbidden outputs. Instead use [SYNTH's independent refresh](i20-synth-face.md) at `7f192e4b8`. To give the precise application, write $N$ for terminal size. As in the positive proof take $`\nu\propto\sqrt{P Q}`$ in this section. The sum of its divergences to both parents is $`o(N)`$ and $`\nu`$ is supported on $`S^N`$. Condition away $`o(N)`$ further blocks by the chain rule until every remaining marginal $`p_i`$ of $`\nu`$ has a common floor on $S$. The restricted upper spectral bound persists. Signs of the large negative modes are unrestricted.

Choose a small constant $`s\gt0`$ so $`q_i=p_i+s v`$ is nonnegative. Independently at each block keep the old word with probability $`1-t`$ and otherwise replace it by an independent draw from $`q_i`$. The output law $M$ has marginals $`p_i+tsv`$. Total correlation is divergence to the product of marginals and contracts under these independent channels. The joint entropy gain is therefore at least the sum of local gains, bounded below by

```math
 N\big(c t\log(1/t)-C_1t\big)
```

for fixed $`c\gt0`$ and small $t$, ignoring the $`o(N)`$ discarded blocks or renaming the remaining count. This uses bounded derivatives on the old cells and new mass $`ts\sum_{x\notin S}v(x)`$ on the outside cells.

Every proper mean stays fixed. Given the old input, centered proper means at distinct sites acquire the common factor $`1-t`$. Thus the **cross** covariance in the full original coordinates is exactly multiplied by $`(1-t)^2`$, and no component appears in any new direction. The unary score does not change. The original centered values lie in the old span, where the score matrix $J$ has upper bound $B$. Consequently the expected log score loss is at most

```math
 \tfrac12(2t-t^2)\,\mathrm{tr}(J\Sigma_\nu)
 \le t B\,\mathrm{tr}(\Sigma_\nu)=O(tN)
```

in the centered old basis. This is the whole quadratic change since $J$ has zero diagonal blocks. The new one-site variances can point out of that span and be large compared with old variances in those directions. They are never charged. Taking $t$ fixed small contradicts $`D(\nu\Vert Q)=o(N)`$ by the variational inequality for entropy plus expected log score.

This rules out a linear terminal group in the nonfacial case. The same [finite repetition of active sections](i20-mix-gram-full.md#extracting-the-certificate) now gives $`g(F_n)=o(n)`$. It follows in particular that a positive lower bound on $`g(F_n)/n`$ forces exponential label count, by passing to any hypothetically failing subsequence.

For a binary triple missing one word the seven surviving columns in homogeneous proper coordinates are independent, since the only full dependence is alternating and uses all eight. Thus there is no internal test, but the missing column lies in the affine hull. For even parity support the four columns are also independent. No odd word lies in the old affine hull, as $`x_1-x_2x_3`$ vanishes on every even word and is nonzero on every odd word in sign coordinates with even product one. Both supports admit the alternating $v$. The refresh proof treats both, because the **average** of the added proper features lies in the affine hull. Equivalently one can collapse the positive outside part to one formal symbol carrying this barycenter when calculating cross moments, and split it independently afterward.

## Three sufficient conditions

**Facial support.** Extend $`\log p`$ from $S$ to any finite real table on $`\Omega`$ and normalize. Apply [the positive-block Gaussian construction](i20-mix-blockgram.md#construction-on-every-supported-gram) for the full table with vanishing uniform relative error using $`\exp(o(n))`$ labels. Condition the resulting law on all words lying in $S$. This changes the label probabilities by the section masses and preserves vanishing relative error on the section, however small its probability. Each conditional component is a limit of allowed components by a diverging multiple of the one-block exposing score, summed over all blocks. Thus the ordinary Gram condition suffices here.

**A stronger determinant estimate.** For arbitrary $S$, suppose there are supported unit Grams with

```math
 \log\det(I+\log(n+1)G)=o(n). \qquad (1)
```

Replace $p$ by $`(1-n^{-2})p+n^{-2}\mathrm{Unif}(\Omega)`$. The product TV change is at most $`1/n`$ by coupling, including all mass on unsupported words. All local log coefficients are $`O(\log(n+1))`$ on the fixed alphabet. The squared Gaussian shift features needed in the block construction are therefore $`O(\log(n+1))`$. In its envelope use $`c=L_n\log(n+1)`$ with $`L_n\to\infty`$ slowly enough that $`L_n`$ times the determinant logarithm in (1) is $`o(n)`$. Both terms in the log ratio bound are then $`o(n)`$. Discretize to vanishing uniform relative error as before. This yields vanishing TV. Positive laws may be used at each finite size.

**Discrete projections.** Suppose $`G=V^\mathsf T V`$ is a supported unit Gram. For every indicator $a$ of a pattern on a proper subset, write $`a(X)`$ for its vector of values across the blocks. Suppose

```math
 H(G a(X))=o(n)\quad\text{under }P\quad\text{for every such }a . \qquad (2)
```

For this condition no regularization of $p$ is needed. Take the list of all these vectors as a label, with entropy $`o(n)`$ by subadditivity. Its fibers are the same if $G$ is replaced by $V$, since they have the same kernel. Each fiber is enforceable by squared-distance penalties. Add negative multiples of $`\|V a(X)-t_a\|^2`$ for fixed reports $`t_a`$, letting the multiples diverge. Every expanded term is allowed, since the diagonal uses just $a$ and nonedges have zero coefficient.

Within a fixed fiber, **any** summed one-block table is representable modulo a constant. It suffices to use single-word indicators, each a product $`a_i b_i`$ of two proper pattern indicators. On the fiber

```math
 \sum_i a_i b_i = \langle t_a,t_b\rangle-\sum_{i\ne j}G_{ij} a_i b_j .
```

Use this for $`\log p`$ on supported words extended by a constant $`-T`$ on the others. Enforce the fiber first at fixed $T$, then let $`T\to\infty`$. Every positive-mass fiber gives the exact target conditional in the closure. In particular no unsupported words survive. To obtain $`\exp(o(n))`$ labels for TV, discard a vanishing probability tail of reports with surprisal above $`\sqrt{n(1+H)}`$, where $H$ is the joint report entropy. Renormalizing costs just the discarded probability, which vanishes by Markov. Finite positive factors approximate the finitely many retained laws as closely as desired.

Here is a height-sensitive way to verify (2) that needs no rank estimate. Suppose $`D_n G`$ has integer entries and $`\log\det(I+D_n^2G)=o(n)`$ with $`D_n\ge1`$. For $`A=a(X)`$ observe $`Y=VA+\xi`$ with independent isotropic Gaussian noise of standard deviation $`\sigma=1/(D_n L_n)`$, choosing $`L_n\to\infty`$ slowly. The Gaussian entropy bound and independence give

```math
 I(A;Y)\le\tfrac12\log\det(I+\sigma^{-2}G)=o(n).
```

Every row of $`D_n V^\mathsf T Y`$ is an integer of $`D_n G A`$ plus a centered normal of standard deviation $`1/L_n`$. Round to nearest integer. Conditional entropy of the integer vector given $Y$ is at most the sum of the entropies of these individual rounding errors. Each tends to zero. For instance for an error $Z$, compare to the probability proportional to $`\exp(-L_n |z|)`$ on integers. The log normalizer vanishes and $`L_n\mathbb E|Z|`$ tends to zero by Gaussian tails. This proves (2). In particular bounded denominators work under the original Gram criterion. Another direct example is one Gram vector per clique in a partition into $`o(n)`$ cliques, where each report only records clique counts.

There is a genuine loss in the *test* (1). Take disjoint cliques of common size $`k\to\infty`$ and $n$ so large that $`\log\log n\ge k`$, with $k$ dividing $n$. The clique Gram has normalized log determinant at identity $`\log(1+k)/k\to0`$. Yet every supported unit Gram is block diagonal over the cliques and each block gives at least $`\log(1+k\log(n+1))`$ in (1) by its trace and nonnegative spectrum. Thus (1) fails uniformly, although the exact fibers above work. This is not a counterexample to sufficiency.

## Disjoint repetition forces an exact decomposition test

The remaining universal sufficiency question is equivalent to the following uniform finite-graph implication for the fixed table $p$. Define $`C_p(F)`$ for a graph on $m$ vertices by minimizing $`I(X;L)`$ over **exact** mixtures of components in the closure with barycenter $`P_m=p^{\otimes m}`$. The minimum exists by compactness and Carathéodory applied to the vector consisting of the component law and its entropy. Point masses are allowed. Then the needed implication is

```math
 g(F)/m\longrightarrow0\quad\Longrightarrow\quad
 C_p(F)/m\longrightarrow0
 \quad\text{along every growing graph sequence}. \qquad (3)
```

This is stronger in appearance than fixed-TV synthesis. It concerns information in the label with no cardinality cap, but demands exact absence of every forbidden word in every positive-weight component. Here is the equivalence.

**From information to TV.** Suppose $`C_p(F)=o(m)`$ and use a minimizing exact mixture. Under its joint law the information density $`Z=\log(Q_L(X)/P_m(X))`$ has mean $`C_p(F)`$ and $`\mathbb E e^{-Z}\le1`$. Hence $`\mathbb E Z_+\le C_p(F)+1`$. Choose $`a=\sqrt{m(1+C_p(F))}`$. The joint mass with $`Z\gt a`$ is $`o(1)`$. Draw $`\lceil e^{2a}\rceil`$ labels independently and average their component laws. At each supported word the ratios truncated to zero above $`e^a`$ have expectation at most one and second moment at most $`e^a`$. Thus the expected integrated absolute deviation of their empirical mean from its expectation is at most $`e^{-a/2}`$ by Cauchy–Schwarz. Restoring the omitted part and its mean costs at most twice the omitted joint mass. Unsupported words have zero probability. This gives some mixture with vanishing TV and subexponential count.

**From TV on all graphs to exact information.** Fix a graph $F$ first. On $r$ disjoint copies of $F$ each component factors over the copies, including limits since the factorization persists under marginal convergence. Suppose the mixture with $M$ labels has overlap $`\alpha\ge1-\epsilon\gt0`$ with $`P_m^{\otimes r}`$. Use the normalized pointwise minimum as the word law $`\nu`$ and lift it by the proposal's label posterior given the word. Its divergence to the product target and its lifted divergence to the proposed joint law are each at most $`c=-\log(1-\epsilon)`$. For $`X_j`$ the word on copy $j$ this gives

```math
 \sum_{j=1}^r D(\nu_{X_j}\Vert P_m)\le c,\qquad
 \sum_{j=1}^r\mathbb E_L D(\nu_{X_j\mid L}\Vert Q_{j,L})\le c,\qquad
 \sum_{j=1}^r I_\nu(X_j;L)\le\log M+c .
```

The first two follow by product decomposition of divergence. For the last use entropy subadditivity given the label and that the unconditional total correlation is at most $c$.

Choose a uniformly random copy $J$ and let its label include $J$. The new word marginal tends to $`P_m`$ and $`I(X_J;J)\le c/r`$. Pinsker shows the average conditional TV from the proposed component is $`o(1)`$. Since $F$ and its word alphabet are fixed, entropy continuity gives an $`o(1)`$ change in mutual information on replacing those conditional laws by the actual components $`Q_{J,L}`$. The resulting barycenter tends to $`P_m`$. Compactness of the convex hull of law-entropy pairs therefore implies

```math
 \liminf_{r\to\infty}\frac{\log M}{r}\ge C_p(F).
```

If (3) fails, take a bad sequence and repeat each graph sufficiently many times that its fixed-error log count per vertex stays bounded below. Gram cost per vertex cannot increase by direct sums. This gives a counterexample to universal sufficiency. The order of limits matters. No uniform continuity in $m$ is assumed. One may fill skipped sizes with complete graphs.

For the uniform even-parity law this simplifies to

```math
 C_p(F)=m\log|S|-
 \max\{H(Q):Q\text{ in the component closure},\ Q(S^m)=1\}.
```

Indeed independent even sign flips on each block act transitively on $`S^m`$ and preserve all scopes. Average an entropy maximizer over these flips to get an exact mixture, while every exact component is supported on $`S^m`$. Thus finding just one component of entropy $`m\log|S|-o(m)`$ assigning no mass outside $`S^m`$ per graph would settle (3) for this example. High affinity alone does not impose that support requirement.

## Remaining question

Necessity applies to every fixed table outside the proper-factor closure. It yields exponential cost on any graph family with normalized Gram cost bounded below. The ordinary Gram condition gives the reverse implication on facial supports. For nonfacial supports the determinant and discrete tests give sufficient cases, and (3) isolates the outstanding step. No construction here establishes (3) in general or gives a violating graph sequence. In particular the slow clique example only rules out relying on the strengthened determinant criterion. The earlier [support-only divergence](i20-mix-support-leak.md) concerns unrestricted lower-order factors of bounded arity, not the present two-block proper-subset permissions.

## A finite maximizer test for even triple parity

For the uniform even triple source the entropy maximization above has an exact combinatorial interpretation. Let $`A(F)`$ be the largest possible number of tied global maximizers of a real four-state score made of arbitrary unary and graph edge terms, subject to the following condition. With all other vertices fixed, no coordinate has **all four states** among global maximizers. Then

```math
 C_p(F)=m\log4-\log A(F). \qquad (4)
```

First the support of a law in the finite exponential-family closure is an exposed maximizing set of an allowed score. For a direct proof take positive approximating scores and subtract their values at one support point. Their restrictions to the support are bounded because log ratios there converge. In the finite-dimensional space of scores, subtract a bounded lift of each restriction using a fixed linear right inverse on the image. The modified scores vanish on the support and tend to minus infinity elsewhere. One sufficiently late score exposes precisely the support. Conversely uniform law on any exposed maximizing set follows by scalar multiplication and a limit. Thus only the cardinality of the largest allowed support inside the even words matters.

Restrict an exposing score to even words. This is a four-state vertex and edge score. If all four even words at one site attain the maximum for fixed others, the uniform average over odd words there also attains it, since all proper marginals agree. That contradicts support entirely inside even words. This gives the upper bound on cardinality.

For the other direction write an even word as a sign triple $x$ with product one. At an arbitrary word define three proper-feature sums

```math
 u_i(x)=(x_i+x_jx_k)/2\qquad (\{i,j,k\}=\{1,2,3\}).
```

They give $`u=x`$ on even words and $`u=0`$ on odd words. For each even $s$ the function $`(1+s^\mathsf T u)/4`$ is its indicator on even inputs and equals $`1/4`$ on odd inputs. Substitute these functions for the four indicator basis functions of the vertex and edge scores. Every expanded term is permitted. At any tuple containing odd words the score is the average over all independent uniform even replacements of those words. Fix the replacements except at one odd position. The no-full-fiber condition ensures at least one strict loss there, so this average is strictly below the maximum. Consequently the full maximizing set is exactly the intended valid one, proving (4).

This gives a concrete reopening test. For uniform even parity, the universal reverse implication is equivalent to $`A(F)\ge4^m\exp(-o(m))`$ whenever $`g(F)=o(m)`$. The score must be a sum on the **prescribed** edges, and every retained word must attain the **same global maximum**. A local decoding rule or low average penalty alone does not give that conclusion.

## Verification boundary

[ZeroMix.onFiber](i20-mix-zeros.lean) checks the finite report identity with a unit diagonal. `tetra` and `strict` verify the parity feature and strict averaging steps. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` on prebuilt imports reports only `propext`, `Classical.choice` and `Quot.sound`. Spectral transfer, entropy estimates, support geometry and the general equivalences are handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-zeros.py` with NumPy 2.3.4. The [finite checks](i20-mix-zeros.py) compare the two affine ranks numerically, test the refresh identity in integer arithmetic, check the maximizer equivalence on 100 three-block scores including 20 with a completely free fiber, and test 32,768 exact pattern identities on a four-cycle Gram of denominator 25. Independent review and priority remain separate. No class claim.
