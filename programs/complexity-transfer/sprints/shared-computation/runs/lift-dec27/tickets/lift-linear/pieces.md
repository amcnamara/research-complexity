# Cutting a row proof at shared gates

[Address erasures and the cost of returning to all tables](masks.md)

**Claim.** Let a distribution on $E$ be uniform through order $`K=\lfloor\delta N\rfloor`$ for fixed $`0\lt\delta\le1`$. Use any polynomial-size binary rectangle DAG on $E$ for a bounded-arity clause problem with two addresses and full tables. Suppose some other domain needs $`2^{cN}`$ physical vertices for a fixed $`c\gt0`$. Form the monotone circuit $R$ of the [mask argument](masks.md#the-circuit-from-a-graph). Then with probability at least $1-1/(2N)$ over an easy row, **all** its accepting proofs in $R$ have the following costs for large $N$.

* For any fixed bound $`b\ge2`$ on the number of earlier gates a piece may assume, one needs $`\Omega(N^{3/4})`$ pieces if each uses at most $`w=\lfloor a\sqrt N/\log N\rfloor`$ distinct address positions for a sufficiently small constant $`a\gt0`$.
* After unfolding an accepting proof into a tree, it has $`\Omega(N^{5/4}/\log N)`$ leaves, including constant leaves. In particular a rectangle **tree** on the easy side must have at least this many vertices up to a constant factor.

The first test permits reuse inside each piece and among the pieces. Both tests permit arbitrary overlap of their coordinate sets. These conclusions do not turn the number of unfolded leaves into a size bound for a general DAG. The first one measures a possible way to reuse vertices without keeping the full vector of predictions.

## The interface of one piece

Include all inputs, constants and gates in the circuit size $m$. A proof for a true gate traces both children of an AND and one successful child of an OR, ending at true inputs and ones. It may reuse a successful subproof. For a gate $g$ and a list $B$ of at most $b$ earlier gates, also allow stopping at any member of $B$ without justifying it. A piece is such a proof using at most $w$ **distinct** address positions outside its stops. A list of pieces proves the output when every stop names a previously proved gate and the last piece proves the output. Gates may be justified more than once. The choice of the whole list can depend on the row. Singletons are the input for these definitions.

Write $A(g,B)$ for the set of binary words allowing at least one such piece. This is a DNF of width $w$. Each proof specifies at most $w$ binary literals after repetitions are removed, and inconsistent choices are omitted. Conversely each term certifies its proof. The number of different terms is at most

```math
\sum_{i=0}^w\binom Ni 2^i \le (1+2N)^w .
```

The count is independent of the number of paths. Sharing a gate between different pieces creates no extra condition. On any partial word, if the earlier gate bits are true, any piece whose term is offered makes its gate true by monotonicity. Even distinct proof choices at a shared OR are harmless.

There are at most $`T=m(m+1)^b`$ pairs $(g,B)$ by padding the list with blanks. Let $`\epsilon=1/(4NT)`$. Require

```math
K\ge C \left(w\log(2N+1)+\log(4NT)\right)^2
\qquad (3)
```

for a sufficiently large absolute $C$ and $`1\le w\le N`$. By the [Bazzi–Razborov theorem as stated in Braverman, Theorem 1](https://www.cs.toronto.edu/~mbraverm/Papers/FoolAC0v7.pdf#page=1), each $A(g,B)$ has probabilities under the easy law and the uniform cube law within $`\epsilon`$ of one another. Indeed this is depth two, and counting even every literal occurrence only adds $`O(\log(w+1))`$ to log size. The absolute constant absorbs this. The exact bounded independence assumption matters.

Call an event frequent if its easy probability is at least $`2\epsilon`$. With easy probability at least $`1-2T\epsilon`$ **every** available piece belongs to a frequent event, by a union bound on the pairs. This controls lists chosen after the row, without a union bound over all lists. Each frequent event has uniform cube probability at least $`\epsilon`$.

## Approaching every frequent event at once

Let $A$ be a DNF event of width $w$ with uniform mass at least $`\epsilon`$. For a uniform word $X$ and an integer $`r\ge0`$,

```math
\Pr[d_{\mathrm{Ham}}(X,A)\gt r]\le
\epsilon^{-1}\exp(-r^2/(4w)). \qquad (4)
```

To see this, let $D$ be the event on the left and assume it is nonempty. For each $`x\in A`$ choose one satisfied term. Every $`y\in D`$ differs from $x$ on more than $r$ positions of **that term**, since changing only those mismatches would put $y$ in $A$. Thus the convex hull of the mismatch vectors against $x$ for points in $D$ has every element of Euclidean norm at least $`r/\sqrt w`$, by summing over the term and using Cauchy–Schwarz. Apply [Talagrand, Theorem 4.1.1, inequality (4.1.2)](https://arxiv.org/pdf/math/9406212#page=50) to $D$ in the uniform product space. Its exponential moment bound gives $`\Pr(A)\exp(r^2/(4w))\le 1/\Pr(D)`$, proving (4). The product space in this step is the uniform cube, with no claim about concentration under the easy law.

Take

```math
r=\left\lceil\sqrt{4w\ln(8NT^2)}\right\rceil .
```

With uniform probability at least $1/2$ a word $x$ lies within $r$ changes of **every** frequent event. Now fix any one easy row for which all available pieces are frequent, and any proof of it by $q$ pieces. At such a uniform $x$, choose for each of those events a word within distance $r$ admitting a piece. Erase the union $J$ of the changed positions. Every chosen term is available in $`x^J`$, even if two of them used opposite bits. Induction in list order proves $`R(x^J)=1`$. Hence

```math
a_{\min(N,qr)}\ge 1/2 . \qquad (5)
```

For $`H_2(\eta)+\eta\lt c`$ with $`0\lt\eta\lt1/2`$, [the full graph cost](masks.md) gives $`qr\gt\lfloor\eta N\rfloor`$ for all sufficiently large $N$. At polynomial $m$ and fixed $b$, the stated $w$ satisfies (3) and $`r=O(N^{1/4})`$. This proves the first assertion. More generally (3) and (5) allow a growing number of stops.

There is also a version with no outside fooling theorem. If each event in the list of possible pairs is determined by some fixed set of at most $K$ coordinates, its two probabilities agree exactly. For example one may require the entire cone above the stops to use at most $K$ positions. In that case require proofs to stop upon reaching those gates and take $w=K$. The same argument gives $`\Omega(\sqrt{N/\log N})`$ pieces at fixed $b$. A bound on the number of coordinates used in a single proof need not bound the whole cone.

## Counting leaves in the unfolded proof

An accepting tree with $L$ leaves admits $O(1+L/w)$ pieces with at most two stops apiece. Here are details to account for long chains and many parents. Give each ordinary leaf weight one. Working from the bottom, cut off each residual subtree as soon as its weight reaches $`\lceil w/2\rceil`$, replacing its root by a stop of weight zero. A cut removes at most $w$ weight because a node has at most two children. If the whole tree has been cut, omit the vacuous remainder. Otherwise keep the final residual piece. This gives at most $1+2L/w$ parts with at most $w$ ordinary leaves each. The total number of stops in these parts is the number of connecting edges between parts.

For a part with $`j\ge1`$ stops, keep the union of the paths from its root to the stops. It has at most $j-1$ binary branch vertices. Make each branch vertex its own piece with two stops at its children. Each remaining maximal chain, including its subtrees off these paths, forms one piece with at most one stop at the bottom. Original stops remain references, with no new leaf cost. There are at most $2j$ such chains, including a possible initial chain. A part with no stops stays whole. All the pieces together still number $O(1+L/w)$. Listing them from the bottom gives exactly the permitted interfaces even when some labels repeat after unfolding.

Apply (5) with $b=2$. This gives $`L=\Omega(wN^{3/4})`$. A bounded-arity rectangle tree gives an accepting proof with at most a constant times its vertex count in leaves, since each local gate is a constant, wire or single binary operation and each sink uses boundedly many literals. If its size exceeds $`N^2`$ the stated tree bound is automatic. Otherwise the polynomial-size analysis applies.

**Boundary.** These tests allow an arbitrary number of different lists and arbitrary fan-out. A circuit can have small physical size while every accepting proof has many pieces or unfolds to many leaves. An unrestricted answer still needs a way to control that case, or a different family exploiting it.
