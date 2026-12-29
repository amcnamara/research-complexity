# One pair of input laws for every physical order

## Claim on a graph

There are sparse bipartite graphs on $n$ vertices such that deciding whether a selected vertex set contains an edge requires **exponential width** for a random read-once order. Each vertex has one physical bit. Other positions, of arbitrary number and in arbitrary locations, are constant. The whole schedule and all transitions can be drawn jointly, independently of the candidate. The error bound is $`1/3`$ on each candidate. Complementing the target makes no difference.

Here is a quantitative form. Write $E$ for the number of core edges counted with multiplicity, $`\Delta`$ for core degree, $`B=512`$ and $`C\le 2\Delta^2`$ for the number of induced matchings below. Take $`E\ge1152C`$. For a draw of the tape let $w$ be its width in states and $D$ its number of distinct physical names visited more than once. Even with rereads,

```math
\Delta\,\mathbb E D+9BC\,\mathbb E\ln w\ \ge\ E/12 .
\qquad (5)
```

Both $B$ and $`\Delta`$ are constants and $`E=\Theta(n)`$. At zero repeats at least $`1/9`$ of the probability is on tapes with $`\ln w\gt E/(432BC)`$. This holds without any bound on the support of the shared choice, on the length of the tape or on the size of candidate-independent preparation. Charge **all** candidate-dependent memory retained between probes to the state. Early stopping with an output can use two absorbing states in the width. A schedule depending on a probe answer is outside this claim.

## Choose the wiring

Use a regular bipartite core with $l$ vertices per shore, $l$ divisible by 256, and $`E=\Delta l`$. Require that **every** partition of the core vertices into $B$ equal blocks has at most $`E/8`$ edges internal to blocks. Keep parallel copies as separate coordinates in the product vector. They define the same independence predicate as a single edge.

**Existence.** Use $`\Delta=256`$ independent uniform bijections. Fix a partition. An edge position in a bijection is named by its left vertex. For $h$ specified positions in that bijection the probability that all are internal is at most

```math
\frac{(l/256)^h}{l(l-1)\cdots(l-h+1)}\le (3/256)^h .
```

Each left vertex has at most one block's worth of choices. The geometric mean of the first $h$ decreasing factors is at least $`(l!)^{1/l}\ge l/3`$, by integration of the logarithm. Independence between bijections gives the same estimate for specified positions distributed over them. A union bound over subsets of $`k=E/8=32l`$ positions costs at most $`\binom{E}{k}\le(3E/k)^k`$. Thus the failure probability for this partition is at most $`(72/256)^k\lt2^{-32l}`$. There are at most $`512^{2l}=2^{18l}`$ labelled partitions. This proves existence with no spectral input.

