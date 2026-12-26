# One negative example per marker defeats every small positive replacement

**Counterexample for [reuse](../../../../../../OBLIGATIONS.md).** The [sandwich question](https://github.com/amcnamara/research-complexity/blob/d97c17407d13f13445a188da151f135c21961c4d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sound/result.md#the-decision-at-the-proof-cut) has a negative answer. For a total increasing bit $f$ with one NOT, let $A$ denote the zero cofactor of that NOT. For one supplied language $K$ write $`J_K`$ for existence of an enabled accepted proof. Even with $`A\lor J_K=f`$, the minimum positive size subject to

```math
 J\le J_K,\qquad A\lor J=f \qquad (1)
```

can exceed every polynomial in $`1+s+b+R`$. Here $s$ pays for the entire source including the NOT, $b$ pays for the positive producer, and $R$ sums the all-one rectangle counts of the one-hole matrices at **all** physical nodes. The counterexample has a linear positive circuit for $f$ and a producer computing the exact one cofactor. Its language depends only on the final support. The obstruction holds for every design of the single output $J$, with no requirement to compute the language, choose a proof or preserve any tags. Another language for the very same producer admits a cheap replacement.

## The comparison

Use unrestricted nonuniform DAGs, exact on every raw word. Pay once per physical binary AND, binary OR and unary NOT including input complements. Inputs, constants and fan-out are free. Let $`S_0`$ denote minimum positive size.

Take positive circuits $P,B$ of sizes $p,q$ on $`m\ge4`$ bits and form the upward closure

```math
 g(x)=[\exists y\le x:\ P(y)=1,\ B(y)=0].
```

Suppose $g$ is nonconstant. With $`L=4m`$, there are a source, a producer and **one fixed language** on $`m+2L+2`$ bits satisfying

```math
\begin{aligned}
 s&\le p+q+2L+8,\quad S_0(f)\le p+q+2L+4,\\[0pt]
 b&\le p+2L+3,\qquad R\le 2(b-1)(1+m+2L)+b+2,\\[0pt]
 S_0(g)&\le \min_{J\ \mathrm{satisfying}\ (1)}S_0(J)
            \le S_0(g)+2L+1. \qquad (2)
\end{aligned}
```

The table selected below may have exponentially many entries. The question charges a rectangle by its presence in the cover, with arbitrary row and column sets. It does not bound the cost of giving those sets or deciding membership in them. We use exactly that freedom. No circuits for the table are available to $J$ at zero cost.

## Source

Use $L$ fresh pairs of marker bits $`a_{i,0},a_{i,1}`$ and two selector bits $`u_0,u_1`$, all independent. Write $`a(z)`$ for the pure marker assignment selecting exactly $`a_{i,z_i}`$ at every position, where $`z\in\{0,1\}^L`$. Let

```math
\begin{aligned}
 M&=\bigwedge_i(a_{i,0}\lor a_{i,1}),& U&=u_0\lor u_1,& D&=P(x)MU,\\[0pt]
 C&=B(x)\lor u_0u_1,& G&=B(x)\lor u_0,& H(v)&=D(C\lor v).
\end{aligned}
```

Use the one paid NOT in $`f=H(\neg G)`$. The two cofactors are $`A=DC`$ and $D$. On the full cube

```math
 f=D(B(x)\lor u_1).
```

Indeed $B=1$ settles the continuation and otherwise, when $U$ holds, the absence of $`u_0`$ implies $`u_1`$. Thus $f$ is increasing. Both constant substitutions fail on any $`P=1,B=0`$ with a pure marker, by choosing the two different singleton selectors. The source uses $`2L-1`$ gates for $M$, one for $U$, two to assemble $D$, two for $C$, one for $G$, one NOT and two for $H$, sharing $B$. The positive decision uses just two gates beyond $D$ and $B$.

The missed positives are precisely $`P=1,B=0,M=1,(u_0,u_1)=(0,1)`$. Their upward closure on all inputs is

```math
 J_* = M u_1 g(x). \qquad (3)
```

In particular every positive $J$ with $`A\lor J=f`$ must accept all of (3), including **supersets on which $A$ already succeeds**.

## One support language

For now assign to each $z$ an arbitrary negative $`Y_z\in g^{-1}(0)`$. The producer computes $`D\land D`$ by connecting **the same wire** twice to one final AND. A proof takes one tagged child at OR and both ordered children at AND, independently at repeated uses. A one leaf has empty support and zero has no proof. The support is the union of the raw labels used. A proof is enabled when its support lies in the input. Induction at each gate shows that an enabled proof exists exactly when the gate evaluates to one.

Every full proof contains at least one label from every marker pair. Accept it precisely when its support contains $`u_1`$ and at least one of the following holds.

* Both labels of some marker pair occur.
* The markers are pure, say $`a(z)`$, and the data support is **not** contained in $`Y_z`$.

Every accepted proof enables $D$ on its own support and uses $`u_1`$, proving soundness. To see coverage, at any missed positive choose a pure marker below the input and take a proof using that marker and selector one. Such a proof exists even with the markers restricted. Its data support $w$ satisfies $`P(w)=1`$ and $`B(w)=0`$ by positivity of $B$. Hence $`g(w)=1`$ and $`w\nleq Y_z`$. This proves $`A\lor J_K=f`$ and $`J_*\le J_K`$ by positivity of enabled existence. It proves the upper bound in (2) for **every** table.

On the other hand, each selected word obeys

```math
 J_K(Y_z,a(z),0,1)=0. \qquad (4)
```

All proofs enabled there have pure markers $`a(z)`$ and data contained in $`Y_z`$. This also covers the possibility of no proof. These are the only zeros on which we shall use $`J\le J_K`$.

## Counting all the rectangles

At a physical node take rows to be its subproofs and columns to be all complete one-hole contexts at that node, over every occurrence. The entry tests membership of the filling in the one language above. At the final AND there is just one context. At every node inside $D$, the context includes the **other complete proof of $D$**, even for a hole at $D$ itself. Thus the context already covers all marker positions.

A column is settled for the second test of acceptance if its own support has a marker collision or, with pure markers $`a(z)`$, already uses some data label outside $`Y_z`$. For every unsettled column $c$ define

```math
 F_c=\{a_{i,1-z_i}:1\le i\le L\}
       \cup\{x_j:(Y_z)_j=0\}.
```

A filling passes the test after the selector check exactly when the column is settled or the inside support hits $`F_c`$. A new marker collision always suffices for this part of the test. Use one rectangle for all rows against settled columns. For each possible data or marker label take the rows containing that label against unsettled columns whose $`F_c`$ includes it. This uses at most $`1+m+2L`$ rectangles, even with arbitrary support overlap. Intersect with the two rectangles testing presence of $`u_1`$ inside or outside. These covers operate on the entire matrix at once, without any charge per occurrence or root path. Each leaf costs at most one rectangle and there are at most $`b+1`$ reachable leaves. The cost in (2) follows.

## Choosing one table against every redesign

Set $`k=S_0(g)`$. Consider **all** positive circuits of size less than $k$ on the enlarged inputs accepting (3). This set of circuits is independent of the table. Fix one such circuit and any $z$. Its restriction at $`(a,u_0,u_1)=(a(z),0,1)`$ accepts all positives of $g$. Because fixing constants does not raise its size, it cannot compute $g$. It therefore accepts some negative $`y(c,z)`$ of $g$. The negative may depend on the entire circuit $c$ and the marker $z$.

There are $`T=2^{4m}`$ markers. With $`h=|g^{-1}(0)|`$ there are $`h^T`$ tables. For a fixed circuit, at most $`(h-1)^T`$ of them avoid every one of its designated errors. Since $`1\le h\le2^m`$,

```math
 \frac{(h-1)^T}{h^T}\le \exp(-T/h)\le \exp(-2^{3m}).
```

For completeness $`k\le2^{m+1}`$ by recursive positive cofactor joins. Let $`N=m+2L+2`$. By listing at most $k$ gates in topological order, padding to $k$ with unused gates and choosing an output, the number of competitors is at most $`[2(N+k+2)^2]^{k+1}`$. Its binary logarithm is at most $`(2m+7)2^{m+2}\lt 2^{3m}`$ for $`m\ge4`$, using $`N+k+2\le 2^{m+3}`$. Thus the union of the avoiding families misses at least one table. Fix any such table once and for all. [Lean](Assign.lean) proves this selection from the cardinal inequality and the restriction hypotheses.

Every competitor now accepts at least one word rejected in (4). The argument includes circuits whose designs depend on the chosen table, since the initial list contained **every** small circuit accepting (3). This proves the lower bound in (2). No random bits or average error remain.

## A linear source giving a superpolynomial obstruction

Use $`m=n^2`$ independent bits on an $`n\times n`$ board. Let $P$ require a one in every row and $B$ test for two ones on a row or column. Both take $`O(m)`$ gates. For the second test on a line maintain the prefix OR and OR into a second state the product of the current bit with the previous prefix OR. The inputs satisfying $`P=1,B=0`$ are exactly the permutation matrices. Thus $g$ is bipartite perfect matching.

[Razborov's monotone matching bound, with an explicit statement in Cslib](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Monotone/BipartiteMatching/Asymptotic.html) already gives $`n^{\Omega(\log n)}`$. [Cavalar, Göös, Riazanov, Sofronova and Sokolov, v2, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) give $`2^{n^{1/3-o(1)}}`$ for the same dense bit model. These results apply to general positive circuits, including shared gates. Constants can be propagated. The weaker classical theorem suffices for the negative answer, with no sparse host assumption.

In this example even $`R=O(m\log m)`$ suffices. Use balanced ORs within rows, a balanced AND of the row answers and a balanced marker tree. In the cover above at each gate inside $D$ use only labels in its own subtree. Each raw label appears once in the tree for $D$ and belongs to $`O(\log m)`$ ancestor subtrees. The two reads of the root use the same matrices. Hence $`1+s+b+R=O(m\log m)`$, while the bound on the size of $J$ exceeds every fixed power of this quantity.

## Two controls

* Keep the producer and change the language to accept every proof using $`u_1`$. At most two rectangles suffice per gate. The enabled bit is $`D u_1`$, so (1) is cheap. This gives a control on the **same** source and producer.
* Keep the construction but let every $`Y_z`$ be the same negative $Y$. On the board, $`D u_1\bigvee_{j:Y_j=0}x_j`$ is a cheap sandwich bit. It accepts all misses since no positive of $g$ lies below $Y$. It stays below $`J_K`$ in the matching example since a chosen edge outside $Y$ can be used in its row of a proof. For general $P$ the same effect is obtained by requiring a proof of $P$ that uses such a label. One extra positive state at each gate records existence of an enabled proof with a hit, combining at AND by a hit on either side and ordinary existence on the other.

The separation is for a single supplied witness. It does not show a large positive minimum for $f$ or disprove a conversion allowed to choose a different language.
