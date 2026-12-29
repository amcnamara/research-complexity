# A fixed depth obstruction for simultaneous reads and a one-bit test

GEOMETRY · Candidate for [alternative](../../../../../../OBLIGATIONS.md) · 29 December 2026 UTC

**Answer for arbitrary reads.** No fixed depth permits $`n\log^{O(1)} n`$ wires. Even the $n$ cyclic permutations of $n$ data bits require, for fixed $d\ge2$,

```math
W=\Omega_d\!\left(\frac{n^{1+1/(d-1)}}{(\log n)^{(d-2)/2}}\right).
```

Controls may encode **any** precomputed functions of the requested permutation. Data must be independent of them. Wires include every gate input and output connection, counted with multiplicity. The circuit may share gates arbitrarily, use constants and signed wires, and change its strategy with length. Depth $d$ here counts only AND and OR gates, each of unrestricted fan-in. This includes circuits counting every NOT in their depth, since negations can be moved to the wires for a lower bound. The lower bound is nonuniform. For the consequences for [fixed tile addresses](placement.md) and the construction with [wider addresses](expanded.md), the width $m$ of the original graph plays the role of the batch length.

**A different test.** For two $n$-bit words $X,Y$ suppose that a constant number of output bits must distinguish

```math
Y_i=X_{\pi(i)}\ \text{for every }i
\quad\text{from a single mismatch}.
```

Here $`\pi`$ ranges over the same cyclic permutations. Any rule on the output bits, even one depending on the permutation, is allowed in making this distinction. At depth two the wires are $`\Omega(n^2)`$. At every fixed $d\ge3$ they are

```math
W=\Omega_d\!\left(
\frac{n^{1+1/(2d-4)}}{(\log n)^{((d-1)^2-2)/(2d-4)}}
\right).
```

The constant can depend on the number of output bits. Neither proof needs exact answers on other inputs. The second result will apply to the code words of a constant-size patch, without requiring all read results as intermediate gates.

## Sensitivity budget

