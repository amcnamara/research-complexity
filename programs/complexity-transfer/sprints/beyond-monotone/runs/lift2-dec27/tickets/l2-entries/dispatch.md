# Reducing several repair entries to one rooted game

**Candidate for reuse, first test.** Three full diagonal products covered by two rectangles force a whole off-diagonal product into their union. Four products covered by three need not. There is still a general reduction from fewer entries to a rooted binary search graph if all the off-diagonal products carry the same problem. The bound counts shared vertices even when the entry cover splits every diagonal product and has no assigned parents.

## Hypotheses and bound

Take a search relation with nonempty finite input sides $A,B$ and minimum full-root binary rectangle DAG size $D$. One vertex carries one rectangle. The union of the two children covers the parent, with arbitrary enlargement, overlap and reuse. A sink must have one fixed valid answer throughout. Count all physical vertices including sinks. There is no randomness, error or communication budget for specifying the two sets of a rectangle.

In a second search problem let $W$ be the set of pairs requiring repair. Let $`R_k`$ count the least total number of vertices in a binary rectangle DAG with at most $k$ designated entries covering $W$ by their union. Entries need not be disjoint, need not respect any partition of $W$, and may include pairs outside it. The same sink rule applies to the **entire** sink. There is no charge or procedure for picking an entry. Assume separate maps $`x_i:A\to U`$ and $`y_i:B\to V`$ for $t$ tags with these properties.

1. For all $a,b,i$, the pair $`(x_i(a),y_i(b))`$ lies in $W$.
2. For every $`i\ne j`$, every valid answer on $`(x_i(a),y_j(b))`$ decodes to a valid source answer on $(a,b)$. The decoder depends only on the answer and may also know $j$. In particular it is uniform over the omitted row tag $i$.

For $`1\le k\lt t`$ the reduction gives

```math
D+1\le (k+1)\left(R_k+2^{k+1}-k-2\right). \qquad (1)
```

In particular a source cost exponential in $k$ with sufficient slack can remain exponential after **arbitrary** reassignment of the diagonal pairs to $k$ entries. This is a lower bound on a union of subgraphs, with no sum of lower bounds on intersecting subgraphs.

## Three tags first

If one rectangle covers two diagonal products it contains both crosses. Thus $`D\le R_1`$ when $`t\ge2`$. In the [previous two-parent example](https://github.com/amcnamara/research-complexity/blob/ba3ae859766e640d9483033bbc25248fee767cb2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-reverse/parents.md#two-entries-and-their-prices), two arms already had a full rectangular hull. Now suppose two entries cover three products.

If a product is contained in neither individual entry, both entries must contain its entire row set or both must contain its entire column set. Indeed a row missing from the first forces the second to take all columns, and then some row must be missing from the second, forcing all columns into the first. If there is no such first missing row, the symmetric argument with the entries exchanged applies, or both have every row.

If both entries take all columns of one tag, the rows of any different tag are covered by their union, so the corresponding whole cross is covered. The same argument works with rows and columns exchanged. In the remaining case each product lies in some one entry. Two of the three use the same entry. Thus a fixed ordered cross is always covered. Pull back the graph at those two tags and, if needed, attach one full root with the two entries as children. This proves $`D\le R_2+1`$ for $`t\ge3`$.

The stronger conclusion about a fixed cross fails for every $`k\ge3`$ at $t=k+1$. On each side specify the set of entries containing an input. For the first $k$ tags these sets are the respective singletons. For the last tag take every subset of size $k-1$ as a possible set, on both sides. Every diagonal pair shares an entry. Each off-diagonal product has a pair sharing none. This example concerns incidence alone. It explains why trying to find a single covered cross would miss the general bound.

## A binary graph for arbitrary splitting

Keep any $k+1$ tags. Add empty entry slots if necessary. Write $`L_e(i,a)`$ and $`B_e(j,b)`$ for the respective membership predicates in entry $e$. Fix a row $a$. For each entry having some row $`x_i(a)`$ choose one such tag as representative. There is a tag $j$ never chosen. The nonempty set

```math
S=\{e:L_e(j,a)\}
```

has two properties. Every member has a row representative different from $j$. For every $b$ at least one member contains the column $`y_j(b)`$, by the diagonal condition. Choose $j,S$ deterministically as functions of $a$ alone. This is valid even when entry choice on the original pairs depends arbitrarily on **both** inputs.

For each fixed $j$ make just one copy of the entire repair DAG. If a vertex has rectangle $`X\times Y`$, give it the following rectangle on the source.

```math
\{a:\exists i\ne j,\ x_i(a)\in X\}\ \times\ \{b:y_j(b)\in Y\}.
```

A witnessing tag passes through some child by the original cover. Every surviving sink answer decodes uniformly by the second hypothesis. Thus forgetting the row witness preserves every cover and physical merge. Unreachable vertices and empty sets may be pruned. When just one child suffices it can be bypassed. The number of vertices here is at most $`(k+1)R_k`$.

Split Alice by $(j,S)$ using at most $`(k+1)(2^k-1)-1`$ internal binary vertices. Route each cell to the following graph for $j$. For every nonempty mask $T$ of entries use the rectangle whose rows belong to **all** projected entry row sets in $T$ and whose columns belong to **some** projected entry column set in $T$. The cell for $(j,S)$, with all columns, lies in this rectangle for $T=S$. A singleton mask points directly to the corresponding projected entry. Otherwise choose the first $`e\in T`$ and point to its projected entry and the node for $`T\setminus\{e\}`$. This is a cover by splitting on whether the column belongs to $e$. The same smaller mask can be reused at every encounter. At most $`(k+1)(2^k-1-k)`$ further internal vertices suffice. Adding the counts proves (1). At a degenerate split only the necessary child is used, and the graph can be trimmed from the resulting full source.

The exponential additive term is a real cost of this proof. A list of covering entries alone would not supply a binary routing graph. For instance, for a forward-coordinate problem on $P$ bits the $P$ individual coordinate sinks always suffice as entries, even when full-root cost is exponential.

## Evidence and comparison

[Dispatch.lean](Dispatch.lean) proves the missing representative, the two simultaneous requirements on $S$, preservation of binary covers and uniform sink answers by the projection, and the fixed cross for three tags. Lean 4.19.0 with trust zero reports at most `propext`, `Classical.choice` and `Quot.sound`. The graph assembly and counts are hand deductions.

[dispatch.py](dispatch.py) tests all 42,875 ways to cover three diagonal blocks of two rows and two columns each by two rectangles, with arbitrary overlap. None omitted a pair in every cross. For three entries it checks all 2,401 nonempty row membership configurations on four tags and the 12,073 relevant column masks. It also checks the examples omitting part of every cross for three through ten entries.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries
python3 -B -Werror "$d/dispatch.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Dispatch.lean")
node graph/github_math.cjs "$d/dispatch.md"
```

Compare [Kushilevitz and Nisan, Definition 1.19 and Lemma 1.20](https://assets.cambridge.org/97805210/29834/excerpt/9780521029834_excerpt.pdf#page=10). In a fooling set a cross rules out a monochromatic rectangle. Here a cross may be included legally and even cheaply in fragments. We recover a single hard **rooted** problem from all those fragments. For the underlying model see [Garg, Göös, Kamath and Sokolov, Theory of Computing 2020, §2](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3). The [earlier corner argument](https://github.com/amcnamara/research-complexity/blob/cd1d961370bdbd0afad793af9a785aee49d02686/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-trace/proof.md) charges last merges for fixed terminal conflicts. Here root allocation itself is free and each projected copy preserves every merge. Independent review and priority are open.
