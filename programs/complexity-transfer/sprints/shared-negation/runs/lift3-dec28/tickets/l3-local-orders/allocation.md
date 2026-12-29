# Uneven allocation across private replies

**PRODUCT · circuit · candidate.** On the same laws as [the tradeoff](tradeoff.md#one-pair-against-the-entire-class), we can even remove the bound on the number of private replies. Instead charge for the formulas made available by their possible values. This gives a second derivation in the small public depth regime and covers a class of highly unbalanced protocols. It uses a different bound on the number of possible observations from [the sparse matrix estimate](filter.md#bounding-the-approximation-cost-without-a-factor-for-the-number-of-leaves).

## The accounting

Assign each public node the number $`s_v=F_{v,0}+F_{v,1}`$ of leaf occurrences in the two formulas for the common record, using separate formulas on the two hypothetical ranks. Allow arbitrary private nodes, including consecutive ones with different senders. Prune the tree by keeping just one child at every public node, but both children at every private node. Let $S$ be the largest total charge $`s_v`$ over all such prunings. This maximum is over independently chosen children, even if the choices cannot occur on one input. Thus $S$ adds at a private split and is the node charge plus the maximum child cost at a public split. Count repeated occurrences by history. The actual producer can pay once for shared gates. This bound concerns the structure of the observations and allows sharing in their producer.

With $r$ public nodes per path as an upper bound and primitive outcome budgets at most $B$ as in [the formula estimate](formulas.md#a-size-bound-for-either-reply), the failure of the best coupling for the entire protocol is at most

```math
 2^{1-b}+\delta\exp\!\left(O\left(b\sqrt{2rS}\left(r+\log(2BS)\right)\right)\right),
 \qquad S\ge1,\quad b\ge1. \qquad (19)
```

Use integer $b$. A tree with no public queries keeps every pair. In particular **no bound on the private depth** is needed. When replacing a multivalued private message by a binary tree, the charge is the sum over the possible continuations once each, wherever the respective answers are leaves of the code tree. This covers highly unequal lengths. The two replies at a public node can still determine which private question is asked next.

## A direct approximation of one separator

As in [the forbidden rectangle argument](filter.md#from-a-failed-matching-to-a-tree-on-one-variable), fix a forbidden rectangle and take its single-word separator. Private nodes become OR or AND. Each public node chooses a child on its own two-bit record. The structural reduction is checked in [Adaptive.lean](Adaptive.lean). Regard all primitive leaf occurrences in different formulas and nodes as independent input bits in this calculation. Their number $D$ is at most $`4^rS`$. Indeed actual counts add at a private split, and at a public split each of the at most four children has bound $`4^{r-1}`$ times its charge under pruning. Include the node's own leaves as well.

Associate a real number $w$ to each subtree. It is zero at a terminal, $`\sqrt{w_0^2+w_1^2}`$ at a private split, and

```math
 w=\sqrt{F_{v,0}}+\sqrt{F_{v,1}}+\max_j w_j
```

at a public node. For every true assignment $x$ and false assignment $y$ of this separator we construct vectors $`u_{x,i},v_{y,i}`$ indexed by primitive occurrence $i$, with a fixed auxiliary space per index, such that

```math
 \sum_{i:x_i\ne y_i}\langle u_{x,i},v_{y,i}\rangle=1,
 \qquad
 \sum_i\|u_{x,i}\|^2\le w,\qquad
 \sum_i\|v_{y,i}\|^2\le w. \qquad (20)
```

This is the dual adversary construction for the particular gates at issue. It extends [the read-once calculation (10)](formulas.md#a-size-bound-for-either-reply).

* For a constant take zero vectors. If a child is constant at a private gate, this gate is either constant or the other child. Use the corresponding vectors unchanged. Otherwise both child weights are positive. At an AND concatenate the two true vectors scaled by $`\sqrt{w_j/w}`$. Use a single false child on the other side, scaled by $`\sqrt{w/w_j}`$. The costs are at most $`\sum_j w_j^2/w=w`$ and $w$, respectively. The cross sum is one since only the chosen child participates. Exchange true and false for OR.
* At a public node copy the vectors of the selected child on that child's coordinates, zero elsewhere among children. In addition include vectors for the two formulas of the record. At each of their leaf indices take the vector from (10) appropriate for **that formula's answer**, which can be either sign independently of the separator answer. Give these vectors orthogonal labels. On the true separator side label each by the preceding record prefix and the current answer. On the false separator side use the actual preceding prefix and the **opposite** current answer. Concretely put the scalar in that coordinate of a standard orthonormal basis, with zero elsewhere. If the records agree, no two such labels match, and only the selected child gives the cross sum. If the records differ, the children are disjoint and the labels coincide exactly at the first difference. There the two formula evaluations have opposite answers, so (10) gives sum one, using symmetry of the inner product for the reversed orientation. The additional squared costs on either side are bounded by the sum of square roots in the recurrence.

For the root, $`w^2\le2rS`$. At private gates this follows by summing the two bounds. At a public gate the root cost is at most $`\sqrt{2s_v}+\sqrt{2(r-1)(S-s_v)}`$, which is at most $`\sqrt{2rS}`$ by Cauchy–Schwarz. Using $S$ defined by unrestricted pruning makes this valid whatever child has largest $`w_j`$. A nonconstant answer requires some public node, and in that case $`w\ge1`$.

Apply the second-kind polynomial argument following (10), now with $`W=w`$ and vector-valued coordinates. Specifically each block $`(i,c)`$ has one slot per auxiliary coordinate. The row of a false assignment $y$ uses the vector $`[c\ne y_i]v_{y,i}`$ in this block. The projection on a given input keeps the entire block for its actual bit. The special column and all bounds are unchanged by (20). Thus the separator has a $`[0,1]`$ approximation on the independent leaf cube with error at most $`1/16`$ and degree $`O(w)`$. An odd majority of order $`O(b)`$ reduces the error to $`2^{-b}`$. Expand in parities and substitute actual primitives as in (9). The budget is at most

```math
 (2B(D+1))^{O(bw)}\le\exp\!\left(O\left(b\sqrt{2rS}\left(r+\log(2BS)\right)\right)\right).
```

Finally apply (6) and (3) exactly as in (7). Constant separators have zero advantage. This proves (19).

## Consequences and scale

With the same $`M,d,J`$ and $r$ as (15), let

```math
 S=O(P^2/\ell^{18}).
```

Then $`b=\lceil\ell^2\rceil`$, $`\log(2B)=O(\ell^2 L)`$ and the logarithmic cost in (19) is $`O(P L/\ell^4)`$, below the available $`\Omega(P/(\ell^3 L))`$. Thus failure is at most $`\exp(-\Omega(\ell^2))`$. In particular $`S\le 2r2^k F`$ for uniform bounds, by the number of leaves after pruning. This **strengthens** the sufficient inequality (15) to

```math
 k+\log_2 F\le2\ell-20L+O(1). \qquad (21)
```

The result also holds for a chain of $`\lfloor P^{3/2}\rfloor`$ private choices, each with a different single public comparison on its exit, followed by termination. Even a complete binary private tree with that many exits has the same bound. A crude maximum-depth bound for the chain would be exponential in its length. On the other side every $h$-round halving example in (17) has $`S=\Theta(N^2)`$, since all $`4^h`$ private histories can lead to opposite-parity comparisons on intervals of length $`2^{\lceil\log_2 N\rceil-h}`$. Here the protocol keeps both final queries in its common-record tree. Thus the sufficient pruning budget is within powers of $`\ell`$ of a certain escape on these very laws.

At (16) allow $`S=O(P^{2-\eta+\eta/16})`$, still with no private-depth bound. Here $`r+\log(2BS)=O(P^{\eta/16})`$. Use $`b=\lceil P^{\eta/32}\rceil`$ to get logarithmic cost $`O(P^{1-11\eta/32})`$ and failure $`\exp(-\Omega(P^{\eta/32}))`$. The separate sparse argument permits the larger amplification exponent in (16) under its original depth conditions. Both proofs allow the same prior exposure of half the rows and the same dispersed restricted prices.

An alternative reading of (19) gives a necessary expense for constant rejection at fixed public depth and fixed primitive budget. If **every** coupling has at least a fixed positive failure mass on the laws, choose $b$ a sufficiently large constant in (19). Then

```math
 \sqrt{rS}\big(r+\log(2BS)\big)=\Omega(n/4^d). \qquad (22)
```

In particular at the parameters of (15) a constant failure needs $`S=\Omega(P^2/(\ell^{12} L^4))`$, taking $`S\le P^2`$ since larger values trivially suffice for the necessity statement. The same order is necessary to force a failure mass of order $`1/\sqrt\ell`$ up to another factor $`L^2`$ in the denominator by taking $`b=O(L)`$ sufficiently large. These are expenses in a specific family of observation trees. Even (22) cannot exclude a single linear-size positive circuit with unrestricted sharing. The [full-price escape](tradeoff.md#where-the-mean-test-first-fails) remains in force.
