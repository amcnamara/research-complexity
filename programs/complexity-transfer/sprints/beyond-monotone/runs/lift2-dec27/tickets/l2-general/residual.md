# What a linear zero-NOT theorem would give on every host

**Conditional conclusion.** Write $`r=2^k`$. For every sufficiently large simple $v$-vertex host $G$ of maximum degree at most $`\Delta`$ and edge expansion at least $`\alpha\gt0`$, on the [two-address closures](../../../../CONTROL.md#the-promise-matters) with any one fixed odd charge, the premise below implies, simultaneously for every integer $`k\ge0`$,

```math
\log_2(2C_k(G)+1)=
\Omega_{\Delta,\alpha}\left(\log_2 v+
    \frac{v}{2^k(1+k)}\right).
\qquad (14)
```

**Open premise.** For the absolute $`D,\sigma`$ of [the packing lemma](packing.md), on every sufficiently large simple $m$-vertex graph of degree at most $2D$ and expansion at least $`\sigma`$, the full two-address vertex-search rectangle DAG cost is at least $`2^{c m}`$ for an absolute $`c\gt0`$. For a specified $`\Delta`$ we may replace $2D$ here by $`\min(\Delta,2D)`$. This premise concerns only zero NOTs. No higher-budget premise or large-alphabet lifting theorem enters (14). For each bounded $k$, (14) would suffice for the desired order. For a growing number of NOTs we identify exactly how much the disjoint restriction can guarantee under that premise.

## The measure extracted by the restriction

For a connected graph $F$ write $S(F)$ for minimum full-product two-address vertex-search rectangle DAG size. Every node is a rectangle on the **whole** private inputs. Its two children cover it, with enlargement, overlap and reuse allowed. The root is full and each sink has one common valid vertex. Count physical nodes including sinks. Write $`M(F)=1+C_0(F)`$. These numbers are independent of the public odd charge. Change the tables by adding the same edge bit to both entries, with boundary the difference of the charges. Such bits exist for any even difference by solving on a spanning tree. This transports Bob's labels bijectively, keeps his port word, and leaves Alice unchanged.

For degree at most $`\Delta`$,

```math
S(F)\le 2C_0(F)+1,\qquad
M(F)\le (2^\Delta+2)S(F).
\qquad (15)
```

* For the first inequality put at each physical gate and leaf the rectangle where the wire is one on the raw row and zero on the raw column. OR gives coverage via the row, AND via the column. A leaf disagreement gives a defective vertex. An output cone of $s$ binary gates has at most $s+1$ distinct leaves by the wire count.
* For the converse, associate to each rectangle a monotone signal accepting all its rows and rejecting all its columns, vacuously for an empty side by a constant. At a sink use the OR of all port tuples of its named vertex appearing in its rows. Every column disables them by the product property. At an internal rectangle with both sides nonempty, if both children contain its entire row side, use AND since their column sides cover. If a child misses some row, the other child contains the whole column side by coverage on that row. If both children contain the column side use OR since their rows cover. Otherwise the latter child also contains the whole row side, so reuse it. This uses at most one binary gate locally and at most $`2^\Delta-1`$ per sink. Monotonicity extends correctness to both closures.

Thus a direct linear theorem in either measure suffices. In particular there is no log loss in going from the zero-NOT separator to the actual two-address game.

Consider the following quantity on the **same** $G$ for each $r$. Allow arbitrary connected nonempty edge-disjoint subgraphs, sharing vertices and omitting edges as desired. Single vertices may repeat.

```math
W_r(G)=\max_{F_1,\ldots,F_r}
              \min_i \log_2 M(F_i).
```

For every connected host, without an expansion bound,

```math
\log_2(2C_k(G)+1)\ge
\max\{\log_2 P,\ W_{2^k}(G)\},\qquad
P=\sum_{w\in V(G)}2^{\deg_G w}.
\qquad (16)
```

For $P$, each port is essential. Take a row using it and constant tables on a word with sole defect at its vertex. Deleting that port gives a negative input. Hence $P$ leaves are required. With $B$ binary and $h$ unary gates in the output cone there are at most $2B+h$ operand edges and at least $P+B+h-1$ edges by connectivity. In particular $`C_k\ge P-1`$.

For $`W_r`$, combine the [one-word comparison](https://github.com/amcnamara/research-complexity/blob/dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md#a-fixed-comparison-costs-one-binary-gate-per-not) with [saving edge addresses](https://github.com/amcnamara/research-complexity/blob/1b82f4303fb2391af94753e454735d73ad1f3a8e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-same-host/overlap.md#overlap-bound). Here are the details to allow shared vertices. Order the $`h\le k`$ NOTs topologically. Their output string decreases weakly in lexicographic order on increasing inputs, by monotonicity of the producer at the first changed bit after fixing earlier outputs. For a proposed string $a$, replace all uses by these constants. Starting with the cut output, sweep backwards through the cut producers, using OR with the producer when the proposed output is one and AND with it when zero. Matching positions pass the tail. At the first mismatch this forces the proposed bit. The monotone signal accepts strings smaller than $a$, rejects larger strings and gives the true output at equality. This keeps each physical binary gate at most once, adding one binary gate per removed NOT.

Start at the least string. At step $i$ fix the earlier saved edge addresses. If a host port disagrees with one of these, send it to zero. Otherwise at each vertex of $`F_i`$ use the input wire for the port restricted to the incident $`F_i`$ edges. At every other vertex use one. Disjoint edge sets suffice. A row of $`F_i`$ extends to a contained host row. For a column put constant tables on omitted edges, satisfying every exterior vertex by solving on each exterior component's tree and a link to $`F_i`$. Other omitted edges get zero. The adjusted charge on $`F_i`$ is odd by summing. Thus the substituted column lies below one host column. Both implications persist on the respective closures.

Maintain that every substituted negative has string at least $a$. If every substituted raw row has string at most $a$, the monotone comparison at $a$ separates the raw rows and columns and hence the two closures on $`F_i`$. Otherwise select one such failing raw row, save its edge addresses and increase $a$ to its string. Every future substituted word lies below this saved word by construction, even at shared vertices. This proves the invariant. There can be at most $`2^h-1`$ strict increases, proving (16). No circuit must compute the saved row.

## Applying the packing lemma

Whenever $`v/(r\log(2r))`$ is sufficiently large take the disjoint subdivisions in (10). For each model, a monotone separator on the subdivision gives one on its suppressed graph with no added gates. At the kept vertices copy the original input ports and at every internal path vertex allow precisely equal address pairs. A global row extends along the paths. Repeat each table down its path so that the two occurrences cancel at each allowed pair, using the guest charge on retained vertices and zero elsewhere. Charge independence allows this choice. This step specifically uses **subdivisions**.

Thus (15) and the open premise give $`W_r(G)=\Omega_{\Delta,\alpha}(v/(r\log(2r)))`$ in this range. For smaller ratios use $`\log_2 P\ge\log_2 v`$. This proves (14). In particular the dependence on the original expansion enters via the pruning allowance and walk length at $`\gamma=\min(\alpha,1)/4`$ in the packing proof. No lower bound on the expansion of the unsuppressed paths is used.

## A matching ceiling for this extraction

Unconditionally, fix the [high-girth family](hosts.md#one-family-with-three-simultaneous-properties) of any fixed degree $`\Delta\ge3`$. On these very same hosts,

```math
W_r(G)=O_\Delta\left(\log_2 v+\frac{v}{r\log_2(2r)}\right)
\quad\text{for every }r\ge1 .
\qquad (17)
```

To see this, let $F$ be any connected subgraph of order $m$. Its number $j$ of edges off a spanning tree satisfies

```math
j=|E(F)|-m+1\le 1+C_\Delta m/\log_2(2v/m).
```

We have $`\log_2 M(F)\le j+O_\Delta(\log_2(2m))`$. Guess the $j$ addresses by an OR over all assignments. For each, restrict the vertex port sets to agreeing tuples. On the remaining tree, for each parent address compute by OR over agreeing tuples of the AND of its input wire and the child feasibility bits for the required child addresses. At the root use no parent. A fixed assignment costs $`O_\Delta(m)`$ binary gates. The circuit accepts exactly words containing a coherent global row. This rejects every negative since the sum of the addressed equations for one Bob witness is impossible. Arbitrary gap behavior is allowed.

Some $`F_i`$ in any packing has at most $`\Delta v/(2r)`$ edges and hence order at most $`1+\Delta v/(2r)`$. A singleton gives $`\log_2 M=0`$. Otherwise its order is at most $`\Delta v/r`$, and for $`r\ge\Delta^2`$ its log denominator is at least $`\frac12\log_2(2r)`$. For smaller $r$ use the degree bound. This proves (17). It works also along every choice of a sequence of edge-disjoint pieces determined by earlier saves. It bounds the minimum comparison available along such a sequence. A proof exploiting which stage succeeds could use further information.

**Overlaps paid by enumeration.** For an ordered sequence of connected subgraphs $`K_i`$ with repeats allowed, delete from $`K_i`$ the $`h_i`$ edges used by earlier pieces. Denote its remaining connected components, including isolated vertices, by $`L_{ij}`$ for $`1\le j\le b_i`$. The [overlap recombination](https://github.com/amcnamara/research-complexity/blob/1b82f4303fb2391af94753e454735d73ad1f3a8e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-same-host/overlap.md#overlap-bound) gives

```math
M(K_i)\le 2^{h_i}\sum_{j=1}^{b_i}M(L_{ij}).
```

For each assignment to the deleted edges take the AND of the component tests on that slice and OR over assignments. A raw row has one passing slice. In every slice of a raw column add the selected deleted-edge values to both endpoint charges. Some component has odd total and rejects. Combining the copies by binary gates gives the displayed cost with the $+1$ convention. Hence

```math
\min_i\left(\log_2 M(K_i)-h_i-\log_2 b_i\right)\le W_r(G).
```

Indeed a most expensive remaining component per step gives an edge-disjoint packing. Thus paying precisely that enumeration loss still meets (17). The estimate need not hold for alternative repairs across shared edges.

Combining (14)–(17), under the open premise the worst-host guarantee from the separate port bound and this extraction has order $`\log_2 v+v/(r\log_2(2r))`$, allowing a common positive expansion threshold up to $`\alpha_\Delta`$. When $r$ is polynomial in $v$ a full logarithm can be lost, even granting linear hardness on expanding graphs. At $r$ of order $`v/(\log_2 v)^2`$ the expression in (17) is $`O(\log_2 v)`$ while the requested exponent has order $`(\log_2 v)^2`$. Multiplicative rounding of $r$ to a power of two has no effect on these comparisons.

**What this does not bound.** The tests realizing (17) are monotone circuits on individual smaller graphs. There is no gluing rule here producing a cheap $k$-NOT separator for the host. In particular the first inequality of (16) runs in only one direction. Even a direct solution at zero NOTs would still leave a separate question about using several residual instances beyond this method.