**Optional polynomial-time wiring.** Put $`l=s^2`$ for $s$ divisible by 16. Use the [sixteen moves of the earlier wiring](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/cuts.md#wiring-before-the-sequence) on the square torus. They are eight identities and eight shears, adding twice the other coordinate with or without one more, in either coordinate, and their inverses. By [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65), the normalized lazy transition $P$ has norm at most $`\theta=(1+5\sqrt2/8)/2\lt1`$ off constants. Indeed the eight-move symmetric adjacency has second eigenvalue at most $`5\sqrt2`$ and least eigenvalue at least $`-8`$. Take a fixed power $a$ with $`\theta^a\le1/16`$ and join two torus copies by **all** length-$a$ walks, so $`\Delta=16^a`$. For block $i$ let $`L_i,R_i`$ denote its left and right parts. Subtracting means from the indicators bounds the internal fraction by

```math
\frac1l\sum_i \mathbf1_{L_i}^{\top}P^a\mathbf1_{R_i}
\le \sum_i\frac{|L_i||R_i|}{l^2}
  +\theta^a\sum_i\frac{\sqrt{|L_i||R_i|}}l
\le \frac1B+\theta^a\lt \frac18.
```

The last step uses $`|L_i|+|R_i|=2l/B`$. The large constant degree here buys an explicit construction. Only the block bound is needed.

One may append two extra vertices, one per shore, and add a star from the new left vertex to the old right shore. Freeze the two extra bits to zero throughout the experiment. All counts below use the original core. This option gives a control with linearly many uses in the three-input address change.

## Choose the laws before seeing any tape

Partition the core edge **positions** greedily into $C$ induced matchings. An edge $uv$ conflicts with all positions whose left endpoint is adjacent to $v$ or whose right endpoint is adjacent to $u$. This includes itself, edges sharing endpoints and parallel copies. There are at most $`2\Delta^2`$ such positions including itself, so at most that many colours suffice. For each class the only edges of the underlying simple graph among its vertices are its own pairs.

Draw a uniform core edge position $e$ and use its entire colour class. Other vertices are zero. In each pair of this class independently choose one of $`00,10,01`$ uniformly.

* Under $`P_0`$ leave the sample alone. It contains no selected edge.
* Under $`P_1`$ replace both endpoints of $e$ by ones. It contains a selected edge.

Thus the class weight for size $s$ is $`s/E`$ and the planted pair within it is uniform. One need not communicate the choice to a scan. Orientations do not enter either law. The same random experiment works for every permutation, including degenerate distributions concentrated on a single permutation.

## Account for any deterministic tape

Let $F$ be the output interpreted as a prediction of **presence** of an edge. Set $`p_j=E_{P_j}F`$. Append ignored visits to omitted names. Partition the core by ranks of first visits into $B$ successive equal blocks. Work within each class of size $s$, orienting pairs by time. Use [the forced-pair notation and estimates](bias.md). The class contributes

```math
\sum_{i=1}^s(f_i^{11}-f)
=\sum_{i=1}^s(f_i^{11}-f_i^{01})+E_{P}\big[FZ\big],
\qquad
Z=\sum_{i=1}^s(3[{\rm pair}\ i=01]-1)
```

to $`E(p_1-p_0)`$, where $P$ is its disjoint background. Only this accounting depends on the tape.

1. For the last term use $`FZ\le Z^2/96+24F^2`$ and $`E_P Z^2=2s`$ from (2). This costs at most $`s/48+24`$. Summed over classes the charge is at most $`E/24`$ by the size assumption.
2. Charge at most one per summand of the first sum for an edge internal to a block or incident to a repeatedly visited vertex. Over all classes these exceptions cost at most $`E/8+\Delta D`$. This bound uses multiplicity.
3. Group the remaining pairs of the class by the block of their earlier endpoint. Each group crosses the cut just after the last first visit of that block. Neither member of any such pair can occur again. In applying (3) to the group, the other pairs of this class can be fixed and averaged out because they are independent of the group under $P$. The same cut may be used for many classes. The sum of group sizes over all cuts and classes is at most $E$.

With natural logarithms, the resulting estimate for every $`t\gt0`$ is

```math
E(p_1-p_0)
 \le E/6+\Delta D+\frac{3BC\ln w}{2t}+\frac{Et}{2}.
\qquad (6)
```

There is no need for the same cut, orientation, queried pair or good deterministic order to work for multiple draws. The left side uses just the two fixed laws.

## Average over the actual coins

Fixing all random choices gives a deterministic tape. This includes any fresh coins by pre-sampling state and step specific transitions. Unused random entries are harmless. With the coins independent of the candidate, averaging $`p_1-p_0`$ gives at least $`2/3-1/3=1/3`$ by the two pointwise guarantees. Taking $`t=1/6`$ in (6) proves (5). In particular without rereads,

```math
\mathbb E\ln w\ \ge\ E/(108BC).
```

For the probability assertion take $`t=1/12`$. With no repeats and $`\ln w\le E/(432BC)`$, (6) gives $`p_1-p_0\le1/4`$. All other tapes have gap at most one. If their probability is $q$ then $`1/3\le(1-q)/4+q`$, giving the claim. Arbitrary measures on tapes obey these same inequalities by integration. A bound on the width of **every** tape is of course also a bound on the geometric mean.

[Orders.lean](Orders.lean) proves the one-sided second-moment charge, summation of the class and group inequalities, finite weighted averaging and the last probability calculation. The graph, law, variance identity, grouping, and application of the hypotheses to the scan are hand arguments. [orders.py](orders.py) tests the order dependence separately from the two laws on small instances.
