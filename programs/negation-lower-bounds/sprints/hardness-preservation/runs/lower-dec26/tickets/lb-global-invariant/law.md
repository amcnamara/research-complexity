# No exact symmetrization from the score distribution

**GLOBAL · native HALF-CLIQUE · candidate.** From **any** cheap exact rank, make another at the **same** width whose orbit score distribution cannot determine any cheap invariant rank. The obstruction persists if the rule additionally sees the individual scores at any fixed polynomial list of permutations. The rule need not preserve constants or be monotone. Its new positive circuits may be redesigned on the raw graph. The restriction is on the information that determines the new rank.

## Statement

On $v$ vertices let $`N=\binom v2`$, $`k=\lceil v/2\rceil`$, $w=v-k$, and let $F$ test for a clique of size at least $k$. Use [the common nonuniform basis](../../../../../../../negation-bounds.md) with binary AND and OR, constants, free wires, unbounded sharing and no depth constraint. Positive size counts binary gates and permits no NOTs. A rank with capacity $K$ takes integer values in $`[0,K-1]`$. Its price bounds the positive size of each cut $`[2R+F\ge i]`$ on the whole cube. In particular even cuts make $R$ nondecreasing under edge inclusion. A polynomial price and polynomial $K$ buy all the cuts together at polynomial cost.

For all large $v$ put

```math
u=\lfloor \sqrt v/4\rfloor,\quad p=\lfloor u^{1/4}\rfloor,\quad
M=2^u,\quad C=\binom up,\quad l=\lfloor u^{1/16}\rfloor .
```

Given any rank $R$ of capacity $`K\ge2`$ and price $s$, there is a rank $T$ of capacity $K$ and price $`s+O(v^8)`$ with the following property. Write $`Z_x(\pi)=2T(\pi x)+F(x)`$ and let $`\mu_x`$ be the exact distribution of $`Z_x(\pi)`$ for a uniform vertex permutation. Fix a list $`\pi_1,\ldots,\pi_J`$ with

```math
JC\lt M .
\qquad (1)
```

Suppose an integer rank $S$ is vertex-permutation invariant and, for some arbitrary function $f$,

```math
S(x)=f\big(\mu_x,Z_x(\pi_1),\ldots,Z_x(\pi_J)\big).
\qquad (2)
```

Then **some cut of $2S+F$ costs more than $`u^{l/8}`$ positive gates**. In particular, no polynomial price works. A cut lacking any positive circuit has infinite price, so in the proof we can assume positive realizability of all cuts. There is no limit on the output rank's capacity. It suffices that (2) hold on **no inputs**. Permutations, the function and wiring may depend on the source, length and all its gates. Every new cut may use raw edges and have different gates. A graph-dependent list or further graph advice falls outside (2). The argument uses invariance of the output function, with no automorphism requirement on its circuit.

Since $`\log_2 C\le p\log_2 u=o(u)`$, (1) allows $`2^{u-o(u)}`$ individual observations with the loss chosen appropriately. The theorem applies in particular at $`K=O(N/\log N)`$ and makes no existence assumption about such cheap native ranks beyond the input to the transformation. The core obstruction to quantiles below also uses a standalone polynomial-size positive Boolean test independent of the existence of $R$.

## Two positive regions where the answer is cheap

Write $U$ for the number of universal vertices, those adjacent to every other vertex. Let $H$ assert at least $k$ vertices of degree at least $k-1$. Then $F$ implies $H$. We will force the bottom of the rank on some graphs with $H=0$ and the top on two other regions.

**First region.** Put $`B=[U\ge k-6]`$. The conjunction of $B$ and $F$ has a positive circuit. OR over six-sets that form a clique and have at least $k-6$ universal vertices outside them. If $B$ holds, delete any $k-6$ universal vertices from consideration. Any clique of size $k$ leaves at least six vertices, and conversely six remaining clique vertices suffice.

