# Two row systems for the same enlarged addition

Start with **any** common table [(2)](cone.md) on the full fractional family, with width $r$ polynomially bounded, addition $Q_0$, and optional lift size $b_0$ of $Q_0$. Use $h=s^2$. The construction also works on a retained family with plain exact embeddings as described below. The only circuit to build reads a fractional weight matrix. This is a size comparison conditional on the starting table.

First discard zero products. Write the old factors as $f_i(w)g_i(c+z_0)$ with $0\le g_i\le1$ and $0\le f_i\le B$, for some finite $B\ge1$. Indeed, (2) is bounded on this compact box and compact addition, and every product is nonnegative. For each nonzero row the column supremum is finite and positive by evaluating at one price where the row is positive. Divide the column by this supremum and multiply the row by it. A bound on the entire table then bounds every rescaled row. No continuity is required. A retained set contained in the same box works too.

## Pricing the added support

Take the [binary readings](readings.md), one per row $i$. For each output $u_i$ append the **terminal** gate

```math
                     \max(-u_i,u_i-1).                                \qquad (9)
```

No gate uses these terminal outputs. Let $G$ be the total number of maxima, so $G\le 2h+4k\lceil r/k\rceil+r=O(h+r)$ in the notation of (8). Use the [gate height](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`. We include the details since the unit mass at a terminal gate matters.

At exact values $y_j$ write the two slacks of gate $j$ as

```math
 d_{jt}(w)=y_j-a_{jt}\cdot w-\sum_{\ell\lt j} B_{jt\ell} y_\ell,\qquad t=0,1 .
```

Choose $`c_j=1+\sum_{\ell\gt j}\max_t |B_{\ell tj}|(2c_\ell-1)`$ in reverse order. Use the nonnegative variables $`p_{jt}`$ with

```math
    \sum_t p_{jt}=c_j+\sum_{\ell\gt j,t} B_{\ell tj}p_{\ell t},\qquad\space
    z_1=\sum_{jt}a_{jt}p_{jt}.                                       \qquad (10)
```

The mass at each gate is in $[1,2c_j-1]$ by backwards induction. It can be assigned arbitrarily between the two inputs. This is a nonempty bounded lift with $2G$ inequalities giving a polytope $H$ of outputs $z_1$. Pairing gives $`c\cdot y-w\cdot z_1=\sum_{jt}p_{jt}d_{jt}(w)`$. Putting mass on maximizing inputs, with either choice or any mixture at ties, shows $c\cdot y=h_H(w)$. Every presentation works in this identity. At a terminal gate mass is **exactly one** in every presentation. Denote its two slacks by $`D_{it}(w)`$ and masses by $`P_{it}`$. On separated matrix signs these slacks are the reading and its complement in some order. All gate slacks are functions of the weight matrix alone on the unit slice.

## Two tables on the same sum

For a number $K\ge8s$ put $M=64 K B$. The new addition is $Q=Q_0+M H$. Use separate lifts and a free projection, costing at most $b_0+2G$ inequalities. Choose one presentation of each sum as $c+z_0+M z_1$ with (10). Use the whole old column $g(c+z_0)$.

Keep the two products $`M d_{jt}(w)`$ against $`p_{jt}`$ per nonterminal gate. In place of the old product at row $i$ and the two terminal products use these four products, two per terminal input $t$,

| Actual row | Column |
|---|---|
| $`M D_{it}(w)`$ | $`P_{it}(1-g_i(c+z_0))`$ |
| $`M D_{it}(w)+f_i(w)`$ | $`P_{it}g_i(c+z_0)`$ |

Both columns are nonnegative. Their total over the two inputs is

```math
     M\sum_t P_{it}D_{it}(w)+ f_i(w)g_i(c+z_0) .                      \qquad (11)
```

This uses the unit mass in (10), without any optimality assumption on $z_0,z_1$. The physical width is $2(G-r)+4r=2G+2r$. No unmodified $f_i$ rows are kept. In particular, if $r=O(D\log D)$ then this width is still $O(D\log D)$. The same order comparison applies at any larger polynomial width.

The identity with all losing translations follows by adding (11) to the nonterminal products. The required scalar depends only on the sum, so one fixed choice at each collision is valid for every price. The standard equations $`w\cdot y+f_{\rm new}(w)^\top u=P+h_Q(w)`$ for $u\ge0$ use a finite affine basis. They give a tested outer lift at this width, with no need to bound the fibers. If the original table came from an actual positive sum lift, the same construction of the factored columns still only asserts this outer-lift guarantee.

For comparison, **the very same addition** admits a table of width $2G+r$ by keeping all gate slacks and the old rows separately. At a fixed reading translation, common subtraction can remove the entire $M H$ payment in that table. Choose a common decomposition of the translation across the words and give those sums priority. One fixed translation suffices for this comparison. The residual is at most $B$, the original bound, independent of $K$. Passing from (11) to this latter table uses signed differences of its two displayed rows to recover $f_i$. Both resulting tables are nonnegative. It is the change in the row functions that matters. The argument supplies no small estimate for the original $B$.

## Coexistence with all ordered tied completions

This cost comparison also applies when the table must work with minimizing completions. Suppose the larger table, at a fixed constant size ratio, has the exact property in [the transfer (8)](../minimizing-completions/transfer.md) with plain coordinate embeddings. All **legal** completions in this paragraph copy the active weights, as when the embedded losses agree throughout the system. Apply the new gates only to those weights and the common scale, with $s$ the smaller side. The added support is constant on each legal fiber. It preserves every minimizing tie and all retained minimizers. The linear completion system has the identical cost. If applying the transfer, each of its inequalities still costs one further product in the smaller table.

In particular, start with a full table at larger side $n$ and take $s=\lfloor n/2\rfloor$. The [spare selector construction (20)–(22)](../minimizing-completions/redesign.md) at `9c39c51734b482e5356a60784e8af08e22c50a91` uses only two legal bounds and $5n^2+2$ extra products to reset one selector. It copies the smaller weights and totals, fixes unused weights to one and lets one unused payment range freely. The larger prices fill a segment of length $`\sqrt{2}`$ at every active price and all of it minimizes. For the long-chord retained set at least a fraction $1-\epsilon$ remains available. Keep that **same** retained set, and use (11) on the reset table. It still works on the full larger family. The [ordered patterns](../minimizing-completions/ties.md) coexist among the minimizing completions exactly as before. The [obstruction](obstruction.md) holds for **every** choice of those completions, even if the label and completion can be chosen together.

In this segment example the two extra products for transfer can also be counted among the new rows allowed in the obstruction. With old addition $Q_0$ taken after reset, its evaluations are independent of this spare payment. Pulling back to the center of each segment already preserves every such evaluation for a fixed presentation, so even those two extra products are unnecessary here. This observation is specific to this example.
