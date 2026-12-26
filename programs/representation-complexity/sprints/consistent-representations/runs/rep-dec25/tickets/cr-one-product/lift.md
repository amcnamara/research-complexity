# What a reduction preserving the function would already prove

Suppose every increasing one-NOT circuit could be rewritten at polynomial cost for the **same total function** with polynomial-width default proof tables and one missing query. Then every increasing one-NOT circuit would admit a polynomial-size positive circuit. This implication holds even if the rewrite may change the guard and leave **every** product test unresolved.

The direction here is a constraint on the proposed reduction. It does not assume a polynomial repair of the missing query. It also does not prove one. Cost throughout is nonuniform binary AND/OR size with unrestricted wires, fan-out, depth, repeated labels and redesign. Inputs and constants are free. A source or rewrite may use at most one NOT. Charge every binary gate, including the guard.

## Statement

Write $`B_0(f)`$ for minimum positive size. Start with any increasing bit $f$ on $`n\ge1`$ inputs from a one-NOT circuit of binary size $B$. Fix a simple graph $E$ of maximum degree at most four on $`N\ge65536(n+1)^2`$ vertices. Define $`\sigma`$ to be the minimum, over vertex sets of size between $`N/3`$ and $`2N/3`$, of the number of vertices needed to touch every edge from the set to its complement.

We construct an increasing bit $F$ on $`n+2N`$ inputs with a one-NOT circuit of binary size at most

```math
2B+320nN+6N+8. \qquad (11)
```

It contains $f$ by restriction. Consider **any** one-NOT implementation of $F$ with $`B'`$ binary gates. Form the default high cofactor producer and the default language using **its own** guard, as in [the shared-signal construction](../cr-common-wire/transfer.md) at `d0df0b59d09178c47b79b656cfde1475f31d56b6`. Let $R$ be the sum, over physical binary gates of that producer, of the minimum numbers of all-one rectangles covering the ones of their proof-context matrices. Then

```math
B_0(f)\le B'\qquad\text{or}\qquad
R\ge (17/16)^\sigma. \qquad (12)
```

For a positive implementation the first conclusion holds directly. If the chosen row or column tables have width at most $`w\ge1`$ then $`R\le B'w`$, regardless of misses. Indeed every actual nonempty row is a union of contained prime rows, by finite descent. One rectangle per prime suffices, using the rows containing that prime and its set of one-columns. Transpose for columns. Thus even arbitrary covers allowing $w$ rectangles per gate suffice for the implication.

**Explicit choice.** Take the square grid of side $`m=256(n+1)`$ and $`N=m^2`$. Every balanced set has at least $`m/3`$ crossing edges. Either at least that many rows are mixed, or there is both a full and an empty row so every column is mixed. Hence $`\sigma\ge m/12`$. As $`(17/16)^{16}\ge2`$, the second lower bound in (12) exceeds $`2^{n+1}`$. Every increasing $n$-bit function has a positive circuit smaller than that by recursively combining the ordered cofactors as $`f_0\lor (x_i f_1)`$. Therefore on this explicit instance

```math
B_0(f)\le B'w. \qquad (13)
```

For polynomial $`B'`$ and $w$ in $B$, one can even conclude $`B_0(f)\le B'`$ if $`B'w`$ is below the second bound in (12). The estimate (13) works at all sizes.

To apply a putative same-function reduction for **all** one-NOT sources, apply it to the circuit for $F$. After dropping unused inputs of $f$, $`n\le B+1`$ by the edge count and (11) is polynomial in $`B+1`$. A constant answer needs no conversion. The reduction has to preserve $F$ on all words for (12) to apply. Equation (13) gives polynomial positive size for the original $f$. Conversely a polynomial positive size bound immediately supplies a rewrite with **at most** one miss. Attach the NOT of zero as a true conjunct if needed. All proofs are accepted and width one works with zero misses. The converse does not demand an artificial failed product. This is an equivalence of size assertions. The forward implication also applies if a reduction promises exactly one miss or has a polynomial-time implementation. We make no polynomial-time extraction claim.

## An encoding on large vertex sets

