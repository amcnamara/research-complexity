# Choosing one procedure for density-zero error

PRIOR · [Decision](../../../../../../OBLIGATIONS.md) · Conditional transfer · [Arithmetic tests](blocks.py) · [Lean](Trust.lean)

**Finding.** For the [one-deadline test](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#statements), the uniform procedure in the [SYNTH density premise](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#quantifiers) can be replaced by **separate procedures with arbitrarily small upper error densities**. Even at one fixed table the infimum need not be assumed attained. There must be one exponential time constant across tables and accuracies. This application of Miller's theorem uses the fixed threshold tables of the deadline report. It does not require a computable choice of the separate procedures, a supplied onset or a uniform convergence rate.

## Statements

Use a valid fixed CLOCK table $e$. At length $r$ let $`p_e(r)`$ be the fraction of the $`2^r`$ binary words with some accepting path from the initial state through tick $`16\cdot 2^{\lceil\log_2(r+1)\rceil}`$ inclusive. Count a word once. A promised error is a one on a fraction at most $`1/3`$ or a zero on a fraction at least $`2/3`$. The open middle imposes no constraint. For a set of lengths $W$ write

```math
 \overline\rho(W)=\limsup_{x\to\infty}\frac{|W\cap[0,x)|}{x}.
```

Input is unary length, with the table after a separator in the uniform versions. The estimating and bit procedures are deterministic and total. Charge training, inputs, calls and output. The source table can be nondeterministic. Take the [fixed-grid construction](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit) as a premise. The following existence statements are equivalent.

1. For some positive integer $C$, for every fixed valid $e$ and every rational $`\eta\gt0`$, there are a unary bit procedure and finite $`b=b(e,\eta)`$ with time at most $`b2^{C(r+1)}`$ and upper density of promised errors less than $`\eta`$.
2. One bit procedure in time $`2^{O(r+1)}`$ has promised errors of upper density zero separately for every fixed valid $e$.
3. One procedure with this time bound returns dyadic fractions $`v_e(r)\in[0,1]`$ satisfying, for each fixed valid $e$,

```math
 d_N(v_e,p_e)=\frac1N\sum_{r=N}^{2N-1}|v_e(r)-p_e(r)|\longrightarrow 0,
 \qquad N=2^k,\quad k\longrightarrow\infty .
```

Thresholding at half proves 3 implies 2. Each promised error costs at least $`1/6`$ on that block. Summing $`o(N)`$ over the dyadic blocks up to and including the last block meeting a prefix gives $`o(x)`$ errors in $`[0,x)`$. Conversely upper density zero gives $`o(N)`$ errors in each such block by the prefix at $2N$. The single length zero is immaterial. Fixing $e$ in the code proves 2 implies 1. The main step is 1 implies 3.

## A fixed precision on the full population

Put $`q=q_j=2^{j+1}`$ for $`j\ge0`$. For now fix $e,j$. For $`1\le i\lt q`$, the report supplies a fixed table on length $`L=2r+2q^2-1`$. Its promised answer is zero if $`q p_e(r)\le i-1`$ and one if $`q p_e(r)\ge i+1`$. The underlying experiment uses $`2q^2`$ pairwise independent samples from the uniform word population, checking distinct indices with existential paths. Only these two implications and the length formula are needed.

Take one separate procedure for each of these tables with $`\eta=1/(8q)`$. Let $`a_i(r)`$ be its bit at $L$, and $`u(r)=q^{-1}\sum_i a_i(r)`$. Write $`w(r)`$ for the number of errors against the two forced implications. Each such error is a promised error of the corresponding table. The elementary inequality is

```math
 |u(r)-p_e(r)|\le (2+w(r))/q .
```

Indeed put $`t=q p_e(r)`$. At least $`t-2`$ indices must give one before errors, since all positive indices at most $`t-1`$ qualify. At most $`t+1`$ indices could give one before errors, since indices at least $`t+1`$ must give zero. These inequalities include $`t=0,q`$. Each violation changes the sum by at most one.

On $`N\le r\lt2N`$ the target lengths are distinct and below $5N$ once $`N\ge 2q^2`$. For each fixed target table the prefix of length $5N$ then has fewer than $`5N/(8q)`$ promised errors for all sufficiently large $N$. This bounds even a concentration of all its errors on the queried progression. Summing the individual bounds gives

```math
 d_N(u,p_e)\le \frac{2+(q-1)5/(8q)}{q}\lt \frac3q .
 \qquad (1)
```

So for each $e,j$ there exists a scalar unary program returning an integer in $`[0,q_j]`$, interpreted with denominator $`q_j`$, satisfying (1) on the entire tail of dyadic blocks. Its time is bounded by $`b'2^{C'(r+1)}`$ for one integer $`C'`$ independent of both parameters. Indeed $`2^{C(L+1)}=2^{2C r}2^{2Cq^2}`$. There are only $`q-1`$ procedures for this fixed program. Writing the unary inputs, simulating the fixed procedures and adding the bits cost at most a polynomial of absolute degree in the time and input sizes, with a finite multiplier depending on the fixed program. Choose $`C'`$ once large enough. This is an existence proof. No program taking $j$ as an input has yet been constructed.

## Learning one accuracy at a time

Follow the [bounded refutations](https://github.com/amcnamara/research-complexity/blob/3e358d952717ae098b485a1b107c1b05189c2f88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-gap/selection.md#the-two-directions) used for individual promised answers. A wrong bit on one promised length would be an unsound refutation of the density premise. Instead, list triples of scalar programs, positive integer time multipliers $b'$ and claimed starting block indices $h$. At accuracy $j$ use the common clock $`b'2^{C'(r+1)}`$, taking zero on timeout, invalid code or invalid output. Enumerate the triples in length order, encoding the multiplier in unary and bounding declared tape counts by code length. Define a good triple by

```math
 \forall k\ge h,\qquad d_{2^k}(u,p_e)\le 3/q_j .
```

A violation has a finite decidable witness. All the true fractions involved are computable rationals by finiteness of the population, path lengths and branching. The unbounded test receives no free run in the charged computation. For fixed $e,j$ a deterministic process lists completed refutations by testing all pairs of triples and eligible block indices in a fair order. At least one good triple exists by (1).

On block $`N=2^k`$, recompute from scratch the first $N$ steps of this process for each $`0\le j\le k`$. Use the least unrefuted index up to $N$, with a zero fallback. Run its scalar program at every $`r\in[N,2N)`$, obtaining the vector $`V_j`$ on this block. This choice is identical at every input in the block. For each fixed $e,j$, the least good triple is never refuted, and every smaller index is eventually refuted by a completed finite test. Eventually $N$ covers that index and all the earlier refutations, and $k$ is past its claimed onset. Thus

```math
 \text{for each fixed }j,\quad
 d_N(V_j,p_e)\le B_j=3/q_j\quad\text{eventually}.
 \qquad (2)
```

This is the elimination argument in [Gold, §7, Theorem 7.1 and proof, pp. 458–459](https://www.cs.famaf.unc.edu.ar/~gabriel/files/gold67limit.pdf#page=12). The theorem there discusses identification without an effectiveness requirement. Here only earlier incorrect descriptions have to disappear. Effectivity follows from finite refutations of block inequalities for clocked programs.

## Choosing precision on the current block

Use **Joe Miller's block comparison** in [Hirschfeldt, Jockusch, McNicholl and Schupp, Theorem 5.9, Lemma 5.10 and Corollary 5.11, pp. 12–13](https://math.uchicago.edu/~drh/Papers/Papers/coarsebound.pdf#page=12). Given uniformly computable binary approximations with upper disagreement densities below specified geometrically decreasing tolerances, the theorem produces a computable approximation with error density zero. [ArXiv v1](https://arxiv.org/pdf/1505.01901v1#page=12) numbers these results 5.8, 5.9 and 5.10. The [later metric formulation, Theorem 8.1](https://arxiv.org/pdf/2106.13118v1#page=58) confirms the 5.9 attribution. The proof uses the triangle inequality on a whole block. We apply that step to mean absolute distances between rational vectors.

Choose the largest $`s\le k`$ satisfying

```math
 d_N(V_i,V_s)\le 2B_i\qquad\text{for every }i\lt s .
```

Zero always qualifies. Return the coordinate of $`V_s`$ at the input length. Fix any $j$. Eventually (2) holds simultaneously through $j$. Then $j$ itself qualifies by the triangle inequality and decreasing bounds. Hence $`s\ge j`$. If $`s\gt j`$, comparison with $`V_j`$ gives $`d_N(V_s,p_e)\le 3B_j=9/q_j`$. This bound also holds if $s=j$. Let $j$ grow only in the proof. The mean tends to zero as required. There is no assumption that the finest attempted grid is reliable.

**Cost.** At $r=0$ return zero. Read the unary argument first. Bound table access and validation by a fixed polynomial in $N$ with fallback zero, for instance reading at most $N$ bits plus a terminator. Every fixed valid table eventually fits. Training through $`k+1`$ accuracies uses polynomial overhead for the bounded runs. The first $`N+1`$ programs have code lengths, tape counts and multipliers bounded by $`O(N+1)`$. For all evaluations in this block the allotted time per program is at most $`O(N+1)2^{2C'N}`$. Universal simulation with a fixed polynomial overhead, including scanning tapes, clocks and normalizing outputs, suffices. There are $`N(k+1)`$ evaluations. All reported denominators divide $`2^{k+1}`$. Distances use one more factor of $N$ and exact polynomial-time integer arithmetic. The truth vector is never needed in these comparisons. The resulting bound is $`2^{O(r+1)}`$ on every input, with one exponent. In particular a large $q$ in a program that has not stabilized cannot impose an unbounded time multiplier. It runs only under the displayed clock.

## Scope of the transfer

The projection to fractions before applying Miller matters. Two perfect separators that disagree on **all** middle lengths can be far apart. For [DECIDE's deterministic dense table](https://github.com/amcnamara/research-complexity/blob/3e358d952717ae098b485a1b107c1b05189c2f88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-gap/tables.md#a-dense-control) one has $`p(2^k+m)=m/2^k`$ for $`0\le m\lt2^k`$. Thresholding at half gives zero promised errors. Choosing zero throughout the middle or one throughout the middle also gives zero such errors, with mutual disagreement approaching one third on each dyadic block. Gold's finite elimination at a fixed density tolerance cannot justify trusting those raw bits on gap lengths. The new targets in (1) have known tolerances on **the entire block**.

Consequently, subject also to [SYNTH's reductions](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/checks.md#exact-change-in-guarantee), statement 1 suffices for their simultaneous selector guarantees and uniform accuracy on blocks with $`\sum_{r=N}^{2N-1}p_e(r)^a\le C_0`$ for some fixed positive integer $a$ and fixed finite $`C_0`$. In particular it suffices for eventual promised correctness on sources with this bound on every late block. The hypothesis in 1 covers all auxiliary tables. Imposing it only on the sources satisfying the power bound would require proving that the auxiliary tables belong to that class too.

The census comparison in the deadline report requires **every sufficiently large promised length** for each fixed source. Mean error alone permits misses in every block. This argument neither supplies statement 1 nor proves that missing implication, a graph decision bound or a verdict on the parent arguments.

## Checks

[Trust.lean](Trust.lean) proves the largest qualifying index estimate and the passage from a separate onset for each precision to the eventual factor-three bound. Multiply all distances and tolerances on a block by a common positive denominator to obtain integers. The two triangle inequalities and decreasing tolerances are hypotheses. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors reports `propext` and `Quot.sound` for `commonOnset`, plus `Classical.choice` for `finite` and `eventual`. The program enumeration, clock analysis and grid transfer are hand arguments.

[blocks.py](blocks.py) checks 4,378 grid cases with arbitrary replies, 40 affine length and error budgets, 438,359 accurate prefixes with unrestricted later reports on two-point blocks and 32,764 lengths of the arithmetic dense control. No accepting paths are sought.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise
python3 -B "$D/blocks.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$D/Trust.lean"
)
```
