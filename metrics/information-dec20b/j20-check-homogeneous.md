# A cylinder test for the homogeneous instrument

CHECK · `j20-check-homogeneous` · 20 December 2026 · start `ec4c5e07c`. I confirm [RANK (1)–(8)](j20-rank-homogeneous.md) `98fac7567` assuming the [ordered rotation block](j20-check-fixed-puri.md) `49fb89823`. A single stationary, one-dependent process on eleven symbols uses real dimension 216. Whole-word TV tends to one against any chronological normalized complex scalar Born train of width at most $`2^{a(\log_2 N)^{1/7}}`$ for some absolute $`a\gt0`$, over all sufficiently large horizons $N$. The approximating cores may vary with time and horizon. No free label chooses a different proposal.

Before reading I knew the ordered and [permutation](j20-check-free-order.md) proofs and the assignment's rare-event statement. After reading I recorded the direct trace calculation, square-root residual test and finite examples before trying them. The general loader and the grouped block premise are separate issues.

## The instrument at a fixed scale

Let $`h=D(1+f)`$. Before scaling, the squared Frobenius norm sum of the reset, finish, read and half symbols is $`h+1+fD+D+fD/4`$. The two cyclic permutations contribute $`2h`$, the two signed additions $`2h+1/2`$, and two separately visible idle symbols $`2h`$. Total

```math
 S=8h+fD/4+3/2 .
```

At $`D=72,f=2`$ take $`\gamma=2^{-10}`$, since $`2hS=762696\lt 1024^2`$. The sum of the scaled vectorized Kraus outer products is positive with operator norm at most its trace $`\gamma^2 S`$. Subtract it from $`I_{h^2}/h`$ and factor the positive real remainder into at most $`h^2`$ outer products. Reshaping factors gives the eleventh symbol. The combined map sends each matrix unit $`e_i e_j^\top`$ to $`1_{i=j} I_h/h`$. Thus it is trace preserving and resets the normalized state when its symbol is ignored. Starting at $`I_h/h`$ gives stationarity. The cylinder probabilities factor across any one omitted observation, regardless of the word leading up to it.

The same outer products multiplied by $h$ form a real measurement on two edge legs in input-output order. For a length $N$ interval of independent normalized maximally entangled edge pairs, the $`N-1`$ interior pairs give $`h^{1-N}`$ in squared scale, the outer mixed legs $`h^{-2}`$, and the measurements $`h^N`$. The resulting $`1/h`$ multiplies the squared Frobenius norm of each matrix product, summed over discarded indices. This agrees with the instrument. No index other than the $h$-dimensional register crosses an observation gap in the sequential implementation.

## Direct cylinder probability

Start from a real locally purified word law $B$ with $s$ sites, at most $q$ letters per site, at most $f$ local flags and bond at most $D$. For the normalized joint amplitude, fixing a joint letter maps the suffix span into the next suffix span. In orthonormal bases the collection of these restrictions stacked over joint letters is isometric because their squared norms add to the input squared norm. Pad unused dimensions by zeros. At the ends choose the unit amplitude and the scalar one as the respective bases. This deals with deficient intermediate spans without an inverse of a nearly singular matrix.

At each site, round toward zero with $b$ digits and saturate at magnitude $`1-2^{-b}`$. The rounded map differs in operator norm by at most $`D\sqrt{qf}\,2^{-b}`$ by counting all entries. With the parent's least positive $b$ in (4) this is at most $`\eta/(8s)`$. The rounded joint amplitude $`\beta`$ differs from the original in Euclidean norm by at most $`(1+\eta/(8s))^s-1\le\eta/4`$ by telescoping. Its norm is at least one half. Normalizing costs at most another $`\eta/4`$, and the squared laws differ in TV by at most the normalized Euclidean error by Cauchy on the sum and difference. Discarding flags contracts TV.

For a letter, collect its $f$ rounded output matrices into one $`fD\times D`$ stack. Ignore $`\gamma`$ for the moment. One digit first halves the buffer, then adds signed input entries divided by two. Each row uses $D$ additions or idles interleaved with $D$ shifts restoring the input coordinates. One buffer shift per row restores the buffer orientation after all $`fD`$ rows. After $b$ digits, starting at zero, the buffer contains

```math
 \sum_{j=0}^{b-1}2^{j-b}M_j x
```

for signed digit matrices $`M_j`$ fed least significant first. Read branches into the $f$ alternatives and clears the buffer. Its Kraus index is summed **after** squaring. Each site uses a fixed-length tag of $`\lceil\log_2 q\rceil`$ idle symbols to distinguish letters even when matrices coincide. A one-letter site needs no tag if $`q=1`$. Use the same upper alphabet bound across sites. Including reset and finish the cylinder length is

```math
 \ell=2+s\left(\lceil\log_2 q\rceil+b(1+fD(2D+1))+1\right)=O_{D,f}(s\log(2sq/\eta)).
```

For any normalized incoming state $`\rho`$, a visible word $w$ of the block, a flag word $j$ and reset index $i$, the complete raw product is the rank-one matrix $`\beta(w,j)u e_i^\top`$ where $u$ is the first register vector. The finish selects that coordinate. The actual product has the common multiplier $`\gamma^\ell`$. Hence for the unique code cylinder of $w$ the probability is exactly

```math
 \gamma^{2\ell}\sum_{i,j}\rho_{ii}\,\beta(w,j)^2=\gamma^{2\ell}\sum_j\beta(w,j)^2.
```

