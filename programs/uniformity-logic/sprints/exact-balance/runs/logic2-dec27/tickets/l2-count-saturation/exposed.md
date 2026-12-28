# Exact completion of the neighbourhoods of selected marks

COUNT · [growth estimate](growth.md) · [replay](exposed.py) · candidate

Use the same labelled hosts and vote $`\phi_{8s}`$ as in (1). Write $`W(G)`$ for the winning roots. The polynomial identity is

```math
 A_n(t)=\sum_G\sum_{S\subseteq W(G)}t^{|S|}=P_n(1+t),\qquad
 [z^k]P_n(z)=\sum_{j=k}^n(-1)^{j-k}\binom jk[t^j]A_n(t).
 \qquad (5)
```

The [selection and shift principle](https://arxiv.org/pdf/1807.05772v1#page=9) occurs for overlapping marked subgraphs in Collet et al., Proposition 2. Here select successful **vertices**, giving weight one irrespective of their number of witnesses. The empty graph has polynomial one. For decision reject zero and odd sizes and at positive even $n$ test positivity with $`k=n/2`$.

**Two results.** The exposed graph of a selection consists of the edges meeting the closed three-neighbourhood of $S$. It includes all $n$ vertices. For fixed $w$ we can price exactly the part of (5) with exposed graph of treewidth at most $w$, in deterministic polynomial bit time using the specified external counting theorem. This allows arbitrary width in the completion. Yet for all sufficiently large even $n$ the **entire retained middle**, even with $`w=\lfloor n^{1/16}\rfloor`$, has absolute value smaller than the true middle by a factor tending to infinity. Thus the deleted sum cannot cancel. This tests one operation on one representation. A different representation can avoid exposing many of these edges.

## Recovering exactly the selected neighbourhoods

Write $`B_i(S)`$ for the vertices at distance at most $i$ from $S$, empty when $S$ is empty. In the exposed graph $H$ recompute $`I=B_3(S)`$ and put $`O=[n]\setminus I`$. Count simple labelled subcubic graphs $H$ with the following vertex colours and tests.

1. Give each vertex a bit for $S$ and a residual degree $`a_v`$ between zero and three. Check $`\deg_H(v)+a_v\le3`$, with $`a_v=0`$ in $I$. Require that each edge meet $I$.
2. For every $`r\in S`$, require some $x$ at distance four from $r$ in $H$ with $`a_x=0`$ and all its $H$-neighbours at distance three from $r$. No choices of $x$ are part of the colouring.
3. Count by $`j=|S|`$ and the populations $`m_i`$ of vertices with $`a_v=i`$, including the zeros. Multiply by the number $`J(m)`$ of simple graphs with these prescribed residual degrees on **these specific vertices**.

All new edges are in $O$ and there was no edge there. A walk of length at most four starting at any selected root cannot use a new edge. Before the first such edge it would already have taken at least four steps. Hence the layers are exact, and any new neighbour of a fourth-layer point is outside that root's third layer. This proves that test 2 means exactly success in the completion. Conversely exposing the specified edges in a completed graph with $`S\subseteq W(G)`$ retains all paths of length at most four from $S$. The colours, graph $H$ and residual graph are uniquely recovered. In particular two selected marks can share an arbitrarily large part of their neighbourhoods, or the same witness, without any extra factor.

For $`J(m)`$ take a particular vertex of largest positive residual degree $d$, decrement its class population, and call the remaining populations $c$. For each $`i=1,2,3`$ take $`k_i`$ neighbours from class $i$, with $`0\le k_i\le c_i`$ and $`\sum_i k_i=d`$. The factor for the transition is $`\prod_{i=1}^3\binom{c_i}{k_i}`$. Move the chosen neighbours simultaneously down one degree and recurse on those populations. Sum the transitions and use one when all residual degrees vanish. Deleting a specific vertex and its incident edges is reversible given its neighbour set. There is no choice of source and no ordering of the target set. This proves the recurrence by induction, including a zero sum when the degrees are impossible.

For fixed $w$ the tests on $H$ are fixed first-order tests with finitely many colours. Use [Zou et al., v1, Theorem 2.2](https://arxiv.org/pdf/2612.00871v1#page=6) as an **external preprint premise** on labelled graphs of treewidth at most $w$, with nonnegative rational weights. Multiply the vertex weight for its residual degree by another variable for a selected vertex. Edge weights are one. Evaluate the five variables at positive integers through $`n+1`$ and interpolate. This is the [fixed-dimensional extraction](https://github.com/amcnamara/research-complexity/blob/1a840ae281f16669a93fc90a1e8ea507fc4decb6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-count/scope.md#exact-transfer-under-the-width-restriction) with bit lengths $`O(n\log(n+2))`$ for evaluations by degree and for numerator coefficients by multiplying at most $`5n`$ linear factors. A common interpolation denominator divides $`(n!)^5`$. The cited theorem includes fixed setup and polynomial bit time for the evaluations. The residual recurrence has a fixed number of counters and at most three neighbours to choose. Its entries count labelled graphs with degrees at most three. All products and sums, including the shift in (5), have polynomial bit cost. The absolute sum of the shifted contributions of one graph is at most $`3^n`$.

The only step here lacking an unrestricted polynomial bound is the initial weighted count of the exposed graphs, with arbitrarily many simultaneously selected roots. The ordinary [covering vote](https://github.com/amcnamara/research-complexity/blob/f3300d96e6d1aad23bef5bf7b887fe5313cc9546/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-cover/plain.md) limits the **whole** third layer to at most three vertices. Saturation constrains only the neighbours of one point. Even for a leaf witness, a three-ball can look like the ball in a cubic tree and have 24 edges out. Continue one of these edges to a leaf and the others to distinct vertices. So the small cut of that proof is unavailable here.

## A bound uniform in the width

On a given set of $v$ labels, the number of simple subcubic graphs of treewidth at most $w$ is at most

```math
 C^v\,v!\,(w+1)^{5v/2} . \qquad (6)
```

Here $C$ is absolute. Compare the spanning partial-tree count of [Baste, Noy and Sau, equation (2)](https://arxiv.org/pdf/1604.07273#page=2). We use sparseness in choosing the edges. For clarity take $`1\le w\lt v`$. Every such graph is contained in a graph built from a clique of size $w$ by adding vertices on existing $w$-cliques. Indeed, remove redundant leaf bags contained in their parent. A vertex unique to a leaf bag has at most $w$ neighbours there. Delete it and complete those neighbours to a clique without increasing the width. In the single-bag case use any vertex. Induct down to $w$ vertices and reverse this process. Every clique of size at most $w$ in the constructed supergraph extends to a $w$-clique, by inspecting the last added vertex of the clique.

Encode this construction by a rooted ordered tree. The root contains the initial clique and each further bag adds one vertex to the clique it uses. Choose an earlier bag containing that clique as its parent. Such a bag exists by considering the last insertion in the clique. Specify at most one omission from the parent bag by position, using inherited order and appending the new vertex. This uses at most $`4^v`$ shapes by a parenthesis encoding, $v!$ choices of labels and $`(w+1)^v`$ choices of omissions. From at most $`wv`$ possible edges choose at most $`3v/2`$. The number of choices is at most

```math
 (w+1)^{3v/2}\big(1+1/(w+1)\big)^{wv}\le (w+1)^{3v/2}\exp(v).
```

This proves (6). Width zero gives only the edgeless graph and for $`w\ge v`$ use the complete graph as supergraph. No bound on the number of decompositions per graph is needed for this upper estimate.

## All signs, hosts and completions in the middle

Let $`s_i=|B_i(S)|`$ in the completed graph. For every contributing selection in the middle, $`s_0\ge n/2`$. Some $`1\le i\le4`$ satisfies

```math
 2s_{i-1}-s_i\ge 7n/15 . \qquad (7)
```

Otherwise four successive doublings with a loss below $`7n/15`$ would give $`s_4\gt 16s_0-7n\ge n`$. This is `Saturation.layers` in [Lean](Charges.lean).

Use just the edges meeting $`B_{i-1}(S)`$, on the $`s_i`$ nearby vertices. This graph is a subgraph of $H$. Put $`a=s_{i-1},v=s_i`$. Fix all the indicated sets in $`\exp(O(n))`$ ways. If the exposed width is at most $w$, apply (6) on those $v$ labels. Of the remaining possible incidences, at most $`3(n-a)-(v-a)`$ are available, since the $`v-a`$ new vertices have each used at least one. Choosing degrees and pairing the remaining ports therefore costs at most $`\exp(O(n))\,n^{(3(n-a)-(v-a))/2}`$ possibilities. This upper estimate even allows extra edges conflicting with prescribed distances. The total exponent of $n$ apart from the width factor is at most

```math
 v+\frac{3(n-a)-(v-a)}{2}
 =\frac{3n}{2}-\frac{2a-v}{2}\le\frac{19n}{15}.
```

Each term has absolute middle weight at most $`2^n`$. Thus even the sum of absolute contributions for $`w\le n^{1/16}`$ is at most

```math
 \exp(O(n))\,n^{(19/15+5/32)n}
 =\exp(O(n))\,n^{683n/480}.
```

The full middle has exponent $`690n/480`$ up to the same form of exponential factors by (1). The signed deleted middle is positive for large even $n$, with ratio to the true middle tending to one. No growth estimate for the runtime of the fixed-width theorem at variable width enters the argument.

This proves global failure of the truncation even though the exposure includes some edges irrelevant to a smaller certificate. Indeed the lower-bound graphs in (1) have only leaf witnesses. The argument gives no failure theorem for a truncation acting **only** on long endpoint comparisons.

## Finite replay

Run `python3 -B exposed.py` in this directory. [The script](exposed.py) compares counting by exposed graphs and residual degrees with exposing selections on every completed class representative, using the label weights from [scores.py](scores.py). The inner enumeration uses actual classes in place of the preprint algorithm. It compares each selection size separately at each of widths zero, one, two and greater than two. For width at most two repeatedly eliminate any vertex of degree within the bound, filling its neighbours into a clique. For degree two this operation is a minor by contracting one incident edge, and the reverse adds one bag of size at most three. Degree zero and one are immediate. Existence of a low vertex follows by the leaf-bag argument. This justifies the finite width tests.

Every coefficient agreed through order ten. There were 69,192 contributing rows before label weights, of which 29,732 had multiple selected roots and at least one selected root with multiple witnesses in the exposure, and 894 had multiple roots and a positive residual degree on the frontier. The recurrence used 1,001 degree states. Listed below are the signed middle sums after (5).

| Order | Width at most one | Width at most two | All widths |
|---:|---:|---:|---:|
| 6 | 360 | 360 | 360 |
| 8 | 80,640 | 504,000 | 504,000 |
| 10 | 23,133,600 | 492,065,280 | 639,938,880 |