Number vertices $`0,\ldots,N-1`$. Let $`o_v,z_v`$ be independent raw bits at vertex $v$. Write $P$ for occupancy of every vertex, $`\bigwedge_v(o_v\lor z_v)`$, and $Q$ for a conflict, $`\bigvee_{\{u,v\}\in E}o_u o_v`$. We need $n$ positive bits $`Y_i(o)`$ that have a copy of all $n$ free inputs **inside each sufficiently large conflicting support**.

For $`1\le i\le n`$ put $`d_i=160n+i`$. Give color $i$ to each unordered pair outside $E$ whose positive difference is $`j d_i`$ for some $`1\le j\le160`$. The intervals $`[j(160n+1),j(161n)]`$ for different $j$ are disjoint, since $`jn\le160n`$ and the next lower endpoint exceeds the current upper endpoint. Thus colors are unambiguous. Set

```math
Y_i(o)=\bigvee_{\{u,v\}\text{ of color }i}o_u o_v. \qquad (14)
```

The union of the color graphs has maximum degree at most $320n$. For any given color $i$, partition each residue class modulo $`d_i`$ into successive groups of at most $161$, filling all but the last. Within a group every pair is colored $i$ unless it lies in $E$. A set independent in color $i$ has at most five members per group, since such members form a clique in $E$. Its size is therefore at most

```math
5(N/161+d_i)\le 5N/161+805n. \qquad (15)
```

Let a word have at least $`N/15`$ one-ports true and $`Q=1`$. Keep the two endpoints of any one conflict edge among them. Greedily choose an edge of each color within these true one-ports, excluding all previously chosen endpoints, including the two fixed ones, and all their neighbors in the union of the color graphs. At each step the number excluded is at most $`2(n+1)(320n+1)`$. The number remaining exceeds (15), since

```math
N(1/15-5/161)\gt N/32
\gt 805n+2(n+1)(320n+1).
```

This proves existence at every step. The only colored pairs induced on the chosen vertices are the $n$ intended edges. The fixed conflict edge itself has no color, and later endpoints never create any other colored pair with earlier ones.

On the conflict endpoints set the one-ports to one. At the two endpoints of the chosen color $i$ put the **same** free bit $`u_i`$. Set all other inputs, including $z$ and the original $x$, to zero. The resulting projection $`\pi`$ lies coordinatewise below the given word for all $u$, and has

```math
P=0,\qquad Q=1,\qquad Y=u. \qquad (16)
```

Here $`P=0`$ because $`2n+2\lt N`$. The projection only hardwires constants and repeats input wires. Computing (14) is charged to the source. No such computation is charged to a circuit obtained by restriction.

## Two uses of the original computation

Set

```math
F(x,o,z)=(P Q)\lor(P f(x))\lor(Q f(Y(o))). \qquad (17)
```

This is increasing on the full cube. Write $`f(x)=H(x,\neg g(x))`$ by cutting the original NOT, with all consumers reading the same signal. Form two copies of the positive gates with inputs $x$ and $Y$. Feed all consumers in both copies the single bit

```math
\neg\big((P g(x))\lor(Q g(Y))\big).
```

When exactly one selector is true the active copy gets its correct bit. When both are true $PQ$ settles the answer, and when neither is true the output is zero. The copies cost $2B$, including the two feeds of the new guard. There are at most $160nN$ colored pairs, at most $2N$ graph edges, $`2N-1`$ gates for occupancy, at most $4N$ for conflict, and at most eight gates to form the guard and the three output terms and combine them. This proves (11). If an independent set $I$ supplies the one-ports and its complement the zero-ports, $`P=1,Q=0`$ and this restriction is $`f(x)`$. By (16) a large conflicting support also contains a projection to $f$, now using the other selector.

## Why even a new guard is constrained

For the proposed rewrite use its positive guard $`G'`$ and cofactors $`A',D'`$ obtained by replacing **all** uses of its NOT output with zero and one respectively. We have $`A'\le F\le D'`$, with $`A'=F`$ at $`G'=1`$ and $`D'=F`$ at $`G'=0`$. Suppose $`B_0(f)\gt B'`$.

