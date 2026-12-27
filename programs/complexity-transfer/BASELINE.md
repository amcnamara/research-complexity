# What a resolution proof costs on restricted address sets

**Opening candidate · hand proof · independent review and priority open.** This upper bound is a control for proposed lifting lower bounds. It specializes the usual simulation to a possibly correlated set of Alice addresses.

## Statement

Let $F$ be an unsatisfiable CNF on $n$ bits with a resolution refutation DAG whose nodes are non-tautological clauses. Use only binary resolutions with both pivot signs absent from the resolvent. At node $u$ write $V_u$ for its variables and $i_u$ for its pivot if derived. Alice holds $a\in A$ for any nonempty $A\subseteq[m]^n$, Bob holds $`b\in(\{0,1\}^m)^n`$, and $z_i=b_i[a_i]$. Put $`p(S)=|\pi_S A|`$. A rooted binary rectangle DAG finding an input clause falsified by $z$ needs at most $`\sum_{u\ \mathrm{axiom}}p(V_u)+\sum_{u\ \mathrm{derived}}(2p(V_u\cup\{i_u\})-p(V_u))`$ nodes including sinks. The root covers all pairs, each internal rectangle is covered by its two children, and the output must be valid on the entire sink rectangle. Reuse is free.

## Proof

Read the proof backwards, starting with the empty clause. At a clause node $u$, keep one entry per attained address pattern on $V_u$. Its Alice set fixes this pattern inside $A$. Its Bob set fixes the selected table bits at those addresses to falsify the clause. Both sets are independent of the path by which the entry was reached. The empty clause has one root entry. An axiom needs one sink per entry.

Consider an entry with pattern $a_0$ at a derived node, resolving $C\lor x_i$ with $E\lor\neg x_i$ into $C\lor E$. Let $t$ be the number of addresses possible at $i$ among Alice inputs extending $a_0$. Use a binary partition of those choices on Alice's side, costing $t-1$ internal nodes. Once the address is fixed use one binary Bob node to split on that table bit, costing $t$ nodes over the choices. Count the entry itself as the first node, including when $t=1$.

At a Bob branch go directly to the appropriate premise entry. A zero falsifies $C\lor x_i$ and a one falsifies $E\lor\neg x_i$. In either case the parent pattern plus the pivot address restricts to an attained pattern on the required premise. The child rectangle can include additional pairs, all of which falsify that premise. This is where the model permitting a covering pair of children is used. Requiring exact partitions along every incoming edge would change the problem.

The cost of the entry is $2t-1$. Across all its clause's entries the sum of $t$ is exactly $`p(V_u\cup\{i_u\})`$. All references to a given premise entry reuse it. The proof order keeps the graph acyclic. Prune unreachable entries. This gives the bound including all sinks.

## Two comparisons

For the full product $A=[m]^n$ and width $w$, length $L$ counting nodes, this costs at most $(2m-1)Lm^w$. If all addresses are equal, every nonempty projection has size $m$ and the bound is at most $2mL$ regardless of width. For $m=1$ the underlying search has no communication difficulty on Alice's side. Thus retaining the same one-coordinate address marginals says little about the size of this particular construction.

The full-product lower-bound target concerns *arbitrary* rectangle DAGs. The estimate is an upper bound from a supplied refutation. A lower bound on the number of entries in that simulation would leave redesigned DAGs open. See the [source comparison](LITERATURE.md) and [finite control](control.py).
