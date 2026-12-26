# A common random vector on any four raw positions

**The endpoint is attainable.** Fix any exact increasing $`f(x)=H(x,\neg G(x))`$ on the full $n$-cube with positive $H,G$ and $B$ binary gates jointly. Write $h$ for the binary size of the continuation with its complemented input treated as a leaf. There is a law of positive vectors of **maximum joint size** at most $`20h+88`$ preserving the supplied guard with probability at least $`8/9`$ at each required pair and pivot. The same bound holds for mean size. The law can use 72 equally likely choices counting repetitions. The law sees the circuit and the four designated positions once. It receives neither the input nor a pair selector when choosing a circuit.

One further bound will be useful. Suppose a positive random bit $P$ on the same inputs predicts $f$ at every pivot with probability at least $`q\in[1/2,1]`$. If its mean or maximum cost is $u$, the corresponding vector cost is at most $`u+20h+92`$ at success

```math
p(q)=1-\frac{1-q}{3(2-q)}
=\frac89+\frac{2q-1}{9(2-q)} .
\qquad (1)
```

Each draw is a deterministic nonuniform DAG using binary AND and OR. Charge every physical gate once including shared producers, with free wires, fan-out, inputs and constants. There is one unary NOT in the supplied source and none in a drawn vector.

## When does a pair need protection?

Words are sets of raw positions. Write

```math
A(x)=H(x,0),\quad D(x)=H(x,1),\quad W=\{x:A(x)=0,\ D(x)=1\}.
```

At pivots $`x\in W`$ we have $`f(x)=\neg G(x)`$. Both $f$ and $G$ are increasing, so comparable pivots agree on $G$. Write $R$ for the four designated positions. For $`i,j\in R`$, use subscripts $i,ij$ on $A$ to mean inserting the indicated positions and on $D$ to mean deleting them, always from $x$. For instance $`D_{ij}=D(x\setminus\{i,j\})`$. All other positions are still ordinary inputs.

At $x$ test $`e=\{i,j\}\subseteq R`$ by replacing its two bits with the indicators that their respective signals are zero, obtaining $y$. If both $`x\cap y`$ and $`x\cup y`$ are pivotal then $`G(y)=G(x)`$ by comparability and positivity. The outer formula below guarantees safety for any single insertion or deletion. Thus even when one change of each kind occurs, both bounds are pivotal. Only two simultaneous changes of the same kind need more care.

* If both endpoints are absent and $`A_{ij}=1`$, request a **positive** assignment at $e$ with label $`X=x\cap R`$. A one at either endpoint prevents the double insertion.
* If both are present and $`D_{ij}=0`$, request a **negative** assignment at $e$ with label $`C=R\setminus x`$. A zero at either endpoint prevents the double deletion.

