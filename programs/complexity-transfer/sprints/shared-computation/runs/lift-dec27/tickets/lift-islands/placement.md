# Placement of XOR sites in a complemented-product pyramid

**Candidate, every field.** Number rows $`0,\ldots,n-1`$ and positions $`0,\ldots,j`$ in row $j$. The two children are at the same and next positions. Write $`N=n(n+1)/2`$, $`J=N-n`$, $o$ for the apex, $`C_v`$ for the children of $v$. Each party has a private bit at every site, with all pairs of words possible. Fix a public set $T$ of $t$ sites. Set

```math
w_v=\begin{cases}a_v\oplus b_v&v\in T,\\[0pt]1-a_v b_v&v\notin T.\end{cases}
```

The apex condition is violated at $`w_o=0`$. A site label $v$ is valid when $`w_v=1`$ and every child has value zero, including when there are no children. Over a field $K$ write $`\chi_K(T)`$ for the least number of rank-one terms $`f(a)g(b)`$ summing exactly to one at every pair. Each term carries one valid label throughout its nonzero support. No size bound on entries, disjointness, or restriction on cancellation is assumed. All upper bounds constructed below other than those using an unknown optimum can use disjoint indicator rectangles.

## A criterion up to a polynomial factor

For each $v$ start with $v$ forced to one. Take all strict descendants reachable by downward paths on which **every site after $v$ lies in $T$**. Denote this set by $`R_v`$. Use the induced edges on $`\{v\}\cup R_v`$ and XOR on the free sites. Count only the site labels, with absent children treated as zero. Let $`\rho_K(v)`$ be the optimum term count on this smaller product and let $`M=\max_v\rho_K(v)`$. Then

```math
M\le\chi_K(T)\le (2N+4) M. \qquad (1)
```

For the lower bound fix a path from the physical apex to $v$ to ones, including $v$. Fix everything else outside $`R_v`$ to zero. All these choices can be made with one fixed pair of private bits at each site. The path above $v$ has no violation. At a remaining site every actual child omitted from the induced graph has value zero. Thus **every** available output is a label of the smaller problem. Pullback uses separate maps, so preserves the identity and does not increase the number of terms.

For the upper bound scan sites outside $T$ in decreasing row order, with fixed tie breaking. A zero requires both private bits one, so an entire zero prefix costs one rectangle. Stop at the first one, using Alice zero, or Alice one and Bob zero. If this occurs at $v$, every site below it outside $T$ is already zero. On that rectangle the identity for $`\rho_K(v)`$ is valid, ignoring even active XOR sites outside the reachable set. Multiplication by the rectangle indicator preserves rank one. If all scanned sites are zero, return the apex condition when the apex was scanned. Otherwise read both apex bits. The two equal pairs return the apex condition and each unequal pair uses $`\rho_K(o)`$. This proves (1), including the case with no scanned sites. The comparison works because zeros of **the complemented product** have rank-one indicators.

Consequently uniform polynomial cost is equivalent to uniform polynomial cost on these rooted XOR graphs. Their term counts are monotone under adding sites to $T$ by the same restriction, even though the two one-site gadgets are different. A long chain and a region with many alternate routes can have very different costs.

## An explicit placement bound

For $`A\subseteq T`$ scan all sites outside $T$ and the additional sites in $A$ together in the same order. A zero at a scanned XOR site has two disjoint realizations. The scan has at most $`(2N+1)2^{|A|}`$ exits including all zero. After a first one, descend through ones, reading the private pair at each unscanned child as needed. When neither child has value one, return the current site. At the all-zero exit also read the apex if needed. If $h$ is the longest directed path in $`T\setminus A`$ counted in vertices, there are at most $`2h+1`$ reads after any exit. Indeed after a scanned one all scanned descendants are zero and no tested unscanned child can occur beyond distance $h$. Thus

```math
\chi_K(T)\le(2N+1)2^{|A|}4^{2h+1}. \qquad (2)
```

For an integer $`\ell\ge0`$, let $`U_\ell`$ contain the starting sites of paths of $`\ell`$ steps entirely in $T$. Write $`u_\ell=|U_\ell|`$. Select a residue of the row number modulo $`k\ge1`$ with at most $`\lfloor u_\ell/k\rfloor`$ members of $`U_\ell`$. Use just those members for $A$. A path of $`k+\ell`$ vertices would visit the residue within its first $k$ vertices while still having at least $`\ell`$ steps left. This proves $`h\lt k+\ell`$ and

```math
\log_2\chi_K(T)\le\log_2(2N+1)+\lfloor u_\ell/k\rfloor+4(k+\ell)+2. \qquad (3)
```

