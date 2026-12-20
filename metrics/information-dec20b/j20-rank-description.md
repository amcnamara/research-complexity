# Exact compilation after observation with a gap in the minimal dynamics

RANK · `j20-rank-description` · 20 December 2026 · start `247fe24f4`. Hand proof with partial formal and finite checks. Independent review and priority open.

## Result and costs

Suppose a supplied rational word representation is promised to give a stationary probability law $P$ on a fixed finite alphabet. It has fixed dimension, and the initial row, all letter matrices and the final column together take $B$ bits in explicit binary rational encoding. Signed entries are allowed. In the **minimal** representation, the sum of the letter matrices has a simple eigenvalue one and every other eigenvalue has modulus at most $`1/2`$. After independent uniform replacement of each letter at rate $`1/100`$,

```math
 \text{an exact homogeneous rational HMM can be constructed with }
 2^{O(B)}\text{ states in }2^{O(B)}\text{ deterministic bit operations}.
 \qquad (1)
```

Here a hidden Markov model (HMM) has a fixed initialization and one rule to jointly emit a letter and update a classical state. It works at **all lengths**. Fresh private randomness is free. Every persistent label counts, including the clock for any block decomposition. A stationary hidden initialization is available within (1). This is offline synthesis given the law. We assume no samples or oracle for the states that can actually be reached. We do not test the promise of valid probabilities.

In particular (1) applies to fixed-dimensional rational instruments given by their symbol maps and initial density in rational real coordinates. Matrix composition acts linearly on the coordinates, and the trace is the final functional. The dimension increases by at most a constant factor for fixed input dimension. The bit count includes the chosen initialization. An unspecified stationary distribution is not a free source of real constants.

The [ternary qutrit family](j20-rank-gap-realization.md) `8a9d925b7` gives a matching worst-case lower bound $`2^{\Omega(B)}`$ for budgets of at most $B$ bits and dimensions and alphabets including that example. Indeed take an even $m$ exponential in $B$ with a sufficiently small constant in the exponent. The construction uses $`O(\log m)`$ bits and forces exactly $`m+1`$ states even with arbitrary real HMM parameters. Thus the exponential state count is also unavoidable for explicit output listing all states. The number of bits selecting one state in such a model is only $`O(B)`$. This does not lower bound the cost of an implicit representation or approximation at fixed TV.

## Information in short probabilities

Write $`H(u,v)=P(uv)`$, including empty words, and let $r$ be the rank of this infinite Hankel matrix. It is at most the supplied dimension by factoring at the word split. Work in the span of the rows $`p_u(v)=P(uv)`$. The update $`D_a`$ slices the future at letter $a$, so $`(D_a x)(v)=x(av)`$. Denote the empty-word coordinate by $`\ell`$ and the empty-prefix row by $`\pi`$. Then
```math
 T=\sum_a D_a,\qquad T\pi=\pi,\qquad \ell T=\ell .
```
Stationarity gives the middle identity, probability consistency the last one. This representation is minimal since it has dimension $r$ and gives all probabilities. Reachable vectors in any representation map linearly to these same future functions, intertwining all updates, and in minimal dimension this surjection is invertible. Thus the gap assumption concerns $T$ and ignores any extra modes in the input.

Take a nonsingular minor $`H_0=H[U,V]`$ of size $r$ with row and column words of length at most $`r-1`$, including the empty column as the first column. To see existence, spans of rows up to each length start at dimension one and grow until full, as a plateau is invariant under all $`D_a`$. Column words grow by prepending a letter, which acts on the evaluation functionals by composing with the corresponding $`D_a`$. The same plateau argument applies. Extend the empty column to a basis. In particular $r$ and such a minor can be found by finite search through length one less than the **supplied** dimension on each side. Choose the largest absolute determinant under the stated restrictions if a basis-independent rule is desired. Put
```math
 D=|\det H_0|,\qquad h=\frac{D}{r\,r!}.
 \qquad (2)
```
These are features of the law computable before synthesis. The short entries and determinant have $`O(B)`$ bits by constant-size rational arithmetic. In particular $`h\ge2^{-O(B)}`$. Use the $V$ evaluations as coordinates. On this space all $`D_a`$ are rational with $`O(B)`$ bits by solving on the basis $U$ with images $`p_{ua}`$. The assigned norm below is the maximum absolute coordinate in this word basis.

