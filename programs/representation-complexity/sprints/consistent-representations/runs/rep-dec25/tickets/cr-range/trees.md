# A different tree for every summand

**COINS · cr-range · simulation · 26 December 2026 UTC · candidate.** A linear-size, strictly positive rational width-two train has exact compatible real squares with $`O(n^3)`$ expanded edges. Even a coarse pointwise approximation by a sum of nonnegative outputs of deterministic bottom-up weighted trees needs $`2^{\Omega(n^{1/3})}`$ summands or states. Each computation can choose its own labeled binary tree and its own unrestricted real scale factors. The proof forces a property of individual amplitudes in *any* small sum of squares, including the exact one.

## A necessary condition on the summands

Use [the positive train](probes.md#a-positive-source-with-a-product-restriction) at `91b847ce940647052b49b04bf423fcce10db7ebb` with $`s=128t`$ for integers $`t\ge5`$. Recall that $`k=8s^2`$ blocks contain $`b=24s+1`$ data bits each, $`n=2kb-1`$ includes all the interleaved switches, $`W=2^{b+1}`$, $`B=2^{2^b}`$ and $`\Lambda=B^{1/4}`$. Write $P$ for the source on all words. [The upper bound](absorb.md) at `0b3e0a672b325ed5fec7aa8cd90885e8a44298ee` includes the switches.

**Statement.** Take $`1\le m\le 2^t`$ functions $`H_j\ge0`$. For each $j$ independently choose any rooted binary tree on all bits. Suppose $`H_j`$ has ordinary matrix rank at most $`2^t`$ across every edge of its chosen tree. Require

```math
P/\Lambda\le Q=\sum_{j=1}^m H_j \le \Lambda P
\qquad\text{pointwise.} \qquad (7)
```

For one $j$, at each of at least $`4t`$ distinct edges of **its** tree, there are two fixed exterior assignments $`y_+,y_-`$ and at least $`2^{2t-4}`$ distinct assignments $x$ below the edge such that

* $`H_j(x,y_\pm)\ge Q(x,y_\pm)/m`$ on both inputs,
* the positive ratios $`H_j(x,y_+)/H_j(x,y_-)`$ are pairwise separated by a factor greater than $`B^2`$.

The assignments may depend on the edge. Only (7) on the slice pinning weak switches within blocks and strong switches between them is needed. This theorem assumes the per-term rank bound. The [common-tree version](probes.md#statement) instead allows arbitrary nonnegative groups provided their total has small ranks on that tree.

Take one term per explicit square. A total budget $`S\lt2^t`$ implies both hypotheses on number and rank, even if each compiled square uses a different tree. The [gate expansion](probes.md#statement) applies separately to each output sub-DAG, with sharing allowed. More generally one may use groups whenever each group's sum has such a tree. The claim concerns *large contributions* of the same term at both inputs. Its ratios cannot be discarded as artifacts of tiny terms.

## One input distribution for every tree

Pin the switches as above. Independently per block, toss a fair coin.

* In alignment mode give every data bit one common uniform sign.
* In probe mode choose a uniform probe index $p$ and a uniform perfect matching of the other $`b-1`$ indices. Give paired indices opposite signs. Use independent fair signs for the probe and for the orientation of each pair.

Choose a term $`H=H_j`$ with probability at least $`1/m\ge 2^{-t}`$ of the event $`G=\{H\ge Q/m\}`$. This is possible because those events cover every input. We now use only this term's tree. Choosing the distribution before the term avoids any union bound over trees or simultaneous alignment of their cuts.

### Few split blocks at each cut

Suppose a cut splits the data of $q$ blocks. Condition on the subset of these in alignment mode, of cardinality $a$, and fix everything except their common signs. There are $`2^a`$ equally likely completions. Keep the good ones in $G$. Form the square submatrix of $H$ by using their inside assignments as rows and their respective outside assignments as columns. Every sign being varied occurs on both sides.

The unperturbed product $`P_*`$ of [equation (2)](probes.md#a-positive-source-with-a-product-restriction) takes the same value $L$ on the diagonal. Off the diagonal at least one aligned block disagrees across the cut, reducing that block's value by a factor at most $`2 B^{-2W}`$. No other aligned block increases. Thus the diagonal entries of $H$ are at least $`L/(m\Lambda)`$, while its off-diagonal entries are at most $`4\Lambda L B^{-2W}`$ by $`0\le H\le Q`$. These bounds give strict row dominance since

```math
4m\Lambda^2\, 2^k B^{-2W}\lt 1 .
```

Indeed $`k+t+2\lt 2^b`$ and $`\Lambda^2=B^{1/2}`$. Consequently at most $`2^t`$ completions are good by the rank hypothesis. This use of $H$ requires no lower bound on off-diagonal contributions. Averaging over all fair alignment choices gives

```math
2^{-t}\le \Pr(G)\le 2^t\,\mathbb E\,2^{-a}
= 2^t(3/4)^q . \qquad (8)
```

Since $`(3/4)^3\lt1/2`$, we have $`q\lt6t`$ on **every** edge.

### Many probes survive on that tree

Use the [disjoint hull selection](probes.md#finding-many-useful-cuts-of-any-small-target) on this tree. Each hull is the minimal subtree joining the data leaves of its block. At most $`12t`$ hulls meet any vertex by (8) and degree at most three. Choosing a hull with deepest top vertex removes at most $`12t`$ intersecting hulls including itself, since all intersecting hulls still under consideration contain this vertex. Thus we can select $`10000t`$ disjoint hulls, as $`k/(12t)\ge10000t`$. This selection is fixed before sampling any particular input.

For each selected block descend toward its heavier child by block data count until the first edge with at most $`2b/3`$ of that block's leaves below. The inside count $h$ is at least $`b/3`$. The edge belongs to the hull. Call the block usable if it is in probe mode, its probe is outside this edge and at least $`4t`$ matching pairs are entirely inside. Conditional on the first two events the number $X$ of inside pairs satisfies

```math
\mathbb E X=\frac{\binom{h}{2}}{b-2}\ge s,\qquad X\le 12s .
```

Here $`h\ge 8s`$ and each inside pair is matched with probability $`1/(b-2)`$. The conditional probability of $`X\ge4t`$ is at least $`(s-4t)/(12s)\ge1/16`$ by bounding the mean from above on the two events. The unconditional usable probability is at least $`(1/2)(1/3)(1/16)=1/96`$.

The number $Z$ of usable blocks is a sum of independent indicators because the tree and cuts are fixed and all block draws are independent. Hence

```math
\Pr(Z\lt 6t)
\le 2^{6t}\mathbb E\,2^{-Z}
\le 2^{6t}(1-1/192)^{10000t}
\le 2^{6t}e^{-52t}\lt 2^{-t-1}. \qquad (9)
```

The good event may be arbitrarily correlated with $Z$. Still, (8) and (9) give $`\Pr(G,\ Z\ge 6t)\ge 2^{-t-1}`$. Fix modes, probes and matchings with at least $`6t`$ usable blocks and conditional good probability at least $`2^{-t-1}`$, by averaging. Keep $`6t`$ of these blocks and $`4t`$ inside pairs per retained block. Fix every other random sign or orientation except the retained probe signs, again by averaging without decreasing the conditional good probability.

### Many useful stages for the same term

Order the retained edges descendant first. No later block has any data inside the current edge. If it did, its connected hull, which contains its later edge outside this subtree, would meet the current hull. Treat the $`N=2^{4t}`$ orientations of the retained pairs in a block as rows and its probe as a sign. The row and sign at every stage are now independent and uniform under the remaining draw.

Apply [the fixed-futures counting lemma](probes.md#a-counting-lemma-for-fixed-futures) to $G$ with density parameter $`1/M`$ for $`M=2^{t+1}`$. Its proof needs only this density and the product structure. At most $`t+1`$ stages fail to have some common past and two fixed futures, one per probe sign, with at least $`N/(4M^2)=2^{2t-4}`$ common good rows. This leaves at least $`4t`$ successful stages. Every future choice is outside the current edge. The fixed past and the other pinned choices give identical inside assignments for corresponding rows across the two completions.

All nonprobe indices in the current block occur in opposite pairs, even the pairs whose orientations were fixed. Their $W$ offsets cancel. Thus $`r=\sum_{i\ne p}\sigma_i2^i`$ satisfies $`|r|\lt W/2`$, with distinct rows differing by at least two in $r$. The rest of the unperturbed product contributes a fixed exterior quotient $C$ for the two completions. The good inequalities still use $m$, so [equation (4)](probes.md#from-simultaneous-success-to-separated-ratios) bounds the ratio between $`CB^{2r}/(4m\Lambda^2)`$ and $`4m\Lambda^2 CB^{2r}`$. This gives separation greater than $`B^2`$ and proves the statement.

## Even unrelated lists of row functions at each cut fail

Here is a consequence **without a rank premise** or a fixed decomposition into groups. Use the same input distribution. Fix any set $G$ of probability at least $`2^{-t}`$, any tree, and any $Q$ between $`P/\Lambda`$ and $`\Lambda P`$. On **at least** $`4t`$ edges the following task is impossible. At one edge choose a list of $`2^t`$ arbitrary real functions of the exterior bits. For each inside assignment, select one function and scale it by any real number. Ask the resulting table $U$ to satisfy

```math
U(x,y)=a(x)\,b_{\ell(x)}(y),\quad
|U|\le BQ\ \text{everywhere},\quad
|U|\ge Q/2^t\ \text{on }G . \qquad (10)
```

Here “everywhere” can mean just the whole pinned slice. The selector, functions and scalings are free, even if computing any of them would be hard. There is **no** consistency requirement between edges, and the lower comparison off $G$ can vanish. No collection of $`2^t`$ such schemes, each on its own tree, can cover the inputs by success sets on which all its edges pass (10). One of the sets would have probability at least $`2^{-t}`$.

**Proof.** Call an edge crowded if $`q\ge6t`$. On such an edge replace $H$ in the alignment argument by $U$, using absolute values, with $m$ replaced by $`2^t`$. The off-diagonal estimate acquires a factor $B$. Dominance still holds since $`4\cdot 2^t\Lambda^2\,2^k B^{1-2W}\lt1`$. This contradicts (8) for **any** $U$ of rank at most $`2^t`$, in particular for (10). If at least $`4t`$ edges are crowded, we are done.

Otherwise discard blocks whose hull contains any crowded edge. No crowded edge is incident to a leaf. Each discarded hull must also contain a noncrowded edge adjacent to some crowded edge, by following its path to a block leaf. There are at most four adjacent edges per crowded edge and fewer than $`6t`$ hulls use each noncrowded edge. We discard fewer than $`96t^2`$ blocks. Among the others the vertex bound $`12t`$ still holds, and $`(k-96t^2)/(12t)\ge10000t`$. The remaining selection, fixing and counting argument works for the prescribed set $G$ verbatim. None of these steps uses any rank bound.

At each successful edge and on both completions of the common rows, $`|U|`$ lies between $`P_* /(2^t\Lambda)`$ and $`2B\Lambda P_*`$. Thus, repeating the ratio comparison for $`|U|`$, larger over smaller is at least

```math
\frac{B^4}{16\cdot 2^{2t}B^2\Lambda^4}
=\frac{B}{16\cdot 2^{2t}}\gt 1 .
```

At least $`2^{2t-4}\gt2^t`$ different labels are required, because a repeated label would give the same absolute ratio. This proves the claim.

## Consequences for small representations

**Deterministic bottom-up weighted trees.** At a leaf the bit determines a state and scalar. At an internal vertex the child states determine a state and a scalar. Multiply all the scalars and a final scalar depending on the root state. Rules can depend on the vertex and length, and a missing transition may give zero. This is the fixed-shape, site-dependent version of bottom-up determinism in [Pushing for Weighted Tree Automata, Section 2](https://arxiv.org/pdf/1702.00304#page=4). A subtree sends one state $`\ell(x)`$ and contributes a multiplier $`a(x)`$. The rest contributes $`b_{\ell(x)}(y)`$. Thus (10)'s form holds with one label per state. Taking absolute values or squaring the output preserves this form.

Consequently (7) is impossible for a sum of at most $`2^t`$ nonnegative outputs of such computations with at most $`2^t`$ states per edge, even with unrelated topologies, orders, transitions and coefficients. Take $`G_j=\{H_j\ge Q/m\}`$, and use $`U=H_j`$ for that scheme on each edge. The conclusion holds equally for the maximum in place of the sum, taking $`G_j`$ where that term wins. In particular a polynomial list of independent deterministic estimates of the scale cannot be used to bracket $P$ this way, regardless of how its eventual exact corrections are implemented. Since $`n=\Theta(t^3)`$, the lower bound is $`2^{\Omega(n^{1/3})}`$ along this family. Reachable states used in an explicit model need entries in the transition or leaf descriptions. No restriction on the precision of the entries is used.

**Cancellation in signed combinations.** Suppose $`V=\sum_{i=1}^l v_i`$ is any sum of vector-valued deterministic computations of that kind, with arbitrary output dimension and a *vector* at the root times the product of scalar weights. Allow signs throughout, $`l\le2^t`$, unrelated trees with at most $`2^t`$ states per edge, and $`Q=\lVert V\rVert_2^2`$ as in (7). Then somewhere on the pinned slice

```math
\max_i\lVert v_i\rVert_2\gt \sqrt{B/l}\sqrt Q .
```

Otherwise use $`U=l\lVert v_i\rVert_2^2`$ at each edge of the corresponding tree. It has the same row form because the inside multiplier scales the entire vector. The assumed bound gives $`U\le BQ`$. On every input at least one vector has norm at least $`\sqrt Q/l`$ by the triangle inequality, so for that vector $`U\ge Q/l\ge Q/2^t`$. These success sets would cover the slice, violating (10). This covers signed mixtures with bounded cancellation, including any fixed linear mixing of scalar outputs by absorbing its columns into the root vectors.

**Normwise sensitivity of unrestricted small squares.** For the term singled out by the first theorem, let $`H_j=\lVert V_j\rVert_2^2`$ describe its group of amplitudes. At one of its indicated cuts choose *any* real linear representation $`V_j(x,y)=D(y)u(x)`$ on a finite-dimensional register with an arbitrary fixed norm. Such a representation exists, for instance using inside gate values of the amplitudes. At a positive entry set

```math
\kappa(x,y)=\frac{\lVert D(y)\rVert\,\lVert u(x)\rVert}{\lVert V_j(x,y)\rVert_2}
\ge1 ,
```

with the induced operator norm. The squared output ratio is

```math
\frac{\lVert D(y_+)\rVert^2}{\lVert D(y_-)\rVert^2}
\left(\frac{\kappa(x,y_-)}{\kappa(x,y_+)}\right)^2 .
```

For all rows with $`\kappa\le\sqrt B`$ at **both** completions, largest over smallest ratio is at most $`B^2`$. At most one selected row can qualify. Even a menu of representations and norms chosen arbitrarily per cut needs at least $`2^{2t-4}`$ members to handle these rows, if the choice per row must work on both completions. This deduction is invariant under rechoosing bases. It measures arbitrary additive register errors relative to register norm, including directions that may never arise by changing an input. It gives no bit lower bound or instability claim for componentwise errors. A general exact circuit has no such norm constraint.

### Why a single accepting computation is different

A structured circuit with disjoint sum supports can select which internal product is active using bits on both sides of a cut. On the hard slice itself, one such circuit easily achieves the allowed distortion. For each block output $`B^{|z|}`$ instead of $`B^z+B^{-z}`$. The sign of $z$ is the majority sign since $b$ is odd and the offsets sum to less than $W$. For each of the two proposed signs, accumulate exact counts of positive data bits on a prefix tree and multiply by the local factors of $`B^z`$ or $`B^{-z}`$ respectively. The two contributions to any given count have disjoint supports by the last bit. Keep only final counts giving the proposed sign. Sum these disjoint alternatives and multiply across blocks. This costs $`O(kb^2)`$ edges. Its output $R$ satisfies

```math
R\le P_*\le P\le 2P_*\le 2^{k+1}R\lt\Lambda R .
```

Only the accepting sign selects the accumulated scale. Multiple candidates can remain live at an inside cut, violating the single-state hypothesis. Thus the proof distinguishes the models on the very inputs it uses. This control gives a coarse approximation on that slice alone. The exact upper bound for all words uses [the signed correction](absorb.md).

## Checks and limits

Use [the pinned Lean command](probes.md#verification-status) with [Dominance.lean](Dominance.lean). At trust zero, `good_count` and `alignment_bound` report only `propext`, `Classical.choice` and `Quot.sound`. They prove the good submatrix cardinality bound from given entry bounds and the powerset average in (8) from given conditional probabilities. [Probes.lean](Probes.lean) covers the fixed-futures inequality and the density gain. The matrix entries, probabilistic conditioning, hull selection, implementation and consequences above are hand arguments.

Run `python3 -B audit.py` here. [The finite replay](audit.py) checks the matching counts at the least inside size for $`t=5,6`$ by an integer recurrence, including the total number of perfect matchings and first moment. It also checks the constants in (8)–(9). The $432$ smaller tree cases use seed 7319, ten blocks of nine bits and pinned switches. Comparing paths with cut counts, discarding crowded hulls, selecting disjoint hulls and testing the order all passed. Of the $240$ cases with crowded cuts, $36$ retained at least one untouched block. The counting test exhausts $39203$ sets of density at least half on two stages of two rows and two signs each. A larger parity test passes with independent futures and fails with a requirement of identical futures, as expected. These tests do not enumerate the large input distribution or arbitrary targets. No independent review or priority finding is claimed.
