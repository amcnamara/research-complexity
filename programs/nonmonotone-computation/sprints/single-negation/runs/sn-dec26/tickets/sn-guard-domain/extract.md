# Restrict the producer, without evaluating the language

Use the [lift](lift.md). Fix any positive producer $Q$ on its given raw inputs satisfying the guard-domain agreement, and suppose $`J_L=F`$ for a support-only rule $L$. Let $g$ be its binary gate count and $r$ the largest physical one-hole rectangle count. On a uniform codeword $y$ write

```math
 \rho=\Pr_y[\,Q(\cdot,y)\ne f(\cdot)\,].
```

The event means failure somewhere on the entire old cube. We prove

```math
 g\le2^m,\quad r\le2^m
 \quad\Longrightarrow\quad \rho\lt 2^{-m}. \qquad (6)
```

The distribution counts restrictions of a fixed exact circuit. The extracted circuit has no randomness.

## The errors choose the proofs

On pure codewords $`W=0`$ and $`F(x,y)=f(x)`$. By (5) each bad slice has some input $x$ with $`Q(x,y)=1`$ and $`f(x)=0`$. Choose one such input and one enabled proof. There is no requirement that the same input be erroneous on different slices.

Each selected proof uses **all** the symbols of its codeword. Otherwise its own support violates occupancy and hence the upper bound in (5). Write $T$ for the subset of old inputs used. Evaluating at the support and using monotonicity gives

```math
 B(T)=1,\qquad f(T)=0. \qquad (7)
```