### An inner cube

Let $K$ be the closed convex hull of $`p_u/P(u)`$ over positive prefixes, and $C$ its nonnegative cone. The hull is compact since the coordinates lie in $`[0,1]`$. Every point has mass $`\ell x=1`$. The cone is closed since this coordinate records the scaling. Each clean update preserves $C$, first on the generating rows by conditioning, including zero continuations, then by linearity and closure. In particular $`TK\subseteq K`$.

For any perturbation $y$ of mass zero with $`\|y\|_\infty\le h`$, expand $`y=\sum_{u\in U}\alpha_u p_u`$. Cramer's rule gives $`|\alpha_u|\le r!h/D=1/r`$ by the determinant expansion. By stationarity at each length,
```math
 \pi=\frac1r\sum_{j=0}^{r-1}\ \sum_{|u|=j}p_u .
```
Thus $`\pi+y`$ still has a nonnegative expansion in the unnormalized rows. Its mass is one. With $`E=\ker\ell`$ and $`Q=\{y\in E:\|y\|_\infty\le1\}`$ this proves
```math
 \pi+hQ\subseteq K .
 \qquad (3)
```
Short prefix probabilities need no separate lower bound. Small ones already reduce the unnormalized determinant in (2).

### A gap estimate without eigenvector conditioning

For $`x\in K`$ each coordinate of $`T^n(x-\pi)`$ has absolute value at most one for all $n$. On $E$ the dimension is $`s=r-1`$ and the eigenvalues $`\lambda_i`$ of $`T|_E`$, counted with multiplicity, have modulus at most $`1/2`$. The simple stationary eigenvalue is outside this restriction since $`\ell\pi=1`$.

Let $`a_n`$ be one such coordinate. For $`s\ge1`$,
```math
 \sum_{n\ge0} a_n z^n
  =\frac{L(z)}{\prod_{i=1}^s(1-\lambda_i z)},\qquad
 \deg L\le s-1 .
```
Cayley–Hamilton gives the identity by coefficient comparison, also for repeated and zero roots. The denominator's absolute coefficient sum is at most $`(3/2)^s`$. Therefore each numerator coefficient is bounded by $`(3/2)^s`$ using $`|a_n|\le1`$. Weighting coefficients of degree $n$ by $`(4/3)^n`$, the numerator has absolute sum at most $`3\cdot 2^s`$, by summing a geometric progression. Each reciprocal factor has weighted absolute sum at most three. Multiplying the series yields
```math
 \|T^n x-\pi\|_\infty\le 3\cdot6^s(3/4)^n.
 \qquad (4)
```
For $`s=0`$ the left side vanishes. No diagonalization or bound on unobservable dynamics is needed.

## Block updates with an explicit margin

Let $g$ be the first positive integer with
```math
 3\cdot6^s(3/4)^g\le h/2.
 \qquad (5)
```
Then $`g=O(B)`$ and (3)–(4) give $`2T^g x-\pi\in K`$ whenever $`x\in K`$.

Use any fixed strictly positive rational observation channel $W$ with minimum entry $w$ and output alphabet size $q$. Uniform replacement is the special case with $`w\ge 1/(100q)`$. For each observed letter $b$ use $`F_b=\sum_a W(b\mid a)D_a`$. For words use the updates in chronological order, so $`F_{ub}=F_b F_u`$ and $`F_{\emptyset}`$ is identity. The sum over letters remains $T$.

Given $`x\in K`$ and an observed word $y$ of length $g$, set $`p_y=\ell F_y x`$ and $`z_y=F_y x/p_y`$. The mass $`p_y`$ lies in $`[w^g,1]`$ since $`F_y x`$ is a sum of clean updates with coefficients in this range. Also
```math
 F_y x-w^g T^g x\in C,\qquad T^g x-\pi/2\in C .
```
Thus $`z_y-c\pi\in C`$ with $`c=w^g/2`$, using $`p_y\le 1`$. For any $`u\in Q`$ the point $`(z_y-c\pi)+c(\pi+hu)`$ belongs to $C$ and has mass one. We have proved
```math
 z_y+chQ\subseteq K\qquad (x\in K,\ |y|=g).
 \qquad (6)
```
The same inclusion holds with $`\pi`$ as center. This is the block argument of [the stationary observation proof](j20-rank-stationary-noise.md) `33356a11e` with a priced coordinate margin. No atom decomposition is required under the present gap.

