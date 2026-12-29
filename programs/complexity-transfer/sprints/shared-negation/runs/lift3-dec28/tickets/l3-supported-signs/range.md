# How far a shared count can go

**WINDOW · circuit · candidate.** One can pool arbitrary monotone preprocessing and still use the [growing-window receiver](receiver.md). But the same count cannot cover the full residual by paying for losses of the number of nonproduct lists in every trial. For polynomially many trials and bounded groups its range would need to be $`\Omega(P^2/\ell)`$. This obstruction holds with global, input-dependent pruning of witnesses. A linear-size escape on the examples identifies the first failed premise.

Keep the [fixed family, closures, physical gate charge and actual residual](receiver.md#promise-and-target). Put $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. All results below are on every sufficiently large order. No independent choice of a new host is used.

## Extra inputs that the receiver can afford

First generalize a trial to a fixed partition into cells of at most $b$ vertices, not necessarily connected. Each cell label gives one slope per boundary edge and one parity contribution bit. It must have some realization by [legal local labels](receiver.md#which-extra-negatives-are-decided) in that cell, with equal slopes on internal edges and the indicated sum of shifted contributions. Use one shift on edges per trial. Agreeing across cells and having odd sum then gives a true global odd witness, by taking one realization per cell. As before one can retain any antitone sublists. A trial counts $d$ cells where its list is not the Cartesian product of **all** the individual bit projections, including the parity bit. On a singleton this is the earlier definition.

For the constructive price take fixed $b$. The cell graph has degree at most $4b$ and the alphabet has at most $`2^{4b+1}`$ labels. The same partition test works on this graph, using $`2^{(4b+1)r}(1+r\ln(P+1))`$ colorings rounded up and at most $`2^{(4b+1)r}`$ guesses per part of size at most $r$. Parallel edges are separate coordinates. The two exponents together are at most $`\ell/2`$ if $`r\le\ell/(4(4b+1))`$. Thus $`o(P^2)`$ gates per trial suffice for this test.

### One nonlocal supply

Supply an arbitrary common vector of $n$ increasing bits computed from the ports for $u$ binary gates. In each of $T$ trials take the label **absence** bits by bounded-size increasing rules on this vector. Each vector coordinate belongs to at most $a$ cell rules **within a trial**, for a fixed constant $a$. The vector can include the raw ports. This permits different cells and filters in every trial. Put $W$ equal to the population of the vector. Every trial's

```math
 S_j=aW+d_j
```

is increasing, with all unary thresholds given by the same local addition as in the [raw-count guard](receiver.md#a-positive-guard-for-the-changing-lists). The local rule on supply bits may be evaluated on the full constant cube to decide whether the list is product. Truth tables for the increasing shifted integer suffice.

Take

```math
 w=\left\lfloor\frac{\ell}{8a(4b+1)}\right\rfloor,\qquad r=2aw.
```

Use one grid of width $w$ on $W$. In each trial accept on $`S_j\ge a(q+2w)`$ at bin start $q$, or on failure of its odd relaxation. The receiver accepts all positives. It rejects every negative for which one trial keeps an odd witness with $`d_j\le aw`$. Conversely if this particular receiver rejects a live negative then some trial retains a witness with $`d_j\lt r`$, because at a low guard the relaxation is exact. This last implication will matter.

Write $`K=1+\lfloor n/w\rfloor`$. With the selector included this residual construction uses at most $`\lceil\log_2 K\rceil`$ NOTs and costs

```math
 O\big(u+(T+1)(P+n)^2\big)
```

gates, versus $`O(K(u+(T+1)(P+n)^2))`$ rebuilding the supply and tests at every bin. The shared cost includes the threshold tables, pairwise eligibility tests at crossings, selectors, guards and readout. Unlimited fan-out is allowed.

For example $t$ global pruning computations may each output the 32 removal flags per vertex. Concatenate them for $`n=32vt`$ and use one trial per computation. The simple pruning that removes a label if it has no compatible neighbor on some edge or cannot be completed to odd total ignoring the edges needs $`O(P^2)`$ gates per computation. There are at most $`32v`$ strict deletion rounds. Each parallel round uses a constant amount per vertex for the edge checks and linear work for all the exclusions of one vertex by prefix and suffix two-flag parity folds. It retains all global witnesses present initially. De Morgan duality implements the removals positively, including the initial legality tests. One may also use the [stronger pair pruning](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/quotients.md) at $`O(P^5)`$ per computation. Neither calculation asserts that few nonproduct lists survive.

For $`t=O(\ell^{1-\theta})`$, $`0\lt\theta\le1`$, these examples take at most $`\ell-\theta L+O(1)`$ NOTs. To include the actual pair, use the [checked joint construction](https://github.com/amcnamara/research-complexity/blob/370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md). Before joint simulation the NOT counts add, with the pair using $`\ell-L+O(1)`$. After simulation take their maximum $h$ plus three. The total gate count is at most $`(2\lceil\log_2(h+1)\rceil+3)`$ times the residual binary count plus $`O(P^{7/2})`$, hence $`o(P^8)`$ even with the stronger pruning. This would give the midpoint for $`t=O(\sqrt{\ell})`$ and the endpoint for bounded $t$ if these receivers covered all of $`V\cap Z`$. The next calculation excludes that premise.

## The range obstruction

Consider any $T$ trials, each with its own partition of maximum size $b$, shift and antitone retained lists of realizable labels. The lists may depend on **all** raw ports and may have unlimited computational cost. Suppose a single increasing scalar $S$ has the property

```math
 S(x)+d_j(x)\le S(y)+d_j(y)
 \quad\text{for every }x\le y\text{ in }V\cap Z\text{ and every trial }j . \qquad (1)
```

The pooled method has exactly this property with $`S=aW`$. Suppose each residual negative has a retained odd witness in some trial with $`d_j\le r`$. For fixed $b$, $`r=O(\ell)`$ and $`T=P^{O(1)}`$, we will show

```math
 \max_{V\cap Z} S-\min_{V\cap Z} S
 \ \ge\ \Omega\left(\frac{P^2}{\log_2(T+1)}\right). \qquad (2)
```

In particular polynomially many trials cannot work with $`n=O(P\,\ell^{O(1)})`$ and bounded multiplicity $a$, even at the smaller of the two target widths. This concerns a **necessary** condition for the displayed guarded decision to reject every residual negative. No supplier of this form can avoid the issue by discarding unused trials. A separate branch that rejects the missing words changes the coverage premise.

### Many independent choices on the original graph

Use the positive edge expansion $\delta$ of the supplied graph. Put $`t=3b`$. For $`t=o(P)`$, choose $`m_0=\lfloor\gamma v/t\rfloor`$ disjoint connected sets of size $t$, for a sufficiently small absolute constant $\gamma$. For existence repeatedly take a deepest subtree of size at least $t$ in a rooted spanning tree. It has at most $4t$ vertices by degree four. Keep any connected $t$ of these vertices for a set and remove the entire subtree. There is room for $`m_0`$ steps.

Delete just the selected sets with union $D$. The remainder has a component $C$ larger than $`v/2`$. Otherwise take one component of size between $`v/4`$ and $`v/2`$ or accumulate smaller ones up to this range. Its original boundary is at most $`4|D|`$, contradicting expansion for small $\gamma$. The boundary of $C$ runs only into $D$ and has size at least $`\delta|D|`$. Thus at least $`\delta |D|/(4t)`$ selected sets have a contact edge into $C$. Keep one contact per such set, and among contacts sharing an endpoint in $C$ keep just one. There remain $`m=\Theta(P/b)`$ sets $`D_i`$, each with a private contact at a vertex $`a_i\in C`$. Use one spanning tree in each $`D_i`$. Other vertices outside $C$ are left unrestricted.

At every vertex of $C$ impose the parity of **all** incident edges internal to $C$, with odd demand just at one fixed vertex and even elsewhere. At a contact vertex use one of three versions, writing $p$ for this parity, $c$ for its demand and $z$ for the address on the contact edge.

| State | Required local equations |
|---|---|
| $\ast$ | $`p=c`$ and $`z=0`$ |
| $0$ | $`p=c`$ |
| $1$ | $`p+z=c`$ |

At every tree vertex require even parity on incident tree edges, counting also the contact at its tree endpoint. Use exactly the resulting lists, leaving all other incidences unrestricted. Changing $\ast$ to either bit **only adds ports**.

Every such word is negative. For a contact bit $`\lambda_i`$ fixed to its state or arbitrary under $\ast$, take slope one throughout the internal edges of $C$, slope $`\lambda_i`$ on the contact and its tree, and zero elsewhere. These labels have odd total demand. Common offsets restore the original public charge. Conversely any odd witness must use exactly such slopes. The local normals are spanned by the displayed equations. All slopes internal to $C$ must agree by connectivity, and oddness requires one since every tree equation is homogeneous. The contact state then restricts its slope as claimed. The tree equations repeat this slope on the whole tree. Address shifts do not change the slope argument.

Every free-boundary region in the reviewed pair misses some vertex of $C$. Use zero tree and contact addresses and put the one parity defect at such a missed vertex within $C$. Thus all free tests pass. The response side rejects every negative, so the full ternary family is in $`V\cap Z`$.

### Each product cell fixes a repeated slope

For any trial and any tree $`D_i`$, contract connected pieces of that tree belonging to the same cell. This contraction uses the tree edges only. The quotient is a tree on at least three vertices because $`|D_i|=3b`$. Select a quotient vertex of degree at least two. Inside its cell there is a connected piece joining two distinct outgoing tree edges. The slopes on these two boundary coordinates **must agree in every realizable cell label**, by equality at each tree vertex and along internal edges. This conclusion does not need any agreement with other cells. A nonempty product list at that cell therefore fixes the common bit to a single value. An empty cell kills the whole trial permanently along an increasing chain.

Select one such cell per tree in that trial. Each selected cell can serve at most $b$ trees since the trees are disjoint. Consequently at any word with $q$ remaining stars, a trial with nonempty lists and $`d_j\le q/(2b)`$ fixes contact choices for at least $`q/2`$ of those stars. These fixed choices may depend arbitrarily on the word and trial. A conflicting future fixing prevents that trial from retaining any global witness by antitonicity.

### Charge the loss on a chain

Begin with all stars. While at least $`m/2`$ remain, take

```math
 h=\left\lceil\frac{\ln(2T)}{\ln(4/3)}\right\rceil
```

distinct remaining positions and assign their bits, as follows.

Fix one trial with nonempty lists and $`d_j\le q/(2b)`$. Let $F$ be the positions it fixes among the remaining stars. Order the $q$ positions with weights $`1/2`$ on $F$ and one elsewhere. Take a uniform $h$-subset and independent fair bits there. The probability of keeping every required fixed bit is the average product of those weights over $h$-subsets. This is at most the $h$-th power of their average, which is at most $`3/4`$. One elementary proof maximizes the sum of products at fixed total weight on the compact nonnegative simplex, choosing a maximizer with least sum of squares. Averaging any two unequal coordinates preserves terms involving their sum and weakly increases terms involving their product. It strictly improves the tie breaker. Thus the maximizer has all coordinates equal. We use just this without-replacement experiment with $`h\le q`$.

The union bound over $T$ trials leaves a fixing under which **none** of the trials with $`d_j\le q/(2b)`$ can retain a witness. Choose such a fixing. Write $x,y$ for the words before and after it. By coverage, some trial at $y$ retains a witness and has $`d_j(y)\le r`$. At $x$ this trial necessarily had

```math
 d_j(x)\gt q/(2b)\ge m/(4b).
```

Using (1) for this trial gives $`S(y)-S(x)\gt m/(4b)-r`$. Repeat for $`\lfloor m/(2h)\rfloor`$ steps. This proves (2). More generally, for $`h=o(m)`$ and $`r\le m/(8b)`$ the same proof gives range $`\Omega(P^2/(b^3\log_2(T+1)))`$, allowing growing cell sizes. The trial selected at each step can be different. No circuit is charged more than once for evaluating an observation.

### Scope and cheapest escape

The bound rules out the common score (1) of range $`O(P\,\ell^{O(1)})`$ for covering the residual this way, even with global monotone availability gates and changing partitions. It does **not** infer a NOT lower bound from numerical range alone. In particular paying only for a capped count, or using a decision that can reject in the presence of many dependent lists, breaks the loss comparison. When every trial need only pay for $`\min(d_j,r)`$, the same argument need not give any increase at all at a word where the new trial reaches exactly $r$.

On the counterexamples even $`O(P)`$ positive gates suffice for a decision accepting all $U$ and rejecting the entire downward closure of the counterexamples. For each tree compute the two possible contact addresses using only the enabled tuples, requiring agreement on the tree edges and ignoring unused edges. Work from leaves to root, with at most sixteen local tuples at each step. At the contact vertex restrict to the supported contact choices. At each vertex of $C$ compute both possible parities on the edges internal to $C$, using the restricted choices if present. Require an even total over $C$. Every coherent assignment passes by cancellation. On the ternary family, summing the tree equations forces contact address zero, so every vertex contributes exactly its fixed demand. Their sum is odd. Antitonicity of rejection gives the asserted downward guarantee. This is one positive filter compatible with the [joint receiver](receiver.md#price-before-and-after-sharing), independent of the trial count.

The [earlier ternary cycle family](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/filters.md#three-possible-states-of-each-cycle) tests isolation by fixed label predicates. Its nested-face argument also uses the loss of a prescribed bit at a fair fixing. The [filter barrier](https://github.com/amcnamara/research-complexity/blob/0c98b0b9454e759241ce5da944195f08be8a2627/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/barrier.md) instead charges exposed label reports subject to local survival. Here it is a shared scalar that pays for the losses of all trial counts, with global pruning allowed. The tree construction places comparable choices in the actual residual. See [verification](checks.md).