Empty labels will need no assignment. A nonempty label is either a singleton or the full two-element complement of its edge in $R$. Each request can be assigned to one endpoint or omitted. Use the [signed endpoint condition](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/criterion.md#endpoint-choices) on the requests retained.

> A positive $`(\{i,j\},X)`$ and a negative $`(\{i,k\},C)`$ must never both be assigned to $i$ if $`k\in X`$, $`j\in C`$ and $`X\cap C=\varnothing`$.

## Four ways to assign requests

Permute the four positions uniformly onto $`0,1,2,3`$. Start with the directed cycle $`0\to1\to2\to3\to0`$. Add the two arrows $`0\to2`$ and $`1\to3`$ to obtain a tournament. In a second graph add both reverse diagonals too. Every triple in this second graph has a unique directed triangle consisting of two consecutive cycle arrows and the closing diagonal.

For a singleton request with label $`\{k\}`$ and edge $`\{i,j\}`$, use the successor of $k$ around that triangle on $`\{i,j,k\}`$. The **restricted** rule retains this assignment only if its arrow belongs to the tournament. It drops exactly two of twelve requests, one per reverse diagonal, since each such diagonal closes just one triangle.

For a double request assign the edge to the tail of its tournament arrow. The **restricted** rule retains only cycle edges, dropping two of six. The full rules omit nothing. Apply these same definitions to either sign.

| Choice | Positive single | Positive double | Negative single | Negative double |
|---|---|---|---|---|
| Tournament | restricted | full | restricted | full |
| Both diagonals bidirectional | full | restricted | full | restricted |
| Favor positive | full | full | restricted | restricted |
| Favor negative | restricted | restricted | full | full |

Every row avoids conflicts. Two singleton requests that might conflict come from the same triangle with two different starting vertices. The successor map is injective there. Two double labels on intersecting distinct edges share the fourth vertex. Finally, if a double request on $`\{i,j\}`$ takes $i$, then an opposite singleton could conflict only by following $`j\to i`$. On a cycle edge this arrow is absent. On a diagonal the table always restricts the opposite singleton to the tournament, which has only $`i\to j`$ on this edge.

By symmetry each fixed singleton is missed with probability $`1/6`$ under its restricted rule and each fixed double with probability $`1/3`$ under its restricted rule. The transitivity here is on edge-label pairs of the specified size. We will use only these marginal probabilities.

## Implementing the table with ordinary positive gates

Use the following partial version of [the earlier construction (5)](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/criterion.md#if-the-graph-passes). Let $`a_{ij,k}`$ be the indicator that the positive singleton with label $`\{k\}`$ on $`\{i,j\}`$ goes to $i$, and $`b_{ij}`$ the indicator that the corresponding positive double goes to $i$. For distinct $i,j,k$ write $l$ for the fourth vertex. Compute

```math
\begin{aligned}
M_{ij,k}&= D_{ik}\lor (a_{ij,k}\land x_k)\lor (b_{ij}\land x_l),\\[0pt]
U_i&=\bigvee_{j\in R\setminus\{i\}}
  \left(A_{ij}\land\bigwedge_{k\in R\setminus\{i,j\}}M_{ij,k}\right),\\[0pt]
T_i&=A_i\lor(D_i\land U_i).
\end{aligned}
\qquad (2)
```

Output constants off $R$. At a pivot any inserted $i$ must have $`A_i=0`$ and any deleted $i$ has $`A_i=0,T_i=1`$, so $`D_i=1`$. These are the individual safety claims.

For a requested positive assignment retained at $i$, the edge term in $`U_i`$ is true. For each other position $k$ outside that edge, if $`x_k=0`$ then $`D_{ik}=D(x)=1`$. If $`x_k=1`$ then either the selected singleton provides $`a_{ij,k}\land x_k`$ or the selected double provides $`b_{ij}\land x_l`$. Also $`D_i=1`$, so $`T_i=1`$. With the empty label all the deletion tests are one and either endpoint suffices.

For a requested negative assignment on $`\{i,k\}`$ retained at $i$, we have $`D_{ik}=0`$ and $`A_i=0`$. Any term of $`U_i`$ with $`A_{ij}=1`$ must have $`x_j=0`$, hence $`j\in C`$. The test $`M_{ij,k}`$ in that term cannot hold. Otherwise a positive assignment to $i$ has label $`\{k\}`$ or $`\{k,l\}`$ contained in $x$, disjoint from $C$ and containing $k$. This is the forbidden conflict. Thus $`T_i=0`$. With the empty label every $`A_{ij}`$ is zero.

These deductions are pointwise. An omitted request allows a possible failure only at its own label and sign. The calculation of (2) uses neither the sign of the pivot nor any negative assignment bit. Copy the positive continuation with constants plugged in for the complemented wire and any forced raw positions. The four $`A_i`$, four $`D_i`$, six $`A_{ij}`$ and six $`D_{ij}`$ cost at most $`20h`$ jointly. For constant assignment bits, each of twelve ordered incidences uses at most four ORs for its two $M$ values and two ANDs to combine them with $`A_{ij}`$. The four final outputs each use two ORs for $`U_i`$ and two gates for $`T_i`$. This gives $`20h+88`$.

## Two laws

**No predictor.** Take the first row with probability $`2/3`$ and the second with probability $`1/3`$. Choose the permutation independently. Any particular singleton is omitted with probability $`(2/3)(1/6)=1/9`$ and any double with probability $`(1/3)(1/3)=1/9`$, regardless of sign. At a fixed pivot and tested pair at most one such request matters. This proves the stated maximum bound with no dependence on pins or on the cost of computing the guard beyond the source budget.

**With a predictor.** Use a biased choice with probability $`\alpha=1/(2-q)`$ and otherwise the first row. Draw the permutation independently of this choice and of $P$. In the biased case use the positive-favoring row when $`P(x)=1`$ and the negative-favoring row otherwise. This instruction is implemented **inside a positive circuit chosen before seeing the input**. Indeed the positive assignments in the negative-favoring row are retained unchanged in the positive-favoring row. Every assignment bit in (2) is consequently a constant or $`P(x)`$. Only four further ANDs are needed for the shared products $`P(x)\land x_k`$. The predictor is computed once on biased draws. Costs are bounded by $`20h+92+u`$ for a maximum budget and $`20h+92+\alpha u`$ for a mean budget.

If $`G(x)=0`$, just the double insertion can change the guard. The positive-favoring row prevents it. If $`G(x)=1`$, just the double deletion can change the guard. The negative-favoring row prevents it. Thus a correct prediction suffices in the biased case. Conditional on a wrong prediction the permutation is still uniform. The worst singleton and double error bounds are respectively

```math
\frac{1-\alpha}{6}+\frac{\alpha(1-q)}6
=\frac{\alpha(1-q)}3
=\frac{1-q}{3(2-q)}.
\qquad (3)
```

This proves (1). The probability promise is for each fixed input and pair. There is no requirement that a draw work simultaneously on all tests.

## A strict improvement for free choice of a tiny gap

If $f$ has $m\ge1$ minimal true words, choose a uniform one and output the conjunction of its positions with total branch probability $`q=m/(2m-1)`$. On the remaining probability output one. Every false word is correctly classified with probability $q$ and every true word with probability at least $`1-q+q/m=q`$. For the zero function use constant zero. Thus with at most $`n-1`$ predictor gates per draw, (1) gives

```math
p(q)=\frac89+\frac{1}{9(3m-2)}.
\qquad (4)
```

The law may have exponentially large support. Generating or listing its support is outside the gate count in the question. The improvement in (4) need not be inverse polynomial. The basic $`8/9`$ law does not require any knowledge of the minimal true words.
