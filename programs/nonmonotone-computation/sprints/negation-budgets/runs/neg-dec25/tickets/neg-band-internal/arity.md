# What the paired states cannot retain

This strengthens [the binary obstruction](boxes.md) on the same source and explains the role of the high-arity rule. Proof arity counts how many child duties are combined at one state. All actual circuits here still have binary fan-in.

**Transition.** For every fixed $`0\lt\epsilon\lt1`$, proofs by the [distribution test](votes.md) with at most $`(1-\epsilon)k`$ children per state require $`2^{\Omega_\epsilon(k)}`$ distinct states on the [grid source](grid.md). This holds even for semantic covers of that arity without the distribution requirement, and even with arbitrary product boxes on the restricted inputs. At arity $`k+1`$, a linear number of the original gate-condition states suffices, using only AND and OR merges. Each large merge can be compiled into binary gates in linear cost. The arity ratio thus tends to one relative to $k$ for polynomial-size proofs in this language.

## Lower bound for growing arity

On [the two product spaces](boxes.md#a-slice-of-the-two-sides), use the mutual graph from (10). The assertion needed for a proof node with $d$ children is just that the parent box is contained in their union. This follows from (1) using point masses and survives restriction.

Put $`\rho=\epsilon^2/512`$ and $`\ell=\lfloor \rho k/8\rfloor`$. Use the same uniform partial matching of size $`\ell`$ as in the binary argument. At most $`2(k+1)\ell\le \rho k^2/2`$ possible pairs are removed. For a box originally missing at least $`\rho k^2`$ mutual pairs, the next random edge kills it with conditional probability at least $`\rho/4`$ until it dies. Thus if there are fewer than $`(1-\rho/4)^{-\ell}`$ states, fix one restriction leaving every nonempty surviving box with fewer than $`\rho k^2`$ missing pairs. As before the root is full on the remaining vertices and (11) is the only possible nonempty terminal.

Call a vertex small in a surviving box if its mutual degree is less than $`L=(1-\epsilon/4)k`$. Either shore has at least $`k-\ell`$ vertices, so each small vertex misses more than $`\epsilon k/8`$ edges. Counting missing pairs at both ends gives fewer than $`\epsilon k/32`$ small vertices per box, counting both shores together.

Call a nonempty box viable if its mutual graph has a matching covering every small vertex. The root is viable. No terminal is viable because (11) gives an isolated row. We show that some child of every viable parent must be viable.

Suppose all its nonempty children are nonviable. Start with a matching $P$ covering every small vertex of the parent. Discard edges not needed for that cover. Process the children one at a time, adding at most one edge to $P$ per child, always inside the parent graph.

* If an edge of $P$ is absent from the child graph, the child is already excluded.
* Otherwise try extending $P$ in the child, greedily matching uncovered small vertices to unused neighbors. This is a **temporary** extension $T$. Nonviability means it must get stuck on some vertex $v$. All neighbors of $v$ in the child are then matched in $T$.

At such a failure,

```math
|T|\lt \epsilon k/32 + d + \epsilon k/32
\le (1-15\epsilon/16)k\lt L .
```

The stuck vertex is unmatched by $P$, hence was not small in the parent. It has an unused parent neighbor even relative to $T$. This edge is absent from the child graph. Retain only the new edge and the old $P$, discarding all temporary additions. This excludes the child while keeping every earlier exclusion.

After processing all children, take the row and column choices of the recorded matching and complete the other factors independently inside the parent box. Each child misses at least one of those prescribed coordinate values, contrary to coverage. This proves the successor claim and hence the lower bound by acyclicity. The proof allows a child to appear at arbitrarily many different parents.

## Upper bound on the full cube

At grid $i$ use the cut state $`(X_i,Y_i)`$ of (6). For each row $r$ take a child with left side all of $`X_i`$ and right side

```math
Y_{ir}=Y_i\cap\bigcap_{c=1}^k\{D_{irc}=0\}.
```

These are conjunctions of original tap tests. The $`k+1`$ right sides cover $`Y_i`$ because at most $k$ cells can be occupied there. AND all children, a valid instance of (1). For the row child use the OR of its $k$ cells. To give a **binary** proof of this OR, after the first $`b-1`$ cells have failed, restrict the left side by exactly those absences and keep the same right side. Either the next cell is one, a terminal on the corresponding restriction, or add its absence to the left restrictions. This is a two-child OR merge. At the end the all-absent left side is empty. The upper guard tree then combines the grid states by the dual binary operations.

Per grid there are $`O(k^2)`$ distinct states and merging gates including compilation of the single $`k+1`$ input AND. Even the descriptions of the domains can share prefix lists. Across all grids the gate charge is $`O(N)`$. The **intermediate** duties inside a binary implementation of the large AND would normally say on the right that *some row of a set is empty*. A conjunction of tests of old wires need not express this union. The lower bound rules out curing the problem just by changing the order, varying which gate tests are kept or adding more proof sharing at small arity.

This also specifies one escape without a large proof rule. If new predicates for emptiness of a row in a set can be used on the right, namely the zero tests of the positive ANDs of the corresponding row occupancies, the same construction has binary duties throughout. Those new gates still have to be charged. The distinction concerns the language for intermediate domains, even though the positive circuit can evaluate these predicates' positive counterparts cheaply.
