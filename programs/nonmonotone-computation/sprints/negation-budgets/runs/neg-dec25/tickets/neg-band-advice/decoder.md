# One shared call with a polynomial gate bound at every width

Use the [address families](product.md) with public cutoffs. For $`1\le d\le n/4`$, one template chosen by $`O(Kd\log(n/d))`$ bits and **one site** suffices on the $d+1$ layers. Besides a two-sign copy of the supplied circuit of size $S, $`O(Kn^{22})`$ binary AND and OR gates suffice. The partitions and weights below are nonuniform but independent of the sets and shared across the menu. In conjunction with the product estimate this gives the order of the information cost for polynomially many calls, even for the two fixed cutoffs.

The [previous decoder](../neg-band/buckets.md) kept a state space exponential in $d$. Here the states cover only logarithmically many cells at a time. They can leave ambiguities across whole groups of cells. We bound the total number of cells affected and supply the cell parities separately.

## Partitions that isolate a clash

Set $`B_0=32d`$. Fix $`H=3\lceil\log_2(4en/d)\rceil`$ partitions into $`B_0`$ labeled cells, allowing empty cells. Require every nonempty set of size $`u\le4d`$ to meet strictly more than $u/2$ cells in some partition. Such a partition has a cell meeting that set just once.

For existence label each coordinate independently and uniformly in each partition. For $`u\ge2`$ and $`j=\lfloor u/2\rfloor`$ the failure probability in one partition is at most

```math
\binom{B_0}j(j/B_0)^u
\le(ej/B_0)^j
\le(eu/(64d))^{u/3}.
```

Here $e$ denotes the base of natural logarithms. Multiplying the $H$-fold bound by $`\binom n u`$ gives at most

```math
\left(\frac{en}{u}\left(\frac{eu}{64d}\right)^{H/3}\right)^u.
```

The base increases with $u$ and at $4d$ is at most $1/16$ since $`e/16\lt1/2`$. The sum is below one, and singletons always pass.

## Advice for a hidden set

Fix a single address with hidden $a$-set $X$, where $a=n/2$. Set

```math
L=\lceil\log_2(n+1)\rceil,\qquad \ell=\min(L,d).
```

In each partition arrange its cells in groups of at most $L$ consecutive cells, using $`\lceil B_0/L\rceil`$ groups. If $c_j$ counts the elements of $X$ in cell $j$, give the following data.

* Give $`c_j\bmod 2`$ for every cell.
* Give the total $`A_G=\sum_{j\in G}c_j`$ for each group $G$, omitting it when there is only one group since the total is then $a$.
* Give the residue $`\sum_{j\in G}w_j c_j\bmod 2^{16\ell}`$ in each group.

These data take $O(d)$ bits per partition. Totals cost at most $`2B_0`$ bits when $`B_0\gt L`$, and the residues cost at most $`16\ell(1+B_0/L)`$. Thus each address needs $`b_0=O(d\log(n/d))`$ bits. Include only messages realized by some $a$-set. All claims of soundness below hold for **any** such message, independent of the actual target used in the call.

Choose weights separating count vectors of equal sum at distance at most $`2\ell`$ in the sum of absolute differences. A group has at most $`32\ell`$ cells. There are at most $`\binom{33\ell}{\ell}^2\le(33e)^{2\ell}`$ possible differences, since each sign has mass at most $`\ell`$. For any nonzero difference, condition on all random weights except one with nonzero coefficient. That coefficient has magnitude at most $`\ell`$, so at most $`\ell`$ choices modulo $`2^{16\ell}`$ cause a collision. The union bound is less than one. Fix such weights separately by group size.

## Monotone feasibility and the number of ambiguous positions

On data input $Y$, let $v_j$ be its count in cell $j$. For each group test existence of a nonnegative vector below $v$ meeting the advised total, residue and cell parities. Also compute these tests after deleting each coordinate in turn. Deletion sets an input to zero. Each test processes the cells in order, starting at partial sum and residue zero. A transition choosing $k$ of the prescribed parity conjoins the current wire with the monotone threshold $`[v_j\ge k]`$. Send it to sum increased by $k$ and residue increased by $`w_j k`$ modulo the modulus. Discard sums above the prescribed total and OR all incoming wires per state. No nonmonotone comparison of input counts is used.

