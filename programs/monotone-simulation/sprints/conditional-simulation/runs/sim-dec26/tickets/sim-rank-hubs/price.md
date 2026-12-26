# Charging the positive choices

Use exact nonuniform binary AND and OR gates, unary NOT gates including those on inputs, free wires, constants and fan-out. Count each gate once in the shared DAG. Use $`n=\binom v2`$ and $`h=\lceil v/2\rceil`$, with the increasing family zero off triangular lengths. Use one polynomial degree over all sufficiently large native lengths. A sole HC answer is required. A directional name need never be output.

## Comparisons, certificates and rank thresholds

Consider [the unrestricted occurrence model](chains.md) of fixed feature arity $r$. Let $M$ count the distinct local Boolean functions with their raw supports across the pool, after deduplication. Then $`M\le\sum_{a=1}^r\binom na 2^{2^a}`$, ignoring constants. A positive DNF for one function costs at most $`(r+1)2^r`$ binary gates, by using its minimal true words. Share these feature bits once.

Let $N$ count comparisons. A nonnegative real weighted threshold on at most $M$ bits can use positive integer coefficients after dropping irrelevant bits and treating constants separately. Indeed a nonconstant finite threshold separates the largest rejected value strictly from the smallest accepted value. Choose an interior cutoff, approximate by positive rationals within the gap and clear denominators. Use [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) for polynomial positive size. If $`P(M)`$ bounds the number of unbounded fan-in gates, splitting their lists of distinct predecessors into binary trees costs at most $`P(M)(M+P(M)+2)`$ binary gates per comparison. Thus an upper price for the comparison pool is

```math
C=(r+1)2^r M+N P(M)(M+P(M)+2).
```

If a rank cut is actually given by a union of conjunctions of comparisons, charge the full formula or the shared DAG. For example $J$ total conjunctions of length at most $b$ across the cuts cost at most $`(b+1)J`$ more gates. With fixed $b$ the number of possible distinct conjunctions per cut is at most $`\sum_{j=0}^b\binom Nj`$. For growing $b$ this enumeration need not be polynomial. The [certificate premise](chains.md#precise-scheduled-form) on selected yes inputs alone does not give such an implementation of the thresholds on the cube. In general charge the supplied joint positive size $S$ of the rank cuts, including whatever comparisons and combination gates they actually use, plus the cost of any separate guard or selector circuits.

In [the extensions after fixing](avoid.md#private-exceptional-bits-when-only-the-residual-scores-are-local), the large enumerations of hypothetical settings are in the lower bound. For an increasing test $T$ and $t$ exceptional inputs, an actual exhaustive upper circuit can use

```math
T(x,z)=\bigvee_{a\in\{0,1\}^t}
\left(T(x,a)\land\bigwedge_{j:a_j=1} z_j\right) .
```

Only $`a\le z`$ enters and $`a=z`$ is included. Thus charge the sum of the specialized circuit sizes plus at most $`(t+2)2^t`$ gates per test unless there is a cheaper shared implementation. Fixing common bits for an adverse restriction does not give a free multiplexer on the original cube. None of the trees of allocations or pivot records occurs as an extra input to a circuit.

## Receiver and the negation count

Under the **external premise** of eventual ordinary size $`s\le n^A`$ for fixed $A$, the [same-length price of the parent](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#model-and-same-length-price) for $K$ levels, $B$ raw guard entries and $T$ total listed edge occurrences is

```math
S+T+2B+2(n+1)s+O(n^3+K)
```

binary gates and $`\lceil\log_2 K\rceil`$ NOT gates. The positive clipped layer copies read the correct direction using the source only on a tie. Clip each rank's masked disjunction between its two adjacent positive rank cuts. Bisection in parallel across active nodes uses one shared inversion per depth and linear binary overhead including the answer selection. With other positive guard circuits replace the raw occurrence charge by their joint price. In a scheduled construction charge every retained leaf and all gluing, as in [SYNTH (8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md). The obstruction already applies to one leaf.

For a fixed certificate allowance $`b\ge2`$ the order $`K=\Theta(n)`$ in the unrestricted-reuse obstruction is attainable for **global directional covers**. Use rank equal to weight, with $`n+1`$ levels, a true conjunction with name $i$ at level $i$, and one full counting table costing at most $`2n^2`$ positive gates. One comparison suffices to certify a threshold. All names tie, so the scalar receiver still uses the source premise. This checks order of growth and makes no sharp constant claim.

## Consequence for a circuit with specified score cuts

For a separate necessary condition take any exact circuit with $q$ NOTs. Let $R$ be the integer whose bits are the inputs to its NOTs in topological order, most significant first. On comparable inputs its first different bit can only increase. Earlier NOT outputs agree, leaving positive functions up to that bit. On equal transcripts the output $F$ is nondecreasing as well. The [transcript cut lemma of Fathi, v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) gives each threshold of $`2R+F`$ a positive circuit of at most the original size. This costs at most $`2^{q+1}`$ copies jointly. The cuts alone need not have short comparison certificates.

If at each yes of rank $i$ at most $b$ true tests from the same polynomial pool as in (4) imply $`2R+F\ge 2i+1`$, they exclude every no of rank at most $i$. Therefore for $`b\le n^\xi`$,

```math
2^q b=\Omega_r(n),\qquad
q\ge\log_2 n-\log_2 b-O_r(1).
```

For constant $b$ this excludes a growing saving for this representation. It is a conditional restriction on the chosen circuit's odd cuts. It makes no inference that an arbitrary circuit has those certificates. The scalar upper budget assuming ordinary size alone is unchanged.
