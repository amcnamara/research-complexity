# One NOT with a total budget of Bob deletions

**Unconditional upper bound for the circuit obligation.** Let $G$ be any connected simple four-regular graph on $v$ vertices with public charge $c$ of odd total. This includes all the requested expanders with one charged vertex. Use the [two-address vertex ports](../../../../CONTROL.md#the-promise-matters), $P=16v$. Accept every word containing one global choice of edge addresses. Reject every word obtained by deleting at most $b$ ports **in total** from the word of one collection of two-entry Bob tables. Take $b$ a nonnegative integer. Answers in the gap are free. Count every physical binary AND, binary OR and unary NOT, including input complements and all producers, once. Inputs, constants, wires, fan-out and depth are free. There is a deterministic nonuniform separator with zero error, at most one NOT and size

```math
O\big(v^5 2^{2K}\big),\qquad
K=\min\{3v,\lfloor 3b/7\rfloor\}.
\qquad (1)
```

Thus every fixed multiple of $`\log_2 v`$ total deletions permits polynomial size. A directly specified alternative costs $`O(v^7 2^{4K})`$. No hypothesis on expansion, lifting or matching is needed. The proof is a hand construction. It does not use a solver as a gate.

## What the negation guards

Write $`Z_w`$ for the set of tuples present in row $w$. Require all rows nonempty by a positive gate $N$. A word with an empty row cannot be positive. On nonempty rows let $`d_w`$ be the binary affine dimension of $`Z_w`$ and set

```math
k_w=3-\min(3,d_w),\qquad
Q=\left[\sum_w \min(3,d_w)\ge 3v-K\right].
```

Thus $Q$ means $`\sum_w k_w\le K`$. The test uses three increasing flags per row. Dimension at least $i$ means some $i+1$ affinely independent tuples are present. OR over these fixed subsets of the sixteen ports for $i=1,2,3$, with an AND inside each term. All three flags are zero on an empty row. Compute the indicated threshold by keeping all prefix thresholds, passing the old value forward or reaching it from the threshold one lower AND the new flag. This costs $`O(v^2)`$ binary gates, including flags and reductions. The **only NOT** computes $`\neg Q`$.

Every nonempty raw Bob row is full or has eight tuples. Indeed a table on an edge is $`p_e+s_e a_e`$ on address $`a_e`$, over the binary field. A nonzero local slope gives a hyperplane. A zero slope gives a full or empty row. For a nonempty row obtained by deletion, an affine space of dimension $d$ has $`2^d`$ points, giving the following bounds.

| $`d_w`$ | Largest possible row size | $`k_w`$ | Minimum deletions from the witnessing raw row |
|---|---:|---:|---:|
| 0 | 1 | 3 | 7 |
| 1 | 2 | 2 | 6 |
| 2 | 4 | 1 | 4 |
| 3 or 4 | 16 | 0 | 0 |

The last line combines two cases. Thus $`7k_w`$ is at most three times the number of deletions spent at $w$, including when the original equation is idle. Every required negative passes $Q$ or fails $N$. The guard only uses a lower bound on deletions. No circuit must know their number or their positions.

## One odd connected component suffices

Use the [affine cover criterion](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#when-does-a-word-have-a-bob-cover). With nonempty rows, at each vertex allow idle $`(0,0)`$, or one of 30 nonidle labels $`(s,t)`$ with $`s\in\mathbb F_2^4`$ nonzero and $`t\in\mathbb F_2`$. A label is available if $`s\cdot a=t`$ on **all** tuples of that row. The four coordinates use a fixed public order of incident edges. A witness chooses available labels whose mask bits agree at the two ends of each edge, with odd total of the $t$ bits.

A word has a witness exactly when it lies below a Bob word, without counting further erasures. One direction takes the slopes and $`t_w=c_w+\sum_{e\ni w}p_e`$. Conversely the prescribed vertex sums $`c_w+t_w`$ have even total. Set offsets off a spanning tree to zero and determine the tree offsets from leaves inward. The root equation follows from evenness. Using the resulting shared offsets and slopes gives one pair of table entries per edge for the whole word.

Draw the edges with mask bit one. Every nonidle vertex touches one. At least one component of these edges has odd sum of $t$ bits. Keep just that component, setting all other vertices idle. On every edge leaving the component the retained endpoint already had bit zero. This establishes that a single connected nonempty set of active edges suffices, even if the given tables had many active components and many idle vertices. The new cover need not meet the deletion allowance. We use it for soundness against the **full** upward Alice side, which excludes all covers by edge cancellation.

## Histories using only positive availability tests

For the moment let $`x_{w,j}`$ be a positive input flag that nonidle label $j$ is available at $w$. We will dualize the entire computation, so no physical gate must produce these flags by negating ports.

For each of the $2v$ possible starting edges use a fixed choice of one endpoint. A state stores at each vertex either the blank symbol or the index of its chosen nonidle label. Start all blank. A blank is interpreted as idle at the final check. Use $v$ steps and 31 actions, one for each label and one padding action.

1. In the first step query the chosen endpoint on the starting edge. In later steps consider edges with one labeled end having mask bit one and the other end blank. Take the first such edge in a public order and query its blank end, using that edge as the required incidence.
2. At a query of $w$ on edge $e$, enable exactly the label actions $j$ having bit one on $e$ and with $`x_{w,j}=1`$. That action writes $j$ at $w$ and leaves all other entries unchanged. If no label is available the history ends with no successor. **There is no idle or skip action on a query.**
3. If there is no edge to query in a later step, enable just padding, which keeps the state unchanged. No new query then arises. At the end check agreement of both mask bits on every edge and odd total of the right sides.

Any accepting history is a witness, since only available labels were written. For the converse start on a one-edge of the chosen odd component. Follow its labels. Whenever a query arises the other end is in the same component and has the required bit. If some of the component is still unwritten, a one-edge of a path to it has a first blank end. Consequently the whole component is written by step $v$. Any remaining steps are padding. This works regardless of how many unedited vertices intervene. No step asks whether a vertex or label is ambiguous.

### Bounding every layer, including histories that fail later

Fix a nonempty input row and any tuple $`a_0`$ there. The available masks including zero annihilate all differences $`a+a_0`$. They form a vector space of dimension $`4-d_w`$ and each mask determines $`t=s\cdot a_0`$. Requiring bit one on a specified incidence either gives no mask, or selects half the space. Hence a query at $w$ has at most $`2^{k_w}`$ actions. This bound applies also to the first query because it specifies an edge.

Along any history a queried vertex is written just once. Give a prefix mass $`2^{-\sum_{w\ \mathrm{written}} k_w}`$. The empty prefix has mass one. A query has at most $`2^{k_w}`$ children each of mass $`2^{-k_w}`$ times the parent's. Padding has one child of equal mass. Dead ends have no children. Total mass at each step is therefore at most one. When $N=Q=1$ every live prefix has mass at least $`2^{-K}`$. Even with different query orders on different branches, at most $`W=2^K`$ histories reach each layer per starting edge. This bound is independent of the locations of exceptional rows.

### Circuit price

Each state uses $O(v)$ bits. For each layer the frontier predicate on an oriented edge is a constant-size test on the two endpoint states. Prefix ORs in a fixed order and their opposite rails select the first eligible incidence and detect an empty frontier. All these are **state** tests. For label $j$ the enable bit ORs over eligible incidences with its mask bit one, ANDing the selected incidence with $`x_{w,j}`$. Updating all entries by this selection and the fixed action costs $O(v)$ gates. The final checks also cost $O(v)$ gates with two rails for parity. These circuits use both polarities of the stored state and only positive occurrences of the availability inputs.

Apply the [live history lemma](histories.md) separately to each starting edge with $`m=30v`$, $r=v$, $`s+T=O(v)`$ and $`W=2^K`$. Each application takes an AND over a list of simulations. A collision can add an accepting history but cannot lose one. For each bounded input one simulation is exact on **all** live histories of that starting edge. Different starting edges can use different exact copies. OR the resulting answers over starting edges, obtaining a monotone circuit $H(x)$ for witness existence on $N=Q=1$. The size is $`O(v\cdot v\cdot v^2\cdot v\cdot W^2)`$ including all copies. The field version instead costs $`O(v\cdot v^5\cdot v\cdot W^4)`$.

## Dualizing once and combining the signs

Form $`M_{w,j}`$ by OR of the ports at $w$ violating label $j$, so it is the removal flag. Use the **dual circuit** of $H$ on $M$, exchanging AND with OR throughout and flipping constants. At each wire this computes the complement of the old wire on the complemented flags. Thus it produces $`F(Z)=1-H(1-M(Z))`$ using only positive gates. This transformation is applied to the whole simulation, including both state rails, occupancy and all merges. There is no complemented input flag and no physical complement at the output of $H$. The separator is

```math
N\ \land\ (\neg Q\ \lor\ F(Z)).
\qquad (2)
```

* Any positive has all rows nonempty. If $Q=0$ it passes immediately. If $Q=1$ no witness can exist, since evaluated on the coherent assignment every selected edge bit would cancel and the total right side would be zero. The exact simulation gives $F=1$.
* Any required negative with an empty row fails $N$. Every other one has $Q=1$ by the total price calculation and has a witness from the shared tables. Thus $F=0$.

The removal flags and nonemptiness tests cost $O(v)$ additional binary gates. The guard and its single inversion fit in (1). The output is exact for every promised word, including fewer than $b$ erasures and rows returning to uniqueness.

## What changes from the earlier bounds

The [exception enumeration](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#sharp-failure-of-this-test-and-a-repair) guesses a set of $k$ exceptional positions and then their labels at cost $`O(\binom{v}{k}31^k v^3)`$. Here the guard can also be set directly to $K=3k$ for at most $k$ arbitrary exceptional rows and deletions of at most three per remaining row. That gives $`O(v^5 64^k)`$ with no input listing the positions. Four deletions **at every row** can give $K=v$ under the dimension accounting, so there is no polynomial claim for that radius.

In [total additions](https://github.com/amcnamara/research-complexity/blob/944e6796e851ff6e7956bae02ae1c7670a737e08/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-edits/upper.md) fixed colors isolate free edges by parity because every other edge of a successful color has a fixed value. On the Bob side a row may have no nonidle label, or a unique one which a witness leaves unused. Treating each such row as a known contribution to a global parity is unjustified. Here we hash **action prefixes**, use only nonidle queries forced by one-edges, and never test for unused hash colors. The upper bound is independent of the small-set edge excess. It gives no lower measure.
