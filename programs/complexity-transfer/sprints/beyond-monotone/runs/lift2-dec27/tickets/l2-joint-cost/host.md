# A simultaneous repair barrier on the fixed host

**REVERSE · reuse · candidate hand result.** Use the [fixed labelled family, two full closures, cost convention and three explicit lower premises](rank.md#fixed-comparison). Write $`\ell=\log_2 P`$. For subsets $`X\subseteq U`$ and $`Y\subseteq V`$ append $(X,Y)$ to a cost to indicate the words still required. All upper bounds below are unconditional on any connected simple four-regular host with odd charge. The lower comparisons use the same graph and singleton charge at every budget.

At **cap $`P^8`$**, the following simultaneous tests cannot establish the requested lower bound with a fixed $`\beta\lt1`$.

* Pack disjoint hard pieces of suitable order $`\Theta(\ell)`$ as below. Even with every order, every saved row, all upward changes of the projected positives and **every** negative in $V$, the minimum NOT count is $`\ell-\log\ell+O(1)`$. This holds also for **every** positive in $U$ against the enlarged local negative set below. The lists of hard faces can include families sharing every free port except one. Every free port in the example is essential.
* Allow the active negative obstruction to lie anywhere inside a host ball of radius $`R=\lceil(\log\ell)^2\rceil`$. This one test handles arbitrary overlaps, every center, and **all** positive words. It permits a completely unrestricted exterior on the negative side subject to the local obstruction. One joint network uses $`O(P(1+R)/\ell)`$ ranks. This is $`o(P/\ell^\beta)`$ for every fixed $`\beta\lt1`$. It covers the hard products from all polylogarithmic packing scales at once.
* The [residual comparison](combine.md) specifies what is still necessary for the **full** promise. The local tests do not handle every negative. A concrete failure with linearly many deletions is given below.

These results concern what correctness on the combined tests can force. An argument using further required words can give a larger lower bound. All order statements are eventual, with no subsequence.

## Local Boolean functions

Write Bob's table on edge $e$ as $`p_e+s_e j`$ at address $j$ over the binary field. Its vertex equations have slope vector given by incident $`s_e`$ and right side $`r_u=c_u+\sum_{e\ni u}p_e`$. The $`r_u`$ sum to one. Conversely any such slopes and any right sides summing to one are realized by tables. Indeed $r+c$ has even sum, and setting the non-tree offsets to zero and assigning the others from leaves towards a root realizes precisely these incidence sums. This is the [mask description](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#when-does-a-word-have-a-bob-cover). A **witness** for $y$ satisfies all enabled tuples. In the spanning subgraph of edges with $`s_e=1`$, call a component odd if the sum of its right sides is one. Include isolated vertices. There is always at least one odd component of a witness.

For a nonempty set $S$ of vertices make a local increasing predicate $`f_S`$ on its $`16|S|`$ bits. At each vertex project its enabled tuples to the internal edges of $S$. Take the binary affine hull of each projected set. Require that there exist address bits on the internal edges belonging to these hulls simultaneously. An empty list fails. A second predicate $`g_S`$ does the same after first discarding tuples with a nonzero address on any edge leaving $S$. Both increase under additions.

Both have ordinary circuits of size $`O((16|S|+1)^3)`$. For example, there are constantly many possible affine equations at each projected list. Enable an equation if it holds on the list, allowing the contradiction at an empty list. Their intersection equals the hull, since a point outside a nonempty affine space is separated by a linear functional after translation. This leaves a fixed linear number of equations and variables. The [ordinary cubic size calculation](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem) applies directly. No free input inversions are assumed when using this estimate in [the clipped construction](bands.md).

### Exact negative scope

For a collection $`\mathcal S`$ write $`V_{\mathcal S}`$ for the words with **some** Bob witness having **some** odd component contained in **one** member. It is downward closed. Then

```math
\bigwedge_{S\in\mathcal S} f_S(y)=0
\quad\Longleftrightarrow\quad y\in V_{\mathcal S}. \qquad (1)
```

For the reverse implication add the equations on this component. No edge with slope one leaves the component. Each local affine hull preserves its equation, and any assignment to internal edges counts each nonzero term twice against an odd sum. For the forward implication an inconsistent family of equations on internal edges has a binary combination with left side zero and right side one. Indeed the right-side vector is outside the image of the coefficient matrix, so extend a basis of the image to get a separating functional. Combine the chosen equations at each vertex separately. The two coefficients of every internal edge agree since their sum is zero. Extend by zero slopes on all other edges and zero right sides outside $S$. The new right sides sum to one and all enabled tuples obey their equations. The offset argument produces a global witness. Its odd components must be inside $S$. This also treats an empty row.

In particular (1) accepts **all** of $U$. Conversely a negative missed by (1) has every odd component of **every** witness outside the tested family of containers. No supplied witness or charge choice is part of the input.

### The other closure

For a partition $`\Pi`$ let $`U_\Pi`$ be the upward closure of rows with all edges between parts addressed zero. Every internal edge of every part is independent. The conjunction of $`g_S`$ over parts accepts all $`U_\Pi`$ and rejects **all** $V$. On a negative, a common assignment in the local hulls with zero crossing addresses would satisfy the global witness equations after setting those crossings to zero, impossible by the odd sum. A fixed public vector of crossing addresses works just as well if the local discards are changed accordingly. In particular these constructions have different requirements on the two sides.

## A sharp comparison with both kinds of overlap

Fix first $a=8$, or in general any fixed $`a\gt1`$. Use the [pinned packing](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#all-scales-on-that-host). It has skeleton order $`n=\Theta(P)`$ and constant $`\lambda\gt0`$ from its equation (3). Take $`t=\lceil C\ell\rceil`$ with $`C\ge2`$ so large that $`\lambda C/768\gt a+3`$. This chooses a scale in the already fixed graph. It leaves the graph and charge unchanged. There are $`L=\Theta(P/\ell)`$ disjoint induced host pieces, each of order $O(t)$ and with rectangle size on its full two-address internal product, minimized over adjusted odd charges, satisfying

```math
\log D_i\gt\lambda t/768-2,\qquad D_i\gt 2P^a+1
```

eventually. Use these pieces as parts of $`\Pi`$, with every remaining vertex a singleton.

**Lower.** The common subpromise $`(U_\Pi,V_\Pi)`$ already includes the entire [saved-row proof](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#extract-from-disjoint-pieces-without-paying-for-copies-of-a-gate). Earlier saved addresses are internal to parts. Every active address can be completed with zero crossing addresses. Raising all unprocessed exterior rows to full stays in $`U_\Pi`$. Every column in that proof uses constant tables on all noninternal edges of the active piece, with exterior vertices satisfied identically. Thus the adjusted odd charge inside supplies an odd component there, also after arbitrary downward changes to the column. Every order of pieces and every saved history obey these requirements, even when chosen adaptively. If $`2^k\le L`$ the pinned extraction on any $`2^k`$ of the pieces would give $`2P^a+1\ge\min_i D_i`$, impossible. This invokes the checked extraction as given.

**Upper.** Apply the [one-sort construction](bands.md#share-the-output-between-all-ranks) to the disjoint supports with $`h=O_a(\ell)`$, $`N\le v`$ and $`w=\lfloor c_a\ell\rfloor`$ for sufficiently small fixed $`c_a\gt0`$. The class has just one sorted output list, including the contributions of the singleton parts. Its length is at most $P+wv$. The joint price with selector fits $`P^a`$ since the local exponent can be chosen strictly below $a-1$. Apply this once to the $g$ predicates for $`(U_\Pi,V)`$ or instead to the $f$ predicates for $`(U,V_\Pi)`$. Both contain the common lower test. Therefore

```math
K_a(P;U_\Pi,V)=\ell-\log\ell+O_a(1),\qquad
K_a(P;U,V_\Pi)=\ell-\log\ell+O_a(1). \qquad (2)
```

The same order $`\Theta_a(P/\ell)`$ holds for the minimum number of joint ranks at cap $`P^a`$ on either subpromise. For the lower implication choose the above pieces with slack as specified. If $`m\le L/2`$ then $`2^{\lceil\log m\rceil}\le L`$ and the extra $6(m-1)$ gates in selection leave $`2(P^a+6m)+1\lt\min_i D_i`$. This contradicts the same extraction. Even the joint cap $`P^{a+1}`$ works for this rank comparison with our slack. The cost conclusions of (2) apply to different promises. Neither implies the corresponding upper bound with both full sides.

**One different free port.** Fix one hard piece $S$. Take its common free set to be all tuples on $S$ with zeros at crossing positions. Fix other ports there to zero and fix exterior stars to their zero-address tuple alone. For each exterior vertex $u$ let just its zero-tuple port additionally vary, keeping all other fixings. These $`\Theta(P)`$ faces have a common free core with one different free port apiece. To see hardness even with the added port fixed one, project the same active product, lowering exterior columns to the fixed indicators and lowering the unused ports on $S$ to zero. The directed differences still name an active defect. Every positive on such a face uses zero crossings and every projected negative has its odd component inside $S$.

Moreover each free port of each face is essential on the **common** subpromise. Extend its tuple to a row by choosing the internal addresses and using zero elsewhere. Removing the port gives a word below a constant-table column with a sole defect at its vertex, hence in $`V_\Pi`$ by the isolated odd component. Both words lie in the face. In fact all negatives on that face belong to the common subpromise. If the spare port is absent there is an empty exterior star. Otherwise all exterior zero tuples are enabled, forcing zero right sides there. Set the crossing addresses to zero in the equations on the active piece. For every enabled active tuple these addresses were already zero. Retain the internal slopes and set all others to zero. The right sides still have odd total and the witness now has an odd component inside the piece. Thus the shared construction works even for this overlap and its directed hardness. Arbitrary other face placements with different exteriors are addressed by the [general face bound](bands.md#other-overlaps-and-outer-circuits).

## One test for all bounded-radius placements

Let $`R\ge1`$ be an integer with $`R=o(\ell)`$. Take $`\mathcal S`$ to be the closed graph balls of radius $R$ at **all** vertices, and abbreviate $`V_{\mathcal S}`$ by $`V_R`$. If the union of any chosen active sets contains an odd component lying in such a ball, all changes outside that component are immaterial to its local contradiction. In particular every placement of every active support inside any such ball is covered without listing the supports.

In degree four each ball has at most $`1+4\sum_{j=0}^{R-1}3^j`$ vertices. Color the centers greedily at distance $2R$, using $`2^{O(R)}`$ colors, since only that many centers are within this distance. Each color has disjoint balls. Here $`h\le 16(2\cdot3^R-1)`$, $`b=P^{o(1)}`$ and $N=v$. The [growing-width estimate](bands.md#costs-at-growing-width) gives for each fixed $`a\gt1`$ a joint price $`o(P^a)`$ including selection, with

```math
w=\Theta_a\left(\frac{\ell}{1+R}\right),\qquad
m=O_a\left(\frac{P(1+R)}{\ell}\right),\qquad
K_a(P;U,V_R)\le\ell-\log\ell+\log(1+R)+O_a(1). \qquad (3)
```

The construction is independent of which local contradiction would certify a particular word. It computes (1) on the entire cube. If $`R=o(\ell^{1-\beta})`$ it beats the proposed scale $`P/\ell^\beta`$ by an unbounded factor. Taking $`R=\lceil(\log\ell)^2\rceil`$ works simultaneously for all fixed $`\beta\lt1`$.

In the pinned packing each source expander of order $t$ has diameter $`O(\log(2+t))`$. From a set of size at most half, its ball grows by a factor at least $`1+h_0/\Delta`$ where $`h_0`$ is the expansion constant. Two balls each covering more than half must meet. Each step in a shortest path can be simulated in the induced host piece within a bounded factor. The socket cycle lengths are fixed. At a socket, change one tuple coordinate at a time, moving through a retained cell tree for a different unchanged cycle coordinate. At least two cycle coordinates are retained. Across a socket edge choose a common entry and use its cell tree. All these trees, as well as the unit trees reaching the anchors, have bounded order since the alphabet is fixed. This proves the same diameter bound for the piece, uniformly over all labelled choices. Thus (3) handles the full negative tests at **every** scale $`t\le\ell^B`$ for each fixed $B$ in the permitted range, including all placements, orders, exterior choices giving a local odd component and arbitrary overlap. The hidden constants, though very large, are fixed. The radius choice eventually dominates every such diameter.

In particular, using arbitrary disjoint or almost coincident hard restrictions can only force the desired improvement by invoking additional correctness information beyond this family. The result also applies if a restriction is chosen after seeing the candidate DAG, provided its required negative words have the indicated witnesses. It does not constrain how a proof could use long-range negative words.

## Where these tests fail

A negative can defeat **every proper regional test** even after many deletions. Here is a construction on the actual host. Choose an independent set $D$ of linear size whose complement is connected. To see existence, choose a spanning tree with a maximum number $L$ of leaves. At most $2L$ vertices have tree degree different from two, by the degree sum. Together with all their neighbors in the tree this accounts for at most $10L$ vertices. Each remaining vertex has tree degree two and both tree neighbors have degree two. Its two nontree neighbors must be leaves. Otherwise add its edge to a nonleaf and remove the first tree edge from this vertex towards that nonleaf. Its former neighbor becomes a leaf and none is lost. There are at most $3L$ nontree incidences at leaves, so $`v\le 12L`$. Greedily select at least $L/5$ independent leaves in the host. Deleting these leaves preserves tree connectivity on the rest.

Start with all slopes one and all offsets zero. This gives a parity half at each star. At every vertex of $D$ fix one arbitrary incident address to zero in that list, deleting four of its eight tuples. Call the result $y$. On the connected complement the undamaged affine halves force any witnessing slope vector to be either all zero or all one there, consistently along every edge. Since $D$ is independent this determines all edge slopes. The all-zero choice forces zero right sides everywhere since every list is nonempty. Hence every witness has all slopes one and has exactly the original right sides. Its odd component is the entire connected graph. Every cover requires the same $`4|D|`$ deletions. Every proper $S$ has $`f_S(y)=1`$ by (1).

Even the extra [one-NOT mask test](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#the-producer-of-the-single-negation) accepts $y$. All original masks support each other and each damaged star has the additional zero-coordinate equation supported at its other endpoint. The uniqueness guard fails and all stars are nonempty. In the [component refinement](https://github.com/amcnamara/research-complexity/blob/9494b833a8252ab1ad3c4c615069bc9f0e5478d4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-total-deletions/components.md#the-component-bound) the surviving graph includes every edge and each damaged vertex contributes at least one to its component parameter. Thus the logarithmic parameter guarantee there also leaves this family out. These are failures of specified tests and guarantees. They give no complexity lower bound for the displayed word family.
