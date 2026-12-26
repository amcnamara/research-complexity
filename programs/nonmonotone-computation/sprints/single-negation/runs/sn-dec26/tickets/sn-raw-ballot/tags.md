# What an increasing rank on the raw input would have to ignore

A possible repair of [the expensive mark rank](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md) is to look at the **actual values** on the marked edges. Two high-guard rejects might be indistinguishable because their join still rejects. Count a new position only when its join accepts with every old position. This is the growth rule satisfied by heights in [the ordered case](order.md#a-positive-comparison-suffices) and by maximum pairwise incompatible sets.

The universal polynomial version of this rule is **equivalent to polynomial last-NOT removal**. This holds even with arbitrary global positive filters, an extra global override and a rank that sees all input bits. The proof below uses only one of the rank thresholds. A general circuit for the answer need not implement the rule.

## The precise implication

Use the notation of [the raw comparison](extraction.md). Restrict the extension to $`a=g=0,c=1`$, so the old seed, guard and join override are in force. Let $p_e$ denote an edge meet on that slice. Write $U$ for the OR of the lower cofactors on the joins. Call two meet values incompatible if their join accepts under the seed. When either has high guard this test equals the lower cofactor on the join.

Allow a positive override $`J\le T`$ and one positive flag $`C_e`$ for each edge, computed jointly on raw blocks. Require only that if $`U=J=0`$ and a unique edge has an accepting meet, its flag is set. Call a position active if its flag and its meet guard are both high.

Allow an arbitrary increasing integer $`R\in[0,M]`$ on raw inputs, where $`M=2^q-1`$ and $`q=\lceil\log_2(r+1)\rceil`$ for maximum packing size $r$. Impose the following rise only on the indicated slice.

> Between two comparable rejecting inputs, a previously zero pair of endpoint blocks acquires an active edge. Its new meet is incompatible with the old meet of every previously active edge. Require a strict rise in $R$.

Zero here refers to the seed blocks after fixing the external switches and colors. It suffices to require the rule when **only** these two blocks change, they receive identical values and no earlier high-guard meet changes. A maximum pairwise incompatible set among active meets obeys this rule on rejections, since earlier incompatibilities persist. The same is true when its size is computed by the chain test of (5). On a rejection, two incompatible active positions must be apart by the crossed join argument.

## Two tags program the joins

For an arbitrary nonconstant increasing seed $f$ on $l$ bits, append two vectors $u,v$ of length $k$. Use

```math
h(u,v)=\bigvee_{i=1}^k (u_i\land v_i),\qquad
f'(x,u,v)=f(x)\lor h(u,v).
```

Keep the guard $G(x)$ and OR $h$ into the old output. This adds $2k$ binary gates with no new NOT. Both cofactors gain the same disjunct.

Choose $k$ disjoint slot edges indexed by $i$, with no assumption of apartness. In the application they are **all** the private copy edges and all the isolated padding pairs in [the parent construction](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#keeping-cross-edges-in-the-packing-bound). Put $`P`$ equal to the joint cost of $J$ and the flags. One of the following holds.

* $`S_0(f)\le kP+2b_0+2k+2`$.
* There is a rejecting $x$ with $G(x)=1$ such that **every** slot $i$ is flagged when only its own endpoints receive $`(x,0,0)`$ and all other blocks are zero.

To see this, let $`J_i(x),C_i^*(x)`$ be the override and that slot's flag on this singleton projection. If the second alternative fails, the following computes $f$ positively,

```math
A(x)\lor\bigvee_i J_i(x)\lor
  \left(B(x)\land\bigwedge_i C_i^*(x)\right).                     \qquad (9)
```

Each accepting word has $B=1$ and either the lower cofactor fires, some override fires, or each singleton has to flag its unique accepting meet. At a rejecting word none of the overrides can fire and $B=1$ would force the high guard. This proves (9) at the stated price, including $k$ copies of the global tests. No monotonicity of the final decoder has been assumed.

Fix $x$ from the second alternative. Let $D$ be any subset of the slots. At both endpoints of $`i\in D`$ put

```math
(x,e_i,v_i),\qquad v_i[j]=[i\text{ and }j\text{ are apart}],
```

where $`e_i`$ is a unit vector. Use zero elsewhere. The resulting $`X(D)`$ is a projection by wires and constants. Every selected slot stays flagged by monotonicity.

* **All inputs reject.** No slot sees its own index in its row. Whenever a pattern edge links endpoints of two selected slots, they are not apart, so neither row contains the other's index. Hence the tags on that join do not intersect. Its old part is at most $x$. All joins and meets reject.
* **Crossed meets count too.** Every old high-guard meet comes from two selected endpoints, since $G(0)=0$. If its endpoints are from slots $i,j$, its second tag is $`v_i\land v_j`$, including the possibility $i=j$. When a new slot $w$ is apart from all of $D$, this tag contains index $w$. Its join with the new unit tag $`e_w`$ accepts. No old high-guard meet changes and no cross can connect a new endpoint with a previously selected endpoint.

Consequently $`D\mapsto R(X(D))`$ is increasing and rises on every apart addition among the slots. This conclusion requires no consistency of ranks on two inputs giving the same summaries.

## Forcing a single raw cut

In the [two-verifier patterns](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#setting-the-budget), the yes packing of size $L$ and the clean no extension of size $H$ in [inequality (2)](extraction.md#a-quantitative-implication-for-every-raw-circuit) use only slots. They have $`L+H\gt M`$. On yes words the projected rank is at least $L$ by growing the first packing and using monotonicity. On no words one can still add $H$ slots, so it is below $L$. If $V$ is the positive raw price of $`[R\ge L]`$ and $K$ is the minimum positive separator size, we have proved

```math
S_0(f)\le kP+2b_0+2k+2\quad\text{or}\quad V\ge K.               \qquad (10)
```

This remains true for a transcript of any circuit whose word happens to obey the rule, since a frozen cut costs at most the circuit size. For the prescribed flags from the upper cofactor and the original override, a single high-guard false positive with $B=1$ suffices for the second alternative directly. For instance take $`f(x_1,x_2)=x_1`$, $`G=x_2`$, $`A=x_1\land x_2`$ and $`B=x_1\lor x_2`$ at $x=(0,1)$. The raw answer has a small positive circuit, while the forced cut can have exponential size under the sparse matching theorem.

For a proposed universal polynomial bound on $P,V$, take complete matching of side $`l+b_0+1`$ in the parent construction. Both $t$ and $k$ are quadratic in that parameter, the degree is bounded, the tag cost is linear in $k$ and the extended block length and binary seed price are polynomial. The [dense bound](https://arxiv.org/pdf/2507.16105v2#page=1) eventually rules out $`V\ge K`$. Thus (10) gives a uniform polynomial positive circuit for every one-NOT increasing seed. Finite exceptions use truth tables. Conversely, polynomial last-NOT deletion gives a polynomial positive circuit for each raw answer by evaluating the extended seed at every meet and its lower cofactor at every join. Use the answer as $J$, flags zero and rank zero. This proves the asserted equivalence for the added rise requirement.

## An obstruction to every forbidden induced graph

Take $k$ **apart** slots and consider an arbitrary graph on their indices with adjacency matrix $W$. Use all $k$ positions and use the rows of $W$ as the second tags. For any $x$ from the second alternative all positions remain active, the input rejects and two of these meets have accepting join exactly at edges of $W$. In fact here the first alternative can be improved to $`S_0(f)\le P+2b_0+k+2`$. Evaluate $J$ and all flags just once on the word with all $k$ selected pairs set to $`(x,0,0)`$. On an accepting $x$ with $A=J=0$ all singleton overrides must also vanish and their flags persist. If no rejecting $x$ with high guard makes all flags hold on the joint input, (9) with that one call computes $f$.

Thus either the seed is cheap or **one fixed rejecting word** allows every graph by a positive substitution of its adjacency bits. Other pattern edges meet a zero endpoint and contribute only isolated vertices. A requirement that this graph always omit even one induced graph on these $k$ positions already forces the first alternative. [The five-cycle](order.md#the-limit-of-demanding-exact-comparisons) is just one example. On five apart pairs one can use these same two tags in place of the cycle-specific gadget.

## Why a general redesign escapes

For the original pairing problem before control extension, the extra tag contribution is exactly the OR of $h$ on the edge joins. It dominates the corresponding meet tests. Pay $2k$ gates per edge for the joins and $2k-1$ for their intersection test, plus one OR with the running answer. Thus, writing $`T_0(f)`$ and $`T_0(f')`$ for the two instances, **at every budget** $j$,

```math
S_j(T_0(f))\le S_j(T_0(f'))\le S_j(T_0(f))+4kt.                 \qquad (11)
```

The first inequality sets all tags to zero. Use (1) to pay separately for the raw extension. In particular (10) cannot be applied just because a circuit computes the total answer. At the two rejecting endpoints of the forced increase, the answer has no intervening fall on the raw cube. A new circuit can discard the tagged comparisons entirely. This is where the transcript argument for [the summary problem](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#every-circuit-on-the-summaries) loses its hypothesis.
