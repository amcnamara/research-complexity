# A finite bound tracking the source size

Keep the [notation, degree hypothesis and polynomial (3)](correction.md). Work over $`\mathbb F_2`$. Logarithms are binary. All costs count binary gates. The circuit is nonuniform and exact, with no assertion about the time to find it.

## Two versions and their premises

Put $`M=N+s+2`$ and $`1\le h\le N`$. We will prove

```math
 \log(1+C(Q))\ \le
 K\,\frac{h\log(2N)+r\log(s+2)}{\sqrt{\log r}} .
 \qquad (7)
```

The parameter $r$ counts sites, with $`3\le r\le h^{1/5}`$. The absolute constant $K$ applies in each of the following two regimes.

* **Fixed order.** Use EXT-UP as in [the flag argument](correction.md). For each fixed $r$, (7) holds for all $h$ sufficiently large depending on $r$, uniformly in $N,s,d$. Hence for each $`\epsilon\gt0`$ there is a finite constant $`K_\epsilon`$ such that even with arbitrary source size,

```math
 1+C(Q)\le (2N)^{\epsilon h}(s+2)^{K_\epsilon}.
 \qquad (8)
```

  For clarity, the bounded range of smaller $h$ in (8) needs separate treatment, given below.

* **Growing order.** Instead assume EXT-CROSS, the integral crossing identity of [Zhou v3, Lemma 6.6](https://arxiv.org/pdf/2611.38525v3#page=105), in the precise form of [the product proof, (10)–(11)](https://github.com/amcnamara/research-complexity/blob/a0d6017116615127b1f2d78851b970d1f5b84d9d/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/rate.md#the-external-identity). The allowable orders $`r=r_j`$ have $`\log r_j=\Theta(2^j)`$, and (7) holds for **every** such $r$ with $`r^5\le h`$. In particular for $h$ large we can take the largest such order, giving

```math
 1+C(Q)\le (2N)^{O(h/\sqrt{\log h})}
                (s+2)^{O(h^{1/5}/\sqrt{\log h})}.
 \qquad (9)
```

The only graph primitive used below is an exact circuit for the following formal polynomial. Sum over all independent edge labels of the complete graph on $r$ sites, each a string of $`\lambda`$ bits. Multiply the $r$ entries of independent site tables addressed by their incident labels. With $G$ the minimum circuit size for this sum,

```math
 \log(1+G)\le O(r^2\lambda/\sqrt{\log r}).
 \qquad (10)
```

For fixed $r$ this follows from the limsup in EXT-UP for sufficiently large width. The local dimension of the unit-width tensor is $`2^{r-1}`$. For the second version use the cited finite proof of (11) there, giving (10) for $`\lambda\ge r^2`$ on the stated sequence. The crossing identity is external. Its use to derive the finite estimate is an additional internal proof dependency. No rate of convergence in the fixed-order theorem is assumed. Substituting polynomials computed by other gates into these tables is valid because (10) is for independent **formal** entries.

## Marked positions in the source

Here is a direct proof independent of the flag reduction. The supervisor suggested compressing the marked paths and sorting by identifier and position. To control the source-size term we sum over internal gate labels of connected pieces before contraction.

For $`1\le t\le2h`$, in the ordered expansion of $P(x+z)$ mark the $t$ positions using $z$. Keep the two input positions distinct even for the same operand. At a gate with nonempty marks, a unary step chooses one marked child. Its weight is one at a sum, the corresponding sign at a difference and the **original polynomial of the other child** at a product. A split has both children marked, is possible only at a product and has weight one. The steps terminate at marked variable inputs, each recording its identifier. This follows from distributivity applied at every gate. In particular there is no expansion cost for the unmarked factors.

For every starting node $a$ and possible destination $b$, precompute $`U(a,b)`$, the sum of weights of all paths consisting entirely of unary steps, including the empty path at equality. Use the base value $`{\bf1}_{a=b}`$ plus a sum over first input positions of step weights times the child values for destination $b$. This takes at most $`O(M^3)`$ gates including the original evaluations. Count just reachable nodes, with at most $`2s+1`$ leaf occurrences as distinct input nodes. Directed acyclicity makes the recursion finite. Parallel steps enter separately.

The remaining shape is an ordered full binary tree with $t$ leaves. Enumerate the at most $`4^{t-1}`$ shapes. States at internal nodes are original multiplication gates. Leaf states are variable inputs, with an associated identifier. The root state $b$ gets factor $`U(\mathrm{out},b)`$. A tree edge from state $a$ to state $b$ on side $i$ gets factor $`U(\mathrm{child}_i(a),b)`$. The product of those factors summed over states is the ordered expansion with the specified shape, provided the leaf identifiers are recorded. The path intervals are independent occurrences even when they visit the same source node. This is exactly the decomposition at successive first splits. For one leaf the root factor suffices.

A word of marked identifiers with multiplicities $`m_i`$ must receive the weight $`\prod_i B_{m_i}(x_i)`$. On summing over all words with those multiplicities the unweighted coefficient is $`D_m P`$, so this computes (3). This use of the whole word sum permits cancellation between orders, shapes and state assignments. No degree cap was used on an individual shape.

## A tree partition with few crossing edges per piece

Put $`L=\lceil16h/r\rceil`$. Process the tree from children to parent. A processed subtree returns either an open connected piece containing its root, of size below $L$ and with at most one cut child edge, or a single cut edge if its root piece was closed. Join the vertex to its open children. The assembled piece has size at most $`2L-1`$ and at most two cut child edges. Close it if its size is at least $L$ or it has two such edges. Close any remainder at the root.

Each closed piece is connected, with at most two child edges and one parent edge to other pieces. At most $`(2t-1)/L`$ closures have size at least $L$. Each of these increases the number of open cut edges by at most one. Every smaller two-edge closure decreases it by one or more. Indeed each closure consumes the child cuts in its assembled piece and replaces them by at most one parent cut. Nonclosing steps just retain the cuts. Thus the total number of pieces is at most

```math
 2(2t-1)/L+1\le r.
```

Place one piece at each of that many sites, leaving the other sites empty. A crossing tree edge transmits the states of its two endpoints. At each site enforce consistency with those states and assign the weight of each crossing edge to the parent site alone. All crossing states together use $`O(\log M)`$ bits **per site**, even if the input shape is a path of successive forks.

Once the site knows its leaf identifiers and its incident crossing states, it can **sum over the remaining states** using $`O(L M^2)`$ gates. For each vertex and allowed state, multiply the local factors by the sums from each internal child over that child's states weighted by the edge factors. Check fixed endpoints, leaf identifiers and the root factor where applicable. Sum at the top of the piece. A leaf identifier may come from several different inputs. This computation includes all of them. It works because the inner edges still form a tree and all outside information needed by the tree calculation is fixed. Enumerating all internal gate assignments instead would cost a power of $s$ proportional to the piece size.

## Computing the multiplicities

Give leaf position $j$ with identifier $i$ the key $`(i,j)`$ in lexicographic order. All keys are distinct. Use the first $`b=\min(t,r)`$ sites also as destinations. Partition the sorted keys into $b$ intervals of prescribed sizes differing by at most one, in fixed order. Their maximum size is at most $`\lceil t/r\rceil`$, including when $t\lt r$.

Enumerate guesses for the strictly increasing upper endpoints, one key per interval. Use lower-open, upper-closed intervals starting below every key. Also guess the counts from each source site to each destination, with the prescribed row and column totals. For each ordered pair, transmit the strictly sorted list of that many keys. A local list stays at its site and is summed as an internal index. The source checks that its outgoing positions use every one of its actual leaf positions exactly once and no others. Their identifiers determine the inputs to the tree computation above. The destination checks the interval, length, distinctness and **attainment of the upper endpoint** after merging its lists.

Read each destination's sorted list with one count carried from the preceding interval. Its incoming identifier is the preceding upper endpoint's identifier. The first interval starts with no pending run. Upon a change of identifier, multiply by $`B_c(x_i)`$ for the previous identifier $i$ and accumulated count $c$, then start a new count. Otherwise increment the count. At an interval end pass the last count forward, except at the last destination, which multiplies by its final weight. Enumerate the at most $`(t+1)^r`$ choices of intermediate counts and require consistency. Counts outside the valid range fail.

Every state assignment fixes all keys. Sorting fixes all endpoints **by rank** because of the prescribed totals and attainment. Then the lists and counts are forced. Conversely all successful tests reconstruct those lists and the deterministic scan. The product of local weights therefore contributes one factor per identifier, once, even for a run covering every interval. Without carrying the multiplicity, two separated occurrences in singleton intervals could give $`B_1^2=0`$ in place of $`B_2=x_i(1-x_i)`$. Counting a run once by its identifier alone does not fix that error.

## Width, routing and final sum

Endpoint, count matrix and carry guesses cost at most $`(Nt)^r(t+1)^{r^2+r}`$ choices. For any one such choice a site sends or receives $`O(h/r)`$ keys, including local keys. One key fits in $`O(\log(2N))`$ bits since $`t\le2h\le2N`$. Including the tree edges, take a common upper bound for incident bit counts

```math
 P_*=\left\lceil C_0\left(\frac{h}{r}\log(2N)+\log M\right)\right\rceil .
```

An unpadded site table costs $`2^{O(P_*)}`$ gates including all its boundary and local indices, the checks, run weights and tree sums. Invalid entries are zero. Indices with unused codes must fail, and zero-length lists have one encoding.

As in [the product routing proof](https://github.com/amcnamara/research-complexity/blob/a0d6017116615127b1f2d78851b970d1f5b84d9d/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/rate.md#finishing-the-estimate), bundle all bit strings between each unordered pair. Split each bundle into $r$ chunks of nearly equal size and route chunk $j$ through site $j$, directly if that site is an endpoint. Intermediates check equality. On a host pair the total is at most $`2P_*/r+2r`$ bits. Indeed for each endpoint the chunks from its incident bundles routed through the other endpoint cost at most $`P_*/r+r`$, also covering one direct chunk of their common bundle. The other direct chunk is charged at the other endpoint. Hence use

```math
 \lambda=\max\{r^2,\lceil 2P_*/r\rceil+2r\},
 \qquad
 r^2\lambda=O\big(h\log(2N)+r\log(s+2)\big).
```

Here $`r^5\le h`$. Require all padding bits zero. This gives a unique extension of every assignment to the routed indices. Even tabulating every new site explicitly costs only $`2^{O(P_*)}`$ per site. For fixed $r$ the width tends to infinity uniformly with $h$.

Use (10) on those tables. Include $`Q_0=P`$ and sum all other terms over shape and guesses. Besides (10), an upper bound on the additional logarithmic cost is

```math
 O\big(P_*+h+r\log(2N)+r^2\log(2h+1)\big).
```

It is absorbed in (7) since $`r^5\le h\le N`$. In particular (9) holds. For (8), choose a fixed order with $`K/\sqrt{\log r}\le\epsilon`$. For bounded $h$ one must avoid an extra power of $N$ if $s$ is small. Use only identifiers that occur in the source. There are at most $`2s+1`$ of them. Enumerate the boundedly many positions with these labels and use the ordered expansion, costing $`(s+2)^{O(h+1)}`$. This handles the whole remaining finite range by increasing $`K_\epsilon`$. One may also allow $h\gt N$ in (8) by the interpolation bound from [the first proof](correction.md), again treating bounded $N$ separately.

## Finite controls

Run `python3 -B width.py` from this directory. [The script](width.py) uses [the earlier polynomial operations](correction.py). Over the binary and ternary fields it checks 3,264 computations for specified shapes and ordered words, 320 nonzero. These enumerate crossing states and sum the internal states in each component. Each resulting layer agrees with both the matrix words and the commutative Hasse computation. The tests include two occurrences of an identical operand, two inputs with the same identifier, shared gates, signed constants and reversed multiplication order.

It also checks 35,154 partitions across all small tree shapes through nine leaves and all size limits up to twice the leaf count, plus 96 larger partitions with left and right combs, balanced splits and seeded random splits. The 27,887 scans include one identifier repeated 128 times across up to 128 groups. Small size limits force actual crossings. These are checks of local identities and counts, without implementing the external contraction or testing its asymptotic size.
