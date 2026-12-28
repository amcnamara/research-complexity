# How little the marginal axioms alone say about precision

PRIOR · realization · adverse test of a proposed transfer from general finite systems

Consider all sets of at most $k$ names, with normalized nonnegative tables, exact deletion of each specified name, and forbidden local assignments imposed by support. A score can have a strictly positive minimum with **exponentially many bits in $k$** even when it reads just one exposed bit. This remains possible with $`O(k)`$ active positions of constant alphabet, a compact rule for the supports, an honest full assignment of score one, and nonnegative conditional deficits. The demonstration below concerns the hypotheses of a general precision theorem. The tests have growing arity and are **different** from the square compiler's ball and order predicates.

## A pair system with explicit coefficient cost

Fix a positive integer $L$. The left symbols are $`X_0,\ldots,X_L`$ and $`Y_0,\ldots,Y_{L-1}`$. The right symbols are $`C_i,D_i`$ for $`0\le i\lt L`$. Symbols are bits except that $`D_i`$ can be 0, 1 or 2. Each also has a bypass value $`\bot`$. Use singleton laws and pair laws across the two sides, with the same singleton marginals everywhere.

On each indicated pair require that the endpoints bypass together. On the ordinary values impose one test per pair as follows.

```math
 \begin{aligned}
 C_i&=X_i,\qquad C_i=Y_i,\\[0pt]
 X_i&={\bf1}_{D_i=1},\qquad Y_i={\bf1}_{D_i=2},\qquad
 X_{i+1}={\bf1}_{D_i\ne0}.
 \end{aligned}
```

Forbid $`X_L=0`$. Take a separate bit $F$ with a pair test requiring $`F={\bf1}_{X_0\in\{1,\bot\}}`$. All ordinary symbols here are values of variables, so for example the last test includes the case $`X_0=\bot`$.

Connectivity makes the bypass probability $b$ common. Set $`p_i=\Pr[X_i=1]`$ and $`f=\Pr[F=1]`$. Reading the two disjoint values of $`D_i`$ gives

```math
 p_{i+1}=2p_i,\qquad p_L=1-b,\qquad
 f=b+p_0=b+(1-b)2^{-L}.
```

The minimum $`2^{-L}`$ is attained. Take $b=0$, use $`\Pr[D_i=1]=\Pr[D_i=2]=2^{i-L}`$, put the remaining mass at zero and couple each tested bit by its specified function. Couple $`C_i`$ by equality and use independent laws for untested pairs. The separate flag agrees with $`X_0`$. No simultaneous ordinary assignment exists since $`X_i=Y_i`$ and the two corresponding indicators cannot both be one. Every full solution therefore bypasses and has $F=1$.

The distinction between coefficient magnitude and binary length can be read off here. A valid inequality $`1\le W f`$ requires $`W\ge 2^L`$. The same bound suffices by summing the doubling equations with weights $`2^{L-1-i}`$ and using $`b\ge0`$. This argument charges only the coefficient against the score, allowing other equality multipliers to be arbitrary.

## Compress the positions while preserving the marginals

Let $`r=\lfloor k/2\rfloor\ge8`$, $`m=\lfloor r/2\rfloor`$ and $`L=2^{m-2}`$. We implement the previous test in tables on **all** subsets through $k$, with at most $`2^{16}k+1`$ physical positions. The exposed $F$ remains a single position. Use two disjoint pools of positions. A left symbol is the sum modulo four on its own set of $r$ positions in the first pool. A right symbol uses $k-r$ in the second pool. Encode $`\bot`$ by the neutral element and ordinary values by distinct nonzero elements. Enforce valid symbol ranges and the terminal test on their defining sets, the cross-pair tests on the unions of the two sets and the flag test on its union with the set for $`X_0`$. Every such scope fits. The all-zero shares with flag one realize a bypass assignment. Every level-$k$ law projects to the pair system, so $`f\ge2^{-L}`$.

Here are suitable sets with little overlap. Each pool has one block of $`2^{16}`$ positions per summand. Index the symbols on that side by distinct binary words of length $m$, possible since $`2L+1\le 2^m`$. In each block use a binary linear map from $m$ bits to 16 bits to choose one position. For independent uniform matrices across blocks a given nonzero difference maps to zero in any one block with probability $`2^{-16}`$. The chance some difference vanishes in more than $`r/8`$ blocks is at most

```math
 2^m\,2^{r+1}\,2^{-16r/8}\lt1 .
```

Choose a successful list separately for each side. It costs $`O(k^2)`$ bits to specify the matrices. This is an existence argument. Given the matrices, the membership tests for a queried set need no exponential list. For a full block selection, solve the binary linear equalities for the index and check its range. It is unique by low overlap. A cross-pair scope is exactly one such selection in each pool. The rule for which pair is tested is the index arithmetic above. As usual impose a forbidden assignment on its own scope and use exact restrictions for supersets.

For a queried set $U$ mark every symbol whose defining set misses at most $`r/8`$ positions in $U$. At most two are marked. Indeed three would occupy at least $`3(r-r/8)-3r/8=9r/4`$ positions, greater than $k$ for $`r\ge8`$. A pair of defining sets has at most $`r/8`$ common positions. For the small ordinary solution above use the following sampling prescription on this one queried set.

1. Use the given pair law if the marked symbols lie on opposite sides and the flag is absent. In every other case sample the marked symbols independently with their singleton laws. If the flag is present, identify it with $`X_0`$ when marked and otherwise sample it independently with its prescribed marginal.
2. On the union of $U$ and the marked sets, excluding the flag, choose uniform shares subject to those marked sums. Restrict to $U$. The number of completions of the sums is independent of their values since each has a position outside the other set. All untested positions are uniform.