## Exact interpolation and persistent state

Use the grid in the mass-one slice with the remaining $s$ coordinates in $`\{0,1/M,\ldots,1\}`$, where $`M=\lceil1/(ch)\rceil`$. For a point $z$ in the cube, round each of those coordinates $t$ independently as follows. Write $`Mt=j+f`$ with integer part $j$ and $`0\le f\lt1`$. Pick $`j/M`$ with probability $`1-f`$ and $`(j+1)/M`$ with probability $f$, omitting zero weights. This includes $`t=1`$. Write $`G(z)`$ for the resulting random grid point. Then
```math
 \mathbb E G(z)=z,\qquad G(z)-z\in M^{-1}Q
 \quad\text{on its support}.
 \qquad (7)
```
For each center in (6), including $`\pi`$, **every** such corner belongs to $K$.

Begin a block by storing a grid point $x$, initially sampled as $`G(\pi)`$. Given $x$, emit block $y$ with probability $`p_y`$, then choose the next stored point according to $`G(z_y)`$. Every reachable stored point is in $K$ by induction. Thus no search over the unknown set $K$ is needed. The probability-weighted expected next point on block $y$ is exactly $`F_y x`$. Summing over the distribution on starting points and using linearity, after an observed sequence of blocks the probability-weighted expected point is the corresponding product applied to $`\pi`$. Applying $`\ell`$ gives exactly that sequence's probability. Prefix marginals give all lengths.

For single-site deployment retain the pair $`(x,u)`$ where $u$ is the prefix emitted so far in the current block, initially empty. At this state emit $b$ with probability
```math
 \frac{\ell F_{ub}x}{\ell F_u x}.
 \qquad (8)
```
The denominator is at least $`w^{|u|}`$, and the probabilities sum to one by $`\ell T=\ell`$. Unless $`|ub|=g`$, retain $`(x,ub)`$. At equality perform the rounding at $`z_{ub}`$ and return to the empty prefix. Equation (8) telescopes to $`p_y`$ for each complete block. The prefix length supplies the phase, with no external clock. This is one homogeneous HMM with at most
```math
 (M+1)^s\sum_{j=0}^{g-1}q^j=2^{O(B)}
 \qquad (9)
```
states. The rule is needed only at reachable pairs. The state bound before specializing to rational data is polynomial in $`1/D`$ at fixed rank, alphabet and minimum channel probability.

## Implementation costs

* **Implicit model.** The short words, grid, block length and matrices take polynomial bit work to compute from the input. Use exact comparisons in (5). A grid point and a block prefix cost $`O(B)`$ persistent bits in total, including the phase. Recompute (8) and the interpolation weights from that label. A common denominator of $`O(B)`$ bits for all letter matrices exists by fixed dimension and alphabet. A product of at most $g$ matrices on a grid point can use the grid denominator times that common denominator raised to the prefix length. Even before cancellation the integers have $`O(B^2)`$ bits, by the fixed number of summands per coordinate per step. Computing the probabilities is deterministic polynomial bit work using transient storage. With unbiased random bits, a rational choice of denominator $d$ is sampled by drawing $`\lceil\log_2 d\rceil`$ bits and retrying integers at least $d$, with fewer than two attempts in expectation. This is expected polynomial sampling work per emission. Initialization by $`G(\pi)`$ already gives stationary **output**.
* **Explicit model.** Enumerate the reachable pairs from the finitely many initial corners, expanding positive transitions until the list stops growing. At most $`q\,2^s`$ edges per pair need be tried and each takes polynomial bit work. Even scanning the entire current list for duplicates is within (1). All probability computations start from the compact label, so exploring cycles never increases precision requirements.
* **Optional stationary hidden start.** Find a closed communicating class in the enumerated model and solve for its normalized invariant row by rational linear algebra. This is polynomial bit cost in the explicit size by clearing denominators and using fraction-free elimination with minor bounds. To check it gives the right words, consider its distribution at the empty-prefix phase conditional on that phase. The phase advances cyclically, hence is uniform, and that conditional distribution is invariant under the $g$-step chain of grid points. Its mean $`x_*`$ therefore satisfies $`T^g x_*=x_*`$ by (7) and $`\ell x_*=1`$. By the gap this gives $`x_*=\pi`$. The preceding induction gives the desired law from that phase. The other phases are its shifts, which give the same law by stationarity. The optional computation remains within the explicit bound, with no claim of polynomial cost in $B$ for this different hidden initialization.

