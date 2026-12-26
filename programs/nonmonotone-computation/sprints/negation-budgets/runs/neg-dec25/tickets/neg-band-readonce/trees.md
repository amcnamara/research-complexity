# Positive trees with arbitrary alternation

Let $N$ be the number of leaf occurrences of a nonconstant positive guard formula after constant simplification. Use binary gates by reassociation, and distinguish occurrences even when attached to the same variable. The [source cost](compose.md) is $s$. In the read-once case $`N\le n`$. Write $`M(F)`$ for the smallest positive DAG size.

## Projecting the two boundaries

Color each occurrence red or blue. Form two sets of masks in the **occurrence cube**.

* Project every minimal one onto the red occurrences, giving $p$ distinct insertion masks.
* Project the complements of all maximal zeros onto the blue occurrences, giving $q$ distinct deletion masks.

Keep the empty mask whenever produced. For this coloring,

```math
M(F)\le(p+q)(s-1)+Npq. \qquad (10)
```

Use [the two formal reply implications](compose.md#a-stronger-interface-that-composes-through-a-growing-tree) at every node. A red leaf uses the singleton insertion AND the empty deletion. A blue leaf uses the empty insertion OR the singleton deletion. At OR take the union of the insertion families and all pairwise unions of deletion masks. At AND do the reverse. This generates exactly the projections above by independence of the two occurrence sets. Duplicated slots can share a reply since the implications hold for arbitrary replies. At the end replace occurrence masks by their images on actual bits. A high insertion into the occurrence word stays high if all other occurrences of the inserted labels are also raised. A low deletion stays low upon further deletions. Unchanged words still give unchanged words. Consequently the same implications hold after the replacement.

Here is the gate count with coincident masks merged. Use the recursion on the occurrence cube, with fixed outer and inner children. A call on a node has two outside masks, one to adjoin to every insertion and one to adjoin to every deletion in that call. Both start empty. An outer child inherits both. An inner child at AND additionally adjoins an insertion from its sibling, and one at OR additionally adjoins a deletion from its sibling. The raw bits are always the same. Thus a node with the same two outside masks can share all gates, even if reached in several ways.

Fix a node. Let $I$ be the union of the occurrence sets of siblings along its path **only** at AND ancestors where the path goes to the inner child. Each outside insertion at this node is the restriction of some root insertion to $I$. Indeed take any insertion at the node, make the prescribed sibling choices at those AND ancestors, choose any sibling insertion at the remaining AND ancestors, and follow the path child at OR ancestors. Projecting the result to $I$ retains exactly the desired outside insertion. This gives at most $p$ possible outside insertions. The dual argument gives at most $q$ outside deletions. Hence every leaf needs at most $pq$ binary gates across all calls. Internal nodes use only wiring, proving (10).

The two counts and flags for whether the empty mask occurs can be determined recursively. A product multiplies the counts and takes AND of the flags. A union adds the counts, subtracts one if both flags hold, and takes OR of the flags. This uses disjoint occurrence sets. For a proposed polynomial cap one may keep just the achievable quadruples under that cap at each node, trying both colors at a leaf and combining pairs of child records. Neither count ever decreases along a path toward the root. This is a polynomial test for that sufficient condition on the given tree.

## Two unequal budgets

For any positive real numbers $u,v$ satisfying

```math
uv\ge N\log_2(2N)
```

there is a coloring with $`p\le2^u,\ q\le2^v`$. If $`u\ge N`$ take all leaves red, and if $`v\ge N`$ take all blue. This includes the base case. Otherwise at an AND gate let $`N_i`$ be the two child sizes and give them the budgets

```math
u_i=uN_i/N,\qquad v_i=v-\log_2(N/N_i).
```

Both are positive since $`v\gt\log_2(2N)`$. Using $`u\lt N`$,

```math
u_iv_i\ge N_i\log_2(2N)-(u/N)N_i\log_2(N/N_i)
\ge N_i\log_2(2N_i).
```

Induct on each child. The insertion counts multiply and the deletion counts add at most $`\sum_i 2^{v_i}=2^v`$. At OR interchange the roles. Taking equal budgets in (10) proves

```math
M(F)\le(2s+N)2^{2\sqrt{N\log_2(2N)}}. \qquad (11)
```

Thus every read-once positive guard admits a subexponential elimination for polynomial sources. The bound also works at any depth with repeated labels in the stated occurrence parameter. In particular the loss is polynomial if $`N\log(2N)=O(\log^2(n+2))`$.

## Limit of counting projections

For $`m\ge4`$ take an OR of $m$ rows, each an AND of $`b=m\lceil\log_2 m\rceil`$ disjoint pairs joined by OR within the pair. Now $`N=2mb`$. If any row has at least half its pairs entirely red, there are at least $`2^{b/2}`$ insertion traces by varying the choices on those pairs. Otherwise every row has at least $`b/2`$ pairs with a blue occurrence. Choosing one such pair per row gives at least $`(b/2)^m`$ distinct deletion traces. Hence in the worst case

```math
\min_{\text{colorings}}\log_2\max(p,q)=\Omega(\sqrt{N\log N}).
```

This only constrains (10) as a price, before pruning or other rewrites. The [weighted construction](rows.md) already improves the exponent on this family to $`O(m\log\log m)`$ by splitting (5) at $`d=m`$. Likewise, on the intermediate rows of the [separating example](lists.md#one-example-separating-the-tests), the same argument with triples gives at least $`\min(3^{b/2},(b/2)^a)`$ traces on one side for every coloring. This is superpolynomial in the full input count despite a polynomial construction satisfying the very same formal reply implications.

## Substituting stronger pieces

A growing tree of pieces satisfying (2) can instead use [the unmerged charge (3)](compose.md#charge). For example take $`h=\lfloor\log_2\log_2 k\rfloor`$, $`t=\lfloor k/h\rfloor`$, for large $k$. Take $h$ disjoint copies of the intermediate rows in the example with parameter $t$ in place of $k$. Combine them by **any** binary AND and OR tree using each copy once, allowing arbitrarily many alternations as $k$ grows. Keep the original long row and the original short rows at parameter $k$, joined by OR with that tree. All variables are essential. Write $`M=2^k`$. The input count is $`\Theta(M)`$.

Each intermediate piece has a polynomial number of bits in $t$ and costs $`2^{O(t)}`$ slots and gates by (5) and (7). For either count each binary combination costs at most twice the product of the child counts. Hence the combined intermediate tree has both counts at most $`2^{O(ht)}=2^{O(k)}`$. For the long row use its CNF, and for the short rows together use their DNF of $`27M`$ terms. With only two more OR operations all counts and the charge in (3) are polynomial in the full input count. This works for every increasing output of a polynomial source using that shared negation.

A restriction recovers any one intermediate piece by setting siblings along its path to the relevant neutral constants. Thus (9) gives log first-hit length at least $`\Omega(t\log t/\log\log t)-O(\log k)=\omega(k)`$. The same two restrictions with slack as in the example force exponential $P$, since the entire intermediate tree can be made zero. This separates a polynomial use of the composition rule from these other sufficient tests even with growing alternation. It does not settle polynomial elimination for all read-once trees.
