# One common rank for the large components and the cost of supplying the marks

**Positive result.** At the [fixed source and deletion](levels.md), there is a polynomial list of rank-one projections such that **every coordinate interval making their outputs constant has a polynomial retained circuit**. A single rank and one positive circuit with an anchor parameter suffice for all those intervals. This includes intervals leaving a linear number of edges free. It explains a limit to the [common restriction](mask.md).

**Obstruction.** There is a way of sharing all large-component data on the entire cube, without an anchor. Even with the fixed low-dimensional quotient tests, weight and cycle information, and any sublinear number of extra raw edges, this particular information requires $`\Omega_c(N)`$ levels of a global rank. This is too many for $p$ NOTs. Both results are independent of the seed hardness premise.

## Shared computations

Write $V$ for the vertex set, $`v=|V|\le2N`$, and take $`h=2^{c+3}(L+1)`$. A component is large if it has at least $h$ vertices, small otherwise. Use all edges of the large allocation and all sufficiently large $N$. Components include isolated vertices.

1. **Small odd components.** For every odd set $S$ of fewer than $h$ vertices inducing a connected subgraph of the *host*, ask whether some present edge crosses its boundary. This is one primal projection, the row summing incidence coordinates on $S$. The target projects to one. If all answers are one, say that the input passes. Passing means exactly that there is no small odd component. Indeed a failed test exhibits a union of components of odd total order, and a small odd component is itself tested. A test failure forces EVEN to be false.
2. **A single rank.** With $C$ ranging over the components of $x$, put
```math
E(x)=\sum_C (|C|-h)_+,\qquad R(x)=\lfloor E(x)/h\rfloor.
```
   In any vertex order count a vertex if it reaches at least $h$ earlier vertices. This is a positive test by transitive closure and thresholds. The first $h$ members of each class, or the entire class if smaller, are skipped. Thus the count is $E$ in every order. All cuts of $R$ are positive and $`R\le v/h\lt B=2^p`$, since $`2^d\le L`$ and $`N\lt2^{L+1}`$. Merging two large components increases $E$ by $h$.
3. **Reachability among large components, in both signs.** Positive reachability is available everywhere. In band $j$, where $`jh\le E\lt(j+1)h`$, the following positive test $`D_{u,v',j}`$ says that vertices $u,v'$ belong to **different large components**. For every pair of disjoint connected host sets $A,B'$ of size $h$ containing $u,v'$ respectively, require that the two sets are each connected internally on the input. Put $A$ and $B'$ first in the vertex order. Count as in step 2, retaining only contributions from positions **after** these first $2h$. Require that this count is at least $jh$. OR over the pairs.

To verify step 3, the removed contribution is $h$ if the sets meet the same component, and zero if they meet different components. In different large components suitable connected sets exist by growing trees. The OR is false if either endpoint is small. Thus on a pair of known large vertices the test gives exactly the missing sign. Large membership itself is positive by counting reachable vertices. We may also supply positive reachability gated by both large memberships.

**Cost.** The number $W$ of connected nonempty host sets of size at most $h$ is bounded by $`v h\,3^{2h}`$ since the host is subcubic and a traversal of a spanning tree has length at most $2h-2$. Enumeration with duplicates allowed is polynomial for fixed $c$. The small odd list costs at most $W(N+1)$ binary gates including a final AND tree. Positive closure costs $`O(v^3)`$ via the ordinary intermediate-vertex recurrence. The threshold table for $n$ bits costs $n(n+1)$ gates by counting prefixes. Thus each vertex order needs $`O((v+1)^3)`$ gates for all the early-neighbor counts and the final thresholds. One order per set pair suffices for all endpoints and bands. Connect the endpoint ORs with at most $`W^2v^2B`$ additional binary gates. Counting the induced closure checks as well, $`O((W+1)^2(N+1)^4)`$ gates cover the whole front end, including both shared constants. This is a bound on the joint cost, without a fresh preprocessing charge per anchor.

## What the anchor supplies

Let $a$ be any passing input. Above $a$, mark one vertex of each **odd** component of $a$. All such vertices are large in every $`x\supseteq a`$. A component of $x$ has odd order exactly when it contains an odd number of marks, by adding the orders of the components of $a$ it contains. Every component without a mark is even. This holds at **every** distance above $a$.

For any fixed $a$, in each band test each marked row of the connectivity matrix on marked vertices for even parity. For each pair use positive reachability and $`D_{u,v',j}`$ as the two input signs. Starting at even, use the updates

