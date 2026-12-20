# One forbidden pair tests all finite supports on the same graph

MIX · `j20-mix` · Extends [the exact barycenter reduction](../information-dec20/i20-mix-zeros.md) at `4d7cdb7c7`. Hand proof, partial Lean checks and a finite adverse example. Independent review pending.

## Decision

Let $F$ be the prescribed graph on $n$ visible blocks. Define $`U=\{00,10,01\}`$ and consider the **full** domain of $n$ binary pairs. Give each vertex arbitrary linear fields on its two bits, and each edge an arbitrary bilinear score between the bits at its two ends. There are no products within a pair. Let $`A(F)`$ be the largest possible number of tied global maximizers of such a real score subject to **every** maximizing word belonging to $`U^n`$. Put

```math
 d(F)=n\log 3-\log A(F).
```

Logarithms are natural. The maximum exists since a single valid word can be pinned by fields and the possible cardinalities are finite. The score may depend on the graph. This test involves no probability distribution over scores, no approximation parameter and no chosen Gram representation.

On **each graph sequence** as $n$ tends to infinity the following are equivalent.

1. $`d(F)=o(n)`$.
2. The uniform product on $`U^n`$ is the exact barycenter of visible component laws in the closure with $`o(n)`$ mutual information between the label and the word.
3. For every fixed law $p$ on every fixed finite block with at least two sites, the same exact barycenter statement holds for $`p^{\otimes n}`$ with all proper factors.

