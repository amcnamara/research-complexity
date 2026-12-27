# Which Tseitin labels can a list omit?

**Result.** The [list threshold](lists.md) admits a graph formula on every finite connected simple graph with odd total charge. At three or more addresses it counts the labels realizable as the only answer. At two addresses it subtracts the largest of four quantities below. Only the first can occur for vertex labels. These deductions extend the supervisor's proposed bridgeless and robust regular cases. They use no lifting inequality.

Write $G=(V,E)$, $`h=|V|\ge2`$, $`n=|E|`$, $`d_v=\deg(v)`$ and $`c:V\to\{0,1\}`$ with $`\bigoplus_v c_v=1`$. In a word $`x\in\{0,1\}^E`$ the **defects** are the vertices where the XOR of incident bits differs from $c_v$. Use the whole Index product on edge bits. The two games use the same private inputs but different answers.

* A vertex label names any defect.
* A clause label $`(v,r)`$ also specifies the entire wrong pattern $r$ on its incident edges. It names the clause false exactly at that local pattern. Count occurrences separately. There are $`M=\sum_v 2^{d_v-1}`$ such labels.

## Why one preserved edge suffices

Call a label critical if some word has just that answer. Each word has an odd number of defects, since each edge is counted twice. Any prescribed odd defect set occurs. Pair the vertices whose incident parity must change from an initial word and toggle along connecting paths. Each path changes only its endpoints. These standard facts appear in [Göös and Pitassi, §4.1](https://www.cs.toronto.edu/~toni/Papers/block-sensitivity.pdf#page=18).

**Preservation lemma.** For any word $x$ and any edge $e$, there is a defect $v$ of $x$ and a word $y$ whose sole defect is $v$, with the same bit as $x$ on $e$ and the same entire star at $v$.

Delete $e$. There are at most two components, precisely one containing an odd number of the original defects. Root a spanning tree in each component. In the odd component choose a deepest defect $v$. All other defects in that component lie outside its rooted subtree and occur in even number. Pair them there, using tree paths that avoid $v$. Do likewise in the other component, if any. Toggling the paths preserves all requested edges. The defect counts here are always those in the original graph with the bit on $e$ retained.

Consequently the critical labels cover every word, and every global cover contains all of them. For **any** list $L$ the values possible at $e$ among its misses are exactly those at $e$ on words whose sole label is critical and omitted from $L$. Apply the lemma to a missed word for one inclusion. The other is immediate. The witnessing vertex may depend on $e$. Preserving two bits at once would be an unnecessary stronger assertion.

Let $w_v$ count the critical labels at $v$. Then the global list price is

```math
\tau=\sum_{v\in V}w_v,\qquad w_v=\begin{cases}1&\text{vertex},\\[0pt]
2^{d_v-b_v}&\text{clause},\quad b_v=\#\text{ components of }G-v.\end{cases}
```

Indeed a wrong star pattern extends to a sole defect at $v$ exactly when on the edges from $v$ into each component of $G-v$ it has XOR equal to that component's total charge. These disjoint equations are necessary by cancellation and sufficient by the path argument separately inside each component. Their sum enforces wrong parity at $v$. This recovers minimal unsatisfiability in the 2-connected case, [SAT 2022, Lemma 2.18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol236-sat2022/LIPIcs.SAT.2022.6/LIPIcs.SAT.2022.6.pdf#page=8). Counting every clause at a cut vertex would overcharge.

## Two positions and two lists

For a critical label at $v$, call $e$ fixed if every word with this sole label has the same bit there. For vertex labels this happens exactly on bridges. For clause labels it happens precisely for

```math
v\in H_e=\{v:\text{every cycle containing }e\text{ passes through }v\}.
```

Thus $H_e=V$ for a bridge. Otherwise $H_e$ includes the endpoints and every other $v$ for which deleting $v$ makes $e$ a bridge. To prove the criterion, differences of two sole-defect words at $v$ are even subgraphs, disjoint from its star when the pattern is named. Even subgraphs decompose into cycles by successively removing a cycle. Conversely any permitted cycle flip preserves the sole label.

For distinct edges $e,f$ let $`A_{ef}(u,v)`$ count the critical labels fixing both bits to $`(u,v)`$ on their respective sole-label words. At saving $`s=\tau-t\gt0`$ a forced parity comparison of right side $`u\oplus v`$ is available from this orientation exactly when

```math
s\le\min\{A_{ef}(u,v),A_{ef}(1-u,1-v)\}. \qquad (1)
```

Each list must omit at least $s$ critical labels. Every omitted critical label supplies genuine missed words. Conversely omit any $s$ counted labels and keep just the other critical labels. Every missed word has the prescribed bits by **two separate applications** of preservation. This proves (1), even when there are additional noncritical labels or many defects.

## Four graph quantities

For a vertex set $U$ write $`w(U)=\sum_{v\in U}w_v`$. A bridge shore is either component left by removing a bridge. Take the maximum over an empty family to be zero. The exact saving $`\tau-t_2`$ is the maximum of the following quantities. For vertex labels use only item 1. All four use the whole graph, including attachments.

1. **Three disjoint bridge shores.** Maximize $`\min\{w(A),w(B),w(C)\}`$ over three pairwise disjoint bridge shores.
2. **One bridge $e$ and one nonbridge $f$.** For the two shores $A,B$ of $e$ maximize $`\min\{w(A\cap H_f),w(B\cap H_f)\}/2`$.
3. **A pair with connected deletion.** For $e,f$ with $`G-\{e,f\}`$ connected maximize $`w(H_e\cap H_f)/4`$.
4. **A series class.** Group nonbridges having exactly the same family of cycles through them. For a class $K$ of size at least two, $H=H_e$ is the same for all $`e\in K`$. Maximize
```math
\frac{w(H)-\max_{P} w(H\cap P)}2, \qquad P\text{ a component of }G-K.
```

**Proof for bridges.** For a sole defect, a bridge bit equals the charge of a shore XOR the indicator that the defect lies in that shore. Two bridges give three regions, with the two outer shores disjoint. Their only complementary pair of bit patterns arises by moving the sole defect between the two outer shores. Thus (1) holds exactly when both outer shores have weight at least $s$. This is equivalent to both bridges having both shores of weight at least $s$.

Contract the components left by deleting all bridges. The resulting tree's edges passing that weight test form a connected subtree when nonempty, since intermediate edges also pass. If it is a path, a sole defect beyond one end satisfies all comparisons among them. If it branches, take three outgoing shores at that branch. On each pair the equation demands exactly one of the two corresponding shore indicators, obtained from the bridge bits by XOR with fixed charges. The three pair equations conflict. Conversely three pairwise disjoint qualifying shores give the same contradiction. This proves item 1.

**Proof for mixed and independent pairs.** In item 2, at any eligible vertex the bridge bit is prescribed by the side. A cycle through the other edge bijects critical patterns with opposite values there while preserving the bridge bit. The two shores therefore contribute half of their eligible weight to each orientation with their bridge bit. Both parities become available at the same saving. In item 3 either edge can be toggled without toggling the other, by taking a cycle through it avoiding the other edge. This permutes sole-defect patterns at each eligible vertex and makes the four counts equal. In both cases *any* comparison already gives a contradiction on the same pair.

**Proof for series classes.** Two nonbridges have disconnected joint deletion exactly when they are in the same class. Indeed a cycle through one avoiding the other exists exactly when the first remains a nonbridge after deleting the other. Contract the components of $G-K$. The remaining graph is a cycle, allowing two parallel edges. No edge can be a loop, which would give a cycle avoiding the rest. Every edge lies on a cycle and every simple cycle in the quotient lifts by paths in the components and hence uses every edge of $K$.

Deleting a pair of class edges gives two arcs of components. For one arc $U$ the XOR of the two bits is its charge XOR the indicator of a sole defect in $U$. A cycle through the pair flips both bits. For the parity corresponding to a defect in $U$ the two complementary counts are both $`w(H\cap U)/2`$. Thus each comparison at saving $s$ specifies an arc with eligible weight at least $2s$.

If $2s$ exceeds the total eligible weight outside a heaviest component, all such arcs contain that component. Placing the sole defect there gives a common solution on this class. Otherwise the complement of **every** component qualifies. The equations for consecutive class edges now demand the charge of the isolated component on their XOR, as if each component were defect free. Summing gives zero on the left and one on the right. This proves item 4.

At a saving above all four quantities there are no comparisons of types 2 or 3. The bridge equations and each series class involve disjoint sets of edge variables, so their separate solutions combine. At a positive saving attained by any item the indicated contradiction suffices. This completes the formula.

## Finite checks

[graphs.py](graphs.py) works directly with actual edge words, one odd charge at vertex zero and no assumed distribution. Changing to any other odd charge translates the words by a fixed edge assignment with the required even parity difference. This bijects the labels, flips fixed bits consistently, and leaves the thresholds unchanged.

For all 771 connected labelled simple graphs of orders two through five, the replay enumerates 55,894 words. It tests single-edge preservation through the sole-label fibers, the cycle criterion for fixed bits and the structural formula against the inconsistent-equation threshold from (1). Through order four it also checks prices by inspecting all 99,064 lists over both label alphabets directly. The closed formula and the preservation argument are hand proofs.
