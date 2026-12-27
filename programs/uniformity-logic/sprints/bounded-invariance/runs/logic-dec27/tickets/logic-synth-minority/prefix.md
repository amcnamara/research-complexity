# Forcing a binary address space at the logarithmic cutoff

Work on one labelled finite simple graph of positive size $n$. The formula is an ordinary two-variable sentence with equality, adjacency $E$ and a unary predicate $F$ for the first vertex. Write $b$ for its number of true starts. The external test requires both $b$ and $n-b$ to be at least $`\lceil\log_2(n+1)\rceil`$. In particular

```math
 n\le 2^b-1.
```

**Construction.** We can force an ordered list of $m$ bit positions with *all* binary prefixes of lengths $1$ through $m$, at total cost exactly $`2^{d+m}-1`$ points. Here $d$ is a fixed integer chosen before the size bound. Each bit position is a true start. Exactly $d$ further starts are true. The upper bound forces equality even in the presence of arbitrary failed positions. Extra local tests at bit positions can constrain a grid on the longest words.

The formulas below are given by effective expansion rules. There are no vertex constants in the language. The letters for sets and roles stand for unary formulas. Whenever a unary formula uses a second name internally that binding is local, even if it shadows an outer variable. A test at the selected vertex uses $F$, so its name need never be retained. For any unary test $U$ use

```math
 N_U(x)=\exists y\,(E(x,y)\land U(y)).
```

Nonemptiness and pairwise equality of all members express that $U$ is a singleton. These conventions also apply inside nested tests.

## Recovering common roles

Set $`C=2^{d-1}`$ with $`d\ge 5`$. Use three sorts $I,M,R$ of selectors, markers and order columns. Require $I$ nonempty. The word vertices have $C$ disjoint roles

* $A,B$ for carrying prefixes,
* three roles $`D_1,D_2,D_3`$ for **nonzero** prefixes,
* $`C-5`$ full copy roles, including $S,H,V$ for the grid.

Allow finitely many unary tags, fixed in advance independently of $d$, including an axis at selectors and a tile at each of $A,S,H,V$. Require exactly one allowed tag per tagged vertex. Allow arbitrary data edges between these sorts and roles except as constrained below. Every suitable graph also has exactly $`2C-1`$ fixed positions outside these sets. Here are explicit details of the overhead.

