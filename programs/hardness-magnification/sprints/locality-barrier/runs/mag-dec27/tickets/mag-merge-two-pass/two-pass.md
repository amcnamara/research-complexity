# One parity pass cannot prepare one bit per part

**Candidate lower bound.** Let $`N=2^n`$, $`s=n^2`$, $`B=\Theta(n^4\log n)`$ and $`L=N/B`$. A table is positive if its minimum circuit size is at most $s$. Count binary AND and OR, unary NOT and constant gates at unit cost, with inputs, fanout and output selection free. Require deterministic exact decision on all tables for sufficiently large $n$.

Take any two fixed partitions $`\mathcal A,\mathcal X`$ of the table positions, each with $`O(L)`$ parts of size at most $B$. Give the decoder and each second reader the entire first vector of part parities $`p=(\bigoplus_{i\in A}z_i)_{A\in\mathcal A}`$. Reader $`X\in\mathcal X`$ returns an arbitrary bit of $`z|_X`$ and $p$. All second readers act in parallel. Final decoding is unrestricted.

**This is impossible.** In particular it fails when each second reader compares its part to a reference chosen using all of $p$ and returns a mismatch flag. The proof allows a different truth table for every reader and first record. It also allows the following extra information.

* Give all second readers and the decoder the raw values outside a fixed set $U$, for free. For every fixed $`\delta\gt0`$, impossibility still holds if $`|U|\ge(1/2+\delta)N`$.
* Thus augmenting the two passes with additional raw reads that supply arbitrary common information before the second pass requires touching at least $`(1/2-o(1))N`$ positions again. This gives $`(5/2-o(1))N`$ raw pins when both full passes are charged. It assumes fixed additional positions and no feedback from second readers. The bound does not address arbitrary sequential readers.

## Why use the exact threshold?

Write $C$ for minimum paid size. Let $F$ ignore address coordinate $v$ and have $`C(F)=s`$. Every nonempty modification confined to $`v=0`$ is negative. Indeed the new function depends on $v$. Fixing $`v=1`$ recovers the old function on the remaining inputs. That restriction costs exactly $s$ since an implementation extends by ignoring $v$, and restricting a circuit to a nonconstant function cannot increase size. In the new function at least one gate directly reads $v$ since a raw output would have constant or unchanged cofactor. Fixing deletes such a gate. Propagate constants, bypass gates reduced to inputs and delete dead gates. No new constant gate is needed at a nonconstant output. This proves the strict change of label.

We will choose many positive tables at this threshold, using one fixed $v$ and polynomially many first records. At any one of those records a positive table constrains the responses to single and double changes on untouched parts. Another positive table can make two such responses collide. No recovery of the table or of a witness is assumed.

## A large pool of twins

Let $m$ be the larger number of parts, so $`m=O(N/B)`$ and $`m\le 2^n`$. A twin is a pair of addresses differing only at $v$. We need both in $U$ and in different second parts. For each $v$ at least $`|U|-N/2\ge\delta N`$ twins lie in $U$. Summed over coordinates, at most $`N\log_2 B/2`$ cube edges are internal to second parts. Indeed a set of $k$ addresses spans at most $`k\log_2 k/2`$ edges by induction. Splitting into halves of sizes $`a\le b`$ adds at most $a$ cross edges, covered by binary entropy $`H_2(a/k)\ge 2a/k`$ by concavity, with the empty case immediate.

Choose $v$ with $`\Omega_\delta(N)`$ usable twins. The address without $v$ is called a context. Keep only contexts of weight within $`n^{2/3}`$ of $`(n-1)/2`$, losing $`o(N)`$ by the variance bound. On the remaining coordinates choose distinct $`w,y,u,x_1,\ldots,x_h`$ with

```math
 h=\left\lceil (41/20)\log_2 n\right\rceil .
```

