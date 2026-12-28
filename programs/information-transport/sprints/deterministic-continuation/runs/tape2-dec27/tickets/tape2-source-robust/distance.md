# Observation distance of the fixed horizon readers

**Candidate for [source](../../../../../../OBLIGATIONS.md).** Use the fixed list and the [model, time coefficients, partitions and counts](rows.md#scales-and-errors) of the [pinned horizon](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/horizon.md). Use the same $132$ readers. Set

```math
P=2^{\min\{j\ge0:l\,2^{2j}\ge 2^{28}q\}},\quad
p=64P,\quad V=2^{\lfloor9q/16\rfloor},\quad Y_0=2^{\lfloor q/2\rfloor}.
```

For all sufficiently large even $n$, outside original planted seed mass $`2^{-\Omega_\mu(q^2/\log q)}`$, **every** genuine NO $Fz$ within suffix distance $33Z$ and **every** allowed set of common partitions satisfy

```math
\max_{1\le i\le132} m_i\ \ge\ \frac{Q}{5280\,sP}
=\Theta_\mu\!\left(\frac{Q(\log n)^{1/4}}{n^{3/4}}\right). \qquad (2)
```

Thus the answer is positive even for any fixed power of $n$ in the question. The reader witnessing (2) may depend on the pair and partitions. Even the [initial description gap](rows.md#the-first-gap-can-be-ignored) can be omitted from the charge. The constants are convenient sufficient bounds.

The graph and map estimates below use the parent candidate. We give explicitly the strengthening of its degree conclusion needed here. No fresh randomness, additional reader or change to the schedule is used.

## The rank calculation bounds all small selected sets

On the same successful event as [the parent degree proof](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/density.md#using-the-ranks), every set of $e$ selected edges incident to a total of $`v\le V`$ vertices satisfies

```math
e\le (84/5)P v\le 17P v . \qquad (3)
```

A bare conclusion that a vertex of degree at most $p$ exists would give no useful strict margin here. For (3) use the event of successful first and second phases and fewer than $h/32$ discarded updates in phase three. It fails with probability at most $`2^{-\Omega(q^2/l)}`$ under the [polynomial descriptions](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/centers.md#initial-graph-and-random-choices). The [conditional estimate](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/density.md#a-restricted-union-bound) controls the ranks on vertex sets up to size $V$, with no restriction on how many internal edges will later be selected.

Here are the details of applying that event. Use **all** selected final edges in one copy. At each earlier vertex let $z$ count the selected final incident vertices descending from it on that side. Give a used child cost equal to the rounded-up log of the parent count divided by the child count, capped at $f$, with unused children charged $f$. These costs satisfy the rank quotas by summing descendant counts. The sum along a used path is at most $`\log V+h`$, where $h$ is the number of phase three lifts. It does not involve $`\log e`$.

At any depth each edge with rank at the floor $`\log P`$ contributes at most the smaller descendant count at its ends, by matching. At multiplicity $i$ the vertices with $`z\ge i`$ number at most $v$, so the rank invariant bounds the floor edges there by $P$ times that number. Sum over $`i\ge1`$ to get at most $Pv$ selected edges with such an ancestor. This applies to the costs chosen from the final selection since the rank invariant is simultaneous.

Write $`h'`$ for the number of used updates, $`a_*`$ for the number of runs between resets and $`r_0=\lceil\log q\rceil`$ for the reset rank. The increase for a used update is at most one minus $f$ plus both endpoint costs and a charge $f$ if the new rank is at the floor. A skipped update has zero increase. Nonnegative ending ranks and the preceding counts therefore give [inequality (8)](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/density.md#using-the-ranks) directly,

```math
0\le e(a_*r_0+3h-fh'+2\log V)+fhPv .
```

The coefficient of $e$ is at most $-q/12$ eventually, since $`a_*r_0+3h=o(q)`$, $`fh/q\to63/50`$ and $`h'\ge31h/32`$. Also $`fh\le7q/5`$, proving (3). No pruning by a minimum degree assumption has been used in this deduction.

## Charging changed rows

Take an original seed satisfying that event and the [map image property](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/horizon.md#grouping-the-rows-without-a-second-large-coordinate). The latter asserts that every set of $V/2$ different edge names has image larger than $`Y_0`$ under at least one of the $32$ maps. Its additional failure probability is $`2^{-\Omega(qV)}`$. Both events use only the first chunk of the original seed, once for the entire word. Neither is conditioned on the NO.

Write $`m=\sum_i m_i`$. If $`m\ge H`$ then (2) follows from $`H\ge Q/s`$. Suppose $`m\lt H`$. By [the deterministic reductions](rows.md) the routing is the same and there are at most $`b\le m`$ failed sites. Let $W$ count all changed rows after padding. For counting copies include the group index in their identity. For each assignment each row belongs to exactly one copy and corresponds to a distinct edge within that copy. Call a copy small if the changed rows there have at most $V$ incident sites across the two sides, and large otherwise.

**Small copies.** Suppose a small copy has $e$ changed rows, $v$ incident sites and $`b'`$ failed incident sites. Unfailed incident sites have degree at least $p+1$. Hence $`64P v\le2e+64P b'`$. Together with (3) this implies

```math
e\le17P b'+(17/32)e,\qquad e\le37P b' .
```

Summing over all small copies in all assignments bounds their total changed-row incidences by $37P b$. A row can contribute repeatedly to this upper bound. Each failed site is used at most once.

**How many large copies can one assignment have?** Write $`L_j`$ for their count in assignment $j$, summed even across groups. Unfailed incident sites each have at least $a+1$ changed raw bits. Each actual difference can be counted at most twice in this assignment, and padding cannot add a difference. Thus

```math
V L_j\le b+\frac{66Z}{a+1}
\le H+66\cdot2^{18}Qq^{12}=O(Qq^{12}).
```

Since $`VY_0\ge Q^{17/16}/4`$, we have $`L_j\le Y_0`$ eventually, simultaneously. This bounds large copies even when many changed rows contain very few changed bits.

**Rows in large copies.** All changed rows that visit a small copy in any assignment are already covered by the incidence bound. Consider the remaining rows of a single large copy of assignment zero. They share a group and a fixed copy index $`i_0`$. If there were $V/2$ or more, choose $V/2$ of their different edge names. One map sends these to more than $`Y_0`$ values. Adding the fixed $`i_0`$ modulo $Q$ preserves distinction, so this one assignment would use more than $`Y_0`$ large copies, a contradiction.

This leaves at most $`(V/2)L_0`$ rows to account for. In assignment zero count the degrees of unfailed incident sites in large copies to get $`64P V L_0\le 2W+64P b`$. Therefore

```math
W\le37P b+\frac V2 L_0\le37P b+\frac{W}{64P}+\frac b2,
\qquad W\le40P b\le40P m . \qquad (4)
```

In particular this argument does not charge a large copy once per row to a single faulty boundary. The part that escapes the small copies is absorbed using the number of incidences required at the good sites.

Finally the [gate count](rows.md#gate-slack-before-any-graph-argument) gives $`W\gt Q/s`$ for a genuine NO. Combining with (4) and $`m\le132\max_i m_i`$ gives (2). All copies, sites and differences refer to the same pair of actual words. The summations concern the number of observations. They do not add execution time from separate runs.
