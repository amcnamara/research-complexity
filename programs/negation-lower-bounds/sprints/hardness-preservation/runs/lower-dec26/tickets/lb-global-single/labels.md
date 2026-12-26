# A labelled graph inside a HALF-CLIQUE orbit

**One projection works for all prices, margins and list lengths.** At the cost of $`O(\log v)`$ more vertices, place a full labelled $v$-vertex HALF-CLIQUE instance inside a vertex orbit for the same native problem. Every data bit is readable by a globally invariant positive circuit. The whole table costs $`O(V^3)`$ at the new order $V$. Thus mixed games on this set of orbits preserve the original game up to a polynomial price increase, while the single-orbit game has value one.

## The graph

Fix $`v\ge4`$ and $`\ell\ge\lceil\log_2 v\rceil`$. Write

```math
 k=\lceil v/2\rceil,\quad r=2\ell,\quad
 a=2r+1,\quad b=r+1,\quad V=v+2a=v+8\ell+2,\quad
 N=\binom V2 .
\qquad (5)
```

The $v$ data vertices are named by distinct $`\ell`$-bit words. Take complementary pairs of words and, if needed, one more word from an unused pair. Thus each value at each position occurs $`\lfloor v/2\rfloor`$ or $k$ times. The remaining vertices consist of $a$ fillers including a distinguished apex, $r$ tags indexed $1,\ldots,r$ in correspondence with position-value pairs, and $b$ satellites. Indeed $r+b=a$.

For **every** labelled graph $x$ use the following graph $`H(x)`$.

* Keep its edges on the data vertices. Join the fillers to one another and to every data vertex.
* Connect the apex to every satellite.
* Join a data vertex to the $`\ell`$ tags describing its name.
* Give tag $j$ exactly $k+j$ neighbors. To do so, join it to the first $j$ or $j+1$ satellites as required. The last tag still needs at most $b$ satellites.
* Set all other pairs absent.

Each data edge appears once and all other inputs are constants. The new threshold is $k+a$. A tag or satellite has degree at most $`\max(k+r,1+r)\lt k+a-1`$. Among the remaining vertices only $a$ are fillers. Thus every accepting clique uses at least $k$ data vertices, and every old $k$-clique extends by the fillers. This proves

```math
 \mathrm{HC}_V(H(x))=\mathrm{HC}_v(x)
\qquad (6)
```

on the entire data cube. The construction applies at **every sufficiently large host order** by choosing $`\ell=\lceil\log_2 V\rceil`$ and $`v=V-8\ell-2`$.

## Positive decoding under every labelling

Let $g$ denote the host adjacency bits with zero diagonal. In the following formulas the vertex variables refer to actual labels in a host input graph. First put $D=v+a-1+b$. The apex has degree $D$. Every data vertex has degree at most $`v+a-1+\ell\lt D`$, the other fillers have degree $v+a-1$, and tags and satellites have smaller degree than $D$. Hence on the image, the following positive test recognizes exactly the tags, which are the nonneighbors of the unique vertex of degree $D$ other than itself.

```math
 T(z)=\bigvee_{y\ne z}\left[\sum_{u\ne z} g_{yu}\ge D\right].
\qquad (7)
```

The exclusion of $z$ is a fixed wire choice. Define

```math
 T_j(z)=T(z)\land[\deg z\ge k+j]\land
 \left[\sum_{y\ne z} T(y)[\deg y\ge k+j+1]\ge r-j\right].
\qquad (8)
```

There are exactly $r-j$ later tags. If $z$ is itself one of them the last test fails. The first two tests exclude everything except tag $j$ and later tags. Thus (8) names exactly tag $j$.

Write $I(i)$ for the indices in data name $i$. Define

```math
 A_i(z)=[\deg z\ge a]\land
     \bigwedge_{j\in I(i)}\bigvee_y(g_{zy}\land T_j(y)),\qquad
 E_{ih}(g)=\bigvee_{z,y}(A_i(z)\land g_{zy}\land A_h(y)).
\qquad (9)
```

Satellites fail the degree condition, and fillers and tags have no tag neighbors. On data vertices the tag incidences are exact binary names. For every vertex permutation $`\pi`$ we obtain

```math
 E_{ih}(\pi H(x))=x_{ih}.
\qquad (10)
```

Each $`E_{ih}`$ is positive and invariant on the **whole host cube**, since permuting vertices merely reindexes the intermediate predicates and the final disjunction. The full table separates different labelled inputs into different vertex orbits. Off the image there is no claim about uniqueness of those predicates or agreement of the decoded output with native HC.

