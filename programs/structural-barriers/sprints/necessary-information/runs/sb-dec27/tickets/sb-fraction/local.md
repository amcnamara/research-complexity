# Turning a local coloring bound into a single report library

In the [finite binary model](../sb-header/endpoint.md), a constant report is sufficient at every fixed fraction

```math
\delta\gt\log_2\rho_3\approx0.55146,\qquad \rho_3^3=\rho_3^2+1,\qquad \rho_3\gt1.
```

The proof gives a sufficient local graph question for all smaller fixed positive fractions. Unlike the [graph test](graph.md), it allows arbitrarily many questions relative to the triangular length, with arbitrary permitted observer inputs.

## A local parameter

On nonempty finite sets $F$ of suppliers and $C$ of questions, let $`r(F,C)`$ be the maximum length of a list $`(x_i,z_i)\in F\times C`$ with $`P(x_i,z_i)`$ and $`\neg P(x_i,z_j)`$ for $`i\lt j`$. Use zero when either side is empty. Write

```math
A_z=\{x\in F:P(x,z)\},\qquad C_F=\{z\in C:A_z\ne\varnothing\}.
```

Make a graph on $`C_F`$ by joining disjoint $`A_z,A_w`$. Write $`N(z)`$ for its open neighborhood. This graph is recomputed on the specified $F$. Whenever $A_z=A_w$, the corresponding vertices are nonadjacent with equal neighborhoods. Keeping one copy preserves chromatic number, and deletion cannot increase triangular lengths of any subfamilies.

For a positive integer $d$ consider the following local assertion. Suppose that

```math
r(F,N(z))\lt d \quad\text{for every }z\in C_F. \qquad (1)
```

Then the graph is properly colorable with at most $`B_d`$ colors for a finite bound depending only on $d$. In particular, the word “local” refers to the ranks in (1). A bound on the number of colors *seen* by each vertex in one particular coloring would be a different statement.

## Conditional conversion

Let $`\rho_d\gt1`$ solve $`\rho_d^{-1}+\rho_d^{-d}=1`$, and put $`\lambda_d=\log_2\rho_d`$. If the local assertion holds for $d$, then

```math
W(R,1,\lfloor\delta R\rfloor)=O_{\delta,d,B_d}(1)
\qquad\text{for every fixed }\delta\gt\lambda_d. \qquad (2)
```

As $d$ increases, $`\lambda_d`$ tends to zero. Indeed at each fixed $`\rho\gt1`$ the sum $`\rho^{-1}+\rho^{-d}`$ eventually falls below one and is decreasing in $`\rho`$. So unbounded values of $d$ with a finite local bound suffice.

**Splitting for fixed questions.** Start with a question set $C$ and all suppliers. At a node $F$ violating (1), choose such a question $z$ by public tie breaking. Split according to membership in $`A_z`$. Suppliers outside it miss $z$. Those inside it miss every member of $`N(z)`$. If the node length is $m$, the children thus have lengths at most $`m-1`$ and $`m-d`$, respectively. To see the second loss, append a list of length $d$ on $`F\times N(z)`$ to a longest child list. All earlier suppliers miss all appended questions. For the other child append one pair using $z$. Recompute the graph in each child. The potential $`\rho_d^m`$ dominates the sum at the children. This gives at most $`2^{\lambda_d R}`$ terminal classes.

**Why a local coloring works globally on its questions.** If two questions are forced to opposite labels by the same observer input, then no supplier admits both, by the separate identities. Hence if they both belong to $`C_F`$, they are adjacent in the graph computed on $F$. One bit per color of a proper coloring lets the observer send working labels on all of $`C_F`$. A question that allows both labels imposes no condition. These labels work for every supplier admitted globally, because the required answer is $`D_1(y,z)`$. The observer only needs $y$ to produce this field.

**Choosing which classes to use.** Set $`\varepsilon=(\delta-\lambda_d)/2`$. Initially $C=Z$. Build the preceding tree. If it has a terminal $F$ of length at least $`\varepsilon R`$, record its color rule on $`C_F`$, remove $`C_F`$ from $C$, discard the tree, and start again. This takes at most $`1/\varepsilon`$ removals. Concatenate the corresponding attaining lists in removal order. Every later question misses all suppliers used by all earlier lists, so the total length is at most $R$.

Keep the final tree, whose terminal lengths are all below $`\varepsilon R`$. Within each terminal, repeat the same splitting rule with threshold one. It adds at most $`2^{\varepsilon R}`$ descendants per terminal since $`\rho_1=2`$. In a final class no two incident questions are disjoint on the class. Thus one label works there for the actual $y$. The final leaf count is at most $`2^{(\lambda_d+\varepsilon)R}`$, allowing the supplier to send one leaf index in $`\lfloor\delta R\rfloor`$ bits if $`\varepsilon R\ge1`$. The report has at most $`1+B_d\lfloor1/\varepsilon\rfloor`$ bits. The reader uses the public recorded rule containing its question or the last bit for the residue. It never receives the class name.

For $`\varepsilon R\lt1`$, use no first bits and send the labels of first admitting suppliers in a public order, omitting empty blocks. There are at most $R$ blocks since they give a triangular list. This proves (2) with the stated integer budget.

## The local assertion for neighborhood length at most two

Here $d=3$. Identify equal supports first. A subfamily of length at most one contains at most one distinct nonempty support. Indeed two different supports admit a point of one outside the other, followed by any point of the other, giving length two.

On the remaining graph choose any supplier hitting some remaining question. Take the whole set $I$ of remaining questions it hits. These are pairwise nonadjacent. Remove $I$ and its current open neighborhood $L$, keeping both sets in the record. Repeat on the induced graph until empty. The union of all the sets $I$ is independent, since every neighbor of an earlier chosen set has already been removed.

Order the remaining vertices by the successive sets $L$, with arbitrary ties. When $v$ enters such a set, one of its neighbors lies in the associated $I$. The selecting supplier hits that neighbor and misses every vertex still present outside $I$, including the entire current $L$. Prepend this pair to any triangular list on the later neighbors of $v$ in the order. The result is a list in $`N(v)`$, of length at most two by (1). Hence the later neighbors have triangular length at most one. There is at most one such neighbor after the initial identification. Color in reverse order with two colors, and use a third color for the independent union. This proves $`B_3\le3`$ and the stated unconditional range of (2). Three pairwise disjoint singletons show sharpness for this local statement.

At higher rank this last argument gives a bound on triangular length of the later neighbors. Two units of length already allow arbitrarily many distinct supports, for instance all complements of singletons on a large finite set. The last greedy coloring step then needs a new argument.
