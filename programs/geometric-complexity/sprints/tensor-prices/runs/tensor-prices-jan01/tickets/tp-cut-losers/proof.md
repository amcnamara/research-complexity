# Exact losses within any prescribed polynomial edge distance

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Starting revision `e8c25ff822a6dd5cbdf7188d867d5cfe394af876`. Use the [direct table](../../../../TRANSFER.md#1-the-actual-table) with every law on masks, every word and every vertex of the actual physical polytope, retaining repeated columns.

**Decision.** Yes, one polynomial lift and one polynomial nonnegative factorization still suffice. For any integer $`R\ge0`$ and tolerance $`\epsilon\gt0`$, require equality on the union of closed radius $R$ balls in the graph of $Q$ around **all** vertices winning at the row. In particular $R=1$ includes every edge out of a tied face. Write $`S_Q=M+T_Q`$ for the word loss plus the vertex deficit. Denote the minimum of $`\mathrm{xc}(Q)+\mathrm{rank}_+(Y)`$ subject to this equality and $`0\le Y\le S_Q,\ Y\ge(1-\epsilon)S_Q`$ by $`C_R(\epsilon)`$, suppressing size.

Put $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom k2`$, $`D=n(n+1)/2`$ and $`m=(d+1)R+1`$. Then

```math
 C_0(\epsilon)\le C_R(\epsilon)\le
 \min\{(m+1)C_0(\epsilon),\ B(n)\},\qquad B(n)\le V(C_n).       \qquad (1)
```

In fact, for the flags lift of size $`p=n^{O(1)}`$ the two separate charges are

```math
 a\le mp,\qquad \mathrm{rank}_+(Y)\le d+p.                      \qquad (2)
```

The [sharper count and physical controls](stress.md) reduce $m$ to $`dR+1`$ in these bounds and give a matching example for the selection step. The size bounds are uniform over positive tolerances. The physical dilation may depend on the tolerance. The row and column functions are arbitrary finite nonnegative reals. No choice of location, cut, law or test is needed to define $Y$. This rules out a superpolynomial obstruction from this condition at any prescribed polynomial radius. It leaves room for a gain over $`D\log D`$.

## Placing copies in the given space

Write $w$ for the vector of pair frequencies of a mask law. These prices range over the whole hull $X$ of the pair incidence vectors. Its coordinate sum is $`\binom r2`$, and each label marginal is an incident sum divided by $r-1$. Hence by the [objective formula](../../../../../objective-mixtures/MODEL.md) the reading of any physical point $z$ is $`w^\top Pz`$ for one linear map $P$ to $`\mathbb R^d`$. The negative of the label-pair block alone realizes every vector in this space. There is also an unused singleton slot, for instance a label bit by itself.

Start with any contact-exact comparison $A$ of width $b$ and lift cost $p$ at this tolerance. Project the body by $P$ to $E$. Every vertex of $E$ has a vertex preimage, since its preimage is a nonempty exposed face in the original polytope. Use one such preimage forever for that vertex in $A$. All deficits and contacts there are preserved and projection costs no inequalities. Rows with equal $w$ can use one representative law. Set

```math
 T_v(w)=h_E(w)-w^\top v,\qquad
 (1-\epsilon)(M+T_v)\le A(w,x,v)\le M+T_v,\quad
 A(w,x,v)=M(w,x)\ \text{if }T_v(w)=0.
```

Choose a linear form $`\ell`$ separating the vertices of $E$ by avoiding finitely many proper hyperplanes. Take pairwise distinct real numbers $`t_1,\ldots,t_m`$. In copy $j$, put $-v$ in the label-pair block and $`t_j\ell(v)`$ in the unused singleton, with all other slots zero. Call this injective map $`\iota_j`$. Allow an extra physical polytope $K$ of lift cost $c$, possibly just zero. Take the Minkowski sum

```math
 Q=\sum_{j=1}^m\iota_j(E)+K,\qquad \mathrm{xc}(Q)\le mp+c.         \qquad (3)
```

Take a product of the lifts and the indicated linear image, using equations freely. All maps land inside the original $D$ slots. With $K=0$ the visible projection is precisely $mE$. Its graph can differ from the graph we must pay for.

Expose a vertex $q$ of $Q$ by an ambient functional. The maximizing face of a sum is the sum of the maximizing faces, and every decomposition of a maximizing point uses only maximizers. Each such face translates into the exposed face of the sum by fixing the other points. Thus at a vertex all of them are points and the decomposition $`q=\sum_j\iota_j(v_j)+y`$ into vertices is unique. For every row,

```math
 T_Q(w,q)=\sum_j T_{v_j}(w)+T^K_y(w).                           \qquad (4)
```

Expose any **physical edge** instead. Each summand face is a point or a segment parallel to that edge. If two copies move, take their visible differences $u,v$ in $E$. Parallelism gives $`u=\rho v`$ and $`t_i\ell(u)=\rho t_j\ell(v)`$. Since $`\ell(u)\ne0`$, this forces $`t_i=t_j`$, impossible. Consequently at most one copy changes across an edge. The $K$ component may also change. This holds for lower dimensional polytopes, nonsimple vertices and any further subdivision arising from adding $K$. No adjacency in an extension is used.

All copies of a winner win by (4). Each step can add at most one losing copy. At distance at most $R$ from any winner, the set $`J_q(w)=\{j:T_{v_j}(w)\gt0\}`$ therefore has size at most $R$. This implication needs no converse.

## Choosing one copy per column

Fix the vertex $q$ before seeing a row or word. Among rows with $`|J_q(w)|\le R`$, take a basis of the span of $`(h_E(w),w)`$ from the vectors themselves. There are at most $d+1$ basis rows. Their exceptional sets together contain at most $`(d+1)R\lt m`$ indices. Fix one index $s=s(q)$ outside this union, arbitrary if the family is empty. The linear form $`(h,w)\mapsto h-w^\top v_s`$ vanishes on this whole span. In particular

```math
 |J_q(w)|\le R\quad\Longrightarrow\quad T_{v_s}(w)=0.          \qquad (5)
```

This one choice works over the continuum, including all intersections between closed winning cells. The index is entirely column data. Define

```math
 Y(w,x,q)=A(w,x,v_s)+\sum_{j\ne s} T_{v_j}(w)+T^K_y(w).        \qquad (6)
```

Only $`M+T_{v_s}-A`$ is left unpaid. It lies between zero and $`\epsilon(M+T_{v_s})\le\epsilon S_Q`$, and is zero in (5) for every word. In particular we pay the **actual** deficit of a losing neighbor.

For the charge, factor $`T_v(w)=\sum_{i=1}^p f_i(w)g_i(v)`$ by lift duality. Fix one lift point for each vertex. Its nonnegative inequality slacks pair with optimal nonnegative multipliers for each row. Equations have zero slack and every support optimum is finite and attained even with unbounded fibers. Use the same argument for $K$. The middle sum of (6) uses just the $p$ row functions $`f_i`$ with column coefficients $`\sum_{j\ne s}g_i(v_j)`$. In the first term pull back the column vector of $A$ by $`(x,q)\mapsto(x,v_s)`$. Thus width is at most $b+p+c$. No factor for the number of choices of $s$ is required. Taking $K=0$ gives total cost at most $`(m+1)p+b`$. This proves (1) since exact $`Y=S_Q`$ always qualifies and lift duality on $`C_n+Q`$ gives the final inequality there.

## Dilation and the limits of exactness

Use [ESCAPE, §§2–5](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd`, with the [independent review](../tp-check-contacts/review.md) at `53953758afc181a0f8088cba385858107269c6dc`. The input consists of a pair-space polytope $E$ of polynomial lift size $p$ and a common nonnegative predictor $H$ of width $d$. Its row factors are barycentric weights by face dimension, with word losses at flag vertices as column coefficients. It equals $M$ at contacts. For each column it is affine on every closed winning cell. On the finite list of cell vertices and all columns choose $`C\ge1`$ so that $`|M-H|\le C T_v`$, using agreement when the denominator vanishes. Affinity and the triangle inequality give the same bound throughout each cell. No lower bound on a positive deficit in the continuum is needed.

Now use $`\lambda E`$ in (3), still writing $v$ and $`T_v`$ in undilated units. Set $`\delta=\min(\epsilon,1/2)`$, $`\lambda\ge 2C/\delta`$ and take $`A=H+(\lambda-C)T_v`$ on that copy. The choice (5) is unchanged by common positive scaling. Formula (6) becomes

```math
 \begin{aligned}
 Y &= H(w,x,v_s)+\sum_{i=1}^p f_i(w)
  \left((\lambda-C)g_i(v_s)+\lambda\sum_{j\ne s}g_i(v_j)\right)+T^K_y(w),\\[0pt]
 0&\le S_Q-Y=M-H(w,x,v_s)+C T_{v_s}
    \le 2C T_{v_s}\le \delta S_Q .
 \end{aligned}                                                     \qquad (7)
```

All displayed factors for $Y$ are nonnegative. Reuse of $`f_i`$ gives (2) with $K=0$, or width $d+p+c$ in general.

**Why the redesign matters.** Simply dilating the flags body and using the displayed $A$ fails the new equality. The zero word has $M=H=0$ at every column, leaving $`C T_v\gt0`$ unpaid at any strictly losing neighbor. Such neighbors exist. The flags cells refine simplices of a nontrivial subdivision of $X$, so some winning face is proper. A vertex of this face has an edge leaving it, since the incident edge directions span its tangent cone and the body has a point outside the face. With equal slopes all copies collapse to one dilation, so all can change across that edge.

With distinct slopes and $K=0$, take a strictly losing $v$ at such a row. Taking $`v_j=v`$ throughout gives a vertex, exposed by an exposing functional for $v$ on the pair block with sign reversed and zero on the extra slot. Its distance from **every** winner is at least $m$, as every copy has to change. At the zero word (7) still misses $`C T_v\gt0`$. Thus even the new dictionary itself fails exact payment on distant losers. The construction gives no polynomial upper bound for $B(n)$ or for $`V(C_n)`$. Nor does it place one fixed body under a fixed width cap for every accuracy. The latter would imply exact feasibility on that body by compactness of the bounded rank-one terms on finite cell vertices, followed by [cell interpolation](../../../../TRANSFER.md#1-the-actual-table).

## Simultaneous prices

The same comparison works after adjoining any finite list of opponents of total lift cost $c$ as $K$. In particular take the [layers](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) and [deletion](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md) bodies at `73eda8e451684e494278509b412b321342d633b1` and `af28ad3b023e1458a2a48d836fe4fc93dbe14f5e`. On their proposed exact domains one may require the **whole row** as well. Partition their union by the first applicable dictionary. Pay $M$ plus that summand's deficit using its exact width $`b_i`$, add every other deficit, and use (7) off the union. Pad inactive row factors by zero. The column coefficients for the scaled copies on the union may differ from those in (7). Use a second set of $p$ slots there for their full deficit sum. The deficit slots of each extra summand use zero row coefficients where that summand pays the word. This gives width at most $`d+2p+c+\sum_i b_i`$, polynomial on their candidate payments for logarithmic moment rank including uniform segments, and for the specified deletion families. The all-law ball result is independent of those candidates. No optimizer-change count enters.

Fix any finite function $`G(n)\ge1`$ in advance. In (7) take $`\delta=\min\{\epsilon,1-2^{-1/G(n)}\}`$ and write $h$ for the resulting width bound. After this single choice of body, take **any** collection of finite placements, restrictions and cut weights. For each placement keep the choices fixed across comparison inputs. Freeze the exact ball entries at their actual values, including numerical losses. One can also freeze additional entries certified exact in this construction. Write $`S[t]`$ for the table with only the remaining entries multiplied by $t$.

Suppose the nonnegative tensor $L$ is order preserving in the remaining entries and satisfies $`L(S[t])\ge t^j L(S)`$ for $`0\lt t\le1`$, where $S=S_Q$. Polynomials with nonnegative coefficients after freezing suffice if each monomial uses at most $j$ remaining entries counted with repetition. **The degree in the frozen entries is unrestricted.** For the [common-law price](../../../../TRANSFER.md#2-a-price-that-allows-different-cuts) with arbitrary cut weights $`\omega`$,

```math
 2^{-j/G(n)} L(S)\le L(Y)\le L(S),\qquad
 F_\omega(L(S))\le 2^{j/G(n)} F_\omega(L(Y)).                    \qquad (8)
```

Indeed $`S[1-\delta]\le Y\le S`$. The placed tensors have the same support. Each mixture of dominated atoms for the smaller tensor remains feasible for the larger one, on its own cut. At **each common law** this increases each logarithmic loss by at most $`j/G(n)`$ bits. Average then optimize. The zero case is immediate. Support prices coincide.

Thus even an upper charge $`K_0(a+\mathrm{rank}_+(Z))^t`$ proved only for comparisons $Z$ satisfying the tolerance and exact ball constraints gives $`F_\omega(L(S))\le K_0(2(a+h))^t`$ when $`t\gt0,\ j/t\le G(n)`$. Use the same $Y$ in every test. The coefficient $`K_0`$ must include any routing, splitting or index-copying cost. This extends [CUT, (7)–(8)](../tp-cut/split.md#a-ceiling-with-no-independence-assumption-on-repeated-inputs) at `0d8e5a813602a56e64a9d27bfb52c914530d75b8`.

For [independent substitutions and crossing charges](../tp-cut/square.md#how-far-positive-placements-can-go) at `106f2317c4d09192dcb186216eaa5a22cbbb921b`, the ordinary dominated numerical cover cost satisfies $`c(S)\le h/(1-\delta)\le2h`$. Use the terms of $Y$ with weights $`1/(1-\delta)`$. This comparison needs no degree bound. Each crossing occurrence is charged its cover cost and each copied label its alphabet size on cuts separating its sites, with exponents given by total normalized separating weight. This uses the independent-substitution hypotheses there. The scaled cover need not preserve exact ball values. For arguments requiring those identities use (8) with the unscaled $Y$.

No bound here rules out a charge exploiting relations on the remaining exact losses, or an unbounded ratio $j/t$ chosen after observing the dilation. Compare [CUT on sharp calibration](../tp-cut/powers.md#return-to-the-dilation) at `1022e030821e04b7907e0a6fd341c64205cc4124`. A different test would have to survive this change in the physical graph. One concrete next question is to impose the same radius-one condition in the graph **after projecting onto price coordinates**, lifting prescribed values back to every vertex over a required projected vertex. Here $K=0$ gives that projection exactly $`m\lambda E`$, so the collapsed-edge objection applies to the present formula. This is a proposed test, with no lower bound claimed.

## Sources and scope of verification

The face and edge facts in (3)–(4) are classical. See [Fukuda and Weibel, CCCG 2005, Corollary 3 and Propositions 4–5](https://www.cccg.ca/proceedings/2005/44.pdf#page=2) for multiple summands, and [Deza and Pournin, v1, Lemmas 2.1–2.2](https://arxiv.org/pdf/1806.07643v1#page=3), who credit Fukuda's notes. I checked those statements and give the short argument above. I did not collate the latter's [journal edition](https://doi.org/10.4153/S0008439518000668). The [earlier adjacency comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/tied-cycle/comparison.md) at `43b064e961961484e723609a553fa33f488f383a` treats connectivity of groups. [GROUP on near winners](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-group/ratio.md#uniform-passage-to-near-winners) at `e369c054a234d0b4adf918ffb56320a6892b1165` uses small numerical loss. Here distance is in the graph, losses can be arbitrarily large, and a fixed column choice gives equality without discarding rows.

For priority I searched program and combined history by Minkowski edges, projections and neighborhoods, including semantic search with a stale local shard warning. I checked the academic index by Minkowski diameter, faces, Helly tolerance and centerpoints and checked public primary sources. The index has S2AG CS v2 of 10 November 2026 with citing year from 2020, arXiv 316 with updates through 29 December, and Crossref to arXiv of July 2026. Reference and citation searches on both Deza–Pournin identifiers had no usable local links. The broad Fukuda–Weibel search was incomplete under the local memory cap. I found no matching preprint or journal identifier in the narrower search. Priority for combining nonparallel copies with sparse linear selection and a shared loss dictionary remains open.

[Select.lean](Select.lean) checks the infinite-family selection argument (5), the unequal-slope calculation, the count of new exceptions along a path and the scalar substitution in (6). For `select` take the vector space of support value and price, one vector for every qualifying row, and the coordinate deficit forms. All four trust-zero checks report only `propext`, `Classical.choice` and `Quot.sound`. Polytope geometry, the input from flags, factor counts and price consequences are hand arguments. The independent review cited above covers the flags input only.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-losers
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Select.lean")
```
