# Low ambiguity at shared gates

[Signed kernel](kernel.md) · [Circuit costs](size.md) · [Supervisor's rank bound](https://github.com/amcnamara/research-complexity/blob/bfd478c8547ada5013b0dc63926db799d98268de/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-072445-hour-four.md#addendum-on-the-cost-of-overlap)

There are three different questions about a pair of inputs.

1. Which **physical terminals** occur in both proofs when the proofs are built separately?
2. How many **different rail labels** occur among these common terminals? Several terminals may have the same label.
3. What terminal is reached by following the **same path** through both proofs from the output?

Low ambiguity in the first sense gives a low-rank nonnegative assignment supported on matching terminals. In fact it suffices that the **number of possible counts** be small in each column, even if the counts themselves are large. Low ambiguity in the second sense gives a low-rank nonnegative assignment to valid rails, regardless of how many copies of one label match. In the third sense even a unique feasible history can require exponential rank if the assignment must follow it.

## Setting and input from the supervisor

Use $`E,\nu,\pi,d`$ as in the [kernel](kernel.md), with a uniformly chosen set of $h$ stars independent of the signs. Take the full support on rows and any set $B$ of rejected columns of probability $`\beta\gt0`$. Each admissible matrix has support within one fixed directional disagreement rectangle $`x_i=a,\ y_i=-a`$ on this product. A nonnegative assignment consists of such matrices with entries summing to one at every pair, extended by zero off the product. All ranks below are ordinary real ranks. Nonnegativity refers to the **entries**, with no sign restriction on a rank factorization.

Use the supervisor's addendum at the pin above. For a nonnegative assignment of total rank $R$ it implies

```math
\beta\le \Delta^2 R,\qquad \Delta^2\le(1-h/N)^{d+1}/2.
\qquad (16)
```

The same argument allows the tapered weights in (1) of the kernel. The bilinear estimate (4) there applies to arbitrary functions on the two sides of the disagreement, with their two norms in place of square roots of masses. Thus the supervisor's weighted singular value argument retains $`\Delta`$ with those weights. For a product $`A\times B`$ with $`\alpha=\nu(A)`$, the centered estimate in the kernel and the same rank argument give

```math
\sqrt\alpha\le\sqrt{1-\beta}+\Delta\sqrt R.
\qquad (17)
```

Indeed total energy is at most $`\alpha\beta`$. Pairing with the kernel therefore has absolute value at most $`\Delta\sqrt{R\alpha\beta}`$ and is at least $`\alpha-\sqrt{\alpha(1-\beta)}`$. These uses of the addendum do not require a partition by the original rectangles.

I found no mismatch in the normalization, restriction to the opposite sign, singular value estimate or first-match count at that pin. I replayed the [pinned overlap check](https://github.com/amcnamara/research-complexity/blob/bfd478c8547ada5013b0dc63926db799d98268de/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/hour-four.py) on the two triples. It gives maximum five matching rectangles, rank sum $50$ and energy $1/2$ for the first match, and rank sum $96$ and energy $241/960$ for equal shares. This comparison is by the kernel's author and is not an independent review.

## Which rectangles survive sharing?

Fix for each row an accepting proof $`P_x`$ and for each rejected column a rejecting proof $`Q_y`$. At an AND the accepting proof follows both wires and the rejecting proof one false wire. At an OR reverse the choices. Use one choice at each reached physical gate in each proof. The choices on each side use **only that side's input** and can be fixed by arbitrary rules. For each physical input terminal $j$ use the rectangle

```math
C_j=\{x:j\in P_x\}\times\{y:j\in Q_y\}.
```

It lies inside the corresponding rail disagreement. The family covers the product because from the output there is always a common next wire until an input is reached. Constants cannot be common. A terminal can also be reached separately by two incompatible histories. It then counts once in $`C_j`$. The raw rectangle where that rail evaluates differently can be much larger than $`C_j`$.

The same observation works at any intermediate set of stops if the remaining task at each matched stop can itself be assigned cheaply. For example, suppose local nonnegative assignments on each $`C_j`$ have total rank at most $b$ per stop, and there is an assignment to the stops supported on their actual matches of total rank $`R_0`$. Multiply each local assignment entrywise by its stop weight. The resulting rail assignment has total rank at most $`bR_0`$, since an entrywise product of matrices of ranks $r,s$ has rank at most $rs$ by expanding into products of rank-one terms. This charges the local continuations without counting all paths by which a stop was reached.

## Possible overlap counts, with repetition allowed

More generally take nonnegative score matrices $`W_1,\ldots,W_L`$ supported on the corresponding matches, with strictly positive total $`M=\sum_j W_j`$ everywhere on the product. Write $`b_0=\sum_j\mathrm{rank}(W_j)`$ and $`r=\mathrm{rank}(M)`$. Suppose that in each column the entries of $M$ take at most $t$ values. Different columns may have completely different values. Then the **equal normalization** $`Z_j=W_j/M`$ entrywise is a nonnegative assignment with

```math
\sum_j\mathrm{rank}(Z_j)\le b_0\binom{r+t-1}{t-1}.
\qquad (18)
```

To see this, factor $`M(x,y)=\sum_{i=1}^r u_i(x)v_i(y)`$. In column $y$ interpolate $1/z$ on that column's distinct positive values by a polynomial of degree at most $t-1$. Its coefficients can depend on $y$. Substitution gives a sum over the monomials in $`u_1(x),\ldots,u_r(x)`$ of degree at most $t-1$, each times one function of $y$. Their number is the binomial coefficient in (18). Apply the entrywise product inequality to each $`W_j`$. Row-specific interpolation works as well. There is no approximation and no dependence on how close two heights are. One can even scale rows and columns of every score by the same positive factors before applying the test, since these factors cancel in $`Z_j`$.

Take the indicators of the $`C_j`$ as scores. Now $`b_0\le L`$ and $M$ counts common **physical terminals**. A constant but very large multiplicity already gives $t=1$. If the actual counts vary, the relevant $t$ may still be much smaller than their maximum. Also $r$ can be smaller than $L$. With $K,h$ linear and $`\beta`$ bounded below:

* For polynomial $L$ one needs both $`r=\Omega(N/\log N)`$ and $`t=\Omega(N/\log N)`$, since $`r,t\le L`$ and (16) requires an exponential rank sum.
* For $L=O(N)$ both bounds improve to $`\Omega(N)`$ by the binomial entropy bound. This case includes identifying all occurrences of a rail as one input vertex **before** constructing the proofs.
* Fix all the $`P_x`$. Except on a set of rejected $y$ of $`\pi`$-mass $`2^{-\Omega(N)}`$, **every** choice of $`Q_y`$ has the stated lower bound on the number of distinct counts as $x$ varies. Indeed choose a minimizing proof separately in every column. Restrict to just the columns with fewer than a sufficiently small constant times the claimed bound and apply (16) and (18). Their mass is exponentially small. With $`\pi[R=1]`$ exponentially small the reverse statement follows by (17) after fixing all $`Q_y`$.

The algebra also gives a local interpretation of $r$. Use the common subgraph of the two proofs, orienting edges toward inputs. Every common internal vertex has exactly one common outgoing edge. For each nonroot vertex $v$ define

```math
D_v(x,y)=\mathbf1_{v\in P_x\cap Q_y}
-\sum_{e\ {\rm entering}\ v}\mathbf1_{e\in P_x\cap Q_y}.
```

Then $`M=1+\sum_{v\ne{\rm root}}D_v`$ by counting vertices minus edges. A vertex reached in both proofs but with no common incoming edge contributes one. A vertex with $`k\ge2`$ common incoming edges contributes $1-k$. Each term of $`D_v`$ is a rectangle indicator. When the physical fan-out of $v$ is one, $`D_v=0`$, since every separate reach must use that same incoming wire. Thus even with many shared gates, a sum of defects of small rank forces $r$ small, and the actual counts have to vary enough to satisfy (18). In particular, if at most $q$ nonroot vertices have no common incoming edge despite being common on each pair, there are at most $q+1$ matching terminals per pair. Merging several such histories into one terminal counts that terminal once.

## Repeated rail labels

Here is a separate way to tolerate arbitrarily many matching copies. Suppose $`L\ge1`$ rectangles cover a product. Each has a label $i$ and is contained in a public rectangle $`H_i`$ on which that answer is legal. The hull of all rectangles of a given label suffices for directional disagreements since the row sign and the opposite column sign are fixed. Suppose each pair matches at most $p$ **different labels** among the $L$ rectangles, $`1\le p\le L`$. There is a deterministic protocol finding a legal label at cost

```math
O\left(p(1+\log_2(L/p))^2\right)
\qquad (19)
```

bits. In particular there is a nonnegative assignment to legal labels with rank sum at most two raised to this cost, by adding the rank-one transcript indicators of the same label. The answer may be legal via $`H_i`$ without one of the original rectangles labelled $i$ matching the pair.

This uses the rectangle elimination idea in [Aho–Ullman–Yannakakis and Lovász, as in Theorems 3.2 and 3.3 of these notes](https://www.cs.toronto.edu/~toni/Courses/CommComplexity/Papers/adi-book.pdf#page=38). The extra step is to use intersections representing a maximum collection of **distinct** labels while shrinking the number of individual rectangles.

Maintain a public product of remaining inputs, intersecting all rectangles with it and discarding empty intersections. Local computation is free. Let $m$ be the remaining rectangle count and $k$ the maximum number of matching labels at any one remaining pair. Always $`k\le p`$.

* If $`m\le 2p`$, Alice sends the membership vector of her row in the remaining row sets. Bob names a match. This costs $O(p)$ bits.
* If some label occurs on at least $m/(2p)$ remaining rectangles, take the first such label in public order and test membership of the pair in its legal rectangle $`H_i`$ with two bits. On success output it. Otherwise all its copies disappear. The retained row and column sets after the two bits form a product. This step shrinks $m$ by a factor at most $1-1/(2p)$ when continuing.
* Otherwise take all nonempty intersections of $k$ rectangles with different labels. Each such intersection is disjoint from **every rectangle with a label outside its list**, by maximality of $k$. These outside labels account for more than $m/2$ individual rectangles, by the failed frequency test. For each intersection, one of its sides must therefore be disjoint from the corresponding sides of at least $m/4$ rectangles. Assign it to such a side in public order. Alice checks whether she is on the row side of any intersection assigned to her. If so she specifies one by its $k$ indices. On failure Bob does the analogous check on his side. A successful report shrinks $m$ by a factor at most $3/4$. If both fail then the remaining product has no pair matching $k$ distinct labels, so $k$ strictly drops.

Use the public state **before the two checks** to define their lists, restricting by the actual transcript after each round. Each one-sided report, including a failure, depends only on that input and the public state. Since the product only shrinks, $k$ never rises. Thus there are at most $p$ double failures. Before $`m\le2p`$ the number of frequency reductions is $`O(p(1+\log(L/p)))`$ and the number of successful intersection reports is $`O(1+\log(L/p))`$. Each report needs at most two flag bits plus $`\lceil\log_2\binom mk\rceil`$ bits, bounded by $`O(p(1+\log(L/p)))`$ since $`k\le p\le m/2`$. This proves (19).

By (16), at constant rejected mass any polynomial family as above has some pair matching $`\Omega(N/\log^2 N)`$ **distinct rail labels**, even with arbitrarily many copies per label within that polynomial. For $L=O(N)$ one needs $`\Omega(N)`$ labels since $`u(1+\log(1/u))^2`$ tends to zero as $u$ tends to zero. The exceptional-column argument above works here too, using a minimizing rejecting proof separately in each column. These conclusions concern labels on common physical terminals. Counting instead the labels attainable by *each side separately* and then intersecting the label sets can give more labels because two different copies may be reached.

## Unique joint reach does not give the same conclusion

There is a small monotone circuit on a product of inputs for which even the **only** common path from the output computes a high-rank selection. This is a counterexample to using path ambiguity alone as a general rank construction. It does not meet the uniform-projection hypothesis.

Take private bits $`u_1,\ldots,u_n`$ and $`v_1,\ldots,v_n`$. Work backwards with two gates per stage as state outputs, using a constant number of additional binary gates per state. In final state $`s\in\{0,1\}`$ return a dedicated rail $`T_s`$ true for every Alice row and false for every Bob column. For stage $i$ and state $s$ use

```math
\bigvee_{a=0,1}\left(
 A_{i,a}\land \bigwedge_{b=0,1}\left(B_{i,b}\lor G_{i+1,s\oplus ab}\right)\right),
\qquad G_{n+1,s}=T_s .
```

This defines $`G_{i,s}`$ with output $`G_{1,0}`$. Use the two rails of one position for $`A_{i,a}`$. Alice offers only $`u_i`$ there and Bob offers both. For $`B_{i,b}`$ use the rails for symbol one at two fresh positions, both zero on Alice's row. Bob sets the one rail to zero for $`b=v_i`$ and one for the other index, using singletons. Use two further singleton positions for the $`T_s`$.

By induction every state is true for Alice and false for Bob. The only discrepant choice at the outer OR is $`a=u_i`$. The guard $`A_{i,a}`$ is true for Bob, so the conjunction must continue. Exactly the $`b=v_i`$ disjunctive gate is false for Bob, and its guard is false for Alice. Hence the unique path of discrepancies reaches $`T_{\sum_i u_i v_i\bmod 2}`$. All incoming uses of a state share its output, at linear physical cost.

If assignments must use the reached terminal, the two terminal matrices must be its two output indicators. Their difference is the order $`2^n`$ Walsh matrix, of rank $`2^n`$ by orthogonality. Thus total rank is at least $`2^n`$. In contrast either terminal alone is a legal answer everywhere in its raw rail rectangle. No contradiction arises with (18) or (19), which allow answers reached separately or merely legal. There is only one feasible joint history even before tie-breaking.

In the uniform-projection setting itself a deterministic tie rule always produces one path. The rank bound still applies to that resulting assignment. Conflating uniqueness of the selected path with uniqueness of a matching terminal would erase the entire cost of reusing a state reached in different ways.
