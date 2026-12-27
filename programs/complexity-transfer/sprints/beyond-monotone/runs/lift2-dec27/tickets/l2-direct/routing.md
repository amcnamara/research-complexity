# A projection preserving many different affine ranks

**ESCAPE · hand reduction for [adaptive choices](adaptive.md).** Keep the fixed family, labels, singleton charge, two full closures and physical cost convention of [the grouping proof](groups.md). The argument works with any request matching or tree shapes in the stated construction. The guest $H$ and the cubic core have separate uses. Put a binary span problem inside $H$. Use the core for independent changes of rank. No minor theorem is needed for the first size range below.

## Simultaneous input map

Fix any $`n\ge2`$ binary columns, one per input bit $`x_i`$, and a binary target. Use dimension at most $`n+1`$ by restricting to the joint span. Suppose the predicate is nonconstant. Let $`B\ge1`$ be an integer. For a partition $`\pi`$ into groups of at most $B$ host vertices let $`R_\pi`$ be the sum of affine dimensions of boundary lists from [the grouping proof](groups.md#separate-directly-on-the-boundary). Membership of a string means that there is a coherent internal address choice within the group. No connectivity is needed here.

For some constant $`c\gt0`$ depending only on the family, suppose

```math
n^2/\log_2(2n)+nB\le c v/\log_2^2 v.
\qquad (1)
```

There is one map $`Z(x,U)`$ into the ports, where $U$ is any subset of **all directed incidences of internal core edges**. Such an incidence is one end of an undirected edge, so there are $`3r'`$ positions on the cubic core of order $`r'`$. The map uses just positive wires and constants in $x$ and the membership bits of $U$. It has the following properties.

1. Every yes word maps above a single coherent Alice word. Every no word maps below one common collection of Bob tables for that word, independent of $U$.
2. For **every** partition $`\pi`$ as above all boundary lists are nonempty and

```math
R_\pi(Z(x,U))=a_\pi+|x|+|U\cap E_\pi|,\qquad |E_\pi|\ge\eta v .
\qquad (2)
```

Here $`E_\pi`$ consists of the core incidences crossing group boundaries, the integer $`a_\pi`$ does not depend on $`x,U`$, and $`\eta\gt0`$ is fixed. Every partition gets the **same** coefficient one for every source variable. Its dependence on the padding can differ. The statement is simultaneous even for partitions chosen after the port word is seen.

For a matrix with $M$ nonzero entries, $`M+nB`$ may replace the left side of (1). The optional stronger range at the end requires one additional external theorem.

## Two disjoint expanders in the host

The core already has expansion bounded below, order $`r'\ge v/2`$ and degree three. Equation (1) implies $`B=o(v)`$, so summing its cuts over the groups gives $`|E_\pi|\ge\delta r'`$ for core expansion $`\delta`$. This also works whenever $`B\le r'/2`$.

The original guest $H$ before filling also has linear order and positive edge expansion, possibly with very small constants. Indeed there are $`\lfloor v/(10A)\rfloor`$ original skeleton vertices. Contract the connected guest groups of [the counting argument](groups.md#count-edges-leaving-the-groups), of size at most a fixed $J$. For each skeleton edge choose one distinct physical crossing edge between its two groups. For a cut of $H$ of smaller side $s$ and boundary $b$ at most $b$ groups are split. Round groups by representatives. The resulting smaller number $a$ of representatives satisfies $`s\le J(a+b)`$. At most $`b+\Delta b`$ selected links cross after rounding. Use skeleton expansion $h$ to obtain $`ha\le(1+\Delta)b`$. This proves the assertion. Routing can be entirely confined to this induced subcubic guest. Ignore every attachment, filler and unneeded chord by fixing its address to zero at both ends.

## From columns to a graph of local affine relations

Require coefficient bits $`y_i`$ to satisfy $`\sum_i a_i y_i=\tau`$, where here $`a_i`$ denotes column $i$ and $`\tau`$ the target. A unary permission allows $`y_i=0`$ and permits $`y_i=1`$ precisely when $`x_i=1`$. Split occurrences of a variable by a trivalent equality tree. With one occurrence impose no constraint at the free end, and with two use equality. A parity equation splits by a trivalent tree of sums with the required bit placed at one node. Summing gives necessity, and filling the internal bits from leaves inwards gives sufficiency. Omit empty tautologies. The direct form costs $`O(M+n)`$ vertices and edges. This is the [earlier affine projection](https://github.com/amcnamara/research-complexity/blob/21d6c5c57f5be48a062dfdb0e15b4bdc1a0d40f3/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md#a-projection-of-sparse-binary-span-programs).

For the dense form, use the block construction for linear maps associated with [Lupanov's estimate](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=383). Split the $y$ list into groups of $`l=\max(1,\lfloor\log_2 n\rfloor)`$ bits. Generate every nonempty subset sum of each group, using one binary addition from a shorter sum and a singleton when needed. Each output equation combines at most one sum per group. The additions and total occurrences, including uses of shared sums, cost $`O((n/l)(2^l+n))`$. Treat each addition as a ternary parity relation, and split all uses by equality trees. Subdivision by one equality vertex per link avoids any parallel edges. The graph is simple and subcubic. There is still **only one unary permission** per variable even in the presence of many uses.

On each permission edge insert $B$ additional degree-two equality vertices. This costs $`O(nB)`$, with no such factor on the remaining graph. Embed this augmented graph as a subdivision inside $H$ by the next lemma. On each new path vertex equate the two participating bits. Every participating vertex lists exactly the tuples permitted by its assigned relation, with unused edge bits fixed at zero. The only dependence on $`x_i`$ is the additional port at its permission leaf. At each core vertex start with the zero tuple and for each incidence in $U$ add its single-unit tuple. Thus the map never needs a product of padding flags. Filler vertices keep the zero tuple.

## Correctness and the rank calculation

For a true input, use the witnesses in the affine graph and zeros elsewhere. For a false input, the augmented equations on the participating edges are inconsistent. A binary linear functional zero on the column space and one on the right-hand side exists by basis extension. It selects equations with zero sum on the left and odd total on the right. Sum the selected equations locally. Each edge coefficient agrees at both ends. Use it as a slope, with unused edges at slope zero, and use the local right-hand sides as demands. Their sum is odd. The public charge plus these demands is an even vector, hence is the incidence sum of offsets on a spanning tree of the connected host. The two-entry tables with these offsets and slopes cover every enabled tuple, including every core padding choice.

For (2), first ignore all restrictions at permission leaves. The remaining system has a solution, since the predicate is nonconstant and the all-enabled input is true. In a group containing a permission leaf, follow the equality path until it first leaves that group. It must leave before it can reach a variable or parity branch, by the $B$ inserted vertices. The initial segment touches the rest of the group only by unused bits fixed to zero. Even if the path later reenters the group, its cut edges are distinct external coordinates. The segment therefore contributes a separate factor to the boundary list, a singleton zero or a free bit according to $`x_i`$. Every other component still has a local solution by restriction of the all-enabled solution. Distinct permission segments give distinct factors. Their total contribution is exactly $`|x|`$.

In the core, internal edges can always be set to zero. Any enabled tuple on an internal one can be replaced by the zero tuple without altering external coordinates. The feasible external strings contain zero and every indicated external unit, and all of them vanish on the other coordinates. Their hull has exactly the dimension $`|U\cap E_\pi|`$. Core choices cannot interact with guest choices through the fixed-zero attachments. This proves (2). In particular no argument uses a promise about inconsistent words outside both closures.

## Elementary routing bound used in (1)

Let a graph of order $N$ have maximum degree at most four and edge expansion $`\epsilon\gt0`$. Every simple subcubic graph with vertices plus edges at most $`c_\epsilon N/\log_2^2 N`$ has a subdivision in it. I include the argument to keep the assumptions separate. It uses the random-walk and local lemma approach of [Kleinberg and Rubinfeld, Short Paths in Expander Graphs, FOCS 1996](https://people.csail.mit.edu/ronitt/papers/path.pdf#page=9). I make no claim of priority for this estimate.

### Mixing

Use the symmetric walk with probability $`1/8`$ along each incident edge and the rest as holding probability. Its eigenvalues are in $`[0,1]`$, since the graph Laplacian has spectrum in $`[0,8]`$ by the sum of squared edge differences. For a nonnegative vector $g$ supported on at most half the vertices, sum the cuts of superlevel sets of $`g^2`$ over their levels. This gives

```math
\epsilon\sum_i g_i^2
\le\sum_{ij\in E}|g_i^2-g_j^2|
\le\left(\sum_{ij\in E}(g_i-g_j)^2\right)^{1/2}
   \left(8\sum_i g_i^2\right)^{1/2}.
```

For a mean-zero vector subtract a median and use this inequality on its positive and negative parts. Their edge energies sum to at most the original energy and their squared norms sum to at least the original squared norm. Thus the spectral gap of the walk is at least $`\epsilon^2/64`$. For $`t=O_\epsilon(\log N)`$ sufficiently large, every entry of the $t$- and $`2t`$-step kernels is between $`1/(2N)`$ and $`3/(2N)`$, by applying the operator norm estimate to unit vectors after subtracting the uniform projection.

### Choose and trim the paths

Give each guest vertex an independent uniform host terminal. Independently conditional on these terminals, sample for each guest edge a walk of length $`2t`$ between its terminals, using an independent seed for that edge. Regard its two halves as starting from their respective terminals. By reversibility and the kernel bounds, conditional on the terminals each half has probability at most three times its unconditioned walk law from its start. Indeed the ratio at any half path is the remaining $t$-step probability to the other end divided by the original $`2t`$-step probability.

A piece is a terminal alone or an edge half, owned by its starting guest vertex. Forbid any intersection of two pieces with different owners, **except the two halves of the very same edge**. In particular a terminal may not meet the other owner's half of its own edge. For a forbidden pair of halves from distinct edges use conditional independence, then the factor three twice. After this bound the starts are independent uniform vertices, even if the two edges have a common endpoint. Stationarity and a union bound over times give probability at most $`9(t+1)^2/N`$ of the bad event. The same bound covers a terminal against a half, or two terminals.

Write $m$ for the number of pieces. Each event uses at most four terminal variables and two edge seeds. Each guest vertex occurs in the descriptions of at most seven pieces, its own singleton and both halves of up to three edges. Thus an event has at most $`28m`$ neighbors by shared variables, including any sharing an edge seed. It is independent of the joint collection outside this neighborhood. For a sufficiently small constant in the size hypothesis the symmetric Lovász local lemma applies. For clarity, with maximum dependency degree at most $`D=28m`$ and event probabilities at most $`1/(4D)`$, conditional probabilities given avoidance of any subcollection of other events are at most $`1/(2D)`$. Induct on its size, first conditioning on nonneighbors and then dividing by the probability of avoiding the at most $D$ neighbors, at least $`1/2`$ by the preceding induction and union bound. The chain rule gives positive avoidance probability. The empty graph needs no choices.

For each edge follow its first half up to, but excluding, the first vertex in the second half. Such a vertex exists at the midpoint or earlier. The excluded vertex is not the first terminal. Use the entering edge as the link. Keep the second half on the other side. Each terminal together with its retained half paths is connected, and sets of different owners are now disjoint. Within each set take a spanning tree and join its at most three attachments to their median. Repeated attachments give empty arms. For two attachments use one of them, and for none use the terminal. The arms are internally disjoint and no vertex in one set lies in another. This gives the required subdivision, including at every inserted equality vertex.

## Optional sharper size

If additionally taking [Chuzhoy and Nimavat, Large Minors in Expanders, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) of 29 January 2019 as an external premise, one may replace $`\log_2^2 v`$ by $`\log_2 v`$ in (1). Apply the theorem to $H$ with fixed expansion parameter reduced to at most one half and bounded maximum degree. Pass from its minor to a subdivision by the same median argument. This version uses no path-length bound. The core remains unused for routing. This extra premise is separate from the three in [the simultaneous lower comparison](groups.md#model-constants-and-dependencies).