Keep contexts with $`w=y=u=0`$ and all $`x_i=1`$. A uniform choice retains each eligible context with probability $`\Omega(2^{-h})`$ since each conditional probability is at least $`1/2-O(n^{-1/3}+h/n)`$. Color each second part independently red or blue. Keep a twin if its $`v=0`$ end is red and its $`v=1`$ end is blue, probability $`1/4`$. Hence there is a fixed choice with a pool of size $M$ satisfying

```math
 M=\Omega_\delta(N/n^{41/20}),\qquad
 m/M=O_\delta(1/(n^{39/20}\log n)). \qquad (1)
```

We keep writing $M$ after any fixed number of constant-fraction thinnings. Context $e$ has first parts $`a(e),b(e)`$ on its zero and one ends, respectively, and red second part $`X(e)`$ on the zero end. In each of these three maps a fiber has size at most $B$. Blue ends never occur in red parts. Call a set of contexts **even** if the edges $`a(e)b(e)`$ give even degrees in the first parts, including two incidences for a loop. Toggling both ends of every selected context preserves $p$ exactly for even sets.

## A common sequence of backgrounds

For every even set $S$ of at most $`1000n`$ pool contexts there are tables $`F_{j,S}`$ ignoring $v$, for the **same** stages $`0\le j\lt n^3`$ up to a common stopping stage. At each stage they agree on $`w=1`$ and on $`w=0`$ they are exactly the indicator of $S$ on contexts. Thus they have the same first vector $`p_j`$ and extra values outside $U$ at that stage. For each $S$ at least one stage has $`C(F_{j,S})=s`$. That stage may depend on $S$.

