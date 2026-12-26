# Arbitrary increasing rules on a Hamming ball

Fix $r$ distinct incoming Boolean signals. Their formal pattern is $`x\in\{0,1\}^r`$. Let $F$ be **any** increasing bit on these patterns, including the result of repeating the coordinates in a gate. Fix an integer $`w\ge1`$.

**Two stages.** Before the center is known, prepare at most $`2^{O(w)}(r+1)^{O(1)}`$ binary monotone real gates on those bits. Then for **each** center $c$, there is a formula with the following properties.

* It computes $F$ on every $x$ of Hamming distance at most $w$ from $c$.
* Its leaves are constants, the original bits or increasing tests on at most two of the prepared scores. Above these tests it uses at most eight layers of unbounded AND and OR. Size is $`2^{O(w)}(r+1)^{O(1)}`$.
* The formula tree can be the same for all $c$, with just the leaves depending on $c$. The scores do not depend on the center, the function or the relative frequencies of the flags.

This distinction will allow simultaneous certificates for the scores and separate treatment of the last few Boolean layers. An input can have many flags per row and can differ from $c$ in both directions.

## The filters and scores

Take a family of subsets of the positions that realizes every prescribed pattern of membership on at most $w$ positions. Also take a family of maps from the positions to $`[w]`$ such that some map is injective on any prescribed set of at most $w$ positions. Both families can have size $`2^{O(w)}(r+1)^{O(1)}`$. A random subset succeeds with probability at least $`2^{-w}`$ and a random map with probability at least $`w!/w^w\ge e^{-w}`$. Take independent samples and union bound over at most $`3^r`$ prescriptions per family.

Use the following choices in this order.

1. OR over a subset $L$ and a map $`\beta`$.
2. AND over a subset $H$ and a map $`\alpha`$.

For a fixed choice, partition $`L\setminus H`$ into buckets $`A_i`$ by $`\alpha`$ and $`H\setminus L`$ into buckets $`B_j`$ by $`\beta`$. For $`I,J\subseteq[w]`$ let $`S_{IJ}`$ be the union of $`A_i`$ for $`i\in I`$ and $`B_j`$ for $`j\in J`$. Write $`x(S)`$ for the number of flags on in a set $S$.

Prepare counts on the buckets and two scores for each $`S=S_{IJ}`$. With positions numbered from zero these are

```math
2^r x(S)+\sum_{i\in S}2^i x_i,\qquad
2^r x(S)-\sum_{i\in S}2^i x_i.
\qquad (1)
```

The coefficients are positive. These take $`O(r+1)`$ binary or unary gates per set. Both scores strictly increase between different counts. At equal counts distinct patterns on $S$ have incomparable score pairs. Thus a single binary increasing test can implement the slice $`D_{IJ}`$ at the count

```math
c(S_{IJ})+|I|-|J|.
```

It returns zero below this count, one above, and at equality returns $F$ on the pattern equal to $x$ on $`S_{IJ}`$ and $c$ elsewhere. Take the upward closure of the accepted pairs, including those above the specified count. Counts outside the attainable range give constants. This is the [two-score encoding](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/peeling.md#one-layer).

## Combining the tests

For the selected $`L,H,\alpha,\beta`$ put

```math
\begin{aligned}
G&=\bigwedge_{i\in L:\ c_i=1} x_i,&
U&=\bigvee_{i\in H:\ c_i=0} x_i,\\[0pt]
E_i&=[x(A_i)\ge c(A_i)+1],&
P_j&=[x(B_j)\ge c(B_j)].
\end{aligned}
```

Inside the outer OR and AND use

```math
G\ \land\ \left( U\ \lor\ \bigvee_I\left[  \left(\bigwedge_{i\in I} E_i\right)\land  \bigwedge_J\left(\left(\bigvee_{j\in J}P_j\right)\lor D_{IJ}\right) \right]\right). \qquad (2)
```

Empty conjunctions and disjunctions use their usual identities. Pad the two guards with those identities so that all node positions are independent of $c$. Even counting both outside choices and the innermost OR as separate layers gives depth at most eight after merging adjacent gates of the same type. The choices range over the two families and at most $`4^w`$ bucket pairs, proving the size estimate.

Call a change from zero to one an extra and a change from one to zero a hole.

**If $`F(x)=1`$**, choose $L$ containing all extras and no holes. Choose $`\beta`$ injective on the holes. Now $G$ holds for every opposing choice. If $U$ fails, all extras are in the $A$ buckets. No holes are there. In the $B$ buckets there are no extras and at most one hole per bucket. Take $I$ to include exactly the buckets with extras. Every $J$ that has no passing $`P_j`$ has one hole per chosen bucket. Thus the count is at least the specified count. At equality the restored pattern includes every extra and may fill some holes. This pattern dominates $x$, so the slice passes.

**If $`F(x)=0`$**, for every first choice take $H$ containing all holes and no extras, and $`\alpha`$ injective on the extras. Then $U$ fails. If $G$ holds, all holes occur in the $B$ buckets, and each $A$ bucket has at most one extra and no holes. For any $I$ passing its tests, its chosen buckets have exactly one extra each. Choose $J$ to include all buckets with holes and no others. All its $`P_j`$ fail. The count is at most the specified count. At equality the restored pattern keeps every hole and may erase extras, so the slice fails.

In particular the hash on the extras need only be good on the rejecting side, and the hash on the holes need only be good on the accepting side. A promise of a single flag in every bucket on both sides would miss the full-cube problem.

## Common centers without enumerating them in the circuit

Let $`\mathcal P`$ be the reachable patterns at one gate on all $m$ input bits, with $`|\mathcal P|\le 2^m`$. Suppose $`u\ge1`$ is an integer with $`u=o(m)`$. There is a list of $`2^{o(m)}`$ partitions of $`\mathcal P`$, each part having a designated center within distance $`w=o(m)`$ of every member. For every radius-$`u`$ ball, even with center outside $`\mathcal P`$, some partition puts its reachable members in a single part.

To see this, set $`t=\lceil\sqrt{m/u}\rceil`$. Choose $j$ uniformly from $1$ through $t$ and order all reachable patterns uniformly. Assign each pattern to the first center within radius $`(2j-1)2u`$. The desired bound on the part radius is $`w=4tu`$. For a fixed reachable point $p$ let $`b_i`$ count reachable points within distance $`4iu`$ of $p$. If the first center among the $`b_j`$ lies among the $`b_{j-1}`$ then every point within $`2u`$ of $p$ is assigned to it, by both triangle inequalities. Averaging over $j$ gives probability at least

```math
\left(\prod_{j=1}^t b_{j-1}/b_j\right)^{1/t}
   \ge 2^{-m/t}.
\qquad (3)
```

A union bound over $p$ gives a list of $`O((m+1)2^{m/t})`$ partitions. Any nonempty intersection with an arbitrary ball of radius $u$ is within $`2u`$ of one of its reachable members. An empty intersection needs no test.

There may be exponentially many **parts** in one partition. We only prepare the scores once at radius $w$. In the proof the input subsets for different parts are disjoint, so we can sum their squared errors before taking a union bound over partitions.
