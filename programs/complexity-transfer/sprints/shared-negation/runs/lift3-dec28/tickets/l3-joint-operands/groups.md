# Which joint sums must actually be available?

This test gives the **entire** real prefix span for free. It charges only what is added to that span to justify checked joint sums. The [test of the completely fused request](joint.md) charges a different resource, the actual answers offered by a prefix representation.

## Sums at a single cut

Use [the same matrix](matrix.md) and project away the top units, mates and optional positions as there. Fix a positive, an order and a cut. Let $S$ be the projected span of all enabled prefix columns and write $`\tau=\sum_i e_i`$. Give the simulation $`\tau`$ for free even if it has no real prefix preimage. A pool supplies
```math
                H=S+\langle\tau\rangle+D,\qquad
                d_*=\dim((S+D)/S).                                    \qquad (10)
```

For example, if a basis change or linear map $Q$ and auxiliary space $E$ certify $`Qv\in QS+E`$, the possible requests are precisely $`S+Q^{-1}E`$ by [the earlier pullback](../l3-covered-bases/cover.md#pool-all-available-directions) at `a165a50863f60819da71c8a6f452720e378cfd31`. Pool the lifted extra directions, including the kernel when needed. For maps made before the display projection, project the pullbacks into the tag and check space. Equation (10) generously allows linear combinations using all the choices. This may include combinations that cannot be made coherently.

We test an additive derivation at this cut. Each checked record has an actual value in $H$. In its construction allow any previously checked records, any vectors in $H$ as adjustments, and up to $b$ fresh **enabled suffix option occurrences**. The sum includes the mark if desired. A block of unchecked work can be flattened up to its first checked output. Count all fresh options it imports with odd coefficient, without charging internal arrangements, repeated occurrences that cancel, fan-out or computations entirely on checked inputs. The record can therefore certify a joint right side without ever certifying its separate operands. Changing its representation, including across skips, is free within (10).

Require a trace of a genuine final solution. Equivalently for the necessity below it suffices that every remaining forced option occurs with odd coefficient in the expansion through the fresh inputs of the trace. This is an explicit restriction on what is justified. An unexplained constant equal to the answer, or a new uncharged summary hiding fresh inputs in an adjustment, would not certify it. A value can be tracked in a new basis by lifting it back before testing (10). If some new directions are brought in during the trace at this cut, include them in the pool. We do not combine incompatible signs of a row into a common real record.

## Arbitrary mask advice and even unused enabled options

Write $u$ for the number of used option positions still unread. The following necessary bound holds on **each** positive individually, even with arbitrary choices after the mask, without requiring a menu to be fixed in advance,
```math
                         b(d_*+1)\ge u .                               \qquad (11)
```

Indeed at each checked addition the sum of its fresh options alone is in $H$, by subtraction. Work modulo $S$. The projected enabled options of the **whole mask** are independent. The first one at each index has a distinct tag, and after eliminating them the extra columns are the independent $`A_W`$. Thus the enabled suffix options are independent modulo $S$ as well. The binary coefficient vectors of the fresh sums have span of dimension at most $`d_*+1`$ by (10). Select a basis **from them**. Its union of supports contains every position occurring in any of the sums and has size at most $`b(d_*+1)`$. The final trace requires all $u$ used positions in that union. This allows unused but enabled options to enter and cancel, including intermediate uses unrelated to the final word.

In particular the trace requires at least $`\lceil u/b\rceil`$ independent **joint** sums of fresh operands at this single cut. The statement counts the space of real requests, not the number of gates or different storage locations. It is sharp with the stated free advice. Partition the remaining used options into groups of size at most $b$. Supply their sums except the last as extra directions. The last lies in their span modulo $`S+\langle\tau\rangle`$ by (2). With $`u\gt0`$ the necessary extra dimension is exactly $`\lceil u/b\rceil-1`$. This escape uses knowledge of the actual solution to make the groups and the basis.

After any $k$ option inspections $`u\ge n-k`$. In the order reading the two options per index together, every next group repairs its previous missing term and removes one mandatory suffix term. At the cut after $j$ full groups $`u=n-j`$. For every $`j\le n/2`$ and bounded $b$, sublinear $`d_*`$ is impossible even if the **entire** pool changes from one cut to the next. This uses only one positive mask and its actual terms after the mate cancellations. No sum over cuts is needed. For growing $b$ the reciprocal dependence in (11) cannot be removed with this much advice.

## When every intermediate sum uses genuine operands

Here the choices of spaces are fixed functions of the observed prefix, with free selection from the declared menu after the mask. Allow the same adaptive scans as in [the middle test](joint.md#what-the-basis-must-represent). The record can use terms of any genuine full solution and any genuine homogeneous corrections. All full solutions use exactly the same projected terms $`v_i(y)`$ in (4). Even individually, the terms of every genuine homogeneous correction project to zero, since only the permanent positions and top units can vary. Accordingly we allow repetitions and arbitrary intermediate cancellations of the $`v_i(y)`$, plus contributions in $H$ that are not counted as fresh terms. The stronger statement here need not allow occurrences of the unused option at a double. It concerns how a simulation builds the needed sums from real solution terms.

Take an integer $s$ with $`d=o(s)`$ and $`s\le n/4`$, where $`d=\lceil3\sqrt n\rceil`$. At each cut permit $N$ alternative pools and scans combined, of added dimension at most $`d_*`$, with
```math
                \log_2 N+d_*\le s/4,\qquad k\le s/8.                  \qquad (12)
```
A pool can include the union of the lifted spaces for different operations if their **total** dimension meets the bound. For all these cuts on one positive mask, simultaneously through the band, every offered pool misses **all** the sums
```math
       \sum_{i\in J} v_i(y), \qquad s\le |J|\le n-s.                    \qquad (13)
```

To see this, enumerate possible permission histories at a fixed time of an adaptive scan, at most $`2^k`$. For each such history the real $S$ is determined and has dimension at most $k$. Thus the offered $H$ has at most $`2^{k+1+d_*}`$ values. A candidate value specifies $J$ by its tags. If this is a size in (13), its check part equals $`A_Jy_J`$ with probability at most $`2^{-s+2d}`$ by (3). This calculation uses the **unconditioned** uniform word in $`\ker A`$, even if that history would restrict the word. Dropping the requirement to follow the history only enlarges the failure event. A union bound at the fixed time costs
```math
 N\,2^{2k+1+d_*-s+2d}\le 2^{1-s/2+2d}.
```
Summing over times and layers still gives $`o(1)`$. In particular (13) and [the completely fused obstruction](joint.md#guessing-a-single-aggregate) can use the **same draw**.

### One step must take almost every operand

Let $U$ be the binary space of supports of terms in (4) whose sum belongs to $H$. It contains the all-ones support. By (13) every word is short, of weight below $s$, or the complement of a short word. The short words form a subspace. The sum of two has weight below $`2s`$, so by (13) is short. Write $Z$ for their union of supports. A uniform short word has expected weight $`|Z|/2`$, since toggling by a word containing an active index pairs the two values there. Thus $`|Z|\lt2s`$. Outside $Z$, every support in $U$ is either identically zero or identically one. All used options already inspected are in $Z$, by the singleton words arising from $S$.

At every checked step the parity support of its fresh terms is in $U$ by the same subtraction used for (11). Since the trace must use each remaining term, **one checked step needs more than $`n-2s`$ distinct fresh terms at once**. This includes arbitrary trees, chains and shared computations in the stated model, and summing the mark into a partial request never helps. In particular for any sublinear added dimension and subexponentially many choices, take $`s=o(n)`$ growing faster than $d$, the dimension and the log count. A single step must then absorb $`n-o(n)`$ genuine terms. Alternatively fixed $`s/n`$ gives linearly many successive cuts.

The simultaneous-pool requirement here is essential. Testing each disjoint operation against its own space chosen from exponentially many possibilities has no such consequence. Nor does (13) rule out a fresh arbitrary solution-dependent re-encoding at a later time. Formula (11) is the appropriate conclusion with unrestricted advice. If one permits the single large operation, its entire requested sum already lies in $S$ after adding the mark and the true prefix terms. The remaining question is how this request is represented and delivered. That is exactly the separate resource in [the joint test](joint.md).