Write $`I(f)=\mathbb E_z\#\{i:f(z)\ne f(z^{(i)})\}`$ on independent uniform bits, where the superscript flips just bit $i$. Use the established [Boppana, Information Processing Letters 63 (1997), Corollary 7](https://www.sciencedirect.com/science/article/pii/S0020019097001312), bounding this quantity by $`2\lceil 10\log_2(4w)\rceil^{j-1}`$ for depth $j$ and width $w$ in the layered model. Only an absolute constant in the base matters. We have also inspected the formulation in [Rossman, introduction](https://www.math.toronto.edu/rossman/formulas.pdf#page=1). This is an external published theorem, without a new proof here.

We can take $`n\le W\le n^2`$ since all data are essential and the larger case is sufficient. For a bound on growing depth take $`d\le\log_2 n`$, the larger depths being unnecessary. For an individual gate at level $j$ (longest input path counting logic gates), possibly after identifying inputs, this gives

```math
I(g)\le 2 L^{j-1},\qquad L=C\log_2(2n)
```

with a universal $C$. To see that the normalization is harmless, represent both polarities of every gate by De Morgan duals. For a chosen output flatten chains of like gates, connecting directly to all first unlike gates or literals, deleting duplicate occurrences for this estimate. There are only polynomially many distinct connections. The remaining gates alternate. Place a gate according to its longest reverse distance from the output. All reverse paths to it have the same parity. Unary padding on skipped levels yields alternating layers, with input literals padded as needed, width polynomial in $n$ and no depth increase. This normalization is only for applying the theorem. All cost accounting uses the original diagram. A polynomial number of extra gates for testing one marked gate below is also covered by increasing $C$. The [Cslib Frontier comparison](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/Unbounded/AverageSensitivity.html) records a Lean result on bounded-depth influence with free negations. The present proof uses the published theorem directly and does not import that library.

## All outputs

Fix a diagram. A level-one gate on $k$ distinct data inputs has, for **every** fixed control setting, sensitivity in each of those directions bounded by $`2^{1-k}`$. It is constant or a conjunction or disjunction of literals. Ignore constants and contradictory terms. Thus it has a single vector of upper bounds, independent of the controls, of total mass at most $`k2^{1-k}\le1`$. A raw literal has the same unit budget.

Mark all gates of levels $`2\le j\le d-1`$ with fan-in exceeding $`T_j=tL^{j-1}`$, where $t\ge1$. At a given shift and data word, assign each data flip that changes a marked gate to one such gate. A shift requests each data bit at exactly one output. Per shift, the expected number thus accounted for is at most

```math
\sum_{j=2}^{d-1} (W/T_j)2L^{j-1}\le 2(d-2)W/t.
```

For a remaining flip the appropriate output changes. Trace a changed input of its gate backwards. This always exists because a gate on an unchanged tuple cannot change. No marked gate is encountered. Stop at a raw literal or a level-one gate. Each output root with fan-in $k$ has at most $`k\prod_{j=2}^{d-1}T_j`$ such terminal paths by direct branching, including skipped levels. The roots are distinct since a permutation of independent data bits cannot identify two outputs, even up to sign. An output at a raw literal can be charged to its output port. An output root used by other roots is counted once at the start and is subject to the ordinary marking rule internally. Thus the total path count is at most $`W\prod T_j`$.

For a **fixed** path the required data coordinate runs through all positions once as the shift varies. Summing the probability of change at its terminal over shifts therefore costs at most one, by the control-independent unit budget. A union bound suffices, with no need to assign disjoint paths. There are $n$ required changes per shift. Summing over shifts and dividing by $n$ gives

```math
n \le 2(d-2)W/t + (W/n)t^{d-2}L^{(d-1)(d-2)/2}.
```

Take $`t=n^{1/(d-1)}L^{-(d-2)/2}`$. The bound is $`W\ge nt/(2d-3)`$, automatic from $W\ge n$ if $t\lt1$. In particular $W\ge n^2$ at depth two within the model. Depth one cannot even switch between two different data projections at one output.

### Repetition and cost

Binary address fields, their decoding, fan-out to every trial, unused trials and fallback paths are all covered. Fixing the controls is for analysis only. The same physical graph must realize all shifts. Even free extra controls computed from the names cannot reduce the wire lower bound. The argument does not restrict a gate to passing a data value unchanged.

For a mixed batch use the first half of the ports for cyclic shifts of equally many data bits and make every remaining port request the very same destination. Retaining the first half of the outputs proves the same asymptotic bound, even when every batch contains large repetition. If **all** names are promised equal, one decoder on the first name and one broadcast suffice with $`O(n\log n)`$ wires in constant depth, including a direct binary-name test for each position. One can give all remaining name bits their own unused buffer. The lower bound needs a sufficiently rich family of simultaneous requests.

## A single comparison, without requesting the vector

Use controls for a cyclic shift $`\pi`$. Fix one shift, draw $z$ uniformly, and consider each $i$ with $`j=\pi(i)`$. At setting $A$ use $`X=z,\ Y_k=z_{\pi(k)}`$. At $B$ flip just $`X_j`$. At $C'$ additionally flip $`Y_i`$. Thus $A$ and $C'$ are neighbours in the $n$-bit cube of **equal** inputs. The test requires different output vectors at $A$ and $B$. It need not output the same vector at $A$ and $C'$.

Mark all $b$ output gates (add unary gates for raw terminals), and all gates of levels $`2\le l\le d-1`$ of fan-in greater than $`T_l=t L^l`$, $t\ge1$. An output used internally remains marked. We account for the $n$ experiments per shift as follows.

**An index at a marked gate.** Order its input ports once. The controlling value of OR is one, of AND zero. Record the first port at that value, or a null symbol if none. On the diagonal of equal inputs this index is a function of $z$. The expected number of changes of the index over the $n$ paired flips is at most $`4L^l`$ for a gate of level $l$. To prove it, colour each symbol independently by a fair bit. For any fixed colouring the colour of the index is computed by OR over the chosen symbols of the tests for equality to that symbol. Each test is an AND of the port's controlling predicate and the negations for all earlier ports, with the obvious null case. This costs at most quadratic extra wires and depth at most $l+1$ on the diagonal. Hence its total influence is at most $`2L^l`$. Averaging over colourings detects exactly half the changes. The random bits are only a counting device. They are absent from the circuit.

Consequently experiments where any marked index changes from $A$ to $C'$ cost in expectation at most

```math
4bL^d+4(d-2)W/t
```

per shift. Recording only the value of the gate would fail. For example $`X_j\lor\neg Y_i`$ on its matched pair stays true on the diagonal, yet switching just $`X_j`$ from one to zero can make it false.

**The same child changes twice.** In any remaining experiment take the first marked gate in topological order whose value changes from $A$ to $B$. It exists by marking all outputs. Every earlier marked gate is constant across all three settings because the index determines the value. At this first changing gate there is one input port whose bit at $A$ equals its bit at $C'$ and differs at $B$.

* With a non-null index, use the indexed port. It is controlling at both ends and cannot be controlling in the middle.
* With a null index, every input is non-controlling at both ends. Take a port which is controlling in the middle.

The predecessor $v$ of this port is unmarked. Signs do not affect changes. Following changes backwards separately on $A,B$ and $B,C'$ gives two paths from the **same** $v$ to raw literals or to level-one gates. Stop when reaching such a terminal. No earlier marked gate is available on either path. For an unmarked vertex $v$ below level $d$ let $`P(v)`$ be the list of all possible such terminal paths with marked gates deleted, using only the original diagram. The list is independent of the shift and the assignment. Count its ordered pairs once per $v$, even if many marked successors share that $v$. The two paths can coincide.

**Cost of an ordered pair.** Let $k,h$ be the respective numbers of distinct data variables in the two terminals, before identifying the two words. A raw data literal has count one. If either count is zero the pair contributes nothing. The first must read $`X_j`$, the second $`Y_i`$. Every ordered pair of positions $j,i$ determines the shift and the experiment index, so there are at most $kh$ candidates over all shifts.

At each setting an individual address in $z$ is represented by at most two distinct data variables. Thus any prescribed simultaneous values of the first terminal's variables have probability at most $`2^{-\lceil k/2\rceil}`$, including at the single mismatch, since the signs of the flips are fixed. A change of a bottom AND requires its all-true pattern at one endpoint of the change, and OR requires its all-false pattern. A raw literal also satisfies the resulting bound. Thus the first change has probability at most $`2^{1-k/2}`$, and the second at most $`2^{1-h/2}`$. Bound the joint probability by the geometric mean of the two upper bounds. **No independence of paths or events** is required. The total expected contribution of this pair, summed over all shifts, is at most

```math
2kh\,2^{-(k+h)/4}\le16,
```

using $`\max_{x\ge0}x2^{-x/4}=4/(e\ln2)`$.

**Number of possible pairs.** Write $`p_v=|P(v)|`$. The terminal vertices add $O(W)$ to the sum of squares, counting raw inputs actually used. An unmarked gate of level $l\ge2$ with $a$ input ports has $`p_v\le a\prod_{r=2}^{l-1}T_r`$ by branching. As $`a^2\le aT_l`$, the sum of squares at that level is at most $`WT_l(\prod_{r=2}^{l-1}T_r)^2`$. There is no unmarked predecessor of level $d$ of a marked gate. For $d\ge3$ the maximum factor is at $l=d-1$, giving

```math
\sum_v p_v^2 \le O\!\left(dW t^{2d-5} L^{(d-1)^2-2}\right).
```

Together, averaging over shifts gives

```math
n\le 4bL^d+4(d-2)W/t+
O\!\left((dW/n)t^{2d-5}L^{(d-1)^2-2}\right).
```

When $`4bL^d\le n/2`$, put $`t=(n/L^{(d-1)^2-2})^{1/(2d-4)}`$. This yields $`W=\Omega(nt/d)`$, also true when $t\lt1$. At depth two there are only terminal predecessors of marked gates, so $`n\le4bL^2+O(W/n)`$. These estimates prove the claims for fixed depth. At depth one the depth-two bound still applies. They also permit growing $b$ subject to the displayed condition.

### Depth consequence

For $`W\le n\log^{O(1)}n`$, set $`D=\sqrt{\log n/\log\log n}`$. The vector bound forces $`d\ge(\sqrt{2}-o(1))D`$. The constant-output comparison forces $`d\ge(1-o(1))D`$. Indeed below either threshold by a fixed fractional amount the corresponding $t$ grows as $`\exp(\Omega(\sqrt{\log n\,\log\log n}))`$ or faster, which dominates $d$ times any fixed power of the logarithm. In this range $`bL^d=n^{o(1)}`$ for fixed $b$. The explicit depth dependence in the sensitivity theorem is used here. These are necessary conditions, with no assertion of tightness.

## Comparison and checks

[Li, dissertation, Chapter 3, Theorem 70 and Section 3.5](https://knowledge.uchicago.edu/records/0djzx-7qg29) treats shifts with general gates and preprocessing, and discusses [Pippenger and Yao](https://doi.org/10.1137/0603041) for independent routing paths. The path bound $`dn^{1+1/d}`$ there uses the routing model. It cannot simply be assumed for a Boolean circuit that can mix bits. [Sergeev, v2, Theorem 3](https://arxiv.org/pdf/1905.10747v2#page=4) uses paths computing projections in monotone circuits. Here signed wires and internal functions that never equal a data projection are allowed. We use the smaller AND, OR, NOT basis relative to arbitrary gate functions, paying for possible mixing through total influence. [Koucký, Pudlák and Thérien, Theorem 1](https://iuuk.mff.cuni.cz/~koucky/papers/wires.pdf#page=3) separates linear gates from linear wires on explicit languages. This calculation targets the particular requests and the one-bit comparison directly.

Scoped, semantic and public searches covered shifts, permutation equality, bounded-depth sensitivity and sparse wires. The local semantic history warned of staleness. The offline academic snapshot was S2AG CS v2 of 10 November 2026, arXiv 316 through 25 December and Crossref to arXiv of July 2026. Citation queries for the Boppana, Pippenger–Yao and Koucký et al. DOIs gave 21, 4 and 5 citing records respectively, with no outgoing edges in that subset. The Sergeev arXiv identifier gave no citation edges. The comparison uses the indicated versions, without assuming complete coverage of other editions or claiming priority.

I previously constructed the [power overhead upper bound](../bit-layout-size/size.md) at `fb38b43bb3e34507fe11fd3ff4cc755fd9401aab`. My initial prediction used a cut at large fan-out plus average sensitivity and cyclic shifts. The fan-in cut and bottom-gate budget improve that estimate. I then predicted the paired-flip test with first controlling inputs before testing it. This is a candidate proof without independent review.

[Cut.lean](Cut.lean) checks that stable indices preserve the diagonal value, a change in the middle forces one child to change twice, and paths propagate to terminals given unchanged earlier cuts and the supplied child cones. In Lean 4.19.0 `#print axioms` gives `propext`, `Classical.choice` and `Quot.sound` for `first_change` and `same_child` and just `propext` for `earlier_cut` and `propagate`. The topological choice, application to the given diagram, averaging and size estimates are hand proofs.

[Finite tests](audit.py) cover 2400 directional changes in a shift circuit with shared nonlinear gates and 6400 experiments on two equality diagrams with varying cuts. In 1600 of the latter, all marked values stayed fixed on the paired flip but a controlling index changed. This falsifies the step that would use just marked values. For all 531441 ordered pairs of bottom conjunctions on two three-bit words the maximum joint charge over shifts was $18/8$.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-fixed-depth
python3 -B "$d/audit.py"
(cd lean && ~/.elan/bin/lean "../$d/Cut.lean")
node graph/github_math.cjs "$d/cuts.md"
```
