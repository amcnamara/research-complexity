# One common position suffices, at a depth cost

**WIDTH · structure · candidate.** On the fixed printed two-edge family of [bit-free-partitions](https://github.com/amcnamara/research-complexity/blob/ea3c0f8e56da0dfd10b51af12104b95e97b1bda4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-partitions/proof.md), the smallest per-AND allowance $h$ permitting polynomial size is **one**. For $`1\le h\le n`$ the following optima hold simultaneously, where $n$ is the number of data sites.

| Cost | Optimum at polynomial size |
|---|---|
| Depth | $`\Theta(\log n+n/h)`$ |
| Maximum number of ANDs on a path | $`\Theta(\log n+n/h)`$ |
| Physical ANDs with nonempty overlap | $`\Theta(n/h)`$ |
| Sum of overlap sizes over physical ANDs | $`\Theta(n)`$ |

The construction uses $`O(n)`$ physical nodes and wires, with binary fan-in. The lower bounds apply to **all** designs of size $`2^{o(n)}`$, even with unbounded OR. Free output polarity by length, free mixed answers, arbitrary reuse and unrelated partitions are allowed. [The conversion](conversion.md) and [the concentration on particular gates](contexts.md) explain why a small local intersection can have a high joint cost.

## Exact inputs

Use the [printed face and its edge proof](https://github.com/amcnamara/research-complexity/blob/ea3c0f8e56da0dfd10b51af12104b95e97b1bda4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-partitions/face.md) at locality two. The fixed pair of alternating Hamiltonian paths on $n$ sites there means the [orders with the balanced matching guarantee](https://github.com/amcnamara/research-complexity/blob/ea3c0f8e56da0dfd10b51af12104b95e97b1bda4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-partitions/proof.md#two-paths-are-enough), for large multiples of 24. Their $`2(n-1)`$ records can include repeated edges. Write $I$ for the independent-set test on their union,

```math
 I(x)=\bigwedge_{ij\text{ in the lists}}(\neg x_i\lor\neg x_j).
```

There are $`m=5n-1`$ bits per vertex, with the complete $`N=2m(2\lceil\log_2 m\rceil+4)`$-bit description visible at once. The $n$ bits of $x$ and the three colour entries $a,b,c$ are separate truth-table positions. All other positions including every wire name are fixed for these orders. A graph on vertex labels has just the source edge ending at a vertex of colour $a$ and, if $`I=1`$, another edge from the corresponding vertex of colour $c$ to a terminal of colour $b$. The second edge continues the first precisely when present and $`a=c`$.

| Condition | Required decision |
|---|---|
| $`I=0`$ | $a$ |
| $`I=1,\ a=c`$ | $b$ |
| $`I=1,\ a\ne c`$ | Either, separately on each print |

Every print in this cube is source-valid. The detached edge in the third row gives genuine mixed answers. On $`a=b`$ one entry suffices. In general an ordinary linear formula for a completion is

```math
 (a\land\neg I)\lor(b\land I).
 \qquad (1)
```

The orders may be fixed nonuniformly. Advice by length can specify a circuit and all orders in advance. There are no free functions of the data, no preprocessing oracle, no coins and no approximation. The wider family in which the two paths vary is discussed below.

Use [negation normal form](conversion.md#circuit-and-states) with literal and constant leaves. At a binary AND take the set $`J_g`$ of common **essential input positions** of its two child functions. Its size must be at most $h$. This allows syntactic dependencies to cancel, and charges each shared position once at this AND regardless of fan-out. Let $L$ count physical nodes reachable from the output, including literal leaves. If all unused input terminals are charged too, add at most $N$ nodes to the upper bounds. A single final complement can be chosen by the designer. If arbitrary internal negations are permitted, AND can be eliminated by De Morgan at constant cost per binary gate and the overlap constraint alone becomes vacuous.

## Lower bound after any redesign

Pin $`(a,b,c)=(0,1,0)`$ or, if the answer gate is complemented, $`(1,0,1)`$. In both cases the uncomplemented root computes $I$ on **all** data assignments. All pins are constants, including the wiring. No copies are identified and no mixed value is used. Essential sets can only shrink.

The prior [semantic disjointness bound](https://github.com/amcnamara/research-complexity/blob/ea3c0f8e56da0dfd10b51af12104b95e97b1bda4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-partitions/reads.md#consequence-for-semantic-disjointness) gives $`2^{\gamma n}`$ nodes for every zero-overlap representation of $I$, for some absolute $`\gamma\gt0`$ and all sufficiently large members. We use this earlier candidate as a mathematical input, with its hand proof and verification limits. Its negative-literal reduction uses disjoint **essential** supports. A lower bound only for syntactic DNNF would be insufficient. Decreasing $`\gamma`$ absorbs a quadratic change when grouping unbounded OR inputs.

Apply [the conditioning bound (3) and (4)](conversion.md#counting-the-actual-residual-functions) on the $n$ surviving sites. Even if sites are discarded as soon as their settings are irrelevant to the next child, the maximum simultaneous number $B$ of pinned sites must satisfy

```math
 2^{\gamma n}\le 5L\sum_{j=0}^{B}2^j\binom nj,
 \qquad \log_2 L+B=\Omega(n).
 \qquad (2)
```

For the second assertion take a sufficiently small constant $`\delta\gt0`$ with $`\delta\log_2(2e/\delta)\lt\gamma/2`$. If $`B\le\delta n`$, the sum has log at most $`\gamma n/2`$ by the binomial estimate. Otherwise $B$ itself is linear. This argument counts pin **locations and values**.

In particular some physical path has linearly many distinct common positions for subexponential size. They can all be simultaneously present, including any partial split at the final gate of this path. If always dropping irrelevant settings, each earlier site has remained essential at every subsequently entered gate from the time it was last set. For $`h=o(n)`$, even before the final local split there are linearly many such sites. This assertion concerns a conditioning path, which need not be an accepting trace on one input.

Let $A$ be the AND-depth, $P$ the number of overlapping physical ANDs, $U$ the sum of the sizes of their intersections, and $W$ the maximum sum along a path. All of these except $B$ may be measured on the original unpinned circuit. By acyclicity,

```math
 B\le W\le\min\{hA,U\},\qquad U\le hP .
 \qquad (3)
```

Thus neither counting just a reused gate once nor permitting a completely different implementation evades the physical aggregate cost. At zero overlap the prior exponential lower bound applies directly.

There is also an independent lower bound on AND-depth. Take an accepting trace at $`x=0`$ of the pinned circuit, choosing one true OR child and both AND children, unfolding occurrences. It has at most $`2^A`$ leaves. Its negative literals must meet every edge of the first path, since otherwise occupying both endpoints of an uncovered edge leaves the trace true. The path has a matching of size $`n/2`$, hence $`A\ge\log_2(n/2)`$. This is a depth argument only. It never charges the unfolding to physical size.

## Matching constructions

For $`h=1`$ let $F$ initially be true. Process each pair $ij$ by replacing the output pointer with

```math
 (F\land\neg x_i)\lor(F\land\neg x_j).
 \qquad (4)
```

The two ANDs receive the **same physical** prefix gate. Each shares at most one position, even syntactically. By distributivity the new gate conjoins the next clause. This costs three internal gates and two levels per record. It is the skew CNF construction of [Balaji, Krebs and Limaye, Lemma 17](https://eccc.weizmann.ac.il/report/2014/183/download/#page=9). Expanding both references to separate copies at every step would give an exponential recurrence. We make no formula lower-bound inference from that recurrence.

For $`2\le h\le n`$, divide each path into consecutive blocks of at most $`h-1`$ edges. A block contains at most $h$ distinct sites. Compute each independent-set test in parallel by a balanced binary division of its **vertices**. Keep four gates for the prescribed occupancies of the first and last site of an interval. For a singleton use the prescribed literal if both agree and false otherwise. At a join, for each required pair of outer bits OR the products of the corresponding child gates over the three compatible pairs of inner bits, excluding two occupied adjacent sites. The two child intervals are disjoint. This costs constant work per tree node and constant depth per level. Finally OR the four outer choices. Thus every block uses linear size, logarithmic depth and zero overlap.

Conjoin the $`2\lceil(n-1)/(h-1)\rceil`$ block outputs in sequence. Adjacent blocks can share a boundary vertex and the two paths share all sites. At each join the new block itself uses at most $h$ sites, so the overlap is within budget. There are $`O(n/h)`$ such gates. Their total intersection size is $`O(n)`$. The number of vertices counted over blocks is linear. At $`h=n`$ just one overlapping AND suffices.

In either construction make $`\neg I`$ by an OR over the offending pairs $`x_i\land x_j`$. With a balanced OR this costs linear size, logarithmic depth and zero overlap. Assemble (1) using two disjoint ANDs and one OR. This chooses $b$ on mixed inputs. The alternative rule choosing $a$ there first uses $`I\land[a=c]`$ as the selector. Even if a final AND with a colour entry then shares that entry, the intersection is at most one. To implement the complement of the selector use $`\neg I\lor[a\ne c]`$ with separate constant-size equality tests. Either completion obeys the bounds. No lower bound assumes either choice.

## Varying the printed names

With all alternating orders allowed, one common uniform polynomial-size circuit still suffices at $`h=1`$. At record $r$, let $`H_{ri}`$ test whether either of its two printed predecessor names denotes site $i$. Equality to a fixed name uses disjoint literals at ANDs, then OR the two tests. Update the prefix to

```math
 \bigvee_{i=1}^n \big((F\land\neg x_i)\land H_{ri}\big).
```

The first AND shares at most the data position. The second uses fresh name positions of this record. All $`H_{ri}`$ can be prepared in parallel. An offending pair can be tested by separately selecting the occupied site indicated by each name, then testing both. To avoid intersecting two large selectors, use an OR over possible ordered pairs $`i\ne j`$ of the conjunction of both name equalities and $`x_i,x_j`$. These positions are pairwise disjoint across the four factors. OR over records to compute $`\neg I`$. This gives the straightforward bound $`O(n^3\log n)`$ with binary depth $`O(n\log n)`$, or $`O(n+\log n)`$ depth with unbounded OR. Equivalently process a second prefix for the negative decision by testing the two names of a single record in succession with positive literals and the same update pattern, then OR the answers for the different records. This improves size to $`O(n^2\log n)`$ without increasing depth. The record layout is fixed by length. For unused lengths choose constants. On every input the circuit is total.

The lower bounds still apply by fixing the orders. The matching table above is for the fixed-order family. There is no assumption that one can efficiently locate particular hard orders.

## Full promise and transfer

Every full separator restricts to these prints. In particular (2) and (3) apply for every choice of off-promise answers. With the [padding convention](https://github.com/amcnamara/research-complexity/blob/ea3c0f8e56da0dfd10b51af12104b95e97b1bda4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-partitions/face.md#the-cheap-rule) the same lower bounds apply for every fixed locality at least two and all sufficiently large vertex lengths, with $`n=\Theta(m)=\Theta_K(N/\log N)`$. Pad from the largest admissible multiple of 24 and reprint indices at their actual widths.

Conversely every acyclic literal-labelled nondeterministic branching program on the print gives an overlap-one circuit. From each vertex OR over arcs the AND of its literal and the already built destination value, using constants for unconditional arcs and terminal values. Each physical vertex and arc is paid once. Size is linear in vertices plus arcs. The AND-depth is at most the longest path, with total depth at most that length times $`1+\lceil\log_2\max(2,\Delta)\rceil`$ for binary OR and maximum outdegree $`\Delta`$. In particular a binary AND/OR/NOT formula of size $s$ gives cost $`O(s)`$ in size and depth. Use negation normal form, series composition at AND and parallel alternatives at OR with fresh starts and ends, making a linear-size acyclic program of outdegree at most two. For an ordinary binary AND/OR/NOT circuit of depth $d$, unfolding to a formula then gives $`O(2^d)`$ after pushing negations to the leaves. These are sufficient conversions even on the full promise. Polynomial size without a depth or program bound supplies no polynomial estimate by this argument.

For example the ordinary balanced formula on the fixed-order face has logarithmic depth. Any conversion to polynomial size and overlap one that also preserved sublinear depth on all subfamilies would contradict (2). Allowing linear depth makes the conversion possible here. Likewise conditioning cannot universally yield polynomial zero-overlap size even from linear-size overlap-one circuits. The exponential number of residual cases concerns the conversion. The original small circuit does not compute them separately. We infer neither an unrestricted size lower bound nor a polynomial-size overlap-one separator on the full promise.
