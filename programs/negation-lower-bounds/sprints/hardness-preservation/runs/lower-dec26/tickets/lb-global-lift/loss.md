# How many proposed edges can disappear after one deletion?

**GLOBAL · a fixed-pair obstruction.** The [signed-call lower bound](incidence.md) compares different pairs. Here one may design everything knowing **both** orbits. A broad class of lifts tries to add edges to the lower input and delete edges from the upper input until an ordinary comparison or a bounded-surplus comparison suffices. Even a positive DAG using both moves and adaptive choices needs superpolynomially many such comparisons on one pair of maximum degree two if its proposed graphs lose too few edges under a single input deletion.

The threshold is sharp to an additive constant. With the ordinary premise, allowing the full loss in one positive deletion map characterizes unrestricted polynomial separation. The characterization includes the cost of the map. Producing it cheaply is still an unresolved requirement.

## What must be certified at a comparison

Let the weights be $t$ and $`t+d`$. Consider $q$ sites in topological order, with binary or vector replies. They may be designed separately for the pair. At site $j$ a positive map $`P_j(x,h)`$ proposes a graph on the same labels given raw input $x$ and earlier replies $h$. Maps can share gates, with arbitrary depth and fan-out. The reply can use a test on the proposal. The following is the **only restriction on where the first drop in replies can be credited**.

For every lower input $x$ and upper input $y$ it must be possible to point to a site where the earlier replies $`h_x,h_y`$ are coordinatewise ordered, $`h_x\le h_y`$, and

```math
u=P_j(x,h_x),\quad v=P_j(y,h_y),\quad
x\subseteq u,\quad v\subseteq y,\quad |v|\le |u|+c . \qquad (10)
```

Here $`c\ge0`$ is the permitted remaining surplus. For example if the final output is a positive function of replies and total-weight thresholds, it must drop on each such pair. A proof robust to arbitrary values outside the stated comparison duties must ensure that some drop is justified. This includes the [threshold recurrence](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/lift.md) with $`c=0`$. Indeed a fixed deletion mask with the lower missing it and the upper containing it gives (10). Equivalently one can simply require a cover by (10), allowing arbitrary replies and choices of covering site, without requiring that the sites already implement a correct circuit. The bound only uses this necessary cover for the indicated method. A proof using raw inputs or other predicates to separate the pair without such a site is outside it.

Each input has a single trace, fixed independently of the opposing input. In particular, when using a proof that works under arbitrary answers off the duties, one can take the least allowed replies on each lower trace and the greatest on each upper trace, in order. At a first drop both replies must then be forced by the duties. The proof model requires (10) for such a comparison. No conclusion about other possible duties is assumed.

Use an integer bound $`b\ge1`$ on the following loss at a one-edge deletion.

```math
|P_j(x,h)\setminus P_j(x-e,h)|,\qquad e\in x. \qquad (11)
```

Keep the earlier replies fixed in this definition. Fixed clearings, fixed insertions, permutations and positive compare-exchange networks without copying have loss at most one, as do their compositions. For a comparator the two ordered outputs preserve the sum, and for any one-input change the outputs remain ordered. More generally an input copied $b$ times before such a network gives loss at most $b$. The lower bound allows arbitrary positive circuits with loss at most $b$ and even gives their gates away for free.

## A necessary prediction

Suppose $`x\setminus y=\{f\}`$, write $`W=y\setminus x`$ and $`g=|W|=d+1`$. At a site satisfying (10), monotonicity gives

```math
P_j(x-f,h_x)\subseteq P_j(y,h_y),\qquad
|u\setminus v|\le b,\qquad |v\setminus u|\le b+c .\qquad (12)
```

Only the loss at this particular deletion with this particular history is needed. A complemented comparison also works with its dual proposal. Indeed swapping the roles of $x,y$ and taking complements of the two proposed words preserves the bound on forward differences after swapping back. For a site in the dual orientation (12) can instead be obtained by freezing the earlier dual replies and deleting $f$ from $`\bar y`$.

The two endpoint experiments can list $`L=u\setminus x`$ and $`R=y\setminus v`$ independently. Their sizes sum to $`d+|u|-|v|\le d+b`$. Also

