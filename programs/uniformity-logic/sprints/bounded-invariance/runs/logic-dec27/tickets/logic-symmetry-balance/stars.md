# Making equality force every check

**Transfer.** Use simple undirected graphs on actual labels, ordinary two-variable logic with equality and one unary predicate $F$ for the first point of a traversal. For fixed integers $`0\lt 2p\le Q`$, a fixed sentence can impose the upper bound $`p/Q`$ on the fraction of true starts on **every** graph. The graphs attaining the bound can encode any two-order source of the following kind.

Take an ordinary two-variable sentence $`\varphi`$ with two strict linear orders, their immediate directed successors and a fixed finite list of unary predicates. Let $`A_\varphi(m)`$ count interpretations of the second order and unary predicates on $`[m]`$ satisfying it with first order natural. The two orders may coincide. There are effective constants $s$ and a sentence $`\theta`$ for which

```math
 \#\{G\text{ on }[n]:Qb_G=pn\}
 =\begin{cases}
 n!\,A_\varphi(m)&n=s+3Qm,\quad m\ge1,\\[0pt]
 0&\text{otherwise},
 \end{cases}
```

where $`b_G`$ counts starts giving true. We use positive $n$. At $`p=1,Q=2`$ this is exact balance with **no contribution from malformed graphs**.

## The local checks to be enforced

Use three nonempty sets of primary points $`A,B,C`$. Only the two incidence blocks $A$ against $B$ and $A$ against $C$ are free among these sets. Rows in $A$ carry $r$ bits specified below. At a designated primary point $a$ the following checks are two-name formulas given unary tests for these sets, the bits and the singleton $a$.

