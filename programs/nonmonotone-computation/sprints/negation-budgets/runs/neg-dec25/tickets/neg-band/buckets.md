# A polynomial monotone decoder for one class of sets

Here is a positive control for the [advice lower bound](advice.md). At one address the decoder needs $`O(d\log n)`$ bits describing a class containing the hidden set, and one signed call. All other wiring is monotone and has size $`2^{O(d)}n^{O(1)}`$ with binary AND and OR. Thus the order of advice is tight for polynomial gates on the triple iterated logarithmic band. The proof also gives a sufficient condition on the positive inputs of an arbitrary target.

## Partitions and advice

Fix $`1\le d\le n/2`$, $`0\le a\le n-d`$ and work through weight $`b=a+d`$. Use $`O(\log n)`$ partitions of $n$ coordinates into $`B=16d`$ labeled cells, possibly empty. Require that each nonempty set of size $`u\le 2d`$ meets strictly more than $u/2$ cells of some partition. In particular such a partition has a cell containing exactly one member of the set.

For existence assign independent uniform labels. For $`2\le u\le 2d`$ and $`j=\lfloor u/2\rfloor`$, failure for a fixed set in one partition has probability at most

```math
\binom Bj(j/B)^u\le (ej/B)^j\le (e/16)^j\le 2^{-u/3}.
```

A singleton always succeeds. With $`\lceil 9\log_2 n\rceil`$ independent partitions the union bound over sets of size at most $2d$ is less than one. Fix the partitions independently of the target.

For an $a$-set $X$, let $c$ be its vector of cell counts in a partition. Supply only the residue

```math
\sigma(c)=\sum_{j=1}^B w_j c_j\bmod 2^{16d}.
```

Choose common weights so distinct nonnegative integer vectors of equal sum at distance at most $2d$ in the sum of absolute differences always get different residues. There are at most $`\binom{B+d}{d}^2\le(17e)^{2d}`$ possible differences since each sign has mass at most $d$. For a nonzero one, condition on all random weights except at a nonzero coefficient. That coefficient has magnitude at most $d$, so the fraction of solutions to the remaining congruence is at most $`d/2^{16d}`$. The union bound is below one. This is a nonuniform existence argument. The **class** of $X$ consists of the $a$-sets with all the same residues.

## Monotone tests of feasible counts

On data input $Y$ let $v$ be its cell count vector for a given partition. Test existence of a vector

```math
0\le c\le v,\qquad \sum_j c_j=a,\qquad \sigma(c)=\text{the supplied residue}.
```

Also run this test with capacity from $`Y\setminus\{i\}`$ for each coordinate $i$, and on the original capacities with either prescribed parity of any one cell count. Under $`|Y|\le b`$ there is at most one feasible vector per partition. Indeed any two differ by at most $2d$ in total since each leaves at most $d$ slack below the same vector $v$.

Each test has a monotone dynamic program. Process cells in order, keeping a wire for each partial sum through $a$ and each residue. Start with just the zero pair true. For a choice $k$ from zero through $a$ in cell $j$, AND the preceding wire with the threshold $`[v_j\ge k]`$ and send it to the state with sum incremented by $k$ and residue incremented by $`w_j k`$, ignoring sums above $a$. OR incoming wires. Omit choices of the wrong parity when prescribed. Input thresholds use the usual recurrence for having at least $k$ ones in a prefix. Thus a test needs $`O(n^2+Bn^2 2^{16d})`$ binary gates, including threshold tables. Deletion is a fixed zero, never a negation. Residues, indices and parity filters on the transition choices are compile-time constants.

## Removing simultaneous errors

Require feasibility in every partition as an output guard. Start with positive rails $`p_i=[i\in Y]`$ and negative rails $`r_i`$ equal to the AND of all partition feasibility tests after deleting $i$. At any $a$-set in the class these rails are exact. On any guarded input through weight $b$, a clash $`p_i=r_i=1`$ requires positive slack in the cell containing $i$ in **every** partition, by uniqueness of feasible counts. Every partition has at most $d$ such cells. If there were $2d$ clashing positions, some partition would put them in more than $d$ cells. Hence there are fewer than $2d$ clashes, regardless of dependencies between errors.

Perform $2d$ rounds. In parallel for each position $i$ and each partition, predict the bit at $i$ from the parity of its cell count and the parity of the other bits in the cell. Represent each parity by two rails for its two possible values. The cell count rails come from the parity-filtered tests. Compute parity on the other positions by iterating the two-input XOR on pairs of possibilities. For example the even rail is the OR of the two equal-value conjunctions, starting with the empty parity even. This is an AND and OR circuit, with no test for absence of a signal. Combine the two parities the same way. Intersect the current possibilities at $i$ with all predictions by AND on each rail separately.

At a class member every prediction preserves the exact word. Elsewhere clashes can only disappear. If any remain, a partition has a cell with a single clashing position. The other positions in that cell each allow at most one bit and the count parity allows just one. The prediction therefore allows at most one bit, even with gaps. At least one clash disappears in this round. No circuit needs to identify the lucky partition or detect a clash.

Finally require $`\bigwedge_i(p_i\lor r_i)`$ and send the final rails to the target. Under both guards, through weight $b$ this is an exact query on a subset of $Y$ because positive rails only decrease. Thus a positive answer is sound for **any** monotone target regardless of its behavior on inconsistent rails. Each class member with positive answer is accepted, and monotonicity retains acceptance on its supersets. This last step uses the monotonicity of the whole DAG even where an intermediate prediction may lose both possibilities across rounds.

For example, with $`H=\lceil9\log_2 n\rceil`$ partitions one may use at most $`H(1+n+2B)`$ tests and $`O(dHn^2)`$ extra binary gates for all rounds and guards. One copy of the supplied circuit with both signs costs $O(S+n)$ for ordinary size $S$, with constants allowed. Charging the two constants adds only two gates. Bounds count shared wires once and need no depth restriction.

## What it covers

For the [address family](advice.md) supply the residues of each hidden $`X_i`$. At selector $i$ call on the exact fixed selector and the decoded data. On the data band a yes input contains $`X_i`$, where the call is exact and accepts. Combine all branches with positive selector tests and the threshold above selector weight $s$. The total number of bits is at most $`16KdH`$. For $`d\le\log_2 n`$, even allowing $`K\le n^J`$, $`S\le N^A`$ and padding to $`N=n+2\lceil\log_2 K\rceil`$, size $`O(N^{J+\max(A,21)})`$ suffices. The exponents are deliberately loose.

More generally, on a band from $a$ through $b$, take the inclusion-minimal positive words **relative to the band**. At each weight $w$ choose a list of classes covering those words, using the construction with starting weight $w$ and difference $b-w$. For $w=b$ just use the one-layer threshold substitution gated by weight at least $b$. OR the guarded decoders, one per listed class. Every positive word contains a covered one. Soundness follows from the subset property. Polynomially many classes and logarithmic width suffice for polynomial size, with arbitrary sharing inside the ordinary target and no address promise. It is enough to cover the positives left after including any already available sound monotone subcircuit, provided their required witnesses are covered.

This condition is restrictive. For threshold at $a$, all $a$-sets are relative minima. No two members of a class can be contained in the same $b$-set. At both members the same decoder is exact, so at their common superset its rails would clash under the feasibility guard, contrary to the round argument. Hence at least $`\binom b a`$ classes are needed by the direct cover, even though the threshold itself is easy. This control rules out inferring the cover hypothesis from ordinary size alone.