```math
W\setminus(L\cup R)=v\setminus u,\qquad
\max(|W\cap L|,|W\cap R|)\ge
r=\left\lceil (d+1-b-c)/2\right\rceil .\qquad (13)
```

Thus one endpoint predicts at least $r$ of the other endpoint's changes. Truncate any list longer than $`d+b`$ to the empty list before counting. A successful site is unaffected. This step allows us to count **without conditioning** on the site or the earlier replies being successful. The lists can use full knowledge of both graph templates.

## One pair with many partners in both directions

For large $m$ take $`n=7m`$ vertices and $`N=\binom n2`$. Set $`d=\lfloor\log_2 N\rfloor`$, $`g=d+1`$. Use $m$ slots, each consisting of two disjoint edges on four private vertices. In each slot one possible bridge joins them to form a four-vertex path. Let $M$ be $m$ or $`m-1`$ so that $`M-g=2a`$ is even. Only the first $M$ slots are used for bridges.

* On the remaining $`3m`$ vertices the lower graph has a cycle. Use any $a$ bridges.
* On those same vertices the upper graph has the path obtained by deleting a fixed cycle edge $f$. Use any $`a+g`$ bridges.

The weights are $`5m+a`$ and $`5m+a+d`$. Slot permutations show that each side consists of representatives from **one** orbit. Require correctness for every relabelling. No lower copy is contained in an upper graph, since the latter is a forest. Both maximum degrees are two, with more degree-two vertices in the upper graph. For counting use only the displayed representatives. Choose bridge sets $`S\subseteq T`$ of the two sizes uniformly among incidences. Then the sole forward edge is $f$ and $W$ consists of the $g$ bridges of $`T\setminus S`$.

Given either endpoint, $W$ is uniform among $g$-subsets of $`M-a=a+g`$ slots. For $`b+c\lt d+1`$, each endpoint list at each site hits $r$ such slots with probability at most $`\binom{d+b}{r}(g/(a+g))^r`$. For a specified $r$-subset use sampling without replacement, then sum over subsets of the list. Locations outside the available slots do not help. Equation (13) and a union bound imply

```math
q\ \ge\ \frac1{2\binom{d+b}{r}}\left(\frac{a+g}{g}\right)^r .
\qquad (14)
```

Here $`r\ge1`$ and the binomial factor is at most $`(2d)^r`$. Thus $`\log q\ge r(\log n-O(\log\log n))-O(1)`$. Polynomially many sites require $`b+c\ge d+1-O(1)`$. The same conclusion holds if only inverse polynomial mass of the displayed incidences must have a site with the stated loss. More explicitly, for any polynomial menu, the mass with even one such site is at most that menu size divided by the right hand side of (14). A bound on the **average** loss over other input changes need not control the particular changes in (12).

There is no difficulty separating this pair directly. For each present edge ask whether its endpoints remain connected with this edge cleared. OR the answers conjoined with the edge. Ordinary positive transitive closure uses $`O(n^3)`$ gates per edge. This recognizes a cycle, so the cost is polynomial. The issue is what an equal-weight or bounded-surplus comparison must first accomplish.

## A stronger exponent when only deleting

For a second fixed pair on $n$ vertices take $y$ to be a clique on $`n-1`$ vertices with one isolate. Join that isolate to a fixed clique vertex by $f$ and remove a matching $W$ of $`g=d+1`$ edges avoiding that vertex to obtain $x$. These are one upper and one lower orbit for all choices of $W$. The lower is connected and the upper disconnected. Use $`d=\lfloor\log_2 N\rfloor`$ again.

Suppose (10) requires $`u=x`$, as in deletion alone. Then $R$ predicts at least $`s=d+1-b-c`$ members of $W$. Keep $y$ fixed and choose $W$ uniformly on the other $`n-2`$ vertices. The probability that any prescribed $s$ edges belong to $W$ is zero for intersecting edges. For a prescribed matching of $s$ edges this probability is

```math
\frac{2^s(g)_s}{(n-2)_{2s}}\le (O(g/N))^s ,
```

where the subscript means a falling factorial. Indeed reveal $`2g`$ distinct vertices in random order and pair them consecutively. For each prescribed edge choose its pair slot and orientation. Thus when $`s\gt0`$,