```math
(e,o)\longmapsto ((e\land b_0)\lor(o\land b_1),\ (o\land b_0)\lor(e\land b_1))
```

for the zero and one signs $`b_0,b_1`$. AND the row answers, using one for an empty list. Write $`P_j`$ for the result. For each $j$ take the even cut $`[R\ge j]`$ and the odd cut

```math
[R\ge j+1]\lor([R\ge j]\land P_j).
\qquad (1)
```

These are all cuts of $2R+F$ on the specified upward interval. The clipping makes off-band values of $`P_j`$ immaterial. There are at most $v/h$ marks. For fixed marks the added price is $`O(B(v+1)^2)`$. In particular, on **every** interval $[a,b]$ on which all the small odd tests are constant, either there is a failed test throughout or the lower endpoint passes. Restrict (1) by the fixed edge bits in the second case. Decode with $p$ NOTs and at most $4(B-1)+p+2B+2$ further gates by the [shared binary search](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/mixed.md#what-changes-with-a-global-commitment). This proves the stated result, including the cost of finding the needed marks from the **known** lower endpoint by ordinary graph traversal at construction time. The initial $N$-bit source is unchanged.

There is a single joint circuit when the marks vary as an **input parameter**. Give each vertex a marked and an unmarked bit in complementary encoding. For a column $v'$ and row $u$, use as one sign the AND of the column mark and reachability. Use as zero sign the OR of the column unmarked bit and $`D_{u,v',j}`$. OR the row result with the unmarked bit of $u$ before the final AND. This still costs $`O(B(v+1)^2)`$ beyond the common part. The promise on the parameter is the marker property above. Alternatively, given both signs of the lower endpoint one can compute its marks positively with $`O((N+1)^3)`$ gates. Use both signs of transitive closure, the parity update and the least vertex in each component. Both signs of the least-vertex test come from the pairwise reachability signs. Include an AND of the small odd tests at $x$ if the construction is also to handle failed inputs.

This joint circuit has no free oracle in its price. It has additional input ports. Hardwiring one parameter per interval gives a circuit **per interval**. Feeding it the correct data at arbitrary $x$ with no parameter is a separate task. In particular copying $x$ into the lower endpoint would also require the absent-edge signs in that version. Explicitly listing all passing lower endpoints whose upward intervals cover the yes set requires exponentially many entries. Below a perfect matching, passing forces the whole matching because of isolated vertices. There are exponentially many perfect matchings by the independent two-state choices in [the split cells](levels.md#the-inputs-that-test-the-whole-list). Each choice of a matching of old vertices lifts by using the selected external port and matching the remaining even path pieces on each side. Such an enumeration bound alone leaves factored implementations open.

## Attempt to eliminate the parameter

Allow the positive circuit for **every** cut to use the following data. For a direct retained circuit, allow arbitrary processing with all its NOTs charged. The specified positive outputs can be shared freely between all gates.

* All final small odd answers, all excess thresholds, all large-membership bits, all large-gated reachability bits and **all** the tests $`D_{u,v',j}`$ above, including values outside band $j$. One may also expose every connected $h$-set indicator and its connections to the other such sets.
* Arbitrary functions of total weight, graphic rank and the entire list of present cycles. Treat them as additional free inputs for this lower bound.
* Final answers of any fixed library of the [primal and dual projections](mask.md#fixed-projection-library), with ranks $`r_i`$. Add any individual tests, even of arbitrary cost, supported within a lower or upper [rank neighborhood](levels.md#what-is-being-counted) of radius $`w_i`$, with a fixed default elsewhere. This includes the clipped containment tests used by [the two local envelopes](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/mixed.md#mixed-positive-separation) in logarithmic weight bands.
* A fixed list of $u$ arbitrary raw edge bits.

Only the stated outputs of the preprocessing are supplied. Ungated reachability through all vertices, the interior of a counting circuit or the original mask descriptions with arbitrary raw-input queries need not factor through this list. The test is whether these shared **answers** can replace the parameter.

Let $`z=\Theta(N^{1/6})`$ be the side in the [six-state embedding](mask.md#embedding-the-intervals-in-actual-host-coordinates), $`a_0=\lfloor(2^{L-c}-1)/(2A)\rfloor`$ the number of additional seeds, $`m=2\lfloor z/4\rfloor`$ and $k=z-m$. In particular $`a_0zm=\Theta_c(N)`$. If

```math
(a_0zm+1)
\left(\sum_i2^{r_i}+\sum_i2^{w_i+1}\right)\lt 2^k ,
\qquad (2)
```

a rank whose positive cuts through this interface compute $2R'+F$ must have range of length at least

```math
\frac{a_0zm-u-a_0z}{2}
\qquad (3)
```

measured by maximum minus minimum. The same lower bound applies to $`2^{p'}-1`$ for any circuit on those observations with $p'$ NOTs. In particular for $u=o(N)$ the prescribed budget fails for every polynomial-size library of logarithmic ranks and radii. This conclusion also holds for any $u$ below a sufficiently small fixed multiple of $N$.

As in [the wire count](levels.md#from-capacity-to-gates-and-the-boundary-of-the-proof), if each test has its own answer wire and all distinct wires together cost $s$ gates, there are at most $s+N+2$ distinct results. Identical results may be charged once. At ranks and radii at most $w$ a successful implementation with $u=o(N)$ at $p$ NOTs must therefore have

```math
s+N+2\ \ge\ \frac{2^{k-w-1}}{a_0zm+1}.
```

This allows arbitrary sharing. The full-state implementation of a higher-rank projection can instead be charged by its distinct state wires as in the cited count. A compact positive circuit computing a high-rank test by a different method would need a separate argument.

### A sequence on actual edges

Fix all blocks other than the selected six-state blocks to a perfect matching. In each selected block set the internal path edges high and use the old vertices for the following description. Each old vertex represents an odd path of $`d_0=971`$ vertices. For large $N$ we have $`4d_0\lt h\le 2zd_0`$. Work independently on each row of each torus, in positions $`i=0,\ldots,z-1`$. The notation $`L_b,R_b`$ in one position denotes the left and right old vertices in state $b$. Use only the following edges.

1. Make two tracks on states zero and one. At $`i\gt0`$ join left $b$ to the preceding right $b$. At $`i\lt m`$ use $`L_bR_b`$ in the position. In the remaining $k$ positions use $`L_bR_{b\oplus v_{i-m}}`$ instead. The same word $v$ controls every row of every selected block.
2. Use the identity pairs on states three, four and five everywhere. In the tail use the identity pair on state two also. In each of the first $m$ positions there are two settings for the two remaining edges.
   * Initially put $`L_2R_2`$ and $`L_3R_4`$.
   * On changing the position remove those two edges and add $`L_0R_2`$ and $`L_2R_1`$.

All same-position edges use the identity word and the appropriate shift, and the previous-position edges use word 15, as in the six-state embedding. No wraparound is needed. The initial extra edge on states three and four connects two small even pairs. The new edges attach **one odd path to each** of the two large tracks. Since the first $m$ positions have no switch, these are different tracks.

Discard every change touching a named raw bit, at most $u$ changes since their four-edge sets are disjoint. In each row discard at most one more change to make the remaining number even. Execute the remaining changes one row at a time. If there are $T$ changes then $T$ is even and $`a_0zm-u-a_0z\le T\le a_0zm`$. Write $`x_{v,t}`$ for stage $`0\le t\le T`$.

At every stage the graph is a forest of the same weight. With no changes each track has $2z$ old vertices. A finished row has added an even number to each. Thus the output is one at even stages and zero at odd stages. All small components are even throughout. The score rank in the lower bound is arbitrary and need not equal the excess rank.

For fixed $v$, all observations other than the specified libraries are nondecreasing along the sequence. The raw bits are unchanged. Small odd probes stay high, weight and rank are fixed and cycle data are empty. The large components only acquire vertices, never merge, and retain all their edges. Every connected $h$-set witness therefore persists in the same large component. The pair status of any two such witnesses is unchanged. The excess grows, while the contribution dropped at the start of any witnessed order remains either zero or $h$. This proves persistence of all the $D$ tests, even outside their intended bands. It also permits arbitrary positive functions of the large-set witnesses and their gated pair relations. The underlying edge sets themselves are incomparable at successive stages.

### Choosing one word for the entire sequence

Fix the list of changes first. At a fixed stage the union for any two different words joins both tracks in every row, so it has only even components. The intersection has an odd component. At the last differing switch an outgoing right vertex followed by the later pairs is an isolated suffix of odd order. No changes are made in any tail. These arguments use the odd sizes of the contracted paths. As in [the common restriction proof](mask.md), a single pulled-back functional can therefore give a non-default answer on at most one word at that stage.

For a lower anchor, each tail position varying among covered words forces two missing bridges of a track pair in a single row, contributing two to graphic rank difference. For an upper anchor it forces a cycle at that position, contributing at least one to the increase of nullity, hence also to dual rank difference. The cycles use disjoint missing edges. These estimates hold at both parities of the stage. In the upper case dual rank difference is nullity difference plus $F(b)-F(x)$ for upper endpoint $b$, which is nonnegative. Each neighborhood thus meets at most $`2^{w_i}`$ words at a fixed stage. The extra factor two in (2) permits either neighborhood at one site. Summing over stages and tests gives one word on which the entire library returns its defaults throughout.

For this word **all** supplied data increase in the non-strict order. Every positive cut must be nondecreasing along the sequence. At each change from one to zero the score $2R'+F$ therefore requires a strict increase of $R'$, and at the other changes it cannot afford any decrease. This proves (3). For a direct circuit, apply the same first-changed-NOT argument to the supplied data. Alternatively take its frozen positive cuts. This proof charges one actual ordering of observations over the whole cube. The coordinate intervals handled by (1) never require the circuit to follow such an ordering of changing anchors.

## The same observations at the initial budget

The order of (3) is attained. Supply the observations above with **no** raw edges, extra libraries or free nonpositive inputs. Use the small odd probes, excess thresholds, large-membership bits $`b_u`$, gated positive reachability and the $D$ tests. Define a global increasing rank

```math
J=R+\sum_{u\in V} b_u .
```

On the level $`J=\ell`$, a positive threshold on the sum omitting $`b_u`$ at $`\ell`$ gives its exact complement. For the same reason the joint tests $`R\ge j`$ and $`\sum b_u+j\ge\ell`$ select exactly $j=R$ on that level. Use the selected $D$ answers for the negative signs between large vertices. Use every large vertex as a mark. The positive row computation with these marks checks evenness of every large component, since the whole component is marked. AND with the small odd probes. Thus on the specified level this gives $F$ with only positive gates after the observations. Clip as in (1) for the odd cut of $2J+F$. All cuts together cost $`O((N+1)^4)`$ gates beyond the common computations, by prefix counting for each omission and at most $`O(B(v+1)^2)`$ gates per level for selecting the band and checking the rows.

For this host $`J\le M=2^{L-c}-1`$ eventually. Only vertices in nontrivial host components among the first $M$ edges can become large. A component other than an isolated pair has minimum degree at least two. A degree-one vertex would force its sole edge in every perfect matching, excluding all further edges at its neighbor. So the number of such vertices is at most the number of edges there. There is linear slack. Each selected six-state block has $`14556z^2`$ edges and $`11652z^2`$ vertices by the [pinned counts](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/palette.py). Hence

```math
\sum b_u\le M-2904 a_0 z^2=M-\Omega_c(N),
\qquad R\le v/h=o(N).
```

The decoder therefore uses only $L-c$ NOTs with polynomial gate count. This is a control in the same interface. The specified quadratic source is still the original input inverter. Here the polynomial degree can depend on $c$. At the retained budget (3) prevents any substitute rank of the prescribed range on these observations. Nothing forces an unrestricted design to expose the same observations.

## Checks

[Excess.lean](Excess.lean) checks the order contribution per class, the two possible contributions from the first $2h$ vertices, comparison on the correct band, parity of a union of marked classes, clipping and the final rank charge, and recovery of bits and bands from the enlarged rank. The eight Lean 4.19.0 reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The graph realization, set enumeration, counts of lost changes and circuit prices are hand arguments.

[excess.py](excess.py) uses [mask.py](mask.py) and its digest-checked generator dependency. From this directory run

```sh
python3 -B excess.py
file="$PWD/Excess.lean"
cd "$(git rev-parse --show-toplevel)/lean"
lean "$file"
```

For every graph on the complete three-by-three bipartite host and each $`h=1,\ldots,6`$, it checked 3,072 excess and separation tables with the enlarged-rank control and 16,896 comparable pairs of inputs, including the marked computation for 4,927 passing lower endpoints counted with multiplicity. For split sides four through eight it verified the ports, forest and parity identities, preservation of large components, and all pairwise unions and intersections on 1,340 stages across words and 13,322 distinct-word pairs. The finite test uses $`h=5d_0`$ between the required sizes.
