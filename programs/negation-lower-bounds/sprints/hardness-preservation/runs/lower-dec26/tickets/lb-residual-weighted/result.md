# Weighted thresholds cannot give a fixed exact K3 subtree with constant losing score

**RESIDUAL · candidate obstruction.** For every fixed number of bottom words and every fixed polynomial size bound, the two requirements in [the preceding model (21)](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/result.md#exact-model-and-conclusion) are incompatible at all sufficiently large lengths even with a separate nonnegative weighted threshold at each position of every high word. Weights, input orders, supports and overlaps can vary freely. Low words may use the whole positive computation.

Under the constant losing score assumption we find **one minimal winner and one maximal loser** at base score, ordered in the wrong direction by every actual high answer. The result rules out this form of local copy. It gives no increase in the negation lower bound.

## Model

Use the polynomial image predicate of [Kardeş v1, §3 before (3)](https://arxiv.org/pdf/2612.00464v1#page=6) with the scale in [Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$. Let $m$ be the least prime at least $`(\log n)^2(\log\log n)^3`$ with binary logarithms. Use the fixed $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`s=\lceil k/2\rceil`$. Identify a word $x$ with its set of ones in $`\mathbb F_m`$. The seed $h$ accepts if $x$ contains the image of $`1,\ldots,k`$ under some polynomial of degree below $c$ whose image on these arguments has cardinality at least $s$.

Take a full subtree with fixed $`B=2^\ell`$ bottom words and $`B-1`$ fresh words, each of length $m$. A single nonuniform positive binary DAG on the same $x$ supplies **all** words. Count each distinct AND or OR once with unrestricted sharing, fan-out, depth and redesign, total at most $`n^A`$ for fixed $A$. Constants and wires are free. Each leaf on word $y$ answers $`h(y)`$ and scores $`[|y|\ge s]`$. At each parent take majority of the two child answers and its own fresh answer, with score $`\max(0,s_1+s_2+s_3-1)`$ on their three scores. Call the root answer and score $T$ and $S$.

A high leaf scores one at $`x=\varnothing`$. Each position there is a constant or computes

```math
\left[\sum_{i\in\mathbb F_m} a_i [i\in x]\ge b\right],\qquad a_i\ge0. \qquad (23)
```

The weights may be real. This is a functional restriction on the supplied bits. All gates used to produce them still count toward the joint bound. For context, [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) gives polynomial-size positive circuits for weighted threshold functions. Removing zero weights and replacing unbounded fan-in by binary trees preserves polynomial size. Real weights on the finite cube also admit integer representations. For a nonconstant function first place the quota midway between the maximum losing and minimum winning sums, then approximate positive weights and quota by rationals within the resulting gap divided by $`2(m+1)`$ and clear denominators. The comparison below uses (23) directly.

## From a losing-score constraint to a contradiction

Suppose

```math
h(x)=0\ \Longrightarrow\ S(x)=S(\varnothing)=d . \qquad (24)
```

The auxiliary bit $`g=[S\gt d]`$ is increasing and $`g\le h`$ on the full cube. Its positive circuit uses the joint DAG plus $`O_B(ms)`$ gates to compute leaf scores by unary counting, then $`O_B(1)`$ gates to compute score thresholds up the tree. Scores never exceed the number of physical leaves. A positive threshold on a parent score is an OR over triples of child lower bounds reaching the threshold plus one in sum. This computation needs no seed answers.

Each high word has at least $s$ positions fixed to one since all supplied bits are increasing. Each high answer $`F_j`$ is therefore an increasing Boolean readout of at most $`m-s`$ slots (23). Apply [the comparison (9)–(11)](comparison.md) with $`\sigma=1/2`$ and $`t=2B-1`$, padding with dummy zero answers for the low leaves. It yields a winner and loser with $`g=0`$ and all high answers ordered. Shrink the winner to a minimal winner $`P_*`$ and enlarge the loser to a maximal loser $`N_*`$. Monotonicity on the former and (24) on the latter give

```math
\begin{aligned}
h(P_*)&=1,\qquad h(N_*)=0,\\[0pt]
S(P_*)&=S(N_*)=d,\qquad F_j(P_*)\le F_j(N_*)\quad\text{for all }j .
\end{aligned} \qquad (25)
```

At base score one can [replace all low answers by zero](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#applying-it-to-an-arbitrary-fixed-projected-subtree) without changing the root answer. Indeed every passing node has positive score. Any passing proof using a low leaf propagates a strict score increase above base up that path, since another input also passes at each majority and the other scores never decrease. At both words the root therefore equals the same increasing expression on the high answers alone. It follows that $`T(P_*)\le T(N_*)`$, excluding $`T=h`$ even for $`B=1`$.

## How the weighted case works

* Sort the inputs of each slot separately. [Summation by parts (10)](comparison.md) shows that increasing every prefix count cannot turn a one into a zero. The proof permits any slot with this property and any increasing Boolean readout. Only the application above uses actual seed leaves.
* The [dominant wire test (19)–(20)](dominant.md) shows why counting literal wires misses a possible obstruction. A slot can behave like its first input on sparse witnesses despite having a growing alternative threshold. Protect that input whenever it is necessary on sparse sets and sufficient on dense ones.
* A private deletion can then affect such a slot only in two exceptional situations. [Rich prefixes (1)–(2)](prefixes.md#a-rich-prefix-of-the-witness) are scarce by the Cartesian product incidence theorem applied to inverse affine maps. [Deficits (3)–(7)](prefixes.md#a-background-deficit-with-two-prescribed-hits) use the original random row for the deleted point and a uniform count over all possible preimages of the first point. This allows the sparse witness to depend on the entire background.
* [Counting and sampling (12)–(18)](comparison.md#which-positions-can-be-deleted) handle the other slots by increasing local tests. If almost all first positions remain protected at every fixed cutoff, a second cutoff makes the reserved errors vanish without shrinking the probability of successful local tests.
* Color sparse witnesses by all answers. A different witness of the same color can be used for each observer. One assignment of private deletions then gives the common pair. The [single-observer test (21)](dominant.md#the-single-observer-test-with-a-background) also fails for every nonempty collection of the selected rows. On the original unpadded samples, [a general increasing readout can pass with constant probability](dominant.md#why-the-background-matters-for-arbitrary-increasing-readouts). The corresponding rarity question for actual high leaves remains open.

## Boundary and next decision

The comparison is one-sided. It gives no conclusion for nonmonotone readouts. It also leaves open arbitrary positive gates supplying high words, a growing subtree and methods mixing different sources. In particular, this does not establish a recurrence for repeated overlapping restrictions in the residual obligation.

A next test is a position that checks whether the subgraph induced by $x$ in its own fixed graph has at least $b$ edges. Unary counting gives an actual positive binary implementation with $`O(m^4)`$ gates per position. Even two disjoint cliques of size $`r\ge2`$ with $`b=\binom r2`$ violate (9) for **every** order. Take the whole clique containing the latest of the $`2r`$ vertices and replace that vertex by any earlier vertex of the other clique. Prefix counts can only rise, but the answer falls. Take $r$ growing to leave the [bounded support case](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/result.md#which-full-support-words-are-excluded). This example refutes the order hypothesis alone. The missing step is a common comparison for high words using separately chosen graphs, or a construction exploiting their extra freedom.

See [checks and attribution](checks.md) for the formal scope, exact finite controls, dependencies and unresolved priority. This is a candidate hand argument with checked finite lemmas, pending independent review.