The cylinders are disjoint, and their union has mass $`\gamma^{2\ell}\|\beta\|^2\ge\gamma^{2\ell}/4`$. No code dictionary or instruction position is stored in the source. The union of visible cylinders is chosen for a probability comparison. It need not be recognized online.

## A terminal Gram and an event cost with free rescaling

Fix any common positive past in the proposed train. Contract its matrices to an incoming vector. Let $F$ be the map that sends the outgoing bond of the window to amplitudes indexed by all remaining suffix words. The probability weight of an outgoing vector $v$ is $`\|Fv\|^2`$. Project its image to coordinates in an orthonormal basis of $`\mathrm{im}(F)`$. This replaces $F$ by at most $d$ rows at width $d$ with precisely the same Gram matrix, including singular cases. Within the event there is one codeword per allowed letter, so the intervening matrices multiply into a single transfer per letter. The positions are fixed independently of the earlier letters. If the event mass is positive, normalize once to obtain a terminal-vector competitor for $B$. This reduction would fail for a code that summed several different proposal words for each individual letter.

Take $`\eta=\xi/2`$ when $B$ is at least $`\xi`$ from all such competitors. Write $`x,y`$ for the unit probability-root vectors of the conditional laws on the event. With $`a_0=\langle x,y\rangle`$, triangle inequality for TV gives $`a_0^2\le1-\xi^2/4`$. Let $`r,t`$ be the respective square roots of event mass. Whatever event mass the competitor chooses,

```math
 \|rx-ty\|^2=(t-r a_0)^2+r^2(1-a_0^2)\ge r^2\xi^2/4.
```

For missing proposal mass the left side is just $`r^2`$. Add the nonnegative squared error off the event. Twice one minus the window affinity equals the full squared error of the roots. Thus each window affinity is at most $`1-\gamma^{2\ell}\xi^2/32`$. Summing root weights backwards uses this uniform bound for every common positive history, with zero contribution from null pasts and final incomplete-window affinity at most one. Since TV dominates one minus affinity, this gives

```math
 \mathrm{TV}(P_{1:N},Q)\ge1-\exp\left(-\lfloor N/\ell\rfloor\gamma^{2\ell}\xi^2/32\right).
```

The argument charges the rare event under the unrestricted experiment and makes no independence assumption on successive windows.

## From rotation letters to every large length

The segment hypothesis is consequential. Grouping a whole rotation into one letter allows arbitrary transfer matrices there, potentially without any cheap bitwise factorization. In [the ordered proof from (6)](j20-rank-fixed-puri.md#simultaneous-interpolation-on-good-inputs), interpolating the function of all other bin inputs and terminal coordinates only requires the span on each segment $`g_j,\ldots,g_0`$ to have dimension at most $`d^2`$. Its two endpoints supply those indices in the grouped train, counting the terminal index on the right when needed. The restriction maps between nested segments fix a complete rotation. The input measure and vector-norm error in (6) are unchanged, so the ordered argument applies. Conversely each source rotation carries at most one binary discarded flag and the old bond 72. This checks both directions of the change of alphabet.

Specifically use the parent (8) with $`s=(T+2)k`$, fixed $`T=100000`$, $`b_0=10^7 k^5((T+1)k+2)`$, $`q=2^{36 b_0}`$, $`\xi=2^{-b_0}`$ and $`d=2^{k-2}`$. The tag costs $`36 b_0`$ symbols and the digit depth is at most $`19b_0+O(\log k)`$. Thus $`\ell\le A k^7`$ and $`\gamma^{2\ell}\xi^2/32=2^{-20\ell-2b_0-5}\ge2^{-B' k^7}`$ for fixed constants. At each large $N$ choose $`k=\lfloor(\log_2 N/(2B'))^{1/7}\rfloor`$. The TV exponent is at least $`\sqrt N/(2A k^7)`$, while $`k-2\ge a(\log_2 N)^{1/7}`$ for some absolute positive $a$. Only the event used in the test changes with $N$.

## Scope and evidence

[Adhikary et al., AISTATS 2021, Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) exhibit failure of exact equivalence between finite hidden Markov and norm-observable models, with a nonterminating uniform Born comparison. [Corollary 5.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=8) separates norm-observable and hidden quantum models. Here one stationary instrument with local discards defeats even length-dependent nonuniform scalar proposals at fixed TV in chronological order. This is a restriction of the approximation comparison in [Glasser et al., Section 4](https://arxiv.org/pdf/1907.03741v2#page=8). It makes no hidden Markov source, order freedom, binary output, polynomial width, noise robustness or priority claim.

[Python](j20-check-homogeneous.py) evaluates all 30 letter triples with alphabets of sizes 3, 5 and 2 using exact signed dyadic programs and three initial states. Duplicate transfers require distinct tags. The cylinder length is 140 and its mass $`2^{-1400}`$. Coherently summing read alternatives changes 26 of 30 cells. A complex integer test uses a singular suffix map on 625 inputs, including 25 nulls. Run `python3.13 -B metrics/information-dec20b/j20-check-homogeneous.py`. [Lean](j20-check-homogeneous.lean) checks the event residual, one backward step and the numerical trace budget at trust zero with Lean 4.19.0 and repository Mathlib. Only `propext`, `Classical.choice` and `Quot.sound` appear. Parent Python and Lean replayed. The construction, block input and rate remain hand arguments.
