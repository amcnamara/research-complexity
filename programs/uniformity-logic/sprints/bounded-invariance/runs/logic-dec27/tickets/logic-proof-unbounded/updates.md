# Two tests using changes of one coordinate

The first family shows why short successes for a single genuine homogeneous rule do not give a sentence-independent stopping test. The second gives arbitrarily large exponential lower bounds for the carrier as a function of the required count. Both constructions use only the syntax of this ticket.

## Common roles without extra vocabulary

Use the [arm construction](../logic-symmetry-balance/stars.md#one-partition-on-the-whole-graph) at `2504539b0fd5839747ceb0fd45f75c076a105dd6`, here with no divisibility requirement. For $g$ data roles, including a padding role, use a center and paths otherwise disjoint with distinct lengths
```math
 3,\ldots,g+2,\quad L=g+3,\quad L+1 .
```
The two longest paths are guides. Each data point is adjacent to exactly the first step of the path for its role and no other structural point. All data-data edges are allowed by the parse. A role may be empty. Write $`s_g`$ for one plus the sum of the lengths.

Here are details of the two-variable parse. For a unary condition $V$ use
```math
 N_V(x)=\exists y\,(E(x,y)\land V(y)).
```
Fixed distance layers from a singleton are differences of successive balls obtained by iterating this operation and taking unions. Nonemptiness and a universal comparison of two members by equality give a singleton test. Local renaming and rebinding implement these operations also when a unary definition is evaluated at one endpoint of a pair.

Starting with the actual $F$, require that the radius $`2L+1`$ ball covers the graph and that the last nonempty layer is a singleton. From that point take the singleton at distance $`L+1`$ if unique, otherwise require and take the singleton at distance $L$. This proposes the center. From it require for each listed length a unique point in that layer with no neighbor a layer farther out. Follow unique inward neighbors. Require disjoint noncentral positions, the exact structural edges and the indicated attachment of every other point, with all data at depth two. These are finite Boolean alternatives, unary tests and checks on pairs. Return false if parsing fails.

One passing parse exhibits that layout. In such a graph the guide tips cannot be reached by shortcuts. From outside the longest guide its tip is uniquely farthest. At depth $`i\ge1`$ on it the other tip is uniquely farthest since $`i+L\gt L+1-i`$. The center is alone at distance $`L+1`$ from the longest tip. From the shorter guide tip it is alone at distance $L$ and there are several points at distance $`L+1`$. Depths at least three from the center contain only arm points, with exactly the indicated ends and inward chains. Hence **all** starts recover the same roles. The positions of the labels of the input graph play no part.

Use $I$ for selectors. After parsing, return false unless $F$ names a selector. At that selector $i$, a bit of any word point is read by
```math
 D_i(x)=N_{M\land N_F}(x)
```
for a marker role $M$. In the second family we use several such roles for a digit. The owner test on a transition point $y$ is $`N_F(y)`$. At a passing selector require that every transition point it owns has no other selector neighbor. This uses a pair test with the other endpoint in $`I\land\neg F`$. In proofs a selector that returns true is called good. No test quantifies over goodness.

## A rule can stop at any prescribed count

Fix $`r\ge1`$. Use $I,M$, padding, roles $`A_0,\ldots,A_r`$ and transition roles $`B_0,\ldots,B_{r-1}`$. Use one bit. At a selector $i$ impose the owner condition and the following.

1. Require $`A_0`$ nonempty, with bit zero at every member. Every member of $`A_r`$ must have bit one.
2. For each $`j\lt r`$, every $`A_j`$ point with bit zero must have a neighbor in $`B_j`$ owned by $i$. Every owned $`B_j`$ point has bit one. Every $`B_j`$ point has a neighbor in $`A_{j+1}`$.
3. On every edge from $`A_j`$ to $`B_j`$ with the latter **not** owned by $i$, require equal bits. On every edge from $`B_j`$ to $`A_{j+1}`$ require equal bits unconditionally.

If there were $r+1$ good selectors, take one initial point and add the first $r$ selectors in turn. At step $j$ the next selector is still absent. Take the transition it requires. All other good selectors enforce preservation because of exclusive ownership. Take any required next-level neighbor and use preservation on that edge at every good selector. At level $r$ the last unused good selector still reads zero, contradicting its final test. Thus even graphs with failed selectors cannot have $r+1$ true starts.

For equality take $r$ selectors and a private marker at each, joined just to that selector among $I$. Make $`A_j`$ the $j$-subsets of selectors. For each such subset $X$ and missing selector $i$ put a $`B_j`$ point owned just by $i$, adjacent to the points for $X$ and $`X\cup\{i\}`$ at levels $j$ and $j+1$. Its subset is $`X\cup\{i\}`$. Encode all subsets at word and transition points by incidence to the corresponding markers. Use no other data edges. Add $r$ padding points as false starts. All selectors pass.

Every permutation of selectors acts by graph automorphisms on their markers, subsets and transitions. The padding points can be permuted independently. Pair each selector with one padding point. Every table lookup now depends only on signs, tags and equality pattern of positions. Equivalent tuples are related by an automorphism carrying their root interpretations with them. Complete any unused entries to a rule $R$. By restriction $`G_R(k)`$ holds at **all** $`1\le k\le r`$ and fails at $r+1$ even with a different choice of rule. Arbitrary padding shows $`U_\theta(r)`$ as well. This is an example of late failure across sentences. For one fixed sentence [the computed bound](cutoff.md#choosing-the-rule) still applies.

## One good selector can force a digit of any fixed width

For $`r\ge1`$ use the sentence $`\psi_r`$ with roles $I$, $`M_1,\ldots,M_r`$, $A,B,C$ and padding. Here $C$ is simply a data role. Put $`V=\{0,1\}^r`$. At selector $i$ read the $r$ bits of a word point as a digit $`d_i(x)\in V`$, using the corresponding marker roles. Every digit comparison abbreviates a finite Boolean test. The only transition role is $B$. Require the owner condition and the following.

1. $A$ is nonempty. For each $`v\in V`$ every point of $A$ has a neighbor in $B$ owned by $i$ with digit $v$.
2. Every point of $B$ has a neighbor in $C$, and every point of $C$ a neighbor in $A$.
3. On any $A$ to $B$ edge whose $B$ endpoint is not owned by $i$, require equal digits. Require equal digits on all $B$ to $C$ and $C$ to $A$ edges.

These are ordinary two-variable tests. The three roles distinguish writing one coordinate from returning to the original role. If there are $k$ good selectors, project each $A$ point to its vector of digits on those $k$ selectors. From any such point and any choice $`(i,v)`$ on these selectors, follow the three edges of a required transition and return. The new vector equals the old one except that coordinate $i$ is now $v$. Every other selected coordinate was preserved along **all three** edges. This argument uses one actual walk for all the comparisons. Starting from a nonempty set, closing under these individual updates forces every vector in $`V^k`$, by setting coordinates successively. In particular
```math
 W_{\psi_r}(n,k)\quad\Longrightarrow\quad n\ge |A|\ge 2^{rk}.
```

Conversely take $k$ selectors with private markers, one per selector per marker role. Use one $A$ point and one $C$ point for each vector, joined to each other, and one $B$ point per selector $i$ and vector $z$, owned by $i$. Join that $B$ point to the $C$ point of $z$ and every $A$ point agreeing with $z$ off $i$. Encode the digits on the three roles by incidence to the appropriate private markers. Then every selector passes, no other point passes, and the false starts are at least $k$. With $`g=r+5`$ this uses
```math
 s_g+(r+1)k+(k+2)2^{rk}
```
points before optional padding. Hence every $`\psi_r`$ is unbounded. The family is effective in $r$ with no size restriction on the output syntax. It tests [whether the startup bound needs a rate](rate.md).
