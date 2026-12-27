# Two endpoint OR trees

The supervisor proposed the sparse comparison in the [hour-five report](../../reports/2026-12-27-082444-hour-05.md#verification-and-handoff) at `e51036c7313338191ccf580de48195489f2ee0e5`. Here are matching lower and upper orders for that type of observation, including the change when the input promise is removed. The charges are for that fixed observation map plus additional arbitrary answers. Adding unrelated ordinary observations is a change of model.

Make each of the $B$ bits of a block an edge in a simple graph. Report the OR of all edges incident at each nonisolated vertex. Put $`v=\lfloor B/n^{1/4}\rfloor`$. This uses at most $2B$ paid AND or OR gates and $`v=o(B)`$ actual local wires. The active vertices are the endpoints of the edges with bit one. Deleting any edge having an inactive endpoint is the negative-test rule of [Aldridge, Johnson and Scarlett, Algorithm 2.2](https://arxiv.org/pdf/1902.06002#page=44). We charge additional answers to handle ambiguity.

### On the product of sparse words

Reserve $`c=\lfloor t/2\rfloor`$ disjoint four-cycles on $4c$ private vertices. On the remaining $`v'=v-4c`$ vertices take $`B-4c`$ edges uniformly without replacement. This is possible since $`\binom{v'}2\gg B`$. With $`k=2t`$ the probability that any $k$ bulk vertices span at least $3k$ edges is bounded by

```math
\binom{v'}{k}\binom{\binom{k}{2}}{3k}
\left(\frac{B}{\binom{v'}{2}}\right)^{3k}
\le
\left[\frac{ev'}{k}\left(O\!\left(\frac{kB}{(v')^2}\right)\right)^3\right]^k=o(1).
```

Indeed the outer factor in brackets is $`O(n^{7/4}\log n)`$ and the cubed quantity before cubing is $`O(n^{-3/2}/\log n)`$. Use only sufficiently large $n$. Smaller sets of bulk vertices can be padded to $k$, and the cycles add at most $k$ edges on any $k$ vertices. Fix a graph with this property.

At most $t$ ones activate at most $k$ vertices. In canonical order there are fewer than $4k$ induced candidate edges. Ask for the bits on this list, with zero padding. One query per digit sees the entire raw block and computes the corresponding digit including the choice of edge. The decoder reconstructs the support. This gives $`O(T)`$ additional answers. Conversely choosing either alternating matching on each four-cycle and zero on the bulk produces $`2^c`$ words of weight $`2c\le t`$ with identical observations. The product forces $`Q\ge cL=\Omega(T)`$ even with global queries. All these sparse words have projected witnesses by the chunk calculation in [the pair proof](pairs.md#making-one-endpoint-fully-variable).

The decoder determines the required index on the promised product. If a decision wire is also desired there, the next level can query the **listed** observations to recover each child word within its own truth function. Use arity $`O(B)`$. Group $`\lfloor n^{1/4}\rfloor`$ block lists per first parent, since their individual widths are $`O(B/n^{1/4})`$. Return the index of the concatenation in that projection or failure, using $`O(s\log n)`$ additional one-bit answers per parent. For subsequent levels the same group size suffices. This costs $`O((L/n^{1/4}+1)s\log n)=o(T)`$ additional answers in all and $`O(n/\log n)`$ nesting. The root returns membership. As in [the projection tree](../mag-merge/decision.md#smaller-oracle-interface) at `17cd902514466798689f3623a3d6b2ea475cf952` the headers can be tags in one query language using two shared paid constants. The total number of query pins is $`O(QB)`$. This decision guarantee, like the sparse lists, assumes the sparse promise. The true decision on all tables could separately be given in one unrestricted query when arity is unconstrained.

### For full projections

In fact **every** graph with $`o(B)`$ vertices fails at the smaller query price. Protect just one incident edge per nonisolated vertex at value one. At the all-one background flip any $t$ unprotected edges. Each resulting word is in the projection by the same chunk proof with a constant-one background. All observations are fixed at one, yet across the blocks there are at least $`\binom{B-v}{t}^L`$ such tuples. Therefore

```math
Q\ge L\log_2\binom{B-v}{t}\ge (1-o(1))H .
```

Even toggling a single unprotected edge is invisible. This is why success on the sparse product alone cannot disprove an $H$ price for full recovery in this basis.

For the full upper bound use [the projection tree](../mag-merge/decision.md#smaller-oracle-interface) beginning at the raw blocks, with no sparse assumption. Each digit of the child index or failure costs one query. The projection of the whole set $Y$ onto any joint domain has size at most $`|Y|\le 2^{O(s\log n)}`$ by counting gate descriptions. Thus $`O(s\log n)`$ bits per node suffice, including absence. With group size $`2^{\lfloor\log_2 s\rfloor}`$, each parent digit has arity $`O(B)`$, including tags. It tests compatibility inside the fixed function of that charged query. Propagate absence if any child is absent. A member of $Y$ gives compatible codes throughout, and success at the root certifies exactly the input table. This gives $`Q=O(Ls\log n)=O(H)`$, $`O(QB)`$ pins and $`O(n/\log n)`$ nesting on every input. The extra OR wires may remain on the lists. With them the cost is at most $`2N+2`$ paid gates. Without them two constants suffice.

### Change of ordinary basis

[ORACLE](../mag-oracle-incidence/incidence.md) at `2389ddb54e666a36291c531eaa91ebeb2b1b6e63` and [CHECK](../mag-check-projection/review.md) at `a77fab2752678eaed3272ccf2134feeaa545c504` give a different answer using XOR as one ordinary binary gate. Their two parity maps and a conditional ordinal on the live set give $`2N+O(N/D)`$ ordinary gates and $`O(Ls\log D)`$ queries, even with the arity, nesting and pin requirements. Take $`D=\lceil\log\log n\rceil`$ for instance. Then $`Q=o(T\log\log n)`$. This would violate [the unrestricted pair bound](pairs.md) in the paid De Morgan basis. The difference is already present in the forcing step. A fixed input at an XOR does not suppress the other input. This comparison does not give a lower bound on arbitrary implementations of an individual parity map unless they retain the stated recovery guarantee.