The contraction of centered future functions, the channel margin and interpolation all concern a single data source. The implicit rule is a succinct representation of its explicit HMM. The exponential state lower bound does not turn into an exponential sampling-time lower bound.

## Comparison and limits

* [Monràs and Winter, v1, Theorem 6, p. 5](https://arxiv.org/pdf/1412.3634v1#page=5) give the invariant polyhedral cone characterization of positive realization. The reachable grid supplies the finite positive rule constructively after blocking. Its size is controlled by (2)–(6).
* [Vidyasagar, 2005, Theorems 2, 3 and 5, PDF pp. 4–5](https://skoge.folk.ntnu.no/prost/proceedings/cdc-ecc05/pdffiles/papers/0862.pdf#page=4) discusses minimal linear representations and gives a sufficient irreducible HMM existence condition involving mixing and finitely many interior cluster points. Here the hypothesis is on the minimal sum before a positive observation channel, with no cluster set test. We seek exact synthesis and pay for all states, without requiring irreducibility.
* [Benvenuti and Farina, Theorem 15, PDF p. 10](https://sites.math.rutgers.edu/~sussmann/papers/res-farina-tutorial-positive-realization.pdf#page=10) lower bound positive realization order using the poles of a scalar nonnegative impulse response. Here the matching lower example uses several endpoint tests sharing a letter matrix. The upper bound constructs all letter kernels together.
* [The earlier observation result](j20-rank-stationary-noise.md) `33356a11e`, [checked at](j20-check-stationary-noise.md) `493850120`, gives existence without the present gap assumption. Its (3)–(5) use a source-dependent entrance time. The new inputs are a conditioning estimate from a short unnormalized minor, a uniform recurrence estimate on minimal coordinates and an exact rational grid algorithm, avoiding selection from an unknown convex body. Only the promised fixed-dimensional rational input regime gives the bit bound (1). If the gap is removed, (4) need not hold. A uniform synthesis bound in that regime would need a different estimate or construction.

**Exposure.** The lower example, earlier cone proof and suggestion to bound entrance by stationary eigenvalues were known before this test. The alternative short-minor bound and implicit grid implementation were recorded during the test. Archive and primary searches under positive realization, HMM realization, pole bounds, invariant cones and observation noise found the comparisons above. No priority claim.

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-description.py`. [Python](j20-rank-description.py) uses rational arithmetic on clean Markov sources with transition rows halfway between the current point mass and the stationary law, followed by one percent uniform replacement.

* On two small controls with directly checked finer information about the reachable hull, enumerate the complete reachable rule with 35 and 196 paid labels, testing all 512 binary and 729 ternary words of three blocks. These controls use smaller grids and block lengths than the general bound. The ternary test also verifies that an overly coarse grid leaves the clean predictive simplex. This failure is of the containment argument only.
* At the actual conservative block and grid sizes, test 36 selected binary paths through rare stationary masses $`2^{-256}`$. Unreduced matrix products reach 173708 denominator bits at block length 637. These tests do not enumerate the resulting HMM. Check also 401 scalar terms of a repeated-root control for (4).

[Lean](j20-rank-description.lean) checks absorption of a signed short-row coefficient given the determinant estimate, the observed margin against a nonnegative functional, exact coordinate interpolation and propagation over one block of a finite mixture. Run with Lean 4.19.0, the repository Mathlib path and `--trust=0 -DwarningAsError=true`. The four declarations print standard axioms. Basis selection, recurrence bounds, hull geometry, the invariant and the resource argument remain hand proofs.