Use the [arm layout for balance](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/stars.md#one-partition-on-the-whole-graph) with binary role codes. Give every point outside the arms and center a common mandatory attachment, then $`d+c`$ optional bit attachments. The $`g=1+d+c`$ attachment sites are the first steps on arms of lengths $`3,\ldots,g+2`$. Add two guide arms of lengths $`L=g+3,L+1`$. All arms are paths from the same center, otherwise disjoint. Allow no further attachments to these arms or the center. With $s$ the center plus all arm vertices, choose $d$ large enough that

```math
 d\le s=1+\sum_{\ell=3}^{g+4}\ell\le 2C-1 .
```

Allocate $`2C-1-s`$ additional distinct singleton codes as filler positions. There are enough codes. With at most $q\ge1$ tags per role, $`q(C+3)+2C`$ codes suffice including fillers. Pick $c$ with $`2^c\ge 2q+4`$ first, then increase $d$ as above. Require a listed code at each non-arm, non-center vertex and exactly one point at each filler code. The attachment bits jointly encode role and tag. The $d$ bonus starts are fixed distinct positions among the center and arms.

For clarity, parse from the actual $F$. Test that the ball of radius $`2L+1`$ covers everything and that the last nonempty layer has a unique point $f$. From $f$ take the unique vertex at distance $`L+1`$ if unique, otherwise require and take the unique vertex at distance $L$. Use it as center. Require for each listed length a single terminal point in that layer with no neighbor one layer farther out. Follow unique inward neighbors to the center. Check disjointness, the entire prescribed arm adjacency pattern, and that all remaining points are at distance two with the specified attachments and codes. These are bounded iterations of unary neighbor tests, layer differences, singleton tests and pair checks. Last-layer choices are finite disjunctions.

One passing parse exhibits this layout. In such a graph the guide arms have no shortcuts. From outside the longest arm the unique farthest point is its tip. From depth $`i\ge1`$ on it the other guide tip wins since $`i+L\gt L+1-i`$. The center is alone at distance $`L+1`$ from the longer tip. From the shorter tip it is alone at distance $L$, with several first steps at distance $`L+1`$. Every point off the arms is two steps from the center, so at depths at least three only arm points remain. The inward chains are unique. Thus every start recovers the same layout, including the roles, whatever the data edges. Failure to parse returns false. On a parsed graph give the bonus starts true, apply the following tests only at $I$, and return false everywhere else.

## Tests at one selector

Let $i$ denote the actual singleton $F$ now in $I$. The tests below are conditions on its own answer. A **good** selector passes all of them, including any additional tests. Goodness is never used *inside* the sentence.

1. Let $`P_i`$ be the $R$-neighbors of $i$. Require $`P_i\ne\varnothing`$ and strict inclusion comparability with the $R$-neighborhood of every other selector. This defines unary predicates earlier and later relative to $i$. For example $`P_z\subseteq P_i`$ tests $`\forall y\,((R(y)\land E(z,y))\to N_F(y))`$, with a witness to the strict difference for proper inclusion.
2. Require a unique $M$-neighbor $`u_i`$ of $i$, with no other $I$-neighbor. A word vertex is **at** $i$ if adjacent to $`u_i`$. Require every such vertex to have no other $M$-neighbor. Define **below** $i$ for a word vertex by having an $M$-neighbor adjacent to an earlier selector. Define **at or above** by having one adjacent to $i$ or a later selector. These are compositions of unary neighbor tests. At a good level $j$, both predicates read the true comparisons to $i$ whenever $i$ is also good. In particular different good levels do not share word vertices.
3. The $i$-bit of any word vertex is $`N_F`$ there. Require $B$ vertices at $i$ with each bit value. For **each** $A$ vertex below $i$ require a $B$ neighbor at $i$ with bit zero and one with bit one. Every $B$ at $i$ must have an $A$ neighbor at $i$. On **every** edge from $A$ to $B$ whose $A$ endpoint is at or above $i$, require the two $i$-bits equal.
4. For each $A$ at $i$, require a neighbor at $i$ in every full copy role. Also require one in each $`D_r`$ if the $A$ vertex has any $I$-neighbor. On every edge from $A$ to a copy role, including the three $`D_r`$, require equal $i$-bits. We can require the tiles at $A$ and its $S,H,V$ copies equal as well.

For instance an extension test is $`\forall x\,((A(x)\land \mathrm{below}_i(x))\to\exists y\,(E(x,y)\land B(y)\land\mathrm{at}_i(y)\land N_F(y)))`$, and likewise for zero. No comparison between two unspecified neighborhoods is required. Different roles distinguish the ends of each undirected edge.

## Counting only passing selectors

Order the $m$ good selectors by strict inclusion of their column sets. Call them levels $`1,\ldots,m`$ in this proof. There are at least $m$ selectors, at least $m$ private markers, and at least $m$ columns since a strict chain of $m$ nonempty finite sets ends with at least $m$ elements.

At good level $j$ there is an $A$ and a $B$ for **each** length-$j$ word read on the first $j$ good selectors. At level one both last bits occur at $B$. Copy a $B$ to its required same-level $A$ neighbor. At higher levels use the $A$ for each word at the preceding *good* level. It is below $j$. Extend it to both $B$ choices at $j$. Every preceding good selector checks preservation across this edge because its $A$ endpoint is at or above that selector. Copy back to $A$ at $j$ as before, using preservation on all first $j$ bits. This argument crosses any gaps left by failures.

Each full role thus costs at least $`2^j`$ points at level $j$, and each $`D_r`$ at least $`2^j-1`$. A one anywhere in a good prefix ensures the required $I$-neighbor. Distinct prefixes cannot share a copy since equalities are checked at every good bit. Put $`e=|I|-m`$. Including the three sets paid for separately gives

```math
 \begin{aligned}
 n &\ge (2C-1)+3m+e+\sum_{j=1}^m(C\,2^j-3)\\[0pt]
   &= 2^{d+m}-1+e.
 \end{aligned}
```

Since $`b=d+m`$, qualification implies $e=0$ and equality in **every** count. In particular $m=0$ is impossible by nonemptiness of $I$. Every selector passed, all word vertices belong to good levels, and there is exactly one representative of each required prefix per role there. A single missed check costing one extra point already violates the cutoff. Conversely at this exact size $`n-b\ge b`$ since $`2^b-1\ge2b`$ for $`b\ge3`$.

For any $`m\ge1`$ before additional tests, realize the bound. Give selector $j$ the first $j$ columns and a private marker. At level $j$ make exactly the indicated words, using zeros beyond their prefixes. Connect to the corresponding marker and to exactly the selectors with bit one. Join every $B$ to the $A$ of its word and to the $A$ of every shorter nonempty prefix. Join every copy to its own $A$. Choose matching tiles, arbitrary axes and no other data edges. This satisfies all four tests. A bijection to the physical labels gives a graph on the requested carrier. No bound, choice of labels or moving vocabulary enters the formula.