Moreover 1 gives $`\exp(o(n))`$ labels with **vanishing uniform relative error on the entire support** and no leakage in closure, for every such $p$. For finite positive factors one obtains vanishing global TV. In particular the unrestricted question of [the parent](../information-dec20/i20-mix-zeros.md#disjoint-repetition-forces-an-exact-decomposition-test) is equivalent to the following single implication over all graph sequences.

```math
 \exists\,G\succeq0,\quad G_{ii}=1,\quad G_{ij}=0\text{ on distinct nonedges},\quad\space
 \log\det(I+G)=o(n)\quad\Longrightarrow\quad d(F)=o(n). \qquad (1)
```

The assumption is the existence of a sequence of such matrices. This note leaves (1) open. It eliminates both the quantification over block laws and the need to arrange an exact decomposition in testing it. A violating sequence would give a fixed-error counterexample on disjoint repetitions for just the uniform law on $U$. The sequence-specific claim about exact barycenters is stronger than the corresponding sufficient condition for TV. We do not deduce 1 from TV alone on a given sequence.

The allowed scores in 3 are sums on proper subsets within a block and on unions of two proper subsets at adjacent blocks. A single hidden label chooses the visible law before the word is sampled. Arbitrary strengths and free sampling randomness are allowed. All labels use the same graph. Closure is taken at each finite size. The construction below charges the entire label, including any masks and pins. There are no further latent variables in a component.

## Necessity in the equivalence and the Gram premise

Statement 3 includes 2. In 2 every positive-weight component is supported on valid words. The support of any component in the closure is exposed by an allowed score, by the [bounded-lift argument](../information-dec20/i20-mix-zeros.md#a-finite-maximizer-test-for-even-triple-parity). Thus every conditional entropy is at most $`\log A(F)`$, which gives 1.

Conversely, assuming 1 take one maximizing set $B$ and the component uniform on $B$, obtained by scaling its exposing score. Its affinity to the product on $U$ is $`\exp(-d(F)/2)`$. This product has nonfacial one-block support. A linear score equal at $`00,10,01`$ must also be equal at $11$. The [single-component necessity with zeros](../information-dec20/i20-mix-zeros.md#necessary-condition) therefore gives the Gram premise of (1). This is the only use of that converse. The support construction by itself works without it, and if testing (1) the Gram is already supplied.

## Three copies and a fixed sparse repair

The main difficulty is that a permutation of the three allowed letters need not extend to a legal map on the fourth. Instead use the following three maps from the **whole** pair alphabet to itself.

```math
 T_0(x,y)=(x,y),\qquad T_1(x,y)=(1-x,0),\qquad T_2(x,y)=(0,1-y). \qquad (2)
```

Each output bit is affine and involves at most one input bit. On each valid letter their outputs list $U$ once each. On the illegal letter the identity copy is illegal. At each vertex choose an independent uniform permutation of the three slots. This produces three report words. For every fixed valid input, the joint output has exactly the same distribution, namely independent uniform permutations of $U$ at the vertices. Each report separately is uniform on $`U^n`$. The three reports need not be independent.

We want all three reports in $B$. This event may be impossible. For instance if $B$ pins even one site to $00$, no unmodified schedule works. We show how to overwrite a **fixed** list of slots by **fixed** letters while retaining a uniform success probability of at least $`\exp(-o(n))`$.

Let $`D=d(F)`$ and $`b=\lceil6\sqrt{nD/2}\rceil`$, capped at $3n$. For a uniform word $X$ on $`U^n`$,

```math
 \mathbb E\,\mathrm{dist}_{\mathrm{Ham}}(X,B)\le\sqrt{nD/2}.
```

Indeed generate a uniform word $Y$ on $B$ in order. At each position maximally couple its conditional law given the past to the uniform letter for $X$, using a fresh draw given the two pasts. This leaves $X$ iid. The conditional disagreement probability is TV. Pinsker, Cauchy–Schwarz and the divergence chain rule give the bound since the law of $Y$ has divergence $D$ to uniform. Thus with probability at least half the reports can be jointly moved into $B$ by at most $b$ individual substitutions, by Markov on the sum of their distances. The zero-deficit and capped cases are immediate.

There are at most

```math
 N=\sum_{j=0}^b {3n\choose j}3^j=\exp(o(n))
```

fixed overwrite lists when $`D=o(n)`$. Taking a union bound in reverse selects one list with success probability $`\alpha\ge1/(2N)`$ over the remaining random permutations. Since the unmodified joint output law is identical for every valid input, **the same list has the same probability for all of them**. No assumption on the one-site marginals of the uniform law on $B$ is needed. Record the set $R$ of vertices touched by this list. Its size is at most $b$. At these vertices we will pin the actual input, since an overwritten identity slot no longer detects every invalid input.

## Simultaneous exclusion at every block order

Write $`\Omega=\prod_{j=1}^s\Omega_j`$, $`s\ge2`$, $`S=\mathrm{supp}(p)`$ and $`f=|\Omega\setminus S|`$. For each missing letter $a$ define

```math
 x_a(w)=\mathbf1\{w_1=a_1\},\qquad y_a(w)=\mathbf1\{w_{2:s}=a_{2:s}\}.
```

The two indicators use proper subsets. Their joint value is $11$ exactly on $a$. Use independent schedules as in (2) for the $f$ tests on the same vertices, with the same fixed overwrite list. Say a schedule succeeds if all $3f$ report words belong to $B$. For every $`w\in S^n`$ the success probability is exactly $`\beta=\alpha^f`$. This includes $`f=0`$ with probability one. If any word outside $`S^n`$ succeeds, every illegal position must be in $R$, since otherwise an identity slot has detected a missing letter.

Slice each successful set by specifying the actual letters on $R$ to lie at one prescribed assignment in $`S^R`$. This produces at most $`|S|^b`$ slices. On the full alphabet each nonempty slice is exposed by an allowed score. In fact subtract the maximum of the original score and sum its pullbacks over all reports, then add negative penalties for mismatches of individual sites at the pins. Each summand is nonpositive. The simultaneous zero set is exactly the slice, including the pins. Every pulled-back unary term uses a proper subset or a constant, and each bilinear term is a sum of allowed products across one edge and unary terms. The penalty at a pin is a sum of single-site terms. No atom of the slice is forbidden.

## Paying for probabilities and randomness

Let $`P=p^{\otimes n}`$. Given a valid word, sample the masks from the prior conditioned on success and include the actual pins in the report. The expected divergence of this mask posterior to the prior is $`\log(1/\beta)`$, hence the report information is at most

```math
 f\log(2N)+b\log |S|=o(n).
```

Given the report, the word law is $P$ restricted to the slice and normalized. To realize the weights, extend $`\log p`$ from $S$ to any finite table, and add the [Gaussian report for this table](../information-dec20/i20-mix-blockgram.md#construction-on-every-supported-gram) at `7ea6486de`, checked at `8d33ab1f2`. Given the word this report is independent of the masks and pins. Its unconditional information under $P$ is at most $`h\log\det(I+CG)/2=o(n)`$ for fixed constants $`h,C`$ by the Gaussian entropy bound, since the shift features have fixed dimension and bounded covariance and the blocks are independent. The joint information is at most the sum by conditional independence. For a fixed field, the finite extension plus its log likelihood is an allowed score by the diagonal cancellation in that construction. Restriction to the exposed slice is realized by a diverging multiple of the exposing score. Thus every conditional law lies in closure. The law-entropy vector is in the convex hull of a compact set, so a finite report gives the same exact barycenter and information by Carathéodory. This proves 3.

For the stronger pointwise assertion take a finite mixture on the full alphabet approximating the normalized finite extension with vanishing uniform relative error, by the same Gaussian construction. Independently take $`m=\lceil n^4/\beta\rceil`$ schedules from the prior. For each valid word the count of successes is binomial with mean $`m\beta`$. Multiplicative Chernoff and a union bound over at most $`|\Omega|^n`$ words give simultaneous relative error at most $`1/n`$ for large $n$ with positive probability. Fix such schedules. Restrict each extension component to each nonempty positive-mass slice, with weight proportional to its original weight times the slice mass. Each valid word is counted once per successful schedule, and invalid words vanish. Hence the resulting unnormalized table is the extension times a success count that is uniformly $`(1+o(1))m\beta`$ on the support. Normalization gives the claimed relative error, however small the extension probability of the support. The number of labels increases by a factor at most $`m|S|^b=\exp(o(n))`$. Approximating the finitely many closure laws arbitrarily closely by positive factors costs arbitrarily little global TV.

Finally, (1) would imply universal sufficiency by the construction. If (1) fails, some sequence has linear deficit on a subsequence. The information lower bound in 2 and [the disjoint repetition converse](../information-dec20/i20-mix-zeros.md#disjoint-repetition-forces-an-exact-decomposition-test) force exponential count at fixed global TV below one on sufficiently many copies of each graph. Direct sums preserve sublinear normalized Gram cost.

## Comparison and checks

The older finite maximizer test was for [uniform even triple parity](../information-dec20/i20-mix-zeros.md#a-finite-maximizer-test-for-even-triple-parity) and used transitive flips. Here the three allowed corners are asymmetric. The overwrite and pin argument replaces that symmetry and yields the test for all finite supports. [Rauh, Kahle and Ay, Theorem 10, preprint v2](https://arxiv.org/pdf/0906.5462v2#page=8) characterizes closure by circuit equations. It does not give the size of these faces over graph sequences. [Spink, Theorem 1](https://arxiv.org/pdf/1310.1570v1#page=1) bounds the number of strict local maxima on a Boolean cube. Here all retained assignments must tie globally, and some allowed single-bit changes may preserve the maximum. The [earlier fixed-field example](../information-dec20/i20-mix-zeros-field.md) at `7de4cc359` rules out one choice of interactions. A counterexample to (1) must bound all allowed scores simultaneously. No priority claim.

[Lean](j20-mix.lean) verifies the local permutation, exact equality of the counts with arbitrary fixed edits and arbitrary report tests, and exclusion of bad inputs after pins. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `--trust=0 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound`. The entropy, transport, exposure, Gram and discretization arguments remain handwritten.

Run `python3.13 -B metrics/information-dec20b/j20-mix.py`. The [integer check](j20-mix.py) uses four clique vertices, one pinned, and exactly one first bit set on the last three vertices. It verifies 12 maximizers and all monomials of the exposing score. Among 1,296 schedules per word no unedited triple succeeds. Overwriting at the pinned vertex gives false positives without pinning. With the pin restriction, exactly 288 schedules succeed at each valid word and none elsewhere. The biased weight check and 32 proper-indicator tests on sign parity also pass. This finite example checks the repair. The asymptotic implication (1) remains unproved.
