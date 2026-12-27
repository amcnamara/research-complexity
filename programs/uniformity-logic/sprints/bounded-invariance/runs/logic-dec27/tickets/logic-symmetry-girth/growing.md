# Growing girth gives a finite cutoff

Put $`d(n)=\max(3,\lceil\log_2(n+1)\rceil)`$. For a two-variable sentence of quantifier rank $r$ with only the first singleton, equality and undirected adjacency, take

```math
 B(r)=\sum_{i=0}^{r+1}3^i,\qquad N(r)=2^{2r+4}.
```

**Claim.** On any simple cubic graph of order $`n\ge N(r)`$ and girth at least $`d(n)`$, all choices of the first vertex give the same answer. In particular the positive exact-half spectrum for the growing requirement is finite with a computable bound.

## Why the roots agree

Use the [one-root comparison](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/locality.md#a-useful-one-root-consequence) on two copies of the graph, with the singleton placed at two arbitrary roots. It suffices to have isomorphic induced rooted balls of radius $`r+1`$ and at least $`B(r)+5`$ vertices. There are no isolates. Here is the specialized argument.

With $i$ quantifiers left, require each of the two assigned points to correspond under the ball isomorphism if it lies within distance $i$ of the root, and otherwise to be outside that radius in both copies. Preserve equality and adjacency of the assigned pair. Start both variables at the root on each side. Smaller layers correspond under the isomorphism since shortest paths from the roots to the ball vertices stay in the balls.

For a quantifier going from $`i+1`$ to $i$, keep just the other point $x$ paired with $`x'`$. Respond to a choice $y$ in either copy.

* If $`y=x`$, copy equality. If $y$ is in the radius $i$ ball, use the isomorphism. A retained point outside radius $`i+1`$ is neither equal nor adjacent to that ball.
* If $y$ lies farther than $i$ and is adjacent to $x$, use the isomorphism when $x$ is within radius $`i+1`$. The new point is still within $`i+2\le r+1`$. Otherwise take any neighbor of $`x'`$, which exists and is outside radius $i$.
* For a distinct nonneighbor beyond radius $i$, choose a point outside radius $r$ avoiding the closed neighborhood of $`x'`$. The ball contains at most $`B(r)`$ vertices by counting walks, so at least five are outside and at most four are forbidden.

The retained point still satisfies the smaller-radius requirement. These moves preserve every atomic test, including the singleton, in both directions. Induction on formulas now gives agreement, with the existential step justified by the move and Boolean operations immediate. The proof uses that a move retains only **one** other point.

For $`n\ge N(r)`$ we have $`B(r)+5\le n`$. For instance $`B(0)=4`$, $`B(r+1)=3B(r)+1`$ and $N$ quadruples at each step. Also $`n\lt 2^{d(n)}`$, so $`d(n)\gt 2(r+1)+1`$. Each induced radius $`r+1`$ ball is a tree. A non-tree edge added to a breadth-first tree would give a cycle of length at most $`2(r+1)+1`$. Cubicity then gives three children at the root and two at each other nonboundary point. Thus all the required isomorphisms exist, including between roots in different components.

## One algorithm

Read the description, compute its rank and enumerate all positive orders below $`N(r)`$. Enumerate simple undirected graphs by upper triangular tables. Check degree exactly three and exclude cycles shorter than $`d(n)`$, which for positive $n$ is the maximum of three and its binary length. For each qualifying graph evaluate the sentence at every singleton by the ordinary recursive truth definition and count the true starts. Record the least order meeting exact half if any.

This entire finite search uses **only the description**. Include it in the cost of each invocation. Accept just when a least order was found and is at most the unary input bound. Reject zero. This takes a computable description-dependent constant plus linear time in the unary bound, with all table construction, arithmetic and evaluation charged. No classification of large possible cubic orders is needed. The same argument works for any fixed computable nondecreasing unbounded girth requirement, by searching for the first size with required girth greater than $`2(r+1)+1`$ and taking the maximum of this size and $`B(r)+5`$.

For fixed girth the growing inequality is the missing step. In particular [the fixed-girth encoding](arms.md) may take a sufficiently large formula rank at compilation and then use the same finite caps at every size.

## A positive instance below the cutoff

On vertices zero through eleven take the cycle in that order and add the matching

```math
 \{(1,7),(9,6),(11,2),(4,8),(10,3),(0,5)\}.
```

The graph is cubic and triangle-free, meeting $`d(12)=4`$. From the singleton define the distance layers $`D_i`$ by unary neighbor operations as in [the decoder](arms.md#allowed-unary-tests). Ask whether some vertex at distance two has no neighbor at distance three,

```math
 \exists x\,\bigl(D_2(x)\land\neg\exists y\,(E(x,y)\land D_3(y))\bigr).
```

Exactly the starts $`4,5,6,7,8,9`$ answer yes. Hence simply rejecting every size would fail.

[Cutoff.lean](Cutoff.lean) verifies the numerical conditions and the bounded search implication given agreement in the tree case. [The earlier two-name proof](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/TwoNames.lean) supplies the abstract formula comparison given the ball and reserve conditions. [growing.py](growing.py) checks the twelve-point instance and examples above the cutoff, including one with two components.