1. **Every independent orientation needs a low proof.** At the fixed ports for any independent $I$, $`A'`$ cannot compute $f$ or the positive bound would follow. Hence some $x$ has $`F=1,A'=0`$. There $`G'=0`$ and $`D'=1`$. Choose any enabled proof of $`D'`$. Its support $s$ is below that word and still has $`D'(s)=1,G'(s)=0`$. In particular it is accepted and $`F(s)=1`$. It has no conflict, so (17) forces $`P(s)=1`$. It must use every port of the orientation, even if it repeats labels and ignores some of $x$.
2. **No large conflict can be low.** If $`G'(s)=0`$ on a word with a conflict and at least $`N/15`$ true one-ports, apply (16). By monotonicity $`G'(\pi(u))=0`$ for every $u$. The positive circuit $`D'(\pi(u))=F(\pi(u))=f(u)`$ has at most $`B'`$ binary gates, impossible.

The second property is why a change of guard cannot dispose of the argument. Merely attaching an independent-set test to a cheap answer would give no reason for a replacement guard to rise on a conflict. The projection uses the **same** rewritten function on the entire lower cube, including words that do not themselves enable the mixed proof.

## Applying the proof cut

The remaining argument adapts [CHAIN, proof tables after changing the producer](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-proof/cut.md) at `e84b7f233eb5c8a06067605e922d981b98f71bc9`. That construction fixes the original guard for its unrestricted-overlap result. We use the two properties above in its place. We include the details to check which splices have enough true one-ports.

For every maximal independent set select one accepted proof from step 1. At a proof occurrence let $L$ consist of the vertices whose one-ports occur inside it. Write $`N_E[L]`$ for its closed neighborhood and take $`|N_E[L]|`$ as weight. Leaves have weight at most five, including weight zero for an original input or zero-port. The root has weight $N$ by maximality. A chosen OR preserves weight. At an AND the two neighborhoods combine by union, so weight is subadditive even for overlapping labels. Descend while above $`2N/3`$, choosing a heavier child at a product. At the first weight at most $`2N/3`$ the weight is at least $`N/3`$. This is a binary gate occurrence, with $`|L|\ge N/15`$.

Select the incidence of that subproof and its actual outside context in the matrix of the physical gate. Assign it to one covering rectangle there. In any group assigned to one rectangle, splicing any chosen inside with any chosen context yields an accepted proof, hence has $`G'=0`$ on its support. It contains at least $`N/15`$ one-ports from the inside. By step 2 every such splice is conflict-free. The argument allows arbitrarily many shared occurrences and raw labels across the cut. It uses the **default** support language. Soundness alone would not imply that the new guard is low.

Let $U$ be the union of the inside one-port sets in this group and $W$ the union of the outside ones. There is no edge from $U$ to $W$, even when they overlap. Fix just one group member with chosen inside $L$ and outside $M$. Its set $`L\cup M`$ dominates all vertices. Take the balanced cut $`T=N_E[L]`$. Every crossing edge $ab$ with $`a\in T,b\notin T`$ touches $`Z=V(E)\setminus(U\cup W)`$. Indeed $a$ cannot belong to $L$ and therefore has a neighbor in $L$, so $`a\notin W`$. If $`a\in U`$, then $`b\notin W`$. Since $b$ is outside $T$ it must then have a neighbor in $`M\subseteq W`$, giving $`b\notin U`$. Consequently $`|Z|\ge\sigma`$, and every maximal independent set in the group avoids this one fixed $Z$.

Sample a uniform independent set and extend greedily to a maximal one in fixed order. The probability of avoiding any fixed $Z$ is at most $`(16/17)^{|Z|}`$. For the initial set, condition successively on avoiding previously tested vertices, which simply deletes them. At the next vertex, removing its neighbors and adding it maps the sets missing it into the sets containing it with at most $`2^4`$ preimages. Hence the conditional probability to miss it is at most $`16/17`$. Extension cannot help avoidance. Summing the group bounds gives $`1\le R(16/17)^\sigma`$, proving (12).

**Scope.** The proof also works with a separate producer and a language covering the pivotal positives if each accepted support is true for $F$ and low for $`G'`$. In that case bound $R$ by the size of the actual producer times its width. A mere permission to redesign the language without the low-support requirement would lose step 2 for the splices. A promise only on the independent orientations would lose the entire second selector. Neither relaxation is part of the question.

[Lean](Lift.lean) checks the shared signal, the induced-pair decoding implication, the two cofactor implications and the cut covering argument under their stated premises. [Finite checks](lift.py) exercise the projections and repeated labels. The combinatorial constructions, bounds, cost interpretation and passage from proof syntax to the premises are hand proofs.
