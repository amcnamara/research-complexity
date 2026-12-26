# Six tested pairs and four tag positions

The [graph criterion](criterion.md) passes every simple graph with at most five edges. At six edges it fails on the complete graph on four vertices. For this graph a direct reduction needs **only four new inputs**. It uses a single actual guard even across the different tag settings. Allow isolated positions for the original data.

## At most five pairs, all pins

A connected component with more edges than vertices must have at least four vertices in a simple graph. With at most five edges overall this forces exactly four vertices and five edges, giving two triangles with a shared edge. Otherwise the [pseudoforest rule](colors.md#distinct-representatives-for-edges) applies to every component.

In fact every book of triangles with common edge $`\{0,1\}`$ passes. Call the other vertices pages. Assign both signs by the same rule.

* Give the common edge to $1$ and each edge $`\{1,j\}`$ to its page $j$.
* Give $`\{0,j\}`$ to $0$, except when the label contains another page and omits $1$. In that case give it to $j$.

A conflict at page $j$ would require the label on $`\{0,j\}`$ to contain $1$, preventing the assignment to $j$. At $0$ a conflict would require each of two labels to contain the other page. Then both labels contain $1$ in order to assign to $0$, contradicting disjointness. Only one edge can be assigned to $1$. Thus (5)–(6) of [the criterion](criterion.md#if-the-graph-passes) work, with a linear bound in $`B+1`$ for five edges because there are at most ten active positions. Unused positions and arbitrary additional pins are allowed.

There is also a direct bound of $`m(4h+3)`$ for a book on $m$ active vertices. Write $`A_i=A(x\cup\{i\})`$, $`A_{ij}=A(x\cup\{i,j\})`$, $`D_i=D(x\setminus\{i\})`$, and $`D_{ij}=D(x\setminus\{i,j\})`$. For every page $j$ use

```math
\begin{aligned}
T_0&=A_0\lor(D_0\land x_1),\\[0pt]
T_1&=A_1\lor D_{01},\\[0pt]
T_j&=A_j\lor\big(D_{1j}\land(D_{0j}\lor A_{1j})\big).
\end{aligned}
```

At a pivot every individual insertion and deletion is safe as in [the proof of (4)](colors.md#distinct-representatives-for-edges). The common edge is handled by $`T_1`$ exactly as there. On $`\{1,j\}`$ an illegal double insertion would have $`D_{1j}=A_{1j}=1`$, forcing $`T_j=1`$. Double deletion requires $`T_j=1`$ with $`A_j=0`$, so $`D_{1j}=1`$. On $`\{0,j\}`$ with both absent, $`x_1=1`$ forces $`T_0=1`$, while $`x_1=0`$ gives $`D_{1j}=D_{0j}=1`$ and forces $`T_j=1`$. With both present, double deletion requires $`T_0=T_j=1`$ and hence $`x_1=1`$. Then $`A_{1j}=A_j=0`$, forcing $`D_{0j}=1`$. Thus both the intersection and union stay pivotal on every tested pair. Each formula uses at most four copies of the continuation and three additional gates.

## The complete graph on four vertices fails

For every pair $d$ take the negative request labeled by its two complementary vertices. Count how many such edges each vertex receives. Some vertex $k$ receives at most one since the total is six. Two distinct other vertices $i,j$ then receive $`\{i,k\}`$ and $`\{j,k\}`$, respectively. The positive request on $`\{i,j\}`$ with singleton label $`\{k\}`$ conflicts at either endpoint. This proves failure using only six negative and twelve positive requests.

## A direct price comparison

Take any positive $H,G$ with $B$ binary gates jointly and increasing total answer $`f(x)=H(x,\neg G(x))`$. As before, set $`A=H(x,0),D=H(x,1)`$, and write $`W=\{x:A=0,D=1\}`$. Let $P$ be the minimum positive circuit size agreeing with $f$ on $W$. Let $h$ be the binary size of the positive continuation, so $`P\le S_0(f)\le P+h`$ by feeding a separator to the continuation.

Add four tag bits $t$ and test all six pairs among them. With $`K=[|t|\ge 3]`$ and $`L=[|t|\ge 1]`$, define

```math
\begin{aligned}
G'(x,t)&=K\lor(G(x)\land L),\\[0pt]
H'(x,t,z)&=A\lor K\lor(D\land L\land z),\\[0pt]
H'(x,t,\neg G'(x,t))&=A\lor K\lor(f(x)\land L).
\end{aligned}
\qquad (11)
```

The identity follows by splitting on $K$ and $L$. This is one total increasing bit. Pivots are exactly the data pivots with tag weight one or two. At these tags $`G'=G(x)`$. Denote the least joint size of a positive vector passing the six tests for this guard by $`Q_6`$. Then

```math
Q_6\le P\le 4Q_6+19,\qquad
n'=n+4,\qquad B'\le 2B+14 .
\qquad (12)
```

For the source count, retain the input cone of the old NOT, with at most two copies of each remaining binary gate for the frozen branches. Compute the OR and AND within each of two disjoint tag pairs. For $K$, take the AND of each pair's AND with the other pair's OR and disjoin those two results. One further OR gives $L$, for eight binary gates in total. Charge six more to combine signals in (11). The new source uses exactly one NOT in addition to the stated binary budget.

For $`Q_6\le P`$, broadcast one separator on the data to all outputs. At a low pivot the image can only decrease the word and at a high pivot it can only increase it. In both cases the positive guard is unchanged. For the other inequality take **any** passing vector $T$. Put

```math
b_{ki}(x)=T_i(x,\{k\})\quad(i\ne k),\qquad
J(x)=\bigwedge_{k=0}^{3}\left[\sum_{i\ne k} b_{ki}(x)\ge 2\right].
\qquad (13)
```

* At a low data pivot, set only tag $k$. If two of the three other signals vanish, testing their pair would insert both and activate $K$, changing the guard. Every row has at least two ones.
* At a high data pivot, $`b_{ki}`$ and $`b_{ik}`$ cannot both be one. By positivity both signals would still be one at tag set $`\{i,k\}`$. Testing this pair would delete both, killing $L$ and changing the guard. There are at most six ones across all four rows, while acceptance would require at least eight.

Thus $J$ agrees with $`\neg G=f`$ on $W$. Its positive circuit uses four copies of the **joint** vector with the tags frozen. Three-input majority costs four gates via $`(a\land b)\lor((a\lor b)\land c)`$. Combining the four majorities costs three further ANDs. This proves (12) with unrestricted DAG sharing and no restriction on how the vector is found. [Six.lean](Six.lean) checks the extraction using an equivalent contradiction. Two ones in row $0$ force the two corresponding rows to point to each other if all four rows pass.

A size upper bound for these six tests in (12) bounds the cost of deletion on the original bit, with additive $h$ for its continuation. Conversely, a positive circuit for any given increasing answer itself supplies a broadcast vector for every pair. Consequently the universal polynomial questions are equivalent. This argument permits arbitrary redesign in both minima. It gives no superpolynomial lower bound.

**Removing one pair.** Removing any one of the six pairs gives a book with two pages. The unconditional construction above passes **all** settings of all remaining coordinates for every one-NOT source. This strengthens the [earlier omission control on ten prescribed squares](https://github.com/amcnamara/research-complexity/blob/82b470f13ff888e15c822ac121649225d9c97688/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-directions/guard.md#fewer-tested-words-and-a-sharp-omission-control). Six is the first edge count at which the criterion fails. The possibility of general polynomial deletion remains open even there.
