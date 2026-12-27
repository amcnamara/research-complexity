# Finding one advice value with all compatible local projections

Fix a connected simple cubic graph $G=(V,E)$ with $n$ edges, $t=2n/3$ vertices, expansion $`\rho\gt0`$ and a public vertex charge $`\tau`$ of odd total. Expansion counts edges per vertex on the smaller shore, so $`\rho\le3`$. All bit sums are modulo two. A word $z$ gives one bit per edge. A defect is a vertex whose incident sum differs from its charge. A Bob table has three cells, and a row chooses one cell independently on every edge. A table is **flat** if its three bits coincide. A tuple of tables reads a pattern if some choice of addresses gives that pattern.

Here is an extraction lemma for an arbitrary function $A$ of the tables with at most $`2^r`$ possible values. All distributions in the proof are auxiliary. The reduction itself remains deterministic.

## Statement

For fixed positive integer $d$ and sufficiently large $n$, put

```math
b=\lfloor \rho t/64\rfloor,\qquad L=1+4/\rho,\qquad \xi=(\rho/1536)^d,\qquad \epsilon=\rho\xi/(1536Ld).
```

Suppose $`r\le\epsilon n`$. One can first choose an advice value $a$. **After** this choice, allow any specified deletion set $`H_0`$ of at most $b/(8L)$ source edges. There then exist the following objects.

* A set $`C\supseteq H_0`$ of at most $b/4$ pinned edges, fixed tables on them and fixed addresses reading bits $`q_C`$ there.
* A connected residual graph $U$ with edge set $`E\setminus C`$, order $`u\gt t/2`$ and expansion at least $`\rho/4`$. The discarded vertices have correct parity using the pins. Subtract all pinned incident bits at each surviving vertex from its charge. The adjusted charge on $U$ is odd.
* A nonempty family of full Bob inputs extending the pins and satisfying $A(Y)=a$. Each member admits rows, using the fixed pinned addresses, realizing a sole defect at **any** vertex of a common component for that input of size at least $15t/16$ in $U$.
* For every $`T\subseteq E(U)`$ of size at most $d$, take any tuple of tables on $T$ reading some pattern extendible to a word with sole defect in the largest component of $U-T$, for the adjusted charge. That tuple occurs on $T$ in the family.

The family is the same for all tests. The realizing member may vary from one test to another. The last clause is a projection statement. It places no independence requirement on the untested tables.

## Consistent partial words

For $`J\subseteq E`$ with $`|J|\le2b`$, keep all vertices when deleting $J$. By expansion, the total order of components of size at most $t/2$ is at most $`2|J|/\rho\le t/16`$. There is a unique large component $`V_J`$. Define $`Q_G(J)`$ as the restrictions to $J$ of words with sole defect at a given vertex of $`V_J`$. Any vertex there works, since toggling a path inside that component moves the defect without touching $J$. These sets are nonempty affine spaces. Indeed a given sole defect specifies a consistent system of incidence equations, solvable on a spanning tree by elimination from the leaves, and projection preserves affinity.

If $`I\subseteq J`$, then $`V_J\subseteq V_I`$ and restriction from $`Q_G(J)`$ to $`Q_G(I)`$ is onto. Extend any allowed pattern on $I$ using a target in $`V_J`$. All fibers have equal size by translating between two preimages. Consequently the uniform distributions are consistent under restriction. This remains true after prescribing a common restriction on $`C\subseteq I`$ in $`Q_G(C)`$. There is no assumption of a simultaneous solution of all vertex equations on $G$.

## A law that can be refined

A state records a pinned set $C$, actual tables there, and a pattern $`q_C\in Q_G(C)`$ read by those tables. Let $j$ of the pinned tables be flat. For $`|C|\le b/2`$, use the following law on full Bob inputs.

1. Choose $`F\subseteq E\setminus C`$ uniformly with $`|F|=b-j`$.
2. On $`C\cup F`$ choose a uniform pattern in $`Q_G(C\cup F)`$ extending $`q_C`$. Put the indicated flat tables on $F$. Keep the pinned tables on $C$, including their unused cells.
3. Sample all other tables independently and uniformly from the six nonflat possibilities.

The pattern on $`C\cup F`$ extends to a sole defect at any vertex of $`V_{C\cup F}`$. On the remaining edges either bit can be read. Every individual input in the support therefore has all the sole-defect witnesses asserted above. This is where restricting the number and values of flat tables matters.