Here is a joint gate bound. All prefix counts on a list of length $V$ cost at most $`2V^2`$ binary gates by the unary recurrence. For (7) compute all prefix and suffix thresholds per row. To omit one position, OR over the splits of $D$ into a count before and a count after that position. At most $2(V+1)$ further gates per omission suffice. This costs $`O(V^3)`$ over all rows, including the degree thresholds. For (8) compute each array of later-tag flags, and again use prefix and suffix counts to omit one position. Cost $`O(rV^2)`$. Share all tests for touching a given tag before making the data names, at cost $`O(rV^2+vV\ell)`$. In (9) first compute $`\bigvee_y(g_{zy}\land A_h(y))`$ for each $z,h$ and combine against the names $`A_i`$. This costs $`O(vV^2+v^2V)`$ for all edge outputs. No input NOT or gate automorphism is assumed.

For comparison the [earlier marked path](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/law.md#a-marked-graph-with-a-uniform-random-integer) encoded optional bits in a region with constant HC answer. Here all $`\binom v2`$ data bits are independent, the threshold is preserved and the vertex cost is logarithmic.

## A two-sided game comparison

Let $`\mathcal H`$ consist of **all** vertex orbits of $H(x)$ with the above fixed naming scheme. Denote by $`\widehat P`$ the law of a uniform relabelling of $H(x)$ for $`x\sim P`$. There is a bijection between labelled data words and these orbits, hence also between arbitrary data laws and invariant host laws supported on them. The transfer never selects two different laws for the same middle position.

Use [the directed gaps](support.md#model) with superscript $`\mathrm{inv}`$ for invariant tests only. With $`C=O(V^3)`$ the joint decoding price, for every pair of labelled data laws,

```math
 d^V_s(\widehat P,\widehat Q)
 \le d^v_s(P,Q)
 \le d^{V,\mathrm{inv}}_{s+C}(\widehat P,\widehat Q)
 \le d^V_{s+C}(\widehat P,\widehat Q).
\qquad (11)
```

For the first inequality fix the host labelling. Substitution gives a positive test on data at the same price. Average its gap over labellings. For the second feed the entire shared table into a data test. Equation (10) preserves its gap exactly. These inequalities hold simultaneously on every link, and after the maximum over links and the minimum over lists, by the bijection and (6). The two host optima in this comparison restrict **only** the allowed orbits of the laws. The tests are ordinary full-cube tests.

Consequently even an assignment of ranks to these orbits with cheap full-cube score cuts agreeing just on this domain pulls back to a cheap full-cube rank on the data. Conversely cheap data cuts compose with (9) to give invariant positive functions agreeing with the required cuts on the domain. This converse does not impose the native score parity outside it.

## A pure forward link always has gap one

Fix a yes graph $x$ and a no graph $y$ in the data. There is an edge present in $x$ and absent in $y$ by monotonicity. Its decoder is one on the entire first orbit and zero on the entire second. This is even an invariant test. Thus at price $C$ every single-orbit alternating list on $`\mathcal H`$ has maximum gap one, regardless of its length.

The obstruction also applies when **only one side** is concentrated. Write $`m=\binom v2`$. For $M$ chosen yes graphs OR their $M$ conjunctions of required decoded edges. It accepts their full mass and rejects every negative graph in the domain. For $M$ chosen no graphs AND the $M$ disjunctions of edges absent from each chosen graph, testing each of those edges for **presence** on the input. The result accepts every yes graph and rejects each chosen no graph. Each construction costs at most $`C+M(m+1)`$. Hence for a forward link with gap below $`\epsilon`$ at this price, the top $M$ orbits on **each** side have total mass below $`\epsilon`$. Each support therefore has more than $`M/\epsilon`$ orbits when $`0\lt\epsilon\le1`$. This explains why the [sampling dependence](support.md#the-order-of-the-polynomial-choices) cannot in general be eliminated. For fixed $`\epsilon\lt1`$ the required support grows at least linearly in the excess price divided by $m+1$.

This is an obstruction to choosing a path **from the given supports** in the actual native game, and to replacing arbitrary invariant laws by pure laws on this fixed restricted domain. The unrestricted minimizing player may use other orbits.

## Checks

Run `python3 -B labels.py` here. [The replay](labels.py) tests all 33,856 labelled data graphs at orders four through six after deterministic shuffled labellings. It checks 502,144 decoded edges, the size and degree caps, and agreement on every old candidate clique after adjoining all fillers. It checks 35 larger frames at odd and even orders and four false-tag examples when the degree threshold in (7) is lowered to the maximum data degree.

Run the [Lean command](support.md#checks) with `Labels.lean`. [Five lemmas](Labels.lean) verify the omitted-column predicate given the row counts, tag identification given the later-tag count, vertex identity from the incidences, edge recovery and threshold arithmetic. The graph construction, gate costs, law comparison and support conclusions are hand proofs.
