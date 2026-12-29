# Pending returns, reading order and free answers

**WIDTH · sharing · candidate.** A large number of reachable returns can really occur in the [masked simulation](simulation.md). There is a matching obstacle to separating two groups of queries in time. Interleaving queries defeats it, even on a family of complete prints with varying wiring.

## Many distinct continuations

Let $`k\ge2`$. Start with $`G_0`$ the AND of $`k+1`$ distinct bits, so its support size is $`n_0=k+1`$. For each $`j=1,\ldots,k`$ introduce two fresh $k$-bit words $`U_j,V_j`$ and a fresh bank $`T_j`$ of $`n_{j-1}+1`$ bits. With $A$ the set of nonzero $k$-bit words put

```math
 G_j=\bigvee_{a\in A}
 \left( ([U_j=a]\land G_{j-1})\land
        ([V_j=a]\land\bigwedge T_j)\right),
 \qquad n_j=2(n_{j-1}+k)+1 .
```

Share the physical $`G_{j-1}`$, the padding product, and word tests via all prefix tests for each bank. One prefix appends one fresh literal by AND. The circuit is syntactically disjoint at every AND. Every variable is essential since the function asks for all base and padding bits and pairwise equality to nonzero words. Take $`n=n_k=(3k+2)2^k-(2k+1)`$. The overall size is $`O(n)`$ since each bank needs $`O(2^k)`$ gates and wires and all padding products together cost $`O(n)`$. With balanced padding and base, depth is $`O(k)=O(\log n)`$ with unbounded OR and $`O(k^2)`$ with balanced binary OR.

With $`b=1`$ the outer AND of each term must enter the left child first in the prescribed simulation. Its size in the current mask is $`n_{j-1}+k`$, strictly below $`n_{j-1}+k+1`$ on the right. The test of $`U_j`$ comes before the shared $`G_{j-1}`$. When $`G_0`$ is entered there are $k$ pending outer addresses and

```math
 |A|^k=(2^k-1)^k=2^{\Theta(\log^2 n)}
```

different such stacks. They all arise on accepting traversals. Their pending predicates at $`G_0`$ with padding fixed to one are distinct point tests on the tuple of $V$ words. Thus even identifying equal return functions at this location would retain this count. For any threshold $`1\le b\le k`$ the same visits to $`G_0`$ still occur.

Pin all base and padding bits to one. A program that reads only $U$ and then only $V$ on accepting paths needs at least $`|A|^k`$ vertices. At a common boundary vertex a prefix for one accepted diagonal pair could be spliced to the suffix of any other, giving false acceptance. Reverse order has the same cost. But a deterministic program can check corresponding bits consecutively, keeping a single flag for a nonzero word, and check each padding and base bit once. This costs $`O(n)`$. Even checking the right child of each term before the left can move the recursive call to the tail. Counting all pending returns in a particular order gives no lower bound against redesign.

## The fully printed family

