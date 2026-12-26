# Tight orbit scale for a polynomial binary cut after averaging

Use [NATIVE's second control](https://github.com/amcnamara/research-complexity/blob/f3691831e66719323ca2eb97ddf28b868ff70fe5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/contrast.md#an-invariant-of-one-layer-that-separates-game-equivalent-graphs) with a choice of its allowed rows specified below. The gain here is an **upper bound on internal function orbits at polynomial binary size**. The game separation itself is supplied by the control.

**Claim.** We can choose these control instances so that for **every fixed** $`A\gt0`$ there is a deterministic polynomial positive binary cut with a gap of at least $`1-V^{-A}`$ between its two orbit means, and every gate has at most $`2^{O_A(V)}`$ translates as a Boolean function, eventually. One side has no errors. The lower bound [from (1) and (2)](transfer.md#the-cost-in-orbits-of-gate-functions) forces $`2^{\Omega(V)}`$ even when counting translates only on the pair. Thus this exponential scale is tight for the mean question, including at polynomial binary price. It is smaller than the [factorial cost](cost.md#copying-whole-circuits) of copying whole rooted binary circuits.

The cut uses a fixed coloring of names. Literal invariance of its output is **not asserted**. The last section identifies exactly which additional operation gives an invariant output.

## A choice of rows for the same control

Take the [independent uniform eight-element rows](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/controls.md#the-rows-and-their-parity) on $n$ positions, with $`2n`$ rows. We need the same expansion condition as there and a cycle bound. Consider the bipartite incidence graph of rows and positions.

Write $`C_r`$ for the number of simple cycles of length $`2r`$ in this graph. Count ordered lists of distinct rows and distinct positions. Each listed row must contain two particular positions, so independence gives
```math
\mathbb E C_r \le (2n)^r n^r\left(\frac{56}{n(n-1)}\right)^r\le 224^r,\qquad r\ge2.
```
Consequently $`\mathbb E\sum_{r\ge2}448^{-r}C_r\le1/2`$. Markov gives a probability at most $`1/4`$ that the weighted sum exceeds two. The supplied expansion estimate gives failure at most $`\sum_{s\ge1}8^{-s}=1/7`$. Choose rows satisfying expansion and the bound of two simultaneously.

Put $`g=\lfloor\log_{448}(\sqrt n)\rfloor`$. Omit one row of each cycle with $`r\le g`$ **only for selection of a dependence**. The number omitted is at most $`2\cdot448^g\le2\sqrt n`$. Eventually $`g\ge2`$, so any two retained rows intersect in at most one position. Given $A$, take $`p=448^{-(2A+3)}`$. The simple cycles still possible in the retained incidence graph have
```math
\sum_{r\gt g}p^r C_r
\le 2(448p)^{g+1}
\le 2n^{-(A+1)}
\le V^{-A},\qquad V=2048n , \qquad (10)
```
for all sufficiently large $n$. In (10) we even count long cycles of the original graph.

Take a maximal independent set within the retained rows, then extend it to the basis used for the **full** control. More than $n$ rows were retained, so there is a retained dependent row $j$. Its expression uses only retained basis rows. Let $D$ consist of $j$ and those rows in its expression. Use the cited control with the parity bit $t$ at $j$. On $D$ every part has 128 options, of parity zero except for $t$ at $j$. We keep all the control's other rows, marks, vertices and game guarantee. In particular $`V=2048n`$ and $`k=\lfloor n/8000\rfloor`$.

## A local parity identity

Each position occurs an even number of times on $D$. Pair its occurrences arbitrarily, once and for all. This gives a simple graph $J$ of degree eight on $D$, since no two of these rows share two positions. Its vertices are **known part numbers**, recoverable by the supplied degree marks. The graph $J$ is fixed nonuniform data.

Choose any one option $`a_i`$ in each part of $D$. For $`ij\in E(J)`$, write $`b_{ij}(a_i,a_j)`$ for nonadjacency in the input. This bit is the disagreement of the two options at precisely the shared position. Thus
```math
\bigoplus_{ij\in E(J)} b_{ij}(a_i,a_j)=t . \qquad (11)
```
Every position of every chosen option occurs exactly once in the sum. In particular changing a single option leaves the XOR on all its incident edges unchanged. We shall compute (11) without simultaneously ordering the options in each part.

## Resolving a forest of parts without choosing names

Temporarily color each vertex name independently and uniformly from $c$ colors, for a constant $`c\ge\binom{128}2/p`$. A part in $D$ is good if its colors are distinct. Use its minimum-color option. Bad parts occur independently, each with probability at most $p$. Reject if the graph induced in $J$ by bad parts has a cycle.

A cycle in that graph gives an alternating closed walk of rows and positions in the incidence graph. Adjacent steps there cannot backtrack, including at the join, since each occurrence at a row is paired just once. It contains a simple cycle using only bad rows. The rows on a fixed simple cycle of length $`2r`$ are all bad with probability at most $`p^r`$. Hence (10) bounds the rejection probability by $`V^{-A}`$. This calculation holds for any fixed labelling of the supplied instances.

On success the bad parts form a forest. For an edge from a child part $i$ to its parent $h$, the message at a possible parent option $v$ is the XOR of all disagreements inside the child subtree, all its edges to good options, and the edge to $v$. This bit is independent of every choice in the subtree. Indeed all edges incident to any varied vertex are counted, so the last observation after (11) applies. Root each component at the least part number. At a possible option $u$ of $i$ combine by XOR the following bits.

* Include $`b_{ih}(u,v)`$ if there is a parent.
* Include the disagreements of $u$ with the fixed good neighbours.
* Include the messages of all child parts evaluated at $u$.

OR over all options $u$ of $i$, gating by membership in the part. By induction they all give the same bit. This works also at an isolated bad root without a parent. Finally XOR the root bits and the disagreements on good-good edges. This returns $t$ by (11). Accept just at $`t=1`$.

For **every** coloring, on all relabellings with $`t=0`$ the result is zero. Averaging success over colorings and uniform relabellings with $`t=1`$ gives at least $`1-V^{-A}`$. Fix a coloring attaining at least this mean. The only randomness in the resulting comparison is the uniform relabelling after the circuit has been chosen.

## Accounting for the binary gates

Here are explicit implementation rules. Use ordinary Boolean circuits first.

* Read part membership by degrees. Goodness and the minimum-color selection are tests using individual names, their colors, and AND or OR over all possible names, one index at a time. For example, forbid a pair of distinct members with equal colors and test the absence of any smaller color in the part.
* The forest and its rooted edge directions use only the vector of good parts and the fixed graph $J$. For example compute reachability by repeated Boolean matrix products on bad part numbers. Test for a cycle by removing each edge and testing whether its ends remain connected. Determine the least number in each component and distances to it by bounded path lengths. All of this has polynomial size. All the internal bits are functions of the good-part vector, so an ordering of the **part numbers** is free of any vertex-name ordering.
* Unroll the recurrence for $`|D|`$ rounds for every oriented part edge and possible parent name, using the direction bits as guards. Start from zero. Leaves settle after one round and a vertex settles one round after its children. The bounded number of terms per option can be combined with ordinary constant-size Boolean gates. Good-neighbour contributions use OR over possible names gated by selection. The OR over child options is one further such fold. The final XOR uses only bits indexed by part numbers. In case of a cycle the rejection guard suffices. This is a finite polynomial circuit, with no enumeration of all option tuples across $D$.

A completed expression with a bounded number of individual name parameters is equivariant under color-preserving permutations, acting on the parameters as well. This follows from the implementation above since a fold over **all** names uses symmetric AND or OR, and the only other indices are fixed part numbers, colors or round numbers. In a binary chain implementing a fold, a partially computed gate needs at most one extra subset of names, the current prefix. Finish each fold before using its output as a value in another expression. In particular the XOR over incident edges runs over neighbours in $J$, **never over a label-dependent ordering of all options**. A partial gate fixes at most constantly many individual names, one coloring and a bounded number of prefix sets. Its orbit has size at most
```math
V^{O(1)} c^V 2^{O(V)} = 2^{O_A(V)} . \qquad (12)
```

Use the common weight $w$ from the supplied control. Take both polarities of ordinary gates, replace a negative edge input by the threshold of $w$ other present edges, and guard the output as in [the layer construction](layer.md#an-invariant-code-on-this-layer). This gives positive binary gates with exactly the required answers at that weight. Prefix counts cost at most $`O(N^3)`$ extra even with separate circuits for each missing coordinate.

For clarity, (12) holds even on the full cube for this implementation. Compute degree thresholds in vertex order and weight thresholds in lexicographic edge order. A prefix of the latter comprises the pairs with smaller endpoint below a cutoff and a partial star at the cutoff, with possibly one specified pair omitted. It is preserved by fixing the cutoffs and omitted endpoints and preserving a bounded number of intervals setwise. The binary prefix-count recurrence adds at most one current edge and the preceding prefix to the data required by an intermediate bit. Completed thresholds no longer require the prefix. The gate pairs produced by the two-polarity construction are still equivariant as pairs even where the two bits cease to be complementary. Swapping rails, applying a fixed Boolean expression, and folding AND or OR on either rail all commute with renaming. Hence intermediate gates still have the indicated stabilizers. This justifies (12) without any wiring action.

## Exact answers with one extra OR of many inputs

There is also an invariant-output version if a single large OR is allowed as a block. Require each part in $D$ to have 128 members. Check invariance of the XOR at each part under changing its option for every fixed choice of its neighbours. This is an invariant polynomial test by bounded degree, using at most ten named options at a time. Reject invalid parses. On valid parses all choices give the same (11) by changing one at a time. This extra guard fits (12) by nested universal folds. It is automatically true on the supplied graphs.

For each valid input the chance of a bad cycle under a fresh coloring is still at most $`V^{-A}`$, since it only uses the disjoint classes of the indicated sizes. Use $`N+1`$ independently sampled colorings. By $`2^N(V^{-A})^{N+1}\lt1`$ there is a fixed list such that every valid input has a successful coloring. OR their guarded answers on the layer and apply the same invariant extension off it. This computes an invariant bit on the cube with exact separation on the pair. All raw gates **below** the combining OR satisfy (12), and the full output orbit is one. One can equivalently OR the individually extended cuts, so the combining OR is the root and on the promise has orbit one as well.

One binary implementation of this last OR needs only $N$ extra paid gates. No bound like (12) has been shown for the intermediate values of that binary fold, which can use many different colorings jointly. The one-coloring result for **means** pays for and controls every binary gate.

## Checks and comparison

[The exhaustive finite test](forest.py) exercises equations (11) and the recurrence on an abstract pairing graph with six parts and seven edges. For every local parity vector it takes all option strings of those parities at the incident edges. It checks 16,384 complete choices and 128,768 cases of induced forests with all fixing choices outside. A subtree OR is checked to have identical bits from every admissible option. This test is independent of the control and supplies no evidence of large-instance game equivalence.

A closely related earlier separation is Eickmeyer and Grohe, [Theorem 4.2](https://arxiv.org/pdf/1107.3430#page=12). Their random binary relation gives ordered strings for choosing representatives, with a Boolean algebra in the structure for the parity test. The observation that random labels can defeat a counting comparison is established there. Here one fixed constant palette has orbit at most $`c^V`$, far too few colors to promise distinctness simultaneously in all parts under the collision bound. It suffices to remove cycles of unresolved parts using (10). The estimates concern a polynomial binary implementation, positive extension from one layer and the two actual orbit laws. No definability theorem for other instances follows.
