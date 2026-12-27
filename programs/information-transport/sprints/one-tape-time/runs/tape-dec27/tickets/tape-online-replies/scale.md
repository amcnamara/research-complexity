# Circuit catalogues and the limit of the transfer

ONLINE · Structural consequences for the pair stream · Comparison with SCALE

## Length, movement and time on the same input

Keep the [delayed parity problem](movement.md#movement-theorem). Only the **oracle** now uses circuit-size tests. At length $`m=2^h`$ the positives are the truth tables of circuits on $h$ inputs with at most $`s_m`$ gates in the [SCALE basis](../tape-scale-queries/queries.md#input-oracle-and-costs) at `e5c3c1fbbb425c9c9680c17c0b348546336f9c27`. Binary AND and OR and unary NOT cost one gate. Input wires, constants, fan-out and output choice are free. Other lengths have constant replies. All logarithms below are binary. We need only the elementary counting upper bound

```math
\log K_m=O((s_m+1)\log(s_m+h+2)).
\qquad (14)
```

List at most $`s_m`$ gates in topological order, with one type and at most two indices into earlier wires per gate, and one output wire. This bounds the number of possible positive words even if many descriptions coincide. By [(13)](prices.md#counting-positive-words) we can use $`\log G_m\le 1+\tfrac14\log\max(1,K_m)`$ for either answer at any split.

If the count is polynomial in the **input** scale, [(8)](movement.md#movement-theorem) follows for polynomial query lengths. In general at $`s_m=\lfloor m^\nu\rfloor`$ for fixed $`0\lt\nu\lt1`$ and cap $`Q=n^C`$, the resulting price estimate is $`\log G=O(n^{C\nu}\log n)`$. For fixed $`C\gt0`$ with $`C\nu\lt1`$ it yields the movement lower bound $`\Omega(n^{2-C\nu}/(\log n)^{3/2})`$. It does not certify a polynomial price in this regime. For general stateless predicates on words through $Q$ bits the trivial $`K_m\le 2^m`$ instead gives $`\log G\le 1+Q/4`$.

There is a stronger **time** consequence independent of any external length cap. With the fixed power schedule above, even at one transition per submission and one per appended bit, except on $`2^{-\Omega(n/\sqrt{\log n})}`$ of all pair streams,

```math
\max\!\left(M,\sum_i m_i\right)
=\Omega\!\left(\frac{n^{2-\nu}}{(\log n)^{3/2}}\right).
\qquad (15)
```

Here the maximum counts work moves or total submitted length, whichever is larger on the very same input. Both costs are bounded by time even with simultaneous work moves and writes. All submitted lengths, including invalid ones and repetitions, occur in this sum. Empty calls are harmless. The proof allows the unfinished tail to be arbitrarily long. More generally (15) only needs the upper bound from (14) with $`s_m\le m^\nu`$ on every valid length.

### Proof by charging submitted lengths once

Write $`p=\lfloor\log n\rfloor`$, $`w=\lfloor n/(256g)\rfloor`$, $`A=1+M/n`$. First restrict to $`M\le n^2`$ and submitted lengths at most $`Q=n^2`$. Outside this event (15) already holds. For each move count use $`c=\lceil M/w\rceil`$ and the full records at threshold $`wc`$. This also covers zero moves. There are $`O_g(A)`$ junctions on a selected record, so at most that many named submissions. From [(5) and (6)](visits.md#geometry-and-ordinary-fields) and [(9)](movement.md#finite-bound-and-price), the binary logarithm of the number of records at a fixed move count is at most $`O_{q,g}(A\log n)`$ for wide records and $`3wg+O_{q,g}(A\log n)`$ for narrow ones.

For a fixed $`\rho\ge1`$, put $`\theta=\nu/\rho`$ and $`W_\rho=\sum_{i\ \mathrm{valid}} m_i^\rho`$. All prices of named calls are determined by the record. Using concavity on **submitted names**, with zero cost for constant predicates, we get

```math
\sum_{\mathrm{named}}\log G_i
\le O_{q,g,\nu,\rho}(\log n)
    \sum_{\mathrm{named,\ valid}} m_i^\nu
\le O_{q,g,\nu,\rho}(\log n)\, A^{1-\theta} W_\rho^\theta .
\qquad (16)
```

The first bound also covers arity zero by increasing the constant. The last sum over lengths is bounded using any one path meeting this record. The estimates hold for the entire record even when the total local write count changes under pasting.

Consequently outside the same order of exception,

```math
A + A^{1-\theta} W_\rho^\theta
  =\Omega\!\left(\frac{n}{p^{3/2}}\right).
\qquad (17)
```

Indeed consider all records meeting a path violating (17) with a sufficiently small positive constant on the right. Their counting and price costs apart from the strip sum to at most a small constant times $`n/\sqrt p`$ in the exponent. The wide term still has decay from $`r_*/2`$ and the narrow term from $`7n/64-3wg`$. Summing over at most $`n^2+1`$ move counts preserves exponential decay. This uses exactness on complete records. It avoids imposing a total time limit on pasted paths.

For $`Z=\max(M,W_\rho)`$, if $`Z\le n`$ the left side of (17) is $`O(1+n^\theta)`$, too small. Otherwise $`A\le2Z/n`$ and the left side is $`O(Z/n^{1-\theta})`$. Thus $`Z=\Omega(n^{2-\theta}/p^{3/2})`$ within the restriction. Take $`\rho=1`$ to get (15). If one instead assesses a nominal bill of actual time plus $`\sum_{i\ \mathrm{valid}} m_i\max(2,\log m_i,s_{m_i})^j`$ for fixed $`j\ge1`$ and the exact power schedule, use $`\rho=1+j\nu`$. The bill dominates a constant times $Z$, including the floor in the schedule. Outside the restriction actual time is already quadratic. This last comparison bounds that stipulated bill only. An upper allowance for substituting a routine is not a lower bound on its actual running time.

## First missing implication for SCALE

The [receiver](../tape-scale-queries/scale.md) at `e5c3c1fbbb425c9c9680c17c0b348546336f9c27` has an entirely different input obligation. It must decide small-circuit membership on raw tables of length $`N=2^h`$ at threshold $`S=\lfloor N^\mu\rfloor`$, $`1/2\lt\mu\lt1`$. Its earlier candidate gives $`\Omega(N^{1+\mu-\nu})`$ time for a fixed smaller power $`0\lt\nu\lt\mu`$ by a packet argument. Equations (8) and (15) are for parity on independent pairs. They do not improve that raw-table statement.

The shared mechanism is a crossing log with a partition of the submitted word's positions. Even an affirmative bound on all query prices would leave the following **source** obstruction to transferring (4).

1. The [receiver's donor law](../tape-scale-queries/queries.md#the-source-and-the-event) fixes the first three quarters and takes the last quarter from [the row evaluation construction](../tape-scale-stream/travel.md#source-parameters-and-gate-cost) at the same revision. Under its circuit-size premise every donor is YES. Its arbitrary coefficients over a binary extension field map linearly to evaluations in a fixed binary basis. Thus the full support is an affine coset $`D=a+L`$ over binary coordinates. Uniform small row projections give no independence across an entire split.
2. The test $`{\bf1}_D`$ has price **one on every partition** by the [coset factorization](prices.md#equality-on-an-arbitrary-split). It equals one on all donor positives and vanishes on every genuine NO. In particular, for any signed measure $`\lambda=\lambda_+-\lambda_-`$ with the positive part supported on those donors and the negative part supported on genuine NO inputs,

```math
\langle\lambda,{\bf1}_D\rangle=\lVert\lambda_+\rVert_1 .
```

Hence a small signed pairing against **all** price-one tests relative to the donor mass is impossible on this support, even after adding NO inputs. This argument needs no assertion that the actual small-circuit oracle is the affine test. It rules out the universal source estimate on these donors. A family restricted to tests really obtainable from the actual oracle might behave differently.
3. The earlier packet proof needs many distinct legal full combinations. A bounded price alone does not ensure those combinations. Equality between two $m$-bit packets keeps both entire projection sets while only $`2^m`$ of $`2^{2m}`$ possible mixtures pass. The packet compatibility conditions are stronger than (7). Separately, (14) does not prove cheap factorization for the true small-circuit predicates at growing thresholds. An identity submatrix forcing many deterministic labels is itself price one.

Thus the first missing input to this proof is a source bound that survives the admissible intersections, or a restriction on actual tests strong enough to replace it. A better count of short descriptions alone does not supply that input. No unconditional claim on the raw-table receiver, clocked simulation or general complexity classes follows here.
