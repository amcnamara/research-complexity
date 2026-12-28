# Which dispersion arguments fail?

SYNTH · [Common estimator](rows.md) · [Concentration test](powers.md) · [Numerical checks](edits.py) · [Accounting in Lean](Edits.lean)

**Two controls.** The first gives fixed tables defeating a direct repetition rule. The second forces **every exact minimizer** of a specified implementation of the joint estimation rule to make infinitely many promised errors. Both are conditional transformations of any procedure satisfying the [density hypothesis](rows.md#quantifiers). They leave unrestricted decision open. A deterministic procedure can decide the particular easy examples by inspecting their descriptions.

## Direct copies and bursts

Take one table with no successes and a second accepting all words precisely at positive power-of-two lengths. The second can count length by halving unary tallies and checking the binary digits, at linear cost. Use [grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) to fit the actual deadline. Compare two layouts for each source.

* The identity layout tests the length itself.
* At length $m$ with $`N\le m\lt2N`$ for dyadic $N$, the other layout copies length $N$ for $`N\le m\lt N+\lfloor\sqrt N\rfloor`$ and length $m$ elsewhere. This is another fixed table. From the length one computes the offset and checks the bound in binary using polynomial work in $`\log(2N)`$ after linear conversion. Use the indicated prefix with an explicit clock, including time zero and the final transition. The complete routine has a linear bound and can be grouped. Treat empty input as a rejection.

On the second source all the ones lie in the indicated bursts, including all the identity ones. The total number of burst positions through block $N$ is $`O(\sqrt N)`$ by the geometric sum. Burst lengths themselves grow without bound. A single uniform procedure may replace its answers by zero on **all** lengths for these finitely many fixed descriptions, leaving every other call unchanged. This preserves the density hypothesis even though the two sources then have identical replies everywhere. Exact comparison with finitely many constant descriptions takes bounded extra access. No rule seeing just these replies and the length can eventually recover both bit sequences. In particular an all-copies majority fails. A map that repeats the power of two throughout its entire block would protect that one length. It would have to obtain the other lengths elsewhere.

More generally $J$ direct descriptions at lengths at most $CN$ give at most $`J(\lfloor CN\rfloor+1)`$ distinct slots, even if the deterministic procedure reads them repeatedly. Only constantly many of the $N$ target lengths can have a fixed positive fraction of $N$ direct copies. A related finite test works for joint monotone encodings of arbitrary bit vectors. Walk up the chain from all zero to all one, switching one of the $N$ coordinates per step. Each monotone or antitone scalar fraction can force opposite promised replies across at most one step. Thus with $`O(N)`$ such rows some adjacent vectors have only $`O(1)`$ rows forcing different replies. All other rows permit common replies. This last observation concerns arbitrary vectors and monotone observations. It does not put the worst adjacent vectors into fixed tables.

## An exact optimizer can still miss one length per block

Fix a concrete implementation of the rule in [rows.md](rows.md#recovering-all-coordinates-and-sharing-one-estimator) with all the additional power losses in [powers.md](powers.md#turning-bounded-mass-into-pointwise-accuracy). Use exactly those three types of tests, namely deterministic maps, single ranks and truncated powers. Choose an enumeration with positive weights $`2^{-s}`$ and an identity map. Use the following implementation details.

1. Precompute the lists of all grids and calls before using any replies. Stop each grid list at the first compilation failure or the prescribed length bound. Omit a whole test if any fraction it needs at any row lacks grids through four. Include each map only if its deterministic values were produced in range with the stated fallback and limits. Use the left endpoint of the interval rule for each fraction. The same limits still eventually admit each fixed test.
2. Within the run at one source, give separate **fixed syntactic descriptions** to different uses of a fraction. Tag by the test index, the particular subtest within it (including each rank of a truncated power), sign, qualification, overflow mode and grid parameters $`q,i`$ as applicable. Include a distinct type code for maps. No tag depends on $N$ or the row $t$. Charge this final coding to the compilation cap.
3. For specificity, take a binary prefix code for the above tuple. After compiling the grid table, increase its alphabet size by one. Append rows at the nonhalting initial state that require this new symbol on the first tape and blanks on the others, write blanks and return to that state. A stay or right move on the first tape records each code bit. The symbol is absent initially and no row writes it. All rows requiring it form the recoverable suffix. Use grid tables beginning with an actual preparation step, so the initial state is nonhalting. This is legal in the [explicit row grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). The extra rows never run.

These choices are immaterial to the positive estimates. They matter for this negative control. No merging of equivalent descriptions is assumed.

**Claim.** Given any uniform procedure $U$ as hypothesized, there is a uniform procedure $`U'`$ satisfying exactly the same density requirement such that this implementation fed by $`U'`$ gives value zero at some length in every sufficiently large dyadic block for the fixed table $`e_*`$ accepting immediately on every word. Every such answer violates the high promise.

### Choosing a length

Compute the full block of reports for $`e_*`$ using $U$. Each signed inverse before clipping, for a vector of signed row reports $D$, has the form

```math
z_i=\frac1N\sum_{t=0}^{N-1} h_{ti}D_t,\qquad -2\le D_t\le2 .
```

For $`r=N+i`$ define a nonnegative score $`g_s(r)`$ for each included test.

* For a map take the fraction of its $N$ rows addressing $r$.
* For a rank take $`\max(0,z_i)`$ for the inverse estimating $`w_r p_r`$.
* For a power test take the maximum of zero and all the unweighted inverses at $i$ entering $`\widehat q_r`$. This is a fixed finite list for each fixed power test.

Set omitted scores to zero. For each fixed $s$ the average of $`g_s`$ over the block tends to zero. The map average is $`1/N`$. Each inverse approximates a nonnegative vector of total mass at most one to uniform $`o(1)`$ error **before clipping**, by the row bound. Sum the finitely many positive parts to bound a maximum. Also $`0\le g_s\le2`$ even for growing indices.

Pick the least minimizer $`r_*=N+i_*`$ of $`\sum_{s\le N}2^{-s}g_s(r)`$. Its score is bounded by the average score, which tends to zero by first taking a finite prefix and then bounding the remaining geometric tail. Consequently $`g_s(r_*)=o(1)`$ for every fixed $s$. No true weights or true outcomes of the selection tests are used.

### Editing reports

Use the following edits only on the block of raw gap calls for $`e_*`$.

* In every included map set all grid answers in the rows addressing $`r_*`$ to zero. The fraction estimate there becomes exactly zero. For each fixed map this edits $`o(N)`$ rows.
* In each inverse used in scoring, set $`v_t=h_{ti_*}D_t`$. If the sum is positive, choose a row with largest positive contribution, using the least index to resolve ties. Replace its signed contribution by at most $`-1`$. Repeat until the sum is nonpositive. The resulting inverse at the chosen coordinate clips to zero.
* Do this separately on every indicated inverse, including those at growing indices. Leave all other calls unchanged.

To realize a replacement, $`v_t`$ is a signed sum of four fraction reports with two positive and two negative coefficients. Force all grid bits for the two positive terms to zero and those for the negative terms to one. In the former case the left endpoint is zero. In the latter the grid through four gives a left endpoint at least $`1/2`$ and every later all-one interval contains one. This forces the claimed bound. Tags keep the edits for different reports disjoint.

Each replacement decreases the sum by more than one. If it is needed, a positive unedited term must remain. Thus at most $`\lceil N\max(0,z_{i_*})\rceil`$ rows change for this inverse. That is $`o(N)`$ for each fixed test. No bound stronger than $N$ is needed for a test with growing index.

### One admissible deterministic procedure

Define $`U'`$ directly on each query of unary length $L$ and description. Each compiled call of interest has

```math
m=8N+t,\qquad L=2m+2q^2-1,\qquad
2q^2\le m+1,\qquad 16N\le L\lt27N.
```

These ranges for dyadic $N$ are disjoint. The largest power of two at most $L$ is $16N$ for such queries. If applicable, recompute the block just described for the fixed source $`e_*`$ using **only the original $U$**. If the query matches an edited pair of length and full table, return the prescribed bit. Otherwise return $U$'s answer. The compilation cap bounds the lengths of the sought descriptions, so a longer input can be ruled out by a bounded scan before falling back. No recursion through $`U'`$ occurs. The per-block computation takes $`2^{O(N)}`$ time and polynomially many additional arithmetic operations on polynomial-bit quantities. Hence the query costs $`2^{O(L+1)}`$ with one common exponent.

For a fixed table, parsing its tag if present fixes the test and grid parameters. At fixed $`N,q`$, the map from $t$ to $L$ is injective. Thus the modified raw lengths for that table number $`o(N)`$ per block. Sum over dyadic blocks up to any cutoff, including the entire last block. This gives upper natural density zero. Union with the original promised errors preserves the hypothesis for each fixed table. The number of descriptions over all blocks may grow. A simultaneous density bound over varying descriptions was never assumed.

### Exact minimization

After the edits the local rank loss at $`r_*`$ is zero for grid value zero because its weighted estimate is zero. Every power interval has left endpoint zero there and nonnegative right endpoint. All map occurrences addressing $`r_*`$ report zero. If any candidate vector gives a positive value to this coordinate, changing only it to zero cannot increase the maximum local sum or any map loss. It strictly decreases the positively weighted identity loss once the identity is included. Hence **every** exact minimizer has the wrong value there. This proves the claim.

The negative example is compatible with [the concentration theorem](powers.md). The true power sum on the chosen table is $N$ at every fixed positive power. A procedure can bypass the fit on this easy table. The control establishes failure of a specific uniform transfer under the stated per-description quantifiers. It gives no impossibility for the original all-length question.
