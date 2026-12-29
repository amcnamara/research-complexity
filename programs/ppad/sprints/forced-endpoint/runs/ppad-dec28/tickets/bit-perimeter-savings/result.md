# A larger correction population survives arbitrary graph redesign

TOPOLOGY · [Alternative obligation](../../../../../../OBLIGATIONS.md) · Candidate

**No family of graphs can guarantee $`O(S^2/(\log S)^2)`$ corrected answers on every promised layout.** In the [possibly empty named box model](https://github.com/amcnamara/research-complexity/blob/17733124413d2f05e74aa6a707547cc5578e0124/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-logarithmic-raw/result.md#promise-and-accounting), take logarithmic setup plus raw label access and constant additional verification of a proposed flip. Give a separate pure supplied face with its box's port parity and neither global count. If $e$ bounds the number of distinct answers requiring a flip on every mixed input, then

```math
e=\Omega\!\left(\frac{S^2}{(\log S)^{3/2}(\log\log S)^2}\right). \qquad (1)
```

The lower bound allows a separate unique word for each answer, hence also applies when all corrected answers must use the same word on a given board. It holds without a supply, with all full triangles of literal southwest colour zero, and even on [short circuits accessed by labels](access.md). The known single-word upper bound is $`O(S^2/\log S)`$. The optimal order between the bounds remains open.

[Placement](packing.md) · [Forced observations](forcing.md) · [Likelihood estimates](comparison.md) · [Access and scope](access.md) · [Evidence](evidence.md)

## Promise

Tile the $`2tS`$ by $`tS`$ rectangle with boxes of side $S$, a multiple of $`36`$. Take southwest to northeast diagonals in all unit squares. Exterior colours are $2$ except for $`0,1`$ at $`(tS-1,0),(tS,0)`$. A full triangle has three distinct colours. The cyclic counterclockwise orders $`012,102`$ have signs $`+1,-1`$. Summing oriented $`01`$ edges minus $`10`$ edges around the triangles cancels interior edges. Thus the signed number of full triangles in a box equals its number of entrances less its number of exits, reading $`01,10`$ counterclockwise on the box boundary. Call this the charge.

* Each box has at most three ports, counting both directions and the exterior. Every box with a full triangle has nonzero charge. Charges of occupied boxes agree in sign within each half. Only one named box $X$ may have a mixed triple. It may instead have one entrance and one exit and be empty.
* Write $z$ for the right charge, so the left charge is $`1-z`$. Red means $`z\gt 0`$, blue means $`z\le 0`$. The supplied datum is a full triangle and the parity of its box's port count. We use the same triangle in a separate pure box of odd parity throughout. No list, occupation bit for $X$, global full count or global cancellation count is available.
* Allow any finite [mutual proposal graph](../../../../../../CONTROL.md) with a source naming itself as predecessor and a different mutual successor. Loops contribute both incidences. Every other vertex with exactly one incidence is an answer. At each answer the initial vote XOR existence of an accepting flip word must be the decision. At most one word may accept there. Correctness applies also on inputs without a mixed triple. Count distinct physical answers on **all** components, even if many use the same word.

Charge all label reads by deterministic exact procedures. We may pad an upper bound $`p=\Theta(\log S)`$ to cover setup plus the complete check of the source or of any specified raw answer including its vote. Allow at most $`r=O(1)`$ additional reads to verify a specified word there. Take integers $`1\le r\le p`$. Setup includes the cost of any input-dependent shared storage or width choices. Include the full proposal evaluations for both mutual incidences, hence the sign of an endpoint is known. Per-bit costs must be summed over all returned bits. Allow arbitrary finite processing and advice fixed by size, and reuse of the raw transcript. Charge nothing for locating an answer. All bounds are worst case on the promise. Randomization below only counts deterministic procedures.

## Three distributions inside the named box

Use $t=2$ with $X$ the left bottom seam box containing the inlet, $Y$ immediately east, $`A,B`$ above them respectively. Other boxes are blank. The [packing](packing.md#counting-sites) gives $`G=L^2`$ groups in $X$, each with $`H=k^6`$ sites, $`k=2^{\lfloor(\log_2 p)/2\rfloor}`$. Write $`J=GH`$. Write $`a=\log_2 k`$ and $`\ell=a+10`$. Each site has $`4^\ell`$ leaves. The group side denoted by $R$ in the packing calculation will no longer be needed. Here $R$ names the second control law. We work at sufficiently large $S$ so $`k\ge 2`$.

A charged site of value $s$ puts all of $s$ on one uniformly chosen leaf. Different charged sites choose independently. Tree loads are the sums of leaf values below each edge, including the neck. A load $x$ uses $`b+x`$ forward slots and $b$ reverse slots, out of $`2b`$ each. Conditional on loads choose independent uniform subsets in every bank, shared at both ends. Independently at every router match active inputs to outputs uniformly, saturating the smaller side. A balanced router thus uses a uniform bijection. At a leaf the incoming count less the outgoing count is its value. Every interior tree router is balanced.

Use two control laws. In each choose distinct groups uniformly without replacement and one uniform site independently within each chosen group. Give the chosen sites the following values, leaving all others zero.

| Law | Sites of value $`+k`$ | Sites of value $`-(k-1)`$ | Net |
|---|---|---|---|
| $P$ | $1$ | $1$ | $1$ |
| $R$ | $k$ | $`k+1`$ | $1$ |

For each chosen group, send its signed value from the southeast pin group north to its row then west to it. Sum the contributions on each step to get the group adjacency loads. Negative values simply reduce the forward count. A path of length zero is allowed. At every assembly the net received including the pin equals the neck load. All assemblies are balanced. Group adjacency loads have magnitude at most $`2k^2`$ and tree loads at most $k$, well within capacity.

In the reference law $Q$ choose a uniform perfect pairing of sites separately in each group. Independently per pair choose magnitude $k$ or $`k-1`$ fairly and assign opposite signs in a fair order. Within each group condition on every tree load at or above site level having magnitude at most a quarter of its edge parameter. This has [overwhelming probability](comparison.md#conditioning-the-pairs) even given any one site's value. Groups remain independent. Every neck and intergroup load is zero. All assemblies are balanced except that the pin assembly has one extra input. It leaves a uniformly random input unmatched.

On all three laws the lower charge is $`+1`$ in $X$ and $Y$ is empty. The upper boxes will supply [independent completions](forcing.md#the-auxiliary-top). Use the auxiliary empty top for taking raw transcripts. For this comparison every answer on either control law initially votes blue, and

```math
\mathbb E_Q[\#\text{ raw blue answers}]\le 2e . \qquad (2)
```

For the short-circuit restriction replace $`2e`$ by $`4e`$ in (2). These facts follow by [replay on legal layouts](forcing.md#the-auxiliary-top). In particular we never impose correctness off promise.

## Why signs give a gain

Record a physical answer name and its whole setup and raw transcript, refining each label by the at most four underlying router records of the [fixed placement](packing.md#a-rectangular-router). Include the name in $`\tau`$. The algorithm sees just the labels. For each name the refined transcripts are disjoint and determine the signed incidence $`\sigma_\tau`$ at an answer, incoming minus outgoing. Use all possible names over setups at the fixed size, with unused names contributing zero. Include width in the name if necessary. This is finite even with variable widths.

Consider only blue raw answer transcripts possible under $P$ or $R$. Two facts drive the estimate.

1. Every such transcript forces at least one particular site to be charged. Otherwise the observations can be matched on layouts with a free choice of [permutation, deletion or return](forcing.md#the-detour). No unambiguous flip test can distinguish them within its additional budget.
2. For each such transcript we have the [signed probability estimate](comparison.md#cancelling-one-observed-charge), uniformly in the name, width and transcript, for some absolute $C$.

```math
\left|P(\tau)-\frac{R(\tau)}{k}\right|\le \frac{C}{kJ}\, Q(\tau). \qquad (3)
```

In brief, a single forced positive site is $k$ times as frequent under $R$ as under $P$. The corresponding ratio for a negative site is $`k+1`$. Distant groups change the likelihood by only $`O(1/k)`$ relatively. Two observed charged groups are sufficiently rare. The dense law compares with any fixed set of observed charges at a cost exponential only in their number.

In any finite source-valid graph the sum of incoming minus outgoing is zero. The source contributes $`-1`$, all internal vertices and isolates contribute zero, and every remaining answer contributes a unit sign. Thus the sum over answers is exactly one on every control, including the auxiliary top by replay. All these answers vote blue. Subtract the second expectation divided by $k$ from the first. By (2) and (3),

```math
1-\frac1k
=\sum_\tau \sigma_\tau\left(P(\tau)-\frac{R(\tau)}k\right)
\le \frac{C}{kJ}\sum_\tau Q(\tau)
\le \frac{2Ce}{kJ}.
```

For one name at most one transcript occurs on any sample of $Q$. This counts actual answer vertices, even if the graph shares all its data across components or abandons the geometric routes altogether. It follows that $`e=\Omega(kJ)`$. Substituting $`J=\Omega(S^2/(p^2(\log p)^2))`$ proves (1). The [finite summation](Signed.lean) is checked separately from the geometric and probability premises.
