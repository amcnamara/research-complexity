# Reusing a constant number of bits across many parity tests

We want to test whether all bits of a vector of binary linear forms in a physical word vanish. A seed may choose an entire order. One way to benefit is to finish and reset many separate tests in succession. There are two problems. Some tests require the same input positions, and the vectors with few nonzero parts can be missed by sampling. This lemma deals with conflicts and many nonzero parts.

## A short list with eight output bits per entry

For any $`n\ge1`$ and $`N\ge 2^{16} n`$ one can prepare $N$ linear maps from $n$ bits to eight bits such that each nonzero word is sent to zero by at most $`N/16`$ of them. Repetitions are allowed. The construction is deterministic and polynomial in $N$. This is the higher-distance version of [the earlier parity list](https://github.com/amcnamara/research-complexity/blob/952535557eedac818873cc0fcaa6e271fa0243a9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim/sharing.md#a-short-list-of-parity-pairs).

Take the smallest positive $r$ with $`r v\ge128n`$ for $`v=2^r`$, so $`rv\lt512n`$. Regard the padded input as coefficients of a polynomial over the field of order $v$, using blocks of $r$ bits. For a nonzero input fewer than $`v/128`$ of the $v$ evaluations vanish, by the degree bound.

Choose $`128r`$ maps from $r$ bits to eight bits. After some choices let $`c_y`$ count how many have killed the nonzero symbol $y$. At each step choose a map minimizing

```math
\sum_{y\ne 0} 2^{c_y}
```

after the step. A uniform binary matrix kills a fixed nonzero symbol with probability $`1/256`$. Each row is fair by toggling a coefficient at a nonzero position. Thus the potential rises by a factor at most $`257/256`$. At the end it is bounded by

```math
(v-1)(257/256)^{128r}\lt 2^{2r}
```

since $`257^{128}\lt2\cdot256^{128}`$. Every nonzero symbol consequently has fewer than $`2r`$ misses. Compose every evaluation with every inner map. All maps are binary linear. This list has length $`L=128rv\lt2^{16} n`$ and miss fraction at most $`1/128+2/128=3/128`$. Cycle through it for exactly $N$ entries. No entry is used more than $`\lceil N/L\rceil\le2N/L`$ times. The new miss fraction is at most $`3/64\lt1/16`$.

There is no seed needed to construct the list. Enumeration of all $`v^8`$ inner matrices per step is polynomial. One can also fix their bits greedily by conditional expectation. For a row with an unset coefficient on the support of $y$, the conditional chance of parity zero remains a half. A determined row contributes zero or one. Multiplying the eight chances gives the exact conditional cost of killing $y$. The field can be presented by finding an irreducible polynomial of degree $r$ by trial division. These procedures use polynomially many bit operations since $`r=O(\log(n+1))`$. A zero-dimensional input needs only zero maps.

## A schedule of disjoint tests

Let $q$ be a power of two. Give each of at most $`q^2`$ chunks a distinct point $`(x,y)`$ in the affine plane over the field of order $q$. Each chunk is a vector of at most $`q/2^{16}`$ binary linear forms, padded as needed. It can use a specified set of physical names. Declare conflicts so that any two chunks sharing a name conflict. Suppose every point has at most $`q/16`$ conflicting neighbours.

Use $`q^2`$ equally likely seeds $`(a,b)`$. They choose the nonvertical lines

```math
y=ax+b.
```

Drop **both ends** of every conflict on the chosen line, using only the description. Process surviving chunks one at a time. At a point choose the entry indexed by $a$ in its list of length $q$ from the preceding lemma. Compute this entry by keeping eight parity bits on the union of its input names, after composing all coefficients. Record a nonzero output by a sticky rejection bit and reset the eight bits. The surviving chunks use disjoint names. Any additional global linear tests of constant output length may run in parallel, updating on those same probes and on the remaining names. No saved chunk values, order indices or counters are needed in candidate-dependent memory.

Each point lies on exactly $q$ lines and each pair on at most one. This follows by subtracting the two point equations, with no common line for distinct points of equal first coordinate. The two field parameters are the classical affine family of [Vadhan, Construction 3.23 and Proposition 3.24](https://people.seas.harvard.edu/~salil/pseudorandomness/basic.pdf#page=16). We use the incidences after deleting conflicts and allowing a different set of failed parity tests for each point.

Fix the candidate **before** drawing the seed. If $t$ of the chunks are nonzero, each has at least $`7q/8`$ surviving successful tests. There are at most $`q/16`$ lost slopes from conflicts and $`q/16`$ from vanishing list entries. Write $`X_l`$ for the number of these detections on line $l$ and $`I_l=[X_l\gt0]`$. Counting incidences and ordered pairs gives

```math
\sum_l X_l\ge 7tq/8,\qquad
\sum_l X_l^2\le tq+t(t-1)\le tq+t^2 .
```

When $`t\ge16q`$ the fraction of lines detecting the candidate is at least $`11/16\gt2/3`$. Indeed

```math
2tq X_l\le q^2 X_l^2 + t^2 I_l
```

by the square of $`qX_l-t`$ for a positive count and equality for zero. Sum over the lines and use $`tq\le t^2/16`$ in the second moment. This gives $`t^2\sum_l I_l\ge(7/4-17/16)t^2q^2`$. The argument allows correlations between all the entries chosen by a seed. In particular many detections on one tape are counted as just **one** successful outcome.

[Lines.lean](Lines.lean) checks uniqueness, the second moment from pair bounds, the dense conclusion and the integer potential inequality. [lines.py](lines.py) checks incidence counts on every subset of the plane of order four. In the plane of order 32 it tests simultaneous conflicts and different erased slopes on 1,539 dense sets. The asymptotic list and the association of chunks to physical names are separate arguments.