Use the [two-edge print and its graph calculation](https://github.com/amcnamara/research-complexity/blob/ea3c0f8e56da0dfd10b51af12104b95e97b1bda4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-partitions/face.md#complete-graph). Take $n$ a large multiple of 24, two alternating Hamiltonian orders on sites numbered one to $n$ and a pair record for each consecutive pair in each order. The binary print has locality two, vertex length $`m=5n-1`$, name width $`w=\lceil\log_2 m\rceil`$ and length $`N=2m(2w+4)`$. Each site value $`x_i`$ occurs at its own successor table bit. The pair records contain the actual predecessor input names in increasing order, pointing to site $i$ by zero-based vertex index $`3+(i-1)`$. The other free table entries are the three distinct colour positions $`a,b,c`$. All remaining positions are fixed. The data and name fields may all be inspected immediately.

Write $I$ for independence of the occupied sites in the union of the two paths. The source edge always goes to a vertex of colour $a$. A second edge from the corresponding vertex of colour $c$ to a terminal of colour $b$ exists exactly when $`I=1`$. For $`I=0`$ the forced answer is $a$. For $`I=1`$ and $`a=c`$ it is $b$. If $`I=1`$ and $`a\ne c`$ the edge is detached, both colours occur among endpoints other than the source, and the answer is free **separately on each print**. This is a family of syntactically valid descriptions including both promise sides and genuine mixed inputs.

**A cheap redesign.** Check the records in their printed order. In a record, decode its first name by a binary decision tree of depth $w$, then query the site indicated by that leaf. If clear, continue. Otherwise repeat for the second name, returning $a$ if both sites are occupied. After all records return $b$. Use fixed defaults for out-of-range names. Each name tree, including the sites queried at its leaves, uses $`O(2^w)=O(n)`$ nodes and wires. The second tree is common to all occupied outcomes of the first. All successful checks point to the same next record. Thus the deterministic program $R$ has size $`O(n^2)`$, path length $`O(n\log n)`$ and $`O(n)`$ alternations between the two kinds of fields. It ignores $c$ on all inputs. Mixed prints get $b$. A comparison of $`a,c`$ at the end permits choosing $a$ there instead. Either program is total on the ambient binary cube. Their separator guarantee is confined to the stated family. By the [arc construction](https://github.com/amcnamara/research-complexity/blob/5423899c7be805f098ca73e7767b32ba18334823/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-overlaps/proof.md#full-promise-and-transfer), this also gives a common overlap-one circuit with linear overhead.

## A necessary alternation bound

Set $`n=8t`$ and divide the sites into consecutive blocks of eight. Within a block denote the **fixed** first path order and the **variable** second path order by

```math
 \begin{aligned}
 &d_0,\ v_0,\ d_1,\ v_1,\ d_2,\ e,\ z,\ e',\\[0pt]
 &d_0,\ v_y,\ d_1,\ e,\ d_2,\ v_{1-y},\ z,\ e'.
 \end{aligned}
```

Concatenate the blocks in the same order in both paths. The $d$ sites and $z$ are odd. The other four are even, so both permutations alternate. In each block occupy just $z$ and $`v_x`$. The data choice $x$ and wiring choice $y$ are independent bits, giving two words $`X,Y`$ of length $t$. The first path has no occupied edge. In the second the only possible conflict is $`v_{1-y}`$ next to $z$, which occurs just when $`x\ne y`$. Connections across blocks have two empty ends. Thus $`I=[X=Y]`$. Every varying truth bit depends only on $X$ and every varying name bit only on $Y$. Sorting each pair's printed names preserves this property.

Pin $`(a,b,c)=(0,1,0)`$. If the program's accept bit is complemented at the output by length, pin $`(1,0,1)`$ instead. In either case the **raw** accepting relation is equality and all these prints are promised. This step removes the freedom on mixed inputs without fixing any of those answers.

Suppose for each accepted diagonal input there is an accepting path with at most $p$ phases, where a phase tests only data bits or only wiring bits. Assign constant and fixed-bit arcs to either side. Allow repeated tests, empty phases, arbitrary locations for phase boundaries and either starting side. For $`S\ge2`$ physical vertices including the start and a unique accepting sink,

```math
 2^{n/8}\le 2S^{p-1},
 \qquad (p-1)\log_2 S\ge n/8-1 .
 \qquad (2)
```

Indeed pad with empty phases to $p$. The initial side and $`p-1`$ boundary vertices specify a rectangle. For each data phase require a passing path between the specified vertices using data or fixed bits, and for each wiring phase require the analogous condition on wiring. The conditions can be combined by concatenation. Every resulting rectangle lies inside equality and covers at most one diagonal pair. Count all choices. This proof only needs a short witness per positive input. Long alternatives and arbitrary off-family answers cannot help it.

Consequently at polynomial size some diagonal input requires $`\Omega(n/\log n)`$ phases on **every** accepting path. Two phases cost exponentially many vertices. The order of the polynomial-size lower bound is attained on the equality restriction by grouping $`\lfloor\log_2 n\rfloor`$ consecutive choices, remembering their data bits and comparing the wiring bits for that group. Read $x$ at $`v_1`$, and read $y$ from a differing bit of the second name of the block's first edge in the second order. Its first name is always $`d_0`$ and the two possible second names are distinct. Each group needs only polynomially many states. This matching upper bound concerns the equality restriction. The common program $R$ for all orders makes $`O(n)`$ phases.

## Preserving an arbitrary mixed completion

There are two different simulation questions on these same prints. For free completion, any separator can be replaced by $R$. For **exact** simulation of every proposed overlap-one separator on all members of this family, the requirement is equivalent to polynomial NBP simulation of every polynomial-size semantic overlap-one NNF.

To see the hard direction, give any such circuit $H$ up to $`n/2`$ input positions, placed on the odd sites. Let

```math
 M=[a\ne c]\land\bigwedge_{i\ {\rm even}}\neg x_i .
```

On the family, $M$ guarantees $`I=1`$ by alternation. Every such input is mixed. Use the total circuit

```math
 (M\land H)\ \lor\ ([a=c]\land R)\space
       \lor\ \bigvee_{i\ {\rm even}} (x_i\land R).
 \qquad (3)
```

The last two parts together compute $`\neg M\land R`$. Compute equality and inequality by their disjoint literal terms. The first AND in (3) is disjoint. The second can share only $a$ since $R$ ignores $c$. Each last AND can share only $`x_i`$. Use the same physical $R$ throughout, costing $`O(n^2+|H|)`$ including wires. This respects the semantic constraint on the entire cube. It preserves all required outputs. Fix any one pair of orders, all even sites to zero, unequal $`a,c`$ and all spare positions. The residual function is exactly $H$. A polynomial NBP preserving the mixed values would restrict to one for $H$. Use a strictly increasing linear padding to multiples of 24 for arbitrary input lengths. If necessary remove an output complement by [inductive counting](comparison.md#balancing-the-certificates). The other direction follows by simulating the total circuit itself.

Thus exact simulation on this family alone would already imply [the broader class equality](comparison.md#lift-and-identification). A requirement covering just promised values loses that inference. The data versus wiring phase bound (2) survives **every** mixed completion and applies by restriction to any full separator in that program model. Neither the synthetic separator nor the mixed embedding provides a full separator, and arbitrary Boolean circuits have no such phase discipline imposed here.
