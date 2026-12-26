# When can branch evaluations suffice on a band?

Use the [model](core.md) on a band $`a\le |x|\le b`$. A *crossing* is a comparable pair of **guard inputs** $`X\subseteq Y`$ in the band with $`G(X)=0`$ and $`G(Y)=1`$. It need not be a positive-negative pair for any single target.

## A test for arbitrary positive query maps

Fix positive maps $`w_j`$ of the raw word, and request both branches at each, including the identity. There is positive postprocessing of the raw inputs and replies, with unrestricted gate count, valid for every increasing output with this guard **if and only if**, at every crossing, some $j$ satisfies

```math
X\subseteq w_j(X)\subseteq w_j(Y)\subseteq Y,\qquad G(w_j(X))=G(w_j(Y)). \qquad (5)
```

Thus one must send both endpoints to the same side while keeping the ordered images in the interval. The images can differ.

For necessity use the targets and branches of [equation (3)](core.md#why-missing-the-condition-defeats-all-postprocessing). An $A$ drop also implies $`X\subseteq w_j(X)`$ since $`h_X`$ has to accept there. A $B$ drop requires $`w_j(Y)\subseteq Y`$ since $`g_Y`$ has to reject there. This gives (5) in either case. Failure precludes even a distribution of positive output circuits on these replies with pointwise success above one half.

For sufficiency return $`A(x)`$ OR the following test conjoined with $`B(x)`$. Seek a low $`X\subseteq x`$ in the band. For each $j$ with $`X\subseteq w_j(X)`$, require the following reply on the actual input.

* If $`G(w_j(X))=1`$, require $`A(w_j(x))`$.
* Otherwise require $`B(w_j(x))`$.

For each fixed $X$ this is a conjunction of designated raw bits and replies. Take the OR over $X$. Every true low input can take itself, by total monotonicity and positivity of the maps. A false low input fails $B$. For a false high input $Y$, the crossing with any proposed $X$ has a site (5). Its image at $Y$ is false, since it lies inside $Y$. The required reply is the actual branch there, so it fails. This proves the criterion, but enumerating all lower inputs can be exponential.

## Bounded changes, including adaptive calls

Allow each query to insert at most $p$ positions and delete at most $q$, measured against the original input, even if the query depends positively on earlier answers. For each crossing define

```math
\begin{aligned}
u(X,Y)&=\min\{|S|: S\subseteq Y\setminus X,\ G(X\cup S)=1\},\\[0pt]
v(X,Y)&=\min\{|T|: T\subseteq Y\setminus X,\ G(Y\setminus T)=0\}.
\end{aligned}
```

The exact condition, still with free positive processing, is

```math
u(X,Y)\le p\quad\text{or}\quad v(X,Y)\le q
\qquad\text{at every crossing}. \qquad (6)
```

Indeed, by (3) at a first drop the lower query itself witnesses the insertion or the upper query witnesses the deletion. There can be no drop at a failing pair, even with arbitrarily many adaptive queries. This argument allows the choice between insertions and deletions to depend on the input. It also works with a common random seed if every draw respects the limits. Conversely all fixed insertions of size at most $p$ together with all fixed deletions of size at most $q$ suffice by (5). The number of sites is at most the sum of the two binomial tails through $p$ and $q$. Including sites which change both ways cannot improve feasibility.

For example at a weight switch $`G=[|x|\ge k]`$ inside the interval, $`a\lt k\le b`$, the exact alternative is $`p\ge k-a`$ or $`q\ge b-k+1`$. Necessity follows from weights $a,b$ and those bounds suffice on all shorter intervals. The usual repeated insertion or deletion construction here also has polynomial gate count when the smaller sufficient radius is bounded. For deletion start with $B$ and at each round keep the preceding protection of true low words by taking $B$ AND the dual guard on the single deletions of the previous round. At false $y$ of weight at least $k$, every present-bit deletion reduces the weight by one and remains false. Induction kills it within $`|y|-k+1`$ rounds. At true low $x$ the recursive reply vector contains the complement of $x$, so it passes. OR with $A$. The cost is $`O((s+1)(n+1)^q)`$. Dualize the whole problem by complementing inputs and output and swapping the branches for the insertion version. This specializes the [SHARE deletion argument](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md). A strict interior cut with both distances growing defeats constant radii. The [ordered-branch site count (2)](https://github.com/amcnamara/research-complexity/blob/77c773cf3b3473c8a9b6161e58d933cd1cc54521/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/calls.md#a-universal-lift-of-a-weight-switch-would-be-expensive) goes further for a centered cut and rules out universal polynomially many sites even without radius limits.

## Polynomial cost for a tree of threshold gates

Let $`p=q=1`$. Suppose $G$ has a formula of $g$ nodes using unweighted thresholds on disjoint child variable sets at each node. AND and OR are included. A variable occurs at most once. For this class (6) is **equivalent to polynomial universal simulation with these radii**, at any width, with arbitrary positive DAGs for the branches. The upper bound uses only the identity and the $2n$ singleton sites. It needs $`O(n(s+1)+(g+n+1)(n+1)^5)`$ binary gates. It is enough that the guard has such a representation of polynomial size, even if a different circuit was supplied.

Write $`D_i=B(x\setminus\{i\})`$ and $`P_i=A(x\cup\{i\})`$. In the existence test above, enlargements of $X$ which stay low pass $B$ automatically when $`B(x)=1`$. Therefore the candidate $X$ must obey exactly these tests, with $x$ in the band.

1. Select at least $a$ positions. Selecting $i$ requires $`x_i=1`$. Omitting $i$ requires $`D_i=1`$.
2. The guard is low on $X$. It stays low when any **one** position $i$ with $`P_i=0`$ is inserted.

The second test uses the zeros only to explain the semantics. The following circuit uses the positive replies. At each subtree tabulate existence for each exact selected count under three requirements. Call them free, low and safe. All three enforce the leaf permissions. Free imposes nothing on the subtree output, low requires output zero, and safe requires zero even after any one permitted insertion there in the sense of step 2.

At a variable the entries for count zero, in order, are $`D_i,D_i,D_i\land P_i`$. For count one they are $`x_i,0,0`$. At a threshold $t$ of $m$ children, take a convolution over choices with the required total count. The free entries require free children. Put $`c=m-t+1`$. The low entries require at least $c$ low children. For safety use the OR of two tests,

```math
\text{at least }c+1\text{ low children}
\quad\lor\quad
\text{at least }c\text{ safe children}. \qquad (7)
```

All unmarked children can be free. One insertion can affect at most one child. With exactly $c$ low children any one of them rising suffices to turn on the parent, hence each must be safe. Conversely the indicated conditions protect the parent's value. Independent witnesses for distinct children combine on disjoint variables. This last point is required even for DAGs computing arbitrary $A$ and $B$ since their replies are already fixed at the actual input.

For explicit accounting, process the children sequentially. Store the total selected count and number of children marked for a requirement. Each new child either uses a free entry or a marked entry, with its count added by enumerating the possible split. Use OR over these options and AND for the two entries. This uses at most $`O((n+1)^4)`$ binary gates per child when constants and empty subtrees have been simplified. Constant guards use one branch. Unused variables participate with free entries only at the final count addition. Take the OR over counts at least $a$ with safe root, conjoin with $B$ and OR with $A$. This proves the stated loose bound and includes all copying of the two frozen branches.

**Checking (6).** For the same tree, existence of a bad crossing can be tested by a separate polynomial table. Store both endpoint weights, both subtree bits, and whether some position of $`Y\setminus X`$ in that subtree flips the lower bit upward or upper bit downward respectively. A leaf allows 00, 01 and 11, and both flip flags are true just for 01. At a threshold aggregate the two counts of true children and the OR of the flags of each type. An upward flip survives exactly at lower count $`t-1`$, and a downward flip at upper count $t$, in each case requiring the corresponding child flag. Combine children sequentially as before. Unused variables affect only counts. At the root look for an allowed pair with bits 01 and neither flag. Thus the condition is decidable without enumerating inputs for this class.

The next issue for unrestricted $G$ is the cost of performing the positive existence test. The condition on the interval alone gives no polynomial gate count by the enumerating proof.
