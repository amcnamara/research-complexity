# EVEN needs a wider nullity interval

The [tree adapter for PM](projection.md#starting-from-edge-count-for-pm) turns a weight interval into a nullity interval of the same span. Here is a limitation of **every** substitution by constants and uncomplemented input bits for EVEN. Repetitions are allowed and the target can have any size. It need not have a block.

## Statement

Take a balanced bipartite source of side $s$. Set

```math
D\ge3,\qquad k=\lfloor D/3\rfloor,\qquad
p=s-4k-1 .
```

Suppose $`p\ge2`$, $`p+1\ge D`$, and

```math
2s-2\ \le\ a\ \le\ p(p+1)+8k-1 .
```

If on **all** graphs of weights $`[a,a+D]`$ the image has nullity in $`[B,B+W]`$ and the image EVEN decision agrees with the source EVEN decision, then

```math
W\ \ge\ D+\lfloor D/3\rfloor .
```

These hypotheses cover $`a=\lfloor s^2/2\rfloor`$ and every $`3\le D=o(s)`$ for all sufficiently large $s$, since $`p=s-o(s)`$. They also apply to the nominal target by taking $B$ equal to its nominal baseline. All intervals have integer endpoints.

## A strict inequality for alternative repairs

For an edge set $X$ let $`f(X)`$ be the nullity of its image and let $`V_X`$ be the binary linear span of the incidence columns of present image edges. The column of an edge is one at both endpoints and zero elsewhere. In each component these columns span all words of even parity there. Paths generate every pair of ones, and each column has even parity in its component. Thus the dimension is the number of vertices minus the component count, and EVEN says exactly that the fixed all-ones demand is in the span.

Image edge count is modular in $X$. The substitution respects unions and intersections even with repeated bits. Hence $f$ is integer valued, nondecreasing by edge addition, and satisfies

```math
f(X\cup Y)+f(X\cap Y)-f(X)-f(Y)
=\dim(V_X\cap V_Y)-\dim V_{X\cap Y}\ \ge\ 0 .
```

If both images pass EVEN but the image of the intersection fails, the right side is **at least one** by the demand vector. In particular the cost of adding a fresh edge $e$, meaning $`f(X+e)-f(X)`$, never decreases when the base grows without $e$. If the image of $X$ fails but both $`X+e`$ and $`X+e'`$ have passing images, the cost of $e$ after $`e'`$ is at least its cost at $X$ **plus one**. We use $`+`$ for adjoining disjoint edges or sets of edges.

The same proof works over any field for a fixed demanded vector, where each input controls a fixed group of columns, constants are allowed, and the measured quantity is the number of present columns minus their rank. No assumption about the rank of the source graph is needed.

## A family of source graphs

Build one graph $T$ of weight $a$ from disjoint pieces. The pairs below specify row and column counts.

* Two odd components consist of a connected graph $A$ of shape $`(p,p+1)`$ and an isolated row $b$. Reserve an absent internal edge $`\ell`$ of $A$.
* There are $2k$ separate copies $`C_i`$ of the complete graph $`K_{2,2}`$. Designate one row and one column in each.

The side on both shores is $`p+4k+1=s`$. Outside $A$ there are $8k$ edges. The graph on $A$ can have any size from $2p$ to $`p(p+1)-1`$ by starting with a tree, giving exactly the stated range for $a$. Choose $`\ell`$ from the unused positions.

Reserve $D$ distinct **direct edges** from $b$ to columns of $A$. Also reserve two **spokes** $`g_i,h_i`$ for each $`C_i`$, joining its designated column to one fixed row of $A$ and to $b$ respectively. These are all absent in $T$.

For any set $Z$ containing at most one spoke at each index, $`T+Z`$ still fails EVEN. The two odd components have absorbed only even components. Any one direct edge repairs the failure. So does completing both spokes at any one index. We only use these facts at weights where agreement is required.

## Lower bound after any short list of single spokes

Suppose for contradiction that $`W\le D+k-1`$. For any $Z$ as above with $`z=|Z|\le k`$, write $`X=T+Z`$. We claim

```math
f(X)\ \ge\ B+z+1 . \qquad (1)
```

Fix any direct edge $e$. The graph $`X+e`$ passes EVEN and has weight $`a+z+1`$. Choose $`z+1`$ different copies $`C_i`$, possible since $`k+1\le 2k`$. At each, remove just one of the two edges at its designated row. The resulting $Y$ still passes, since each modified copy remains connected. It has weight $a$, so $`f(Y)\ge B`$.

For each removed edge, switch the choice at that row alone. This gives another passing graph of weight $a$. Its intersection with $Y$ has the row isolated, since the spokes touch only columns of the copies. This intersection has weight $`a-1`$. **Its image must fail** since adding $`\ell`$ preserves the isolate and gives a promised failure at weight $a$, and the image decision is monotone everywhere. The strict inequality now charges at least one for restoring the removed edge to $Y$. This cost can only increase when other edges have been restored. Thus for every direct edge $e$,

```math
f(X+e)\ \ge\ B+z+1 .
```

If $`f(X)\le B+z`$, add $`D-z`$ direct edges. The first addition reaches at least $`B+z+1`$. Each further edge costs at least two. It would cost at least one at $X$, and the first edge is an alternative repair there. The final value is at least

```math
B+z+1+2(D-z-1)=B+D+(D-z-1)\ \ge\ B+D+k ,
```

since $`D\ge 3k`$, $`z\le k`$ and $`k\ge1`$. This contradicts the upper endpoint and proves (1).

## Two spokes versus one direct edge

Starting at $T$ and adding $D$ direct edges charges at least one for each edge after the first, by strictness. Hence $`f(T)\le B+W-D+1\le B+k`$.

Choose a maximal set $Z$ of spokes with at most one per index and $`f(T+Z)=f(T)`$. It has size $`z\lt k`$. Otherwise any $k$ of them would still have zero total cost by monotonicity, violating (1). At $`X=T+Z`$ **both** spokes of each unused index therefore cost at least one, by integrality and maximality.

Choose $k$ unused indices. Add all their $`g_i`$ to $X$, for a cost of at least $k$. Write $Q$ for the new graph. It still fails, while each of the chosen $`h_i`$ would repair it and so would any direct edge. These answers are promised since $`z+k+1\le D`$.

Add one direct edge and then all $k$ chosen $`h_i`$. Each $`h_i`$ costs at least two, since it already cost at least one at $X$ and gains at least one from the alternative repair at $Q$. Finish with $`D-z-2k-1\ge0`$ further direct edges. Each costs at least one by the same strict inequality at $Q$. The final weight is $`a+D`$ and (1) makes the final nullity at least

```math
(B+z+1)+k+0+2k+(D-z-2k-1)=B+D+k .
```

This last contradiction proves the claim.

## Scope

Strictness uses a fixed demanded vector. PM can hold for two connected graphs for completely different reasons. In particular the [positive PM adapter](projection.md#starting-from-edge-count-for-pm) is consistent with the bound. The proof also needs the **same substitution** on every input. It does not justify a lower bound for arbitrary positive preprocessing, for varying projections with bounded error, or for circuit size. The identity maps an EVEN weight interval into a nullity interval of span at most $`D+2s-1`$ by $`1\le c\le2s`$. The optimal widening and the feasibility of a constant-factor widening for small growing spans remain open here.