**Refinement identity.** Fix a further set $T$ disjoint from $C$ with $`|C\cup T|\le b/2`$. The parent law is a mixture of the child laws obtained by pinning the tables on $T$ **and** a compatible pattern on $T$ they can read. For the mixture, in step 2 draw on $`C\cup F\cup T`$ instead, still extending $`q_C`$. This set has size at most $2b$. Keep the additional bits on $T$ as the new pinned pattern. Nonflat tables on $T$ still come from step 3 and can read either bit. By consistency, forgetting the additional bits gives exactly the parent distribution of tables.

For the reverse conditioning fix the child, including both its tables and its pattern. The tables specify $`F\cap T`$. Given that intersection, the probability of the specified pattern on $T$ is independent of the locations in $`F\setminus T`$, by uniform restriction to $`C\cup T`$. The nonflat table choices on $T$ are independent as well. Thus $`F\setminus T`$ is uniform of the required smaller size outside $`C\cup T`$. The remaining flat values have the uniform conditional distribution given the new pinned pattern and all remaining nonflat tables retain their law. This is exactly the child law. Mixing only over table values and then imposing a preferred pattern would not justify that assertion.

**Lower mass.** Assume $`|T|\le d`$, $`b\ge4d`$ and $`b\ge\rho n/192`$. Prescribe any one child on $T$ with compatible pattern and tables reading it. Expose flat status on $T$ without replacement. At any exposure at least $`b/2-d\ge b/4`$ flat slots and at least $`n-|C|-b-d\ge n/2`$ nonflat slots are still available. Thus the probability of a requested flat status is at least $`\rho/768`$, and that of a requested specific nonflat table is at least $1/12$. Independently of these locations, the requested extension pattern has probability at least $`2^{-|T|}`$ since there are at most $`2^{|T|}`$ extensions and restriction is uniform. It supplies the specified values of every requested flat table. Hence the child has mass at least

```math
(\rho/1536)^{|T|}\ge\xi . \qquad (1)
```

All the preceding claims concern finite probabilities. The virtual bits sampled on nonflat pinned tables are kept only to choose a compatible address for each such table.

## Density and pruning together

In the empty state take $a$ with probability at least $`2^{-r}`$. Write $p$ for the probability of $A(Y)=a$ in the current state. It is always positive. In any permitted refinement there is a child of positive mass with density at least $p$. First pin $`H_0`$ that way. Start with all vertices and remove these edges.

Keep the current vertex set and all edges outside $C$. Repeatedly discard a nonempty shore of size at most half the current order and boundary smaller than $`\rho/4`$ times its size, whenever possible. Pin all remaining edges incident to this shore by a nondecreasing refinement. Isolated vertices need no new pins. When no such shore exists, test the bounded projections. If an extendible tuple on $T$ is absent from the support with advice $a$, refine on $T$. The child using that tuple and an extendible pattern has density zero and mass at least $`\xi`$. By averaging, another child has density at least

```math
p/(1-\xi)\ \ge\ 2^\xi p .
```

Choose such a child, delete $T$, and resume pruning. The extension test on the current graph agrees with the compatible-child test. Indeed $`q_C`$ extends to a sole defect in $`V_C`$, which lies among the surviving vertices, so all discarded vertices are correct and the adjusted charge is odd. The large component after deleting $T$ is $`V_{C\cup T}`$, since all edges at discarded vertices are pinned. A residual word with the prescribed sole defect combines with $`q_C`$ to give exactly the required global extension.

Here are the bounds ensuring every refinement was permitted. Write $h$ for the number of deliberate edge deletions, including $`H_0`$ and the tests on missing projections, excluding peeling. After $s$ missing-projection refinements we have $`2^{-r+s\xi}\le1`$. Thus

```math
s\le r/\xi,\qquad h\le b/(8L)+dr/\xi\le b/(4L). \qquad (2)
```

For the discarded union $X$, the original boundary is at most $`h+(\rho/4)|X|`$. At the first crossing of $t/2$ discarded vertices we would have $`|X|\le 3t/4`$ and boundary strictly below $`\rho t/4`$, contradicting expansion. Thus $`|X|\le4h/(3\rho)`$, and the total pins number at most $`h+3|X|\le Lh\le b/4`$.

For clarity about the order of the estimates, at the start of each test the current pins number at most $b/4$. A proposed test adds at most $`d\le b/4`$, so the refinement and (1) are already available. After selecting its child, (2) applies to the new deletion count. Before each peeling refinement the same boundary estimate applies to the proposed enlarged discarded union, so it fits as well. The process terminates since each test either succeeds on every bounded set or pins at least one new edge, and each peel discards vertices.

Take all members of the final support with advice $a$. Fix one address reading each pinned bit. The four conclusions now follow. In particular, the number of possible advice values is the only property of the advice used here.