```math
q\ge \binom{d+b}{s}^{-1}\left(\frac{N}{O(g)}\right)^s .
\qquad (15)
```

For fixed deletion masks $`b=1,c=0`$ the exponent of $N$ is $`(1-o(1))d`$. This is a lower bound even for masks and comparison wiring chosen especially for these two graphs.

## The threshold and unrestricted separation

Let $`0\le c\le d`$ be bounded. Under the ordinary fixed-template recognition premise, the following are equivalent at polynomial prices for arbitrary pairs in the question.

1. There is a positive separator $J$.
2. There is one polynomial-size positive map $P$ with $`P(z)\subseteq z`$ everywhere, $`P(x)=x`$ on all lower copies, and $`|P(y)|\le t+c`$ on all upper copies, whose loss is at most $`d+1-c`$.
3. There is a polynomial list of such positive maps, each retaining every lower copy, for which each upper copy has **some** map of output weight at most $`t+c`$. There is no loss bound in this last statement. The list has polynomial total gate cost.

From 1 set $`h=d-c`$ and, in a fixed edge order, use

```math
P(z)_i=z_i\land
\left(J(z)\lor\left[\sum_{j\lt i}z_j\ge h\right]\right). \qquad (16)
```

If $J$ passes this keeps everything. Otherwise it erases the first $h$ present positions. This uses $J$ once with a polynomial positive prefix table. The output weight is between $`\max(0,|z|-h)`$ and $`|z|`$. Monotonicity then bounds loss by $`h+1`$ for every single deletion. This proves 2, which implies 3.

For 3 use on each output the [bounded deletion recurrence](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/lift.md) at each gap zero through $c$, with one ordinary test for the lower template. Conjoin all these tests and the threshold for at least $t$ ones, over every map. Each lower copy passes. A small enough output on an upper copy cannot contain a lower copy because it is a subset of the original upper. Its own gap test or the threshold rejects. Only polynomially many gates are used, with exponents depending on $c$ and the ordinary and map prices. The maps need not preserve any labelling symmetry.

In particular the large loss in (16) is attainable with cheap gates on the two controls. More quantitatively on the second control, allow any $`1\le b\le d+1`$ and $`c=0`$. Use its connectivity separator in (16) with $`h=b-1`$, then enumerate the $`\binom{N}{d+1-b}`$ residual fixed clearings in the recurrence, composing each with $P$. Each composed proposal still has loss at most $b$. This attains the leading exponent in (15). Even the ordinary test here is cheap since connectivity rejects every subgraph of the disconnected upper graph.

Using (16) for a general upper bound would already require $J$. The equivalence makes precise the remaining issue for maps that preserve the lower inputs. A successful construction must identify many dispensable positions collectively, or use a different means of proving separation. The counting proof gives no lower bound on unrestricted positive size.

## Comparisons and checks

Compare the [earlier word-reconstruction bound](https://github.com/amcnamara/research-complexity/blob/813a379a3a78f8b108fee66846d766d7027e371d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/trade.md) on a prescribed ordinary gate game. There both endpoints reconstructed a common intermediate word on actual routes. Here proposals may differ on the actual pair, and (12) charges their disagreement to loss of an actual positive map under a frozen history. One graph orbit on each side suffices. Compare also [the hard-deletion count](https://github.com/amcnamara/research-complexity/blob/788a3d092ac571551c5224139986550532d5276c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cards.md), where the extra positive tests can already separate some pairs directly. No such test is assumed to satisfy (10).

[Loss.lean](Loss.lean) checks freezing in (12), the counting inequalities for the two prediction lists in (13), and the one-step arithmetic of (16). All three statements passed with printed axioms contained in `propext`, `Classical.choice` and `Quot.sound`. [loss.py](loss.py) checks 2,017,944 close pairs with proposed words through seven bits, 35,528 slot incidences and 254,967 ordered erasure cases, attaining the loss bound for each allowed erasure count through ten bits. Run the [commands](incidence.md#boundary-and-checks) with these files. The graph constructions, sampling bounds, proof model and prices are hand arguments. Independent review and priority are open.
