# The product of labelled endpoint sets at locality two

**Result for [promise](../../../../../../OBLIGATIONS.md).** A list of exact circuit graphs admits one graph whose other endpoints encode precisely the Cartesian product of the input answer sets. Its first bit on a tuple is any supplied Boolean circuit of the input labels. Its endpoint is a source exactly when an odd number of tuple entries are sources. The construction uses $O(R)$ vertex bits and $`O(R\log(R+1))`$ printed bits at $K=2$, where $R$ counts vertex bits and gates including all label circuits. The constants do not depend on the number of factors. A mixed input is allowed in every coordinate.

**Prior method.** [Goldberg and Katzman, Theoretical Computer Science 980 (2023), Theorem 6, pp. 16–22](https://ora.ox.ac.uk/objects/uuid%3A26f81156-4c16-4001-952f-52dde92627ae/files/r8c97kr31v#page=16) already attach forward and reversed copies in a proof about sequences of queries. See the three-query example on p. 18 and Listings 1.3–1.4. [Buss and Johnson (2012), Theorem 6.1 and Corollary 6.2](https://www.math.ucsd.edu/~sbuss/ResearchWeb/NPSearch/NPSearch.pdf#page=31) give the earlier closure statement, detailing the proof for ITER. The following is a direct specialization and size analysis for independent exact graphs. We make no priority claim for the product or reversal.

## Domain and signs

Use [the mutual-edge convention](../../../../../../CONTROL.md) on $`k\ge1`$ graphs. For factor $j$, give fan-in-two acyclic circuits $`S_j,P_j,L_j`$ on $`n_j\ge1`$ bits producing two words of that width and a Boolean label. Its zero word is $`s_j`$. Require $`P_j(s_j)=s_j`$, $`S_j(s_j)\ne s_j`$, and $`P_j(S_j(s_j))=s_j`$. The outer circuit $F$ has $k$ inputs and one output. Include all input words, tables, gate types and references in the source description. Set $`W=\sum_j n_j`$ and $R=W+g$, where $g$ counts all gates including $F$. An explicit truth table can always be expanded into a binary decision tree in time polynomial in the table length.

In graph $G$ use just the edges $`u\to v`$ with $S(u)=v$ and $P(v)=u$. Write $I,O$ for indegree and outdegree. With distinguished source $s$ define

```math
d_G(x)=I(x)-O(x),\qquad
w_G(x)=d_G(x)+[x=s],\qquad
A_G=\{x:w_G(x)\ne0\}.
```

Thus $`A_G`$ is the set of all other genuine endpoints. Its sinks have weight $+1$ and its sources weight $-1$. Isolates, loop vertices, interior words and $s$ have zero weight. As each edge contributes once to each degree sum, $`\sum_x w_G(x)=1`$.

## Joining two graphs without new vertex bits

For graphs $G,H$ rooted at $s,t$, use all pairs $(x,y)$ with root $(s,t)$. Define a relation $J$ by exactly two rules.

1. Put every edge of $G$ on the slice $y=t$.
2. At each $`x\in A_G`$, put a copy of $H$ on the fibre with first coordinate $x$. Keep the orientation for $`w_G(x)=+1`$. Reverse every edge for $`w_G(x)=-1`$.

No choice of an answer is made. The only shared vertices are $(x,t)$ for $`x\in A_G`$. If $x$ is a sink, it receives the old incoming edge and supplies the outgoing edge of the new copy. If $x$ is another source, it supplies the old outgoing edge and receives the reversed outgoing edge of $t$. Both joins have one edge in each direction. In particular, a forward copy at a detached source would give two outgoing edges there. Elsewhere at most one rule contributes. The root keeps its old outgoing edge and no incoming edge. Loops are counted once each way, and copies of disconnected components are included in full.

The resulting identity holds at **every** pair.

```math
\begin{aligned}
w_J(x,y)&=d_G(x)[y=t]+w_G(x)d_H(y)+[x=s][y=t]\\[0pt]
        &=w_G(x)w_H(y).
\end{aligned}
```

The formula uses the root correction exactly once. The first term is the slice, the second the signed fibre and the last restores the distinguished vertex to weight zero. Induct from the right on any nonempty list. The answer set on the resulting $W$ bits is exactly $`\prod_j A_j`$ with weight $`\prod_j w_j(x_j)`$. This also rules out every unmatched partial tuple. [Product.lean](Product.lean) proves the degree conditions, root condition and weight identity for arbitrary relations satisfying the two degree bounds and root conditions, including the induction over heterogeneous vertex types.

## A single circuit for the whole list

To avoid repeated copying of an already combined circuit, use these independent evaluations on each field $`x_j`$.

```math
\begin{aligned}
o_j&=[P_j(S_j(x_j))=x_j],& i_j&=[S_j(P_j(x_j))=x_j],& z_j&=[x_j=s_j],\\[0pt]
a_j&=\neg z_j\land(o_j\oplus i_j),& b_j&=a_j\land o_j .
\end{aligned}
```

These are respectively the outgoing, incoming, root, answer and negative-answer bits. Compute the following exclusive prefixes and suffixes, using the empty conjunction one and empty parity zero.

```math
e_j=\Big(\bigwedge_{p\lt j}a_p\Big)\land\Big(\bigwedge_{p\gt j}z_p\Big),
\qquad r_j=\bigoplus_{p\lt j}b_p.
```

An edge of factor $j$ is present precisely when $`e_j=1`$ and is reversed precisely when $`r_j=1`$. This follows by expanding the two graph rules. Each earlier field must be an answer permitting a fibre, each later field lies on its root slice, and each earlier source reverses the entire remaining relation. The test and reversal are unchanged across that edge since neither reads $`x_j`$.

When $`e_j=1`$, the successor writes $`S_j(x_j)`$ if $`r_j=0`$ and $`o_j=1`$, or $`P_j(x_j)`$ if $`r_j=1`$ and $`i_j=1`$. The predecessor uses the opposite choices, with their own existence bits. Each unwritten field is copied. Thus neither map uses a raw proposal at a missing port. For each direction at most one field has a live write, including a possible loop, by the degree and join proof. The proposals reproduce the relation on all incident words. A missing direction proposes self, which is mutual only if the other direction also proposes self. This adds a loop at every isolate and changes no weight. At zero, the backward proposal is zero and the first forward step is a genuine, nonzero mutual neighbour.

All evaluations, including the compositions, take a constant number of copies of each factor circuit. Equality tests and word multiplexers take $O(W)$ gates. The two prefix operations and one suffix operation use $O(k)$ gates with fan-out and need no index search. Feed $`L_j(x_j)`$ to input $j$ of $F$. This is $O(R)$ gates in total, since $`k\le W`$. The uncompiled graph used exactly $W$ bits with its label specified separately.

## Paying for locality once

Use the labelled endpoint encoding at `b986bfa61e7b6d0555982b68efde59e1a41b0185`, specifically [the shared traces](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) and [the two-input proof](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md). This internal candidate proof awaits independent review. The precise dependency is a uniform encoding for arbitrary source-valid exact circuit graphs with a Boolean label, with linear width in inputs plus gates. It preserves each non-distinguished endpoint bijectively with its orientation, stores its label first and permits recovering the old vertex by coordinate projection, without assuming agreement. It uses two shared traces, local legality tests and a constant number of depth layers for those tests. It is applied **once**, after forming the list circuit.

That application has source zero with all three required equations, locality two, and width $m=O(R)$. The label at an old answer is $`F(L_1(x_1),\ldots,L_k(x_k))`$ even if its value at the original root would be one, since the encoding masks only that root. The projected blocks recover the entire tuple. Encoding it in the other direction takes polynomial time by evaluating the two traces. Print both maps with at most $`2m(2\lceil\log_2(m+1)\rceil+4)`$ name and table bits plus a width header. All scans, gate copying, naming, shifts and table printing are deterministic and polynomial in the total source description. Syntax and source validity can be checked first, with a fixed dummy output on failure. The global agreement promise need never be tested.

For an empty list the product is the singleton empty tuple of positive sign. Use $`00\to01`$ or $`00\to10`$ according to the nullary value of $F$, and self proposals at missing ports. This costs constant width.

## Both sides, mixed factors and multiplicities

Let $`C_j`$ be the nonempty support of the labels on $`A_j`$. For $`v\in\{0,1\}`$ let $`N_j(v)`$ count those answers with label $v$ and $`D_j(v)`$ sum their weights. Define $N,D$ on the output graph the same way. For either choice $T=N$ or $T=D$,

```math
T(b)=\sum_{\substack{c\in\{0,1\}^k\\ F(c)=b}}\ \prod_{j=1}^k T_j(c_j).
```

Each summand follows by disjoint choice of tuple coordinates and multiplication of weights. Thus there are $(N(b)+D(b))/2$ sinks and $(N(b)-D(b))/2$ other sources of colour $b$. In particular $D(0)+D(1)=1$. The *unsigned* support is exactly $`F(\prod_j C_j)`$.

* If every factor agrees, the target agrees with $F$ of the forced bits.
* More generally, fix all singleton supports and let each mixed coordinate range independently over both bits. If this restriction of $F$ is constant zero or constant one the image is on that respective promise side. For example, a fixed zero masks any mixed input under AND.
* Otherwise both output colours occur, and either answer is allowed for the decision. Signed cancellation does not remove actual answers. Even two identical mixed descriptions have independent answer coordinates here. Under XOR the diagonal gives zero but an off-diagonal pair can give one. Nothing requires a repeated query to return the same witness.

No simulation of an adaptive or consistent oracle and no unrestricted time lower bound follows from this identity.

## Verification boundary

[check.py](check.py) compares the actual mutual edges of the flat proposals with the recursive relation, allowing the specified extra loops, then compares signed endpoint sets. It checks all 3,074 source-valid raw one- and two-bit graph descriptions by grouping on the 40 normalized mutual graphs. It checks every ordered pair of representatives and all 16 binary functions on their first bits. Of 25,600 cases, 21,832 are constant on support and 3,768 are mixed. Two larger examples combine detached sources, missing ports, two-cycles, loops and isolates. They give five sinks and four other sources together. Repeated factors also test 27 and 81 answers. This tests the circuit rules before the locality encoding.

Use Lean 4.19.0 from the repository root. `Graph.product` reports no axioms. `Graph.product_weight` and `Chain.weight` report `propext`, `Classical.choice` and `Quot.sound`. Circuit realization, encoding, costs and prior comparisons are outside this formal check.

```sh
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-labels
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Product.lean")
python3 -B "$D/check.py"
node graph/github_math.cjs "$D/product.md"
```
