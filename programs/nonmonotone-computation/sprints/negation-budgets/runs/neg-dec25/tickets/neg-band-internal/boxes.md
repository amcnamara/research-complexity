# Exponential cost of binary proofs using gate conditions

The [grid control](grid.md) admits a linear-size positive DAG. We show that a particular way to justify the partial separators needs exponentially many states even with unboundedly many conditions per state, arbitrary overlaps, arbitrary forgetting of conditions and unlimited sharing.

## Exactly which proofs

Use states from [the distribution test](votes.md#meaning-of-a-state), with each side given by **any conjunction of tests of individual original taps**, allowing both values. A terminal is separated by one original tap, possibly a constant. At an internal state allow two children satisfying just

```math
X\times Y\ \subseteq\ (X_1\times Y_1)\cup(X_2\times Y_2).
\qquad (9)
```

This is semantic coverage so a proof need not specify a split variable. Unrelated parents can use the same child without charge. At arity two (9) is equivalent to the robust rule of (1). It does not require a partition. A proof is a finite DAG.

**Claim.** Such a proof for (4)–(5) needs $`2^{\Omega(k)}=2^{\Omega(N^{1/4})}`$ distinct states. The same holds under the more generous box convention below. In particular binary gates implementing a vote need not have intermediate duties describable in this language.

## A slice of the two sides

Pick a pivotal leaf $i$ of the top tree $H$. Set the other leaves so $H$ equals this one bit. Outside block $i$ use the same grids as in (7), identically on both sides. On block $i$, use the real words of [the independent grid realization](grid.md#realizing-words-and-checking-essentiality). There are two sets of inputs.

* On the left set $`g_i=0`$. Every row $r$ independently chooses a column $`f(r)`$ and occupies just that cell.
* On the right set $`g_i=1`$. Every column $c$ independently chooses a row $`h(c)`$ and occupies just that cell.

Always $`R=1,S=0`$. Thus these are subsets of $U,V$ respectively, in bijection with the full product spaces of maps

```math
f:[k+1]\to[k],\qquad h:[k]\to[k+1].
```

On the left every nonconstant original tap depends on at most **one row choice**. The low-side masked row test may see a prefix or subset of that row. Its completed test is true, so all the subsequent row conjunctions are fixed. All the masked column inputs are zero. On the right the row masks are all one, and each masked column computation depends on at most **one column choice**. The completed collision flags are all zero. This also covers the guard. Below the fixed OR sibling each data bit wire is constant or just the cell value. Above the sibling, the non-control gates of the guard inside the data area are fixed. The remaining control taps have fixed values on each side and never decrease from left to right.

Consequently every state on these inputs is a box

```math
\mathcal B=\prod_{r=1}^{k+1}L_r\ \times\ \prod_{c=1}^k R_c,\qquad
L_r\subseteq[k],\quad R_c\subseteq[k+1]. \qquad (10)
```

We allow **all** such boxes from now on. No complexity is charged for specifying any factor. The root is the full box. Apart from empty boxes, only cells can separate at terminals. Indeed every nontrivial row computation on the left is one on the right, and every nontrivial column computation on the right is zero on the left. All taps differing inside a data gate coincide with that cell. Thus a terminal box must have a fixed $`r,c`$ with

```math
L_r=\{c\},\qquad r\notin R_c . \qquad (11)
```

## Removing sparse boxes simultaneously

Associate to each box the bipartite graph of **mutually allowed** choices,

```math
E(\mathcal B)=\{(r,c):c\in L_r,\ r\in R_c\}.
```

Take $`\ell=\lfloor k/256\rfloor`$ steps of choosing a uniform edge of the complete remaining bipartite graph and removing both endpoints. More precisely, each step is uniform conditional on the previous choices. Fix $`f(r)=c,h(c)=r`$ at each removed pair. Also restrict all remaining choices to the remaining opposite vertices. This still leaves the full product problem on $`K+1,K`$ vertices with $`K=k-\ell`$. A box survives only if every chosen edge was mutually allowed in it.

Suppose the original graph of a box misses at least $`k^2/32`$ edges. Each step removes at most $`2(k+1)`$ possible edges. Throughout the process at least $`k^2/64`$ forbidden edges remain, among at most $`2k^2`$ possible edges. The survival probability is at most $`(1-1/128)^\ell`$. Thus with fewer than $`(128/127)^\ell`$ states one can fix a restriction killing all these boxes by a union bound. A surviving box now misses fewer than $`k^2/32\lt K^2/16`$ edges of the remaining complete graph. The root remains full and (9) still holds. No fixed or removed entry can furnish (11) since its cell value is identical on both sides.

## Following a binary cover

In a nonempty surviving box call a vertex small if its degree in the mutual graph is less than $`K/2`$. The number of small vertices on both shores together is less than $`K/4`$. Each misses more than $`K/2`$ edges and each missing edge is counted at most twice.

Maintain a matching in the box graph covering every small vertex, with each retained edge touching a small vertex. Its size is less than $`K/4`$. Initially take the empty matching. A box with this invariant cannot be terminal since (11) makes row $r$ isolated.

The following elementary property of products controls even arbitrary semantic transitions. If a nonempty box is covered by two boxes, then either one contains it or there is one coordinate $v$ such that both children contain every other parent factor and their $v$-factors cover its $v$-factor. Indeed if neither contains the parent, take any coordinate with a missing value for the first child and any such coordinate for the second. Distinct coordinates would allow a point missed by both. Hence all misses are at a single coordinate. This coordinate is a row or a column.

If one child contains the parent, follow it. Its graph contains the parent graph, so discard edges no longer needed. Otherwise if $v$ is unmatched, match it to an unused neighbor in the parent graph. This is possible since it is not small. Follow a child containing its matched value. All edges of the matching persist because the other coordinates only expand relative to the parent. In particular this child is nonempty.

For any still uncovered small vertex of that child, use its neighbors in the **parent** graph. It was not small in the parent, so has at least $`K/2`$ neighbors there. Until the last required edge is chosen the number of occupied vertices on either shore is at most

```math
\#\{\text{small in parent}\}+1+\#\{\text{small in child}\}-1\lt K/2.
```

Thus it has an unused neighbor. This edge cannot involve the already matched coordinate $v$, so it is present in the child. After covering all small vertices, discard edges incident only to nonsmall vertices. This restores the invariant.

Every reached state must now have a successor in a finite acyclic proof, a contradiction. This proves the claimed exponential bound. The argument also works for any fixed arity of **ordinary product covers** after an explicit binary refinement of each bounded-size cover into boxes.

For a cover by $d$ boxes, some child misses values on fewer than $d$ different parent coordinates. Otherwise pick distinct failing coordinates greedily, one per child, and defeat all children at the same point. Split on membership in that child's factor for each of its fewer than $d$ exceptional coordinates. A fully passing subbox feeds the child. Every other subbox is covered by the remaining $`d-1`$ children. Recurse with that smaller list on each of these subboxes, stopping at a containing child. This yields a bounded number of binary nodes depending only on $d$ and respects sharing of the original child roots. This extension concerns covers by a fixed number of boxes. A high-arity distribution test implemented by new gates is precisely what escapes the lower bound.