This gives the prescribed cross-pair marginals because a full cross pair uses exactly $k$ positions and leaves no room for the flag. It also gives the flag test when visible. To check restriction from $U$ to $`V\subseteq U`$, the marked indices can only decrease. Each dropped sum has a missing position outside $V$ and outside the other defining set, because more than $`r/8`$ positions are missing. Summing over a private missing share removes that constraint completely, leaving uniform shares subject to the surviving sums with their original joint law. This holds for two drops too, with distinct private shares. The only other possible discrepancy is removing the flag with two opposite-side sums still marked. They are disjoint and $`|V|\le k-1`$, so at least one has a private missing share. Its sum is invisible after projection. Thus replacing the independent coupling by the specified pair law makes no difference on $V$. This proves every restriction, including for partially exposed sums on overlapping sets.

Consequently the minimum of the one-bit score is exactly $`2^{-L}`$. With one additional level the minimum is one. Otherwise conditioning on $F=0$ and restricting leaves all the cross-pair scopes available, contradicting the same lower bound. This is an explicit cost of retaining one name. It does not use semidefinite positivity.

## Original size, symmetry and integer controls

Use any sufficiently large even $n$ that accommodates these positions, with $k$ proportional to $j+1$ and $`n=2c(2j+4+(j+2)^d)^2`$ for fixed $`c,d`$ as in the sprint. Add dummy positions. Fix $`n/2-1`$ votes to one including the designated isolate role, let the flag position vote $1-F$, and set all others to zero. Then $`B=n/2-F`$ and, writing $`L_{\rm loc}`$ for termwise expectation,

```math
 g=n-2L_{\rm loc}[B]=2f,\qquad
 Q=L_{\rm loc}[(n-2B)^2]=4f,\qquad
 P=L_{\rm loc}[(n-2B)(n+1-2B)]=6f .
```

These identities persist after each conditioning with room for the terms. Thus the sign and polynomial comparisons in the [mean claim](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md) can all hold while $`-\log_2\min Q=L-2`$ exceeds every polynomial in $n$. This uses the growth of $k$ with $n$. For example the same numerical sizes can be taken along the easy [odd-side waiting subsequence](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md#a-coarse-answer-on-the-same-fixed-sentence). At those sizes the **actual** waiting machine has balanced graphs and minimum zero. Changing the support rules is crucial.


A permutation-invariant variant is possible if we enlarge the answer alphabet. In every nonempty observation display an injection of **all** active roles into the ordinary names, and the set of $`n/2-1`$ fixed winning names containing name one and disjoint from that injection. Use the remaining names for padding. Restrictions to nonempty sets preserve this metadata exactly. The queried active roles may carry their joint deterministic order by role. Average uniformly over placements for the forward direction. Conversely the distribution of the metadata is identical across all nonempty tables by pair restrictions. Condition on any positive placement in each such table and use unit mass at the empty set. This preserves the full level without retaining an additional queried name. The previous lower bound holds for each placement, hence also in the invariant family. Requiring role labels to be pairwise distinct on the queried set alone would not justify this conditioning.

The metadata costs $`O(n+k\log n)`$ bits per observation before renaming. After simultaneous permutation, an observation is determined by the queried active subset and its shares, isolate membership, and the two counts of queried padding votes. This still uses at most $`2^{O(k)}\mathrm{poly}(n)`$ orbits. This variant tests symmetry separately from bounded answer size. The original fixed-position control uses a constant alphabet and has no placement metadata. Neither variant supplies a graph or the compiler's bounded-radius predicates.

## Precedents and verification

The operation of replacing many variables by sums on partially shared sets has precedent in Razborov's [boundary expansion and Theorem 3.2](https://people.cs.uchicago.edu/~razborov/files/ultimate.pdf#page=9) for tree-like resolution and Berkholz and Nordström's [Lemma 3.3](https://jakobnordstrom.se/docs/publications/QuantifierDepthWeisfeilerLeman_ECCC.pdf#page=9) for pebble games on parity formulas. Benabbas, Georgiou, Magen and Tulsiani [Lemma 3.2](https://theoryofcomputing.org/articles/v008a012/v008a012.pdf#page=11) prove marginal compatibility for their product construction under boundary expansion and a bound on the number of dominated constraints. They use a balanced pairwise independent predicate distribution. Here the prescribed correlations between sums are biased. The two-pool construction, missing-share check with an exposed flag and exact score calculation are the transfer test. No priority claim is made.

[Gap.lean](Gap.lean) checks the doubling recurrence, the precision inequality including bypass mass and the necessary coefficient against the score. Its mixed-sum lemma treats the separate conditional comparison. The proof of compatibility and role averaging is by hand. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and dependencies on `LEAN_PATH`, `lean --trust=0 -DwarningAsError=true -j1 Gap.lean`, reported only `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B precision.py` here. [The exact fixtures](precision.py) check singleton agreement, the doubling arithmetic, 196 and 1,936 one-name deletions at levels two and four respectively in small disjoint layouts, and all sixteen fixed sum pairs for two four-share sets overlapping in one position. The last test eliminates a private share and checks the resulting uniform law. The fixtures use ordinary symbols only, represented by their own residues since the bypass is unused. The binary maps for four sample lengths use a fixed seed. These tests verify local calculations. The asymptotic statement uses the counting argument above.