Here is the construction, adapting the [context-preserving substitutions](https://github.com/amcnamara/research-complexity/blob/43feca606369c015f639e56d6855897cc1965304/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-preprocess/cap.md#an-exact-cost-core). Start with $y$ on $`w=1`$. The initial size is $`o(s)`$ uniformly. Group the $`n-1`$ context bits into chunks of width at most $`\lfloor\log_2 n\rfloor`$. Build all equality tests per chunk by sharing binary prefixes at cost $`O(n)`$ per chunk including negations. Each selected context needs only $`O(n/\log n)`$ further gates, followed by an OR and the slice selection. This gives $`O(n^2/\log n)`$ including the empty indicator.

To add a positive conjunction indexed by $`I\subseteq[h]`$ of size $`\lfloor h/2\rfloor`$, successively substitute at the inputs

```math
 y\gets y\lor u,\qquad
 u\gets u\land x_i\quad(i\in I),\qquad
 u\gets u\lor w .
```

Each substitution costs at most one additional gate on a minimum circuit. On $`w=0`$ the condition $`y=u=0`$ is preserved by the first substitution, each middle step is identity when the required ones hold and cannot repair a missing one, and the last substitution is identity. On $`w=1`$, between conjunctions the function is $y$ OR the accumulated terms, independent of $u$. The final substitution sets the old $u$ to one there. All intermediate values on this slice are common to all $S$.

At $`w=1,y=0`$ different subfamilies have different endpoints by evaluation on the middle layer. Their log count is at least $`2^h/(h+1)`$, exceeding $`O(s\log(n+s))`$, the log count of size at most $s$ circuits by listing gate types, at most two predecessors per gate and an output. Choose one subfamily whose endpoint on this slice alone costs more than $s$, order it once and use this same sequence for all $S$. There are at most $`1+2^h(h+2)\lt n^3`$ stages. The first crossing of $s$ has size exactly $s$ for each $S$, as claimed.

Call a stage attained if it gives size exactly $s$ for some such $S$. At each attained $j$ fix one such set $`S_j`$ as a comparison. Let $`T_j=F_{j,\varnothing}`$. It need not itself be positive. Call the at most $`1000n`$ red parts touched by $`S_j`$ exceptional at $j$. At any other red part $X$, let $`f_{j,X}(R)`$ be the actual reader bit on the local word of $`T_j`$ with the zero ends of contexts in $R$ at $X$ toggled, with the common first vector and extra values for stage $j$. Evaluate the fixed truth tables even at formal input combinations. Unreachable entries can be filled arbitrarily since the contradictions below realize the words jointly. Call $R$ **blind** if its answer equals $`f_{j,X}(\varnothing)`$, and visible otherwise.

At a fixed attained stage, no nonempty union of blind choices, one per nonexceptional red part, can have even multiplicity at every $a$. Otherwise change just these zero ends at $`F_{j,S_j}`$. The first vector and extra information remain fixed. The second vector stays fixed by blindness, while the threshold argument makes the result negative. This restriction uses blindness relative to the comparison table only. Two visible choices on the same part have equal answers because the output is one bit.

## A short path fact

The following count specializes the weak rainbow walk method of [Hsieh, Kothari, Mohanty, Munhá Correia and Sudakov, Lemma 2.5](https://people.math.ethz.ch/~sudakovb/even-covers-edge-colored-graphs.pdf#page=5) to singleton edge colors. See also the endpoint comparison in the [proof of Theorem 1.7 of Keevash, Mubayi, Verstraëte and Sudakov](https://mathweb.ucsd.edu/~jverstra/rainbowturan.pdf#page=14). We apply the count to the subgraph of bad edges and give the details for multigraphs.

In an edge-colored multigraph on at most $`m\le 2^n`$ vertices, suppose at most $`\Delta`$ edges of any one color are incident to a vertex. A good edge has a path of length at most $`2n`$ between its endpoints avoiding its color. Loops are good by the empty path. At most $`4n\Delta m`$ edges are bad.

Indeed, if more edges were bad, the bad subgraph after iteratively deleting vertices of degree below $`4n\Delta`$ would have a nonempty remainder with at least this minimum degree. From a root take walks of length $n$ with distinct edge colors, allowing repeated vertices. There are at least $`(3n\Delta)^n`$ walks. Two walks ending at the same vertex must have identical color sets. Otherwise traversing one and returning on the other gives a closed walk with a color used just once. The remainder around its unique edge gives a path avoiding that color, contradicting badness. For one prescribed color set there are at most $`n!\Delta^n`$ walks from the root. Thus there are at most $`2^n n!\Delta^n\lt(3n\Delta)^n`$ walks, a contradiction. This proof needs only one unique color.

## Repeated first and red pairs

Suppose at least half the contexts are in cells $`(a,X)`$ of multiplicity at least two. Within each such cell make disjoint pairs of contexts, keeping $`\Omega(M)`$ pairs. Drop red parts with only one pair, losing at most $m$. Regard a pair $`\{e,d\}`$ as an edge $`b(e)b(d)`$ because the two $a$ incidences cancel. There are $`n^3+1`$ cycles of length at most $`2n+1`$ whose sets of red parts are disjoint **between** cycles. Indeed give edges individually distinct temporary colors and use the short path fact with $`\Delta=1`$ to find a cycle, allowing loops and parallel edges. Delete all pairs in the red parts used, at most $`(2n+1)B`$ per step. By (1) even after $`n^3`$ steps there remain more than $`4nm`$ edges.

Each cycle gives an even set of at most $`4n+2`$ contexts. Two cycles have a common stage of exact size $s$. Take a red part $X$ used by the first. In $X$ the two local words differ precisely by a nonempty subset of the disjoint pairs there, on the zero ends only. Toggling arbitrary subsets of the pairs available at $X$ in the original retained collection gives the same local cube from either word. There are at least four words since we kept at least two pairs. Every nonempty toggle from either base preserves all first parities and all other local words, and makes the table negative. Both base words therefore need singleton fibers for the same bit on this cube. That is impossible on more than two words.

## Few blind tests in the simple case

Otherwise retain the contexts alone in their $`(a,X)`$ cell. The map $`e\mapsto(a(e),X(e))`$ is injective. Fix any attained $j$ and omit exceptional red parts for the next estimates. There are at most $m$ blind singletons. Two at the same $a$ would give a forbidden union at distinct red parts.

For any subset $H$ of first parts, the number of red parts containing a blind pair with both $a$ endpoints in $H$ is at most $`|H|`$. Select one such pair per counted part. These edges on $H$ have no cycle, even of length two, since that would give a forbidden union using distinct red parts.

Consider a specified family of unordered test pairs within red parts, using at most $K$ contexts per part and at most $D$ partners per context, where $`1\le D\le K`$. The total number of blind test pairs is at most

```math
 4m\sqrt{KD}. \qquad (2)
```

Choose each first part in $H$ independently with probability $`p_*=1/\sqrt{KD}`$. At a red part with $r$ blind test pairs let $Z$ count those induced by $H$. Distinct local contexts have distinct $a$ values, so $`\mathbb E Z=r p_*^2\le1`$. Conditioned on one edge being induced, at most $`2D`$ other edges share an endpoint and each has conditional probability $`p_*`$. The rest retain probability $`p_*^2`$. Therefore

```math
 \mathbb E Z^2\le\mathbb E Z(1+2Dp_*+\mathbb E Z)\le4\mathbb E Z,\qquad
 \Pr[Z\gt0]\ge \mathbb E Z/4 .
```

The last inequality follows by Cauchy–Schwarz, including the zero case. Sum the probabilities over red parts and use $`\mathbb E|H|\le m p_*`$ to obtain (2). Neither estimate requires a uniform distribution of the pool over red parts.

[Blind.lean](Blind.lean) verifies the induced-color inequality from absence of parity cancellation by injecting all masks of one pair per counted part into their incidence vectors on $H$. It then proves (2) for $`0\lt p_*\le1`$ under the stated first and neighbor moment bounds. Concretely, each part has $`r p_*^2\le 1`$ and each pair has at most $`2/p_*`$ others sharing one endpoint. The formal second-moment step uses $`8Z\le Z^2+16\mathbf{1}_{Z\gt0}`$. The implication from the decision problem to absence of cancellation is by hand.

## How to activate the two local collisions

We construct a random even support independent of $j$. It has two intended targets $`X=X(d),X'=X(d')`$ with $`a(d)=a(d')`$ and $`X\ne X'`$. At $X$ we want the support to meet exactly one of the two local patterns

```math
 \{e\},\quad \{e,d\},\qquad e\ne d,\qquad X(e)=X(d). \qquad (3)
```

At $`X'`$ we want the analogous pattern with primes. At stage $j$ a trial succeeds if it has this geometry, both targets are nonexceptional and **both** choices at each target in (3) are visible. If a support with exact size $s$ at $j$ realizes these two local collisions, flip just the zero ends of $`d,d'`$. Their common $a$ preserves the first vector. Each target switches between two visible words, preserving its bit. The other answers stay fixed while the table becomes negative. We will arrange success at the eventual stage of the support.

Set $`D_0=\lceil\sqrt n\rceil`$. Divide contexts by their cell multiplicities $`(b,X)`$, light for at most $`D_0`$, heavy otherwise. Keep the larger class. The following trials use only the retained pool. In either trial, when a geometry condition fails, return the empty support and mark failure. For conflict estimates keep the originally sampled target names even on failure.

### Light cells

Use the multigraph with edge $`e=a(e)b(e)`$ of color $`X(e)`$. Each vertex sees at most $`D_0+1`$ edges of a color, by the two multiplicity bounds. Fix for each good edge a short path as above avoiding its color.

Choose $d$ uniformly in the pool, $`d'`$ uniformly among contexts with $`a(d')=a(d)`$ including $d$. Conditional on these, choose $`e,e'`$ independently uniformly in their respective red parts, allowing equality with the sampled context. Each of the four contexts is marginally uniform and the two sides are exchangeable.

Require distinct targets, distinct contexts within each target, good $`e,e'`$ and that each of their paths avoid the other target color too. Failure has probability $`O(nD_0m/M)`$. Indeed the target coincidence probability is at most $`m/M`$ since coincidence requires $`d=d'`$. Each same-context probability is at most $`m/M`$. Bad edges use the short path bound. Given $d,e$, the path for $e$ has at most $`2n`$ colors and each can occur at most once among the choices of $`d'`$. Averaging $`2n/|\{c:a(c)=a(d)\}|`$ over $d$ costs at most $`2nm/M`$. Exchangeability handles the other direction.

Use the symmetric difference of the two edge-plus-path sets. This is even, has at most $`4n+2`$ contexts and meets the targets exactly in $`\{e\},\{e'\}`$. Shared path edges can cancel without affecting these patterns.

For a fixed attained $j$, the probability of an exceptional target is $`O(nB/M)`$ and the probability of a blind singleton on a nonexceptional target is $`O(m/M)`$. To bound blind pairs, group red parts by their retained sizes in intervals $`[r,2r)`$ for powers of two $r$. Apply (2) to all local pairs in one group with $`K=D=2r`$. There are $`O(mr)`$ blind pairs, and each ordered pair has probability at most $`1/(Mr)`$. Total blind-pair probability is $`O(m\log(2B)/M)`$ per side.

### Heavy cells

Within each heavy cell $`(b,X)`$ take disjoint chunks of size $`k=2\lfloor D_0/2\rfloor`$, dropping a final incomplete chunk. This retains at least half. In each trial take an independent uniform perfect matching within every chunk. Regard a matched pair $`\{e,d\}`$ as an edge $`a(e)a(d)`$ of color $`X(e)=X(d)`$. Its two $b$ incidences cancel. This coloring has local degree one by injectivity of $`(a,X)`$. Conditional on the matching, fix short paths for good edges before choosing any targets.

Choose $`d,d'`$ as in the light case, and use their respective partners as $`e,e'`$. Conditional on the matching all four marginals are uniform, and each matched edge has the same chance of being chosen on either side. Require distinct targets, good matched edges and paths avoiding the other target color. The preceding geometry bound now costs $`O(nm/M)`$, using $`M/2`$ edges. In particular, given the matching and $d$, the first path is already fixed and the same bound on possible $`d'`$ applies.

Take the symmetric difference of the two edge-plus-path sets and include both contexts of every remaining edge. This is even, has at most $`8n+4`$ contexts and meets the targets exactly in $`\{e,d\},\{e',d'\}`$. Again the two paths need not be disjoint.

The exceptional and blind singleton estimates are unchanged. Before conditioning on the matching each ordered pair of distinct contexts in a chunk has probability $`1/(M(k-1))`$ on one side. Use (2) with $`K=B,D=k`$ on the family of all within-chunk pairs. The probability of a blind pair at a nonexceptional target is at most

```math
 \frac{8m\sqrt{Bk}}{M(k-1)}
 =O\!\left(\frac mM\sqrt{\frac Bk}\right)
 =O_\delta\!\left(\frac{n^{-1/5}}{\sqrt{\log n}}\right).
```

This use of the random matching concerns the distribution of tested pairs. The path estimate held for every matching.

## Choose the support before learning its cost

By (1) and the preceding bounds, for every fixed attained stage a trial fails with probability at most $`n^{-1/10}`$ for sufficiently large $n$. Take 64 independent trials, including new matchings in the heavy case. The probability that any attained stage has no success is at most $`n^3 n^{-64/10}=o(1)`$. No independence between stages is needed. All comparison sets $`S_j`$ were fixed before sampling.

Each intended target has unconditional probability at most $`B/M`$ at any specified red part. The chance that any intended target meets a red part touched by the support of **another** trial is at most $`2\cdot64^2(8n+4)B/M=o(1)`$ by independence between trials. Thus we can simultaneously avoid these conflicts and have a success at every attained stage.

Take the symmetric difference $S$ of the supports. It is even with $`|S|\le64(8n+4)\le1000n`$. It has some stage $j$ of cost exactly $s$ by the common sequence. At that stage take a successful trial. The two local patterns are unchanged in $S$ because other supports miss its targets. Thus the modification after (3) gives opposite decisions with identical records. This completes the lower bound in both cases.

The quantifier over stages is essential. One cannot assume a common threshold stage for all sparse supports or choose a convenient first record, including zero. The change that forces the contradiction is an actual negative table. No inference from counting assignments outside the decision slice is used.