Require the original tests to pass as a guard. Form positive rails $`p_i=[i\in Y]`$ and negative rails $r_i$ given by the conjunction of all tests after deleting $i$. At a set realizing the message, every group has its exact prescribed total. The rails are exact there. A present coordinate cannot be deleted without losing a required total, whereas deleting an absent one changes nothing.

On guarded inputs with $`|Y|\le a+d`$, in each partition the slacks

```math
s_G=\sum_{j\in G}v_j-A_G
```

are nonnegative and sum to at most $d$. Consider any clashing position, meaning both rails are one. In every partition its cell must be among the following.

1. In a group with $`s_G\le\ell`$, the feasible count vector is unique. Two choices would differ by at most $`2s_G`$ and have equal residues. Deletion feasibility forces the unique vector to leave at least one unit of slack in the clashing cell. At most $s_G$ cells of the group can do so.
2. If $`s_G\gt\ell`$, then $`\ell=L`$, as total slack is at most $d$. Count the entire group against its slack. It has at most $`L\lt s_G`$ cells.

In particular **at most $d$ cells per partition** can contain clashes, even counting every cell of every large-slack group. There are fewer than $2d$ clashing positions, since otherwise some $2d$ of them meet more than $d$ cells in a partition.

## From possibilities to exact inputs

As in [the earlier construction](../neg-band/buckets.md), treat each rail pair as the set of possible bits at its position. In each parallel round, at every position $i$ intersect its possibilities with the predictions from every partition. A prediction is the advised parity of its cell XOR the possible parities of all other positions in the cell. Compute possible parities by composing the two-rail rule for addition modulo two. For example the even rail is the OR of the two equal-value conjunctions. All operations on possibilities use only binary AND and OR. Gaps are allowed and an empty set of possibilities propagates an empty prediction.

At a realizing set the unique possibilities are preserved. Elsewhere the set of clashes can only shrink. A nonempty set of clashes now has an isolating cell in some partition. The other rails of that cell permit at most one joint assignment, so its prediction eliminates that clash. After $2d$ rounds require completeness, the AND over all positions of the OR of their two rails. Under the guards there is an exact word $`Z\subseteq Y`$, since positive rails only decrease during the rounds.

## Combining addresses and charging resources

For each address compute its fixed positive selector test and the decoder guards, then conjoin them. OR the enabled data rails coordinate by coordinate, attaching the exact fixed selector rails of each enabled branch in the same fashion. Require at least one enabled branch. On a valid selector exactly one address can be enabled. The common output of the signed call on these wires is therefore sound whenever enabled in the band, since its exact word lies below the input. At the actual hidden set the correct message enables it and the call accepts. Monotonicity keeps it accepting at every superset on that selector. Also OR in the public threshold term of each matched address and the threshold for selector weight above $s$. This handles unused, excessive and deficient selectors. Only the target call requires its description, and no gate of the target payload needs to be named.

The modulus is at most $`(2(n+1))^{16}`$. A group test costs $`O(n^2+|G|n^2 2^{16\ell})`$ gates using prefix threshold tables and binary trees for the ORs. Summing over groups, original and deleted tests and $H$ partitions costs $`O(n^{21})`$ per address even using $`H=O(n)`$. Unchanged tests can be reused and the parity rounds need only $`O(dHn^2)`$ further gates per address. The stated looser polynomial covers all selector and threshold costs. Constants may be shared. A single signed copy uses $O(S+N)$ gates.

Finally retain all but $j$ bits of each address message, $`0\le j\le b_0`$, padding messages to the same length. For each of $2^j$ trial suffixes build one multiplexed call, using that suffix at all addresses and disabling any branch with an unrealized message. OR the guarded answers. Wrong messages never cause false positives, and the required suffix occurs for **each** address separately. Only the queried selector matters, so this takes $2^j$ sites rather than $`2^{mj}`$ for $m$ addresses. The choices are nonuniform. Gate cost grows by at most $2^j$. At $j=b_0$ there is no selection information. Thus on the width-matched family the combined cost of selection bits per address plus log call count is of order $`d\log(n/d)`$, with no assertion about the optimal constant on the call term.
