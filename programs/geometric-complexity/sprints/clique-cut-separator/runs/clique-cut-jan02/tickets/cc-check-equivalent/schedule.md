# Scheduling the rounds before each edge is used

This is a separate selection argument for the [switch construction](../cc-adversary/slots.md#positions-and-exact-switches). An edge in the active block may occur late in the selection process. Its earlier rounds still work. Discarding **every round** touching the selected positions protects all of them, even when several are first used simultaneously.

## Finite lemma

Take $`B\ge1`$ blocks on the same $k$ labels and $`d=\binom{k}{2}`$ edges. A position is an edge in a block. In each position place a finite list of vectors indexed by the same set of rows. The span of all vectors has dimension at most $a$. Let $`g=\binom{v}{2}`$ for $`2\le v\le k`$, let $J$ be a positive integer number of jobs per selected position and take $`R=4g(J+1)`$. Write $`H_R=\sum_{i=1}^R1/i`$. Suppose

```math
        (J+1)g\left(\frac1{R+1}+\frac{a H_R}{dB}\right)\lt1. \qquad (1)
```

Then one can select a block and $v$ labels and assign to each of the $g$ positions between those labels in that block $J$ families of vectors with these guarantees.

1. All vectors in all assigned families come from distinct positions outside the $g$ selected positions.
2. In **each** of its assigned families, every vector at the corresponding selected position is a linear combination of the family with coefficients of absolute value at most one. The same holds for any signed combination of its vectors of total absolute coefficient at most one.

## Proof

Build $R$ rounds, keeping the [parent's volume rule](../cc-adversary/slots.md#reserve-changes-for-all-possible-functionals). In each round maximize the size of an independent family using distinct remaining positions. Among maximizers take maximum Euclidean volume. Remove the positions used by this family. This removes at most $a$ positions in the round. Empty families are allowed.

A vector from a position still remaining **after** this round is in the family's span by maximal cardinality. Replacing any member by the vector is legal with respect to positions. The volume ratio in the span is the magnitude of the corresponding expansion coefficient, by determinant multilinearity. A ratio above one contradicts maximality. This also covers an empty family since every surviving vector then vanishes. The signed extension follows by the triangle inequality. The exchange is the one in [Awerbuch and Kleinberg, Proposition 2.2, PDF p. 4](https://www.cs.cornell.edu/~rdk/papers/OLSP.pdf#page=4), applied only to positions eligible for replacement.

Give each position its first removal round $`\tau`$, using $`R+1`$ for survival. Choose a uniform block and, independently, a uniform set of $v$ labels. Write $A$ for the resulting $g$ positions. Each position belongs to $A$ with probability $`g/(dB)`$. Hence

```math
 \mathbb E\sum_{e\in A}\frac{J+1}{\tau(e)}
 \le (J+1)g\left(\frac1{R+1}+\frac a{dB}\sum_{i=1}^R\frac1i\right).
```

Fix a choice with sum below one. For every integer $`t\ge1`$ put $`n_t=|\{e\in A:\tau(e)\le t\}|`$. Then $`(J+1)n_t\lt t`$. Discard every round meeting $A$. Of rounds $1$ through $`t-1`$, at most $`n_t`$ were discarded. At least $`J n_t`$ remain. Assign jobs in order of increasing removal round, breaking ties arbitrarily and using any free earlier round. At each deadline the count suffices for the full prefix. The sentinel permits all $R$ rounds. No family is reused. The exchange argument applies separately to each job since its round precedes the target's first removal. This proves the lemma.

## From families to a common choice of endpoints

Suppose each vector in a family is the reading at a second endpoint minus the reading at a first endpoint, with both encoding the same value. To pay for a target vector $z$ with expansion $`\sum_j c_j v_j`$, orient each position so the starting reading minus the alternate reading is $`\mathrm{sign}(c_j)v_j`$ for every row. Choose either orientation at zero. In row $y$ switching only where beneficial gives a decrease at least

```math
 \sum_j\max(0,\mathrm{sign}(c_j)(v_j)_y)\ge\sum_j c_j(v_j)_y=z_y.
```

Orientations are fixed before choosing the row. Only the proof of a lower bound on the starting value uses row-dependent changes. In particular, given a vector $p$ with $`p/2`$ in the signed extension of the selected position's list, four jobs for $`p/2`$ and four for $`-p/2`$ give at least $`2|p_y|`$ for all $y$. This requires independent realization of all endpoint choices at distinct positions, as checked separately in the application.

## Cost and formal coverage

If $`g=O(m^2)`$, $`B=\Omega(w/\log m)`$, $`N=2dw`$ and $`J=O(1)`$, then the first term in (1) costs below one quarter and the second is $`O(a m^2\log^2 m/N)`$. The bound uses $`H_R\le1+\ln R`$. Even $`J=O(\log m)`$ suffices under $`a m^2\log^3 m\le cN`$ for small enough absolute $c$. Random choice here only proves existence and incurs no error or random resource in the lift.

[Schedule.lean](Schedule.lean) proves the prefix bound and an injection of all jobs into positive integers strictly below their deadlines avoiding **all** selected removal times. It uses finite Hall on the nested admissible sets. Both declarations report only `propext`, `Classical.choice` and `Quot.sound`. The volume argument, averaging, endpoint application and asymptotic estimates are by hand. Replay from the repository root.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-equivalent
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Schedule.lean")
```