1. Require every row to have a neighbor in each column set, and every column to have a row neighbor. At a row start require strict inclusion comparability of its neighborhood with that of **each other row**, separately in each block. At a column start reject a different column of that same set with the same row neighbors.
2. Over all primary starts these are exactly the [incidence conditions](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/incidence.md). In the inclusion order columns appear at unique cuts, one new column per row. Each block encodes a strict linear order on the rows with an equally large set of columns. Relative to a designated row, later rows are those with strictly larger neighborhoods. Its immediate successor is the later row whose neighborhood lies in every later neighborhood. The test at candidate $x$ says, for every incident column $y$, that all later rows touch $y$. That inner condition rebinds $x$. The earlier direction uses the union instead of the intersection. No third name is needed.
3. For the general transfer let $r$ include the input unary bits and one bit for each quantified occurrence after existential normalization. At a row start require all bit equations and the outer sentence as in [the two-name equation proof](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.md#the-two-names-in-an-equation). For an existential test use the designated point for the free argument, quantify a candidate row, evaluate relative order atoms as above and read inner bits at the appropriate arguments. Closed bits are replicated. Induction simultaneously over every row forces the unique truth assignment even for repeated or unused arguments. Denote the conjunction at primary $a$ by $`J(a)`$.

Thus passing $J$ everywhere gives exactly the source models with column vertices ranked by their cuts. Later we also use direct checks on unary letters in place of step 3. The construction only needs that $J$ is a local two-name test with a unary singleton for its designated primary.

## One partition on the whole graph

The following construction also specifies an optional padding set used in the [threshold proof](threshold.md). Take $`\epsilon=0`$ without padding and $`\epsilon=1`$ with it. For each $`X\in\{A,B,C\}`$ provide $Q$ roles $`X_0,\ldots,X_{Q-1}`$, with $`X_0=X`$. For $`i\gt0`$ the points of $`X_i`$ are potential partners of primaries of $`X_0`$. Allow **all** edges between these two sets at the layout stage. When enabled, the padding set $P$ has arbitrary internal edges. It may be empty. There are no other free edges within the data besides these and the two primary incidence blocks. The data comprises all these roles and the optional padding.

Set $`g=3Q+\epsilon+r`$. From a center draw disjoint arms, sharing only the center, of lengths

```math
 3,\ldots,g+2,\quad d,\quad L,\quad L+1,
 \qquad L=g+Q+3.
```

Use the unique $`d\in\{g+3,\ldots,g+Q+2\}`$ making $`s=1+\sum_{\ell}\ell`$ divisible by $Q$, summing the displayed arm lengths. This works since $d$ ranges over a complete residue system. The center and all arm positions are the $s$ structural slots. There is no isolate.

Use the first steps of the first $g$ arms in increasing length as markers. Take one marker per data role in the fixed order $`A_0,\ldots,A_{Q-1}`$, then the $B$ and $C$ families, then $P$ if enabled. Each data vertex is adjacent to exactly its own role marker among these. Use the remaining $r$ markers for optional bits at $`A_0`$ only. Forbid every unlisted edge, including attachments to the three extra arms. Role sizes apart from the three nonempty primary sets are not prescribed.

These requirements use [the earlier bounded distance formulas](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/layout.md#pointed-formulas), with all vertices in the ball, the indicated length set and role list, and no isolate. Here are the details justifying that change.

* Require the radius $`2L+1`$ ball from the actual $F$ to cover the graph and its last nonempty layer to be a singleton $f$. From $f$ use the unique vertex of layer $`L+1`$ if that layer is a singleton. Otherwise require layer $L$ to be a singleton and take it as center.
* From this center read layers out to $`L+2`$. For every prescribed length $`\ell`$ require a unique point of layer $`\ell`$ with no neighbor in the next layer. Follow successive unique inward neighbors down to layer one. Require all these positions and the center to be pairwise disjoint. Require all other points to be in layer two and assigned by the markers, then check every required and forbidden block and every nonemptiness condition.
* Each ball is a fixed iteration of adjoining points with a neighbor in the previous ball. Difference gives layers. All choices of last layer are finite Boolean cases. For a unary test $U$, uniqueness with existence uses $`\exists x\,U(x)`$ and $`\forall x\forall y\,((U(x)\land U(y))\to x=y)`$. All adjacency checks use two names, shadowed only locally in unary tests.

One passing parse already exhibits a graph of the asserted shape. On any such graph, all data are at distance two from the center and cannot shorten a route on a long arm. From a start outside the two longest arms the unique farthest point is the longest tip. From depth $`i\ge1`$ on that arm the other tip wins at distance $`i+L\gt L+1-i`$. From the shorter guide arm the longest tip wins. The radius bound follows. From the longest tip the center is alone at distance $`L+1`$. From the other tip it is alone at distance $L$ and at least two other first steps occur at distance $`L+1`$. The reconstructed center is therefore fixed. At depths at least three the no-outward-neighbor test identifies just the prescribed endpoint. Every inward step on an arm is unique. Data edges, even a complete padding block, cannot change this conclusion. Thus all starts recover **the same** positions, roles and bits. If no parse passes, the answer is false everywhere.

## Private partners

Call a primary $`a\in X_0`$ good if $`J(a)`$ passes and, for every $`1\le i\lt Q`$, it has a unique neighbor in $`X_i`$ which has no other neighbor in $`X_0`$. These conditions say exactly that the $Q$ data positions consisting of $a$ and these partners form a private star in the partner blocks. Their other permitted edges, including incidence and marker edges, are unaffected. Good stars are disjoint because each partner identifies just one primary. Different families have disjoint roles.

At a primary start the designated primary is $F$ itself. At a start in $`X_i`$ for $`i\gt0`$ use the unary test

```math
 H(z)=X_0(z)\land\exists w\,(F(w)\land E(w,z)).
```

Require it to be a singleton. Test goodness at this designated primary. For example its neighbors in $`X_j`$ are defined by $`N_j(z)=X_j(z)\land\exists w\,(H(w)\land E(w,z))`$. Require each $`N_j`$ to be a singleton and use
$`\forall x\forall y\,((N_j(x)\land X_0(y)\land E(x,y))\to H(y))`$.
Use $F$ in place of $H$ on the primary case. Crucially the singleton for $J$ changes while the **layout formulas still use the actual start**. These are finite syntactic substitutions. A partner start with no primary or several primaries fails. If a partner sees one good primary, it must be that primary's unique partner in its own role.

## Exact equality

Disable padding. Require the layout at every true start. Order the structural positions by center first, then arm length, then depth. At these starts accept exactly the first $`ps/Q`$ slots by a fixed disjunction. At data starts accept exactly on a good star at indices $`0,\ldots,p-1`$. Write $z$ for the number of good stars and $e$ for the number of uncovered data vertices. Whenever a layout exists,

```math
 n=Q(s/Q+z)+e,\qquad b_G=p(s/Q+z),\qquad pn-Qb_G=pe.
```

This counts actual vertices, including indistinguishable copies. An extra partner can invalidate a whole star. Every uncovered vertex has zero contribution to $`b_G`$. Equality forces $`e=0`$, so every primary passes its own check. Conversely, on complete private stars with every primary passing, equality holds. The fraction never exceeds $`p/Q`$, so the probability $`2b_G(n-b_G)/n^2`$ reaches $`2p(Q-p)/Q^2`$ exactly in that case. The reflected fraction $`1-p/Q`$ cannot add graphs.

Under equality the three primary sets have equal size $m$. Given a canonical source model, assign the $n$ labels to the structural slots, the first-order row list, both column lists in cut order, and the partners in index order at each primary. Each edge is now determined. Conversely these lists can all be read back from the graph. This proves the exact factorial identity. There is no extra count for the choice of a start. A swap of primary and partner roles or an exchange of equal-looking orders cannot preserve the different length markers.