With $`k=\max(1,\lceil\sqrt{u_\ell}/2\rceil)`$ the excess over $`\log_2(2N+1)`$ is at most $`4\sqrt{u_\ell}+4\ell+6`$. In particular $`u_0=t`$. This argument can also be applied within each set $`R_v`$ with the extra root forced to one, scanning only the selected XOR levels. Its deepest marked one is a valid new start, and when none is active use $v$. Thus (1) gives a bound of order $`\log(n+1)+\sqrt{\max_v |R_v|}`$ on the logarithm. Each $`R_v`$ lies in at most two undirected components of $T$, entered at children. In particular components of size $`O(\log^2(n+1))`$ suffice for polynomial cost.

There is a different useful test for long thin sets. If every $`R_v`$ has at most $b$ sites per row, bisect the remaining height in the forced problem. Read all pairs on the middle row. With any one there, continue from that site below. Otherwise discard the middle row and everything below it. Every answer returned above is still valid because the omitted immediate children at the cut are zero. After at most $`\lceil\log_2 n\rceil+1`$ bisections the problem ends. This gives $`\rho_K(v)\le4^{b(\lceil\log_2 n\rceil+1)}`$. A single vertical chain, for example, does not by itself force exponential cost.

## Sharp worst placement

For every $`0\le t\le N`$,

```math
\max_{|T|=t}\log_2\chi_K(T)=\Theta(\log(n+1)+\sqrt t). \qquad (4)
```

Only the lower bound here uses the [prior all-field XOR result](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/result.md). Put a full XOR triangle of largest fitting side $s$ at the apex, $`s(s+1)/2\le t`$, and place surplus XOR sites arbitrarily. Fix all sites below row $`s-1`$ to zero. The last retained row now has exactly the bottom failure rule, so every physical answer transfers and $`\chi_K(T)\ge\chi_K^\oplus(P_s)`$. This pays $`\Omega(\sqrt t)`$ in the logarithm for large $t$. The sink argument below gives the other summand for every placement, including $`t=0`$. The maximum of the two bounds pays at least half their sum. The same restriction works for a translated complete XOR triangle, using a path of ones down to just above its apex. A failure at the last site of that path certifies the missing logical apex.

## Shared DAG and mandatory sinks

Write $`d_v=|C_v\cap T|`$ and

```math
L=1+\mathbf1_{\{o\in T\}}+\sum_v 2^{1+d_v}.
```

The minimum number of sinks is exactly $L$, the minimum total number of nodes in a binary rectangle covering DAG lies between $`2L-1`$ and $`3+18J+L`$, and $`\chi_K(T)\ge L`$. In particular sharing gives $`\Theta(n^2)`$ nodes regardless of placement. The DAG starts with the entire input product and its children may overlap and enlarge rectangles.

For the apex condition set all values to zero. For a site label use just a path of ones ending at that site. These force the chosen answer uniquely. Vary the realization of a prescribed one between the two opposite private pairs. A rectangle containing both must include a mixed pair giving zero. At each prescribed zero on $T$ use the two equal pairs, for which a mixed pair gives one. A prescribed zero elsewhere permits just the pair of ones. Vary independently at all prescribed sites. Any two distinct choices give a mixed pair excluding the label, proving all the charges for sinks and for nonzero terms. Counting edges in the reachable binary graph gives the node lower bound.

For the upper bound, reading a pair takes three binary nodes. Keep two common entries for a current one, indexed by its two unequal pairs at an XOR site and by Alice zero or Alice one and Bob zero at the other sites. Read the apex pair first, transferring success to these entries and terminating on a zero. For each internal entry test the left and then, only on a zero, the right child. The first zero has at most two realizations, giving at most nine internal test nodes per entry. Transfer successes to the matching common entry, dropping previous conditions. Double failures give $`2^{d_v}`$ sinks per entry. At the bottom the entry itself is a sink. This counts shared nodes once. For $`T=\varnothing`$ the [earlier disjoint scan](https://github.com/amcnamara/research-complexity/blob/932bebebfe97e8fe20bbe8c67997cdcc45a1b29a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-oriented/scan.md) also gives the optimum total $`4N+1`$.

## Checks

[Lean](Placement.lean) proves the sparse residue, the length obstruction and the local incompatibilities. [Replay](placement.py) exhausts all placements and private inputs through side three, including 262,144 combinations at side three, checks scan rectangle volumes and shared sinks, tests the converse on all reduced words there and performs 25,600 residue tests at side four. The reductions and resource accounting are hand arguments. The [separated junctions](https://github.com/amcnamara/research-complexity/blob/932bebebfe97e8fe20bbe8c67997cdcc45a1b29a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-oriented/junction.md) used positive products between groups of at most seven XOR sites. For the present polarity that same placement has polynomial cost by (1) and (3). The unrestricted all-positive count is a separate question.