These proofs are rejected. They still provide rows and one-hole contexts, as in [the earlier cut](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/cut.md#cut-proofs-of-rejected-words). The earlier argument required the producer to compute the full one cofactor, which would have supplied a rejected proof for every prescribed codeword. Here the proof supply is exactly the proposed failure of extraction.

## Grouping without assuming small overlap

Suppose $`g,r\le2^m`$ and $`\rho\ge2^{-m}`$. We have at least one binary gate since a selected proof includes all $`32m`$ symbol positions. Weight an occurrence in this proof by the number of distinct bank positions in its subtree. Descend from the root as long as a child has weight above $`12m`$. At the stopping occurrence a selected OR is impossible, and a product has some child of weight between $`6m`$ and $`12m`$ inclusive because child positions combine by union. Choose that child. It is a binary gate.

Group the incidences by physical gate and record the following.

* At each bank position indicate inside only, outside only or both. Let $S$ and $V$ be the inside and outside position sets, $`I=S\cap V`$.
* At each old input indicate absent, inside only, outside only or both.

Inside means in the chosen subproof. Outside includes everything else, even another use of the same gate. In a group every splice retains precisely the same old support $T$. There is a group with at least $`q^{16m}/M`$ different codewords, where

```math
 M=\rho^{-1}g\,3^{32m}4^n\le2^{56m}. \qquad (8)
```

Indeed $`n\le m`$ and $`3^{32}\lt 2^{52}`$. The count is over physical gates, even if each gate has very many occurrences.

Use the subproof from a codeword $u$ and the outside from another codeword $v$ in this group. The result is a valid complete proof with symbols from $u$ on $S$ and from $v$ on $V$. If $u,v$ agree on $I$, its bank support is pure. By (5) this pure word is a codeword. It agrees with $v$ outside $S$, so it equals $v$ by the first code property. Consequently $u,v$ agree on $S$.

Each assignment on $S$ has $`q^{16m-|S|}`$ extensions in the whole code. Thus the group has at least $`q^{|S|}/M`$ different projections on $I$. In particular

```math
 |I|\ge |S|-\log_q M\ge 6m-56m/256\gt4m.
```

This forces the repeated positions by agreement on pure splices alone.

## An odd pair forces an answer on every proof of its support

Put $`j=|T|`$ and use the prime $`t=t_j`$ from (2). Choose $`d=2t-1`$ positions of $I$, possible since $`t\le2m`$. Fix the other positions of $I$ to a most frequent assignment in the set of distinct projections. This gives a family $U$ of strings of length $d$ with

```math
 |U|\ge \frac{q^{|S|}}{M q^{|I|-d}}\ge q^d/M.
```

Use one representative proof of the group per string. For any choice of $t$ of these $d$ coordinates, fix the other coordinates and restrict both sides to that fiber. Each index gives its own row and column as proof objects since the free coordinates occur on both sides. The resulting matrix has the following **exact** entries on its strings $`a,b`$ of length $t$.

```math
 {\bf1}\{a_i\ne b_i\text{ at every coordinate}\}
 \,{\bf1}\{\langle a,b\rangle=1\}. \qquad (9)
```

Here the inner product is binary on the concatenated symbols. To prove (9), evaluate at the support of the splice. The bank has at most $t$ doubles and singletons elsewhere. Even when it happens to be pure, the old decision is zero by (7). Fewer than $t$ doubles or even parity makes $W$ false. Acceptance would contradict exactness.

With $t$ doubles and odd parity, $P,B,W$ are true. The support is **minimal for $F$**. On every subset the old decision stays false. Deleting any old label makes the available thresholds strictly larger than $t$, deleting a singleton loses occupancy, and deleting either member of a pair leaves fewer than $t$ doubles. The case $`j=0`$ has no old label to delete. Thus exactness supplies an accepted proof with this very support. That proof may be unrelated to the splice. Support consistency forces acceptance of the splice too. This is the reason for the weight hierarchy in (2).

## Finite rectangle estimate

Apply the finite part of [the distance and signed sum calculation](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/distance.md). We spell out the magnitudes because the alphabet is fixed here. The displayed asymptotic simplifications there for a growing alphabet are unnecessary.

1. A family avoiding distance $t$ in length $`d=2t-1`$ has size at most $`a_0=2^d q^{t-1}`$. Over the prime field of order $t$, take for each word $u$ the product of the Hamming distance from $u$ minus $h$ for $`1\le h\lt t`$. On the family this gives a diagonal evaluation matrix with nonzero diagonal. Expanding equality indicators spans functions specifying at most $`t-1`$ positions, of total dimension at most $`a_0`$.
2. By (8), $`M\le 2^{56t}\le q^t/2^{d+1}`$, so $`|U|\ge2a_0`$. In a uniform order of $U$, vertices preceding all neighbors in the graph of pairs at distance $t$ form an independent set. Cauchy–Schwarz on the sum of inverse closed degrees bounds the number of ordered edges below by $`|U|^2/(2a_0)`$. Partition these by the differing coordinates and the common assignment on the others. There are at most $`2^d q^{d-t}`$ parts.
3. Thus some fiber has at least $`q^{2t}/(2^{2d+1}M^2)`$ ordered pairs differing everywhere. On its square the odd and even counts among those pairs differ by at most $`q^t(1+\sqrt q)^t`$. Indeed the binary inner product sign matrix on $b$ bits has orthogonal rows and norm $`2^{b/2}`$. In inclusion-exclusion for the forbidden coordinate equalities, fix $h$ common symbols, sum over their possible values and use this norm on the remaining bits. The resulting term is bounded by $`q^{(t-h)/2}`$ times the number of strings in the fiber. Sum over all sets of common positions.
4. An all-one rectangle of (9) has area at most $`q^t`$ by the same norm and Cauchy–Schwarz. Restricting the actual covers therefore gives

```math
 2r q^t+q^t(1+\sqrt q)^t
 \ \ge\ \frac{q^{2t}}{2^{2d+1}M^2}. \qquad (10)
```

The right hand side is at least $`2^{396t}`$ by (8). The second term on the left is at most $`2^{385t}`$. It follows that $`r\ge2^{140t-2}\gt2^m`$, a contradiction. This proves (6). It also works if equal rows or columns were deduplicated, since a rectangle pulls back along the identifications.

## Price of the extracted decision

At small prices choose any good codeword and pin the bank to it in $Q$. This leaves at most $g$ positive binary gates and computes $f$ on **all** inputs. No proof choice or rectangle test runs in the extracted circuit. At larger prices use $`S_0(f)\le2^n\le2^m`$, obtained by recursively joining the ordered cofactors as $`f_0\lor(x_i\land f_1)`$, with free one-bit increasing functions. This proves (1) in every case.