**Second region.** Put $r=k-p$, $m=v-r=w+p$. Let $e$ be the number of edges in the join of $r$ universal vertices and the balanced complete $(p-1)$-partite graph on $m$ vertices. Define

```math
P=[U\ge r]\land [|x|\ge e].
```

On $P$, remove any $r$ universal vertices. The residual graph has at least the extremal edge count for avoiding a $p$-clique. By [Turán's theorem with equality, Theorem 1](https://mathweb.ucsd.edu/~jverstra/261B-Lecture2-2017.pdf#page=1), every graph here with more than $e$ edges is a yes graph. At equality every no graph is complete multipartite with $k-1$ parts, including the $r$ singleton parts. Conversely any complete multipartite graph with at most $k-1$ parts is a no graph.

Thus $`P\land F`$ is positive and cheap. On the layer of weight $e$, simulate the complement of an edge by the test for at least $e$ other ones. Nonadjacency including equality must be an equivalence relation for a complete multipartite graph. Check transitivity and count least-labelled representatives, those adjacent to all earlier vertices, to test at most $k-1$ parts. With both signs of edge bits available, push negations through this polynomial circuit using both polarities of each gate. AND the resulting yes test with $P$, and also accept on $P$ above the layer. Below the layer $P$ vanishes. All cases are exact.

## Inserting one labelled positive test

For the positive test $G$ specified below, put $`D=P\lor(B\land G)`$. By the two regions, both $D$ and $`D\land F`$ are cheap positive tests. Define the single new rank

```math
T=\begin{cases}
K-1 & D=1,\\[0pt]
R & D=0,\ H=1,\\[0pt]
0 & D=0,\ H=0.
\end{cases}
```

For $`1\le i\le2K-2`$ take $`D\lor(H\land[2R+F\ge i])`$. At $i=2K-1$ use

```math
(D\land F)\lor (H\land[2R+F\ge 2K-1]).
\qquad (3)
```

The other cuts are constants. On $D=1$ the second term in (3) already implies $F$. On $D=H=0$ one has $F=0$. Thus these are all the actual cuts. The old rank is needed on the rest of the cube. It will never enter our observations on the test graphs.

For costs, a positive table of all thresholds of $a$ bits takes at most $`2a^2`$ gates by the prefix recurrence. Use it for vertex degrees, the flags, weight and universal counts. The six-set tests cost $`O(v^8)`$ in total. Simulating all missing edge tests separately costs $`O(N^3)`$, and the transitivity and representative tests cost $`O(v^3)`$ further gates. Together with the price of $G$ below, all new logic except constant-size combinations per cut fits in $`O(v^8)`$. The extra cost over a **shared** old cut table is $`O(v^8+K)`$. If a circuit with actual NOT inputs is desired, pad unused addresses by false cuts to the next power of two. Split the active binary prefix by the even midpoint cuts, using one NOT per level on the OR of active midpoint decisions. Select the odd cut at the last active address. This costs $`O(K)`$ more binary gates and $`\lceil\log_2 K\rceil`$ unary NOTs with input integer exactly $T$.

## A marked graph with a uniform random integer

Make $k-6$ vertices universal. On the remaining $w+6$ vertices place a path with

```math
b=\binom u2+4u+9
```

internal vertices, called tags in their order from the first endpoint. Give the first endpoint three private leaves and the last one private leaf. Every internal vertex has one private optional edge to its own fresh leaf. Unused positions are isolated in this residual graph. This needs $2b+6$ positions at most, which fit since $`v\ge16u^2`$. All graphs have $B=1$, $H=0$ and $F=0$ because the residual maximum degree is four. Also $P=0$. The missing edges number at least $`\binom{w+6}{2}-2(w+6)`$, whereas at the threshold $e$ the missing edges number $`O(v^2/p)=o(v^2)`$. Thus $T$ on these graphs is zero or $K-1$ according to $G$. The same statements hold at every labelling.

Each tag and its optional bit are positively readable on this family. Mark a vertex if at least $k-6$ other vertices are universal. Here this selects exactly the residual vertices. Restrict edges to marked endpoints and recompute degrees. The unique residual vertex of degree at least four is the first endpoint. Follow walks from it through vertices of degree at least two with no immediate backtracking. For each length store the possible last ordered pairs, updating by an OR over previous vertices distinct from the new endpoint. These inequalities are between fixed indices. Through the last tag precisely the ordered path prefix survives. A tag bit is its residual degree test at three. All these tests use only positive logic, including on arbitrary graphs where several tags may pass. The cost is $`O(v^3+bv^3)`$.

Use $2(u+1)$ consecutive tags for $u+1$ disjoint pairs. The order of their labels within each pair gives the bits of an integer $W$ uniform on $`0,\ldots,2M-1`$ under a uniform relabelling. The independent transpositions within pairs act transitively on the bit strings with equal multiplicities. Both signs of each bit are positive ORs over allowed tag positions in the corresponding order. Use $2(u+2)$ further tags to give both signs of a fixed parameter $a$ in $`[0,2M]`$ via optional edges and three tags for a one-hot mode. The last $`\binom u2`$ optional bits are the edge variables of a data graph $X$ on $u$ vertices. Varying $X$ with a fixed program is a positive projection, with no data complements.

### The three modes of the same positive test

Let $Y$ be the subset of the $u$ data vertices indicated by the low $u$ bits of $W$. A clique witness is a $p$-set spanning all its edges in $X$. An independent witness is a $p$-set spanning no edges. Write $c(X),d(X)$ for the numbers of the two kinds of witnesses, each at most $C$. For a fixed program let $j$ count the values of $W$ giving $G=1$.

| Mode | Range of $a$ | Accept on $`W\lt M`$ | Accept on $`W\ge M`$ | $j$ |
|---|---|---|---|---|
| Control | $`0\le a\le2M`$ | $`W\lt a`$ | $`W\lt a`$ | $a$ |
| Clique | $`0\le a\le M`$ | $`W\lt a`$ | $Y$ is a clique witness | $a+c(X)$ |
| Dual | $`0\le a\le M`$ | $Y$ fails to be an independent witness | $`W-M\lt a`$ | $M+a-d(X)$ |

The clique test checks the cardinality and requires each potential edge to be present or one endpoint unselected. The dual test accepts an incorrect cardinality or any selected present edge. All comparisons and cardinality tests involve bits with both signs and cost $`O(u^2)`$ gates, as do the edge checks. OR the three tests gated by their mode flags. This finishes the positive circuit $G$ without enumerating the $2M$ choices. Its values away from the marked family need no interpretation.

**Unconditional control.** For this one cheap Boolean $G$, every nonconstant orbit quantile, meaning a threshold at any integer $`1\le j\le 2M`$ of the accepting count on this grid, has superpolynomial positive size even with raw graph inputs. At $`j\le M`$ set clique mode with $a=j-1$. The threshold is exactly CLIQUE. At $`j\gt M`$ set dual mode with $a=j-M$. The threshold says there is no independent witness. Both require the [separator bound](separator.md). The same proof applies to rounding an orbit mean at any fixed interior threshold with either tie convention. This control is independent of any cheap HC rank premise. The next argument handles even rules that merge the two endpoint values.

## Why observing individual columns as well does not help

For $`0\le j\le2M`$ write $`z_j`$ for the value of $S$ on a control graph with parameter $j$ and empty data. The rank is invariant by hypothesis. Every programmed graph with accepting count $j$ has the same law, supported on scores zero and $2K-2$ with upper probability $`j/(2M)`$.

We claim that **all** such programmed graphs have rank $`z_j`$ even with the individual columns in (2). Couple their labels to the control by using the same positions for all the tags. The clique table differs from the prefix $`[W\lt a]`$ on $c(X)$ positions, and this prefix differs from $`[W\lt j]`$ on $c(X)$ more. The dual table differs from $`[W\lt M+a]`$ on $d(X)$ positions and the latter prefix differs from $`[W\lt j]`$ on $d(X)$ more. Hence at most $2C$ positions differ. Under a common uniform initial relabelling, each fixed permutation produces a uniform $W$ in that column. By a union bound the probability of **any** mismatch is at most $`JC/M\lt1`$. Independence among columns is unnecessary. Choose a common labelling with equality of all observations. Equation (2) then gives equal ranks, and invariance carries the equality back to the two original labellings.

Now $`z_0,\ldots,z_{2M}`$ is nondecreasing. For the lower half, at each $a=0,\ldots,M-1$ insert the last edge of the unique possible clique on a chosen $p$-set in otherwise empty data. Clique mode changes the count from $a$ to $a+1$. For the upper half, at each $a=1,\ldots,M$ start with all edges except the pairs inside a single $p$-set. Filling one missing pair destroys the only independent witness, changing the dual count from $M+a-1$ to $M+a$. In both cases the graph changes by adding an edge. Positive even cuts force the order without any monotonicity assumption on $f$.

**If the endpoint ranks differ**, let $j$ be the first index at which $`z_j\gt z_0`$. The even cut at $`2(z_0+1)`$ therefore tests grid count at least $j$. The unconditional control gives the required positive lower bound on that cut.

**If the endpoint ranks agree**, the empty graph and each join defining $e$ have the same rank $`z_0=z_{2M}`$. Indeed their observations are respectively all bottom and all top on no graphs, exactly as on the two controls. For the empty graph both $H$ and $D$ are false, and for the join $P$ is true.

Project a data graph $X$ on $u$ vertices into the native graph by adding $r$ universal vertices and leaving the other $m-u$ vertices isolated within the residual graph. The result is a yes graph exactly when $X$ has a $p$-clique. If $X$ is $(p-1)$-colourable, each colour class fits into one part of a balanced $(p-1)$-partition of the $m$ residual vertices, since $`\lfloor m/(p-1)\rfloor\ge u`$. Fill each part to the required size with unused vertices and add all cross edges. The resulting join is one of the no graphs at $e$.

Every word has rank at least the empty graph's rank. Every projected colourable graph has rank at most its containing join's rank. Thus the odd cut

```math
[2S+F\ge2z_0+1]
```

accepts every projected yes graph and rejects every projected $(p-1)$-colourable graph. This contradicts the same [positive separator bound](separator.md) at any price at most $`u^{l/8}`$. It is essential here that the lower bound uses the colourability promise. Not every graph without a $p$-clique need be colourable with $p-1$ colours.

**Ordered observations alone.** If $f$ ignores the full law, the same conclusion holds up to $`J\lt2M`$. Two consecutive controls differ only at one value of $W$. With a common relabelling all $J$ columns can avoid it. Invariance links each consecutive pair and forces equal endpoints. This argument would fail for a non-invariant output. The original $T$ is itself available from one column.

## Verification

Run `python3 -B law.py` here. [Replay](law.py) checks 11,148 dense residual graph and threshold cases, 20,496 cut cases, 67,584 data graph and grid threshold cases including the coupling distances, 2,144 marked frames with all choices of the ordering bits, and the adjacent-control collision for a fixed list of 15 permutations of eight tags with 16 possible values. The marked-frame checks use $v=152$, $u=4$, $p=3$ to exercise the modes with small parameters. They do not test asymptotic hardness.

From the repository root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/Law.lean)
```

[Lean](Law.lean) checks the cut formula including (3), the grid order and first threshold from adjacent inequalities, the two threshold reductions on counts, propagation of equal adjacent controls and the final parity separation from endpoint bounds. Lean 4.19.0 reports subsets of `propext`, `Classical.choice` and `Quot.sound`. Graph gadgets, gate prices, coupling, positive restrictions and the approximation argument are hand proofs. Turán's extremal theorem is an established input. Independent review and priority are open.
