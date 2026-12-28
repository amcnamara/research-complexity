# Arbitrarily small optimal weights suffice to test the full question

For a task $T$ in the [exact model](integer.md), let $`q_T(p)`$ minimize the report length over all allowed first maps and common readers at budget $p$. Write $w$ for fractional cover weight and $m$ for ordinary rectangle count, both minimized. Put $`p(w)=\lfloor w^{3/4}\rfloor`$.

**Reduction.** Fix any nondecreasing finite function $`L:[1,\infty)\to[1,\infty)`$. The bound $`q_T(p(w))=O(w^{1/4})`$ holds uniformly over all tasks if and only if it holds uniformly over those satisfying both of the following conditions.

* Every term in every minimum fractional cover has weight at most $`1/L(w)`$, even after merging repeated rectangles.
* $`m/w\ge L(w)`$.

In particular if the normalized optimum is unbounded, a witnessing sequence can meet both conditions, with exactly the prescribed first budget. The same reduction transfers a universal upper estimate from this restricted family. The issue is to control the first budget when changing the weight. A restriction to one copy at the larger budget alone would be insufficient.

## A color product at any fixed budget

For even $`n\ge4`$, replace $x$ by $`(x,a)`$ and $z$ by $`(z,b)`$, with $`a,b\in[n]`$. Add $`a\ne b`$ to $P$, leaving the observer promise and answer independent of the colors. Call the task $`T_n`$. The separate witnesses ignore the colors. At every fixed budget,

```math
q_{T_n}(p)=q_T(p).
```

One direction ignores both colors, and the other restricts to $`a=1,b=2`$. This also proves equality for a specified first map lifted by ignoring the color, with arbitrary joint decoding on each side.

Write $`c=4(1-1/n)`$. The new weight is $`cw`$. Indeed combine any optimal cover with the [balanced cuts](examples.md#incidence) by taking products and multiplying weights. Conversely fix an ordered color pair with distinct colors. Restrict any cover at these colors to obtain a cover costing at least $w$. In any nonempty rectangle the color projections on the two sides are disjoint, so that rectangle contributes to at most $`n^2/4`$ such restrictions. Summing gives the lower bound $`n(n-1)w/(n^2/4)=cw`$. At equality all positive rectangles have complementary balanced color projections. This does not require the rectangles themselves to be products.

**Every optimal term is small.** Project the left and right sides of each positive rectangle onto the original alphabets, keeping both projections as one rectangle inside $P$. Give it its original weight divided by $c$. For every original incidence $e$ the weights before division on rectangles projecting over $e$ sum to at least $c$, by the same color counting at $e$. Thus after division we have an optimal fractional cover. Each positive term covers at least one tight incidence $e$ there, since otherwise we could decrease it slightly.

At this $e$ the original undivided weights sum to exactly $c$. Group them by the left color projection. These groups cover every directed pair of distinct colors to weight at least one, since a rectangle actually covering that colored incidence contributes to the corresponding cut. Every cut has the maximum area, so all these inequalities are equalities. By the [sign vector calculation](examples.md#no-optimum-avoids-tiny-weights) each group's total is at most $`4/n`$. This proves the individual bound for any optimal term, including after merging.

For an ordinary cover, at any original incidence the rectangles projecting over it must cover the disequality matrix on the colors. Its $n$ rows are distinct, so this needs at least $`\log_2 n`$ rectangles. Giving each projected rectangle weight $`1/\log_2 n`$ proves

```math
m(T_n)\ge w\log_2 n .
```

## Repetition with the observer choosing a row

Let $`r=2^{16}`$. First form $S$ by taking $r$ supplier coordinates, each in $`X\cup\{\bot\}`$ where $`\bot`$ admits no questions. The observer has $`(j,y)`$ and the reader $`(i,z)`$. Require $`P(x_i,z)`$ on the supplier side and $`i=j`$ and $`Q(y,z)`$ on the observer side. On legal triples use the original answer. The one-bit witness uses $`\beta(x_j,y)`$ with an arbitrary default on the dummy.

The weight is exactly $`rw`$. A cover per coordinate attains this. Restrict to suppliers with just one nondummy coordinate. There are $r$ disjoint copies of $P$ on these rows and a rectangle cannot cover incidences in two copies. Now take the color product $`S_n`$ of this entire task. Its weight is $`W=crw`$. Write $`p'=p(W)`$. We claim, for all sufficiently large $w$ uniformly in $n$,

```math
q_T(p(w))\le q_{S_n}(p')+16. \qquad (13)
```

Fix any protocol for $`S_n`$ at $`p'`$, writing its maps as $`A',B',D'`$. Freeze the two colors at one and two. Restrict the supplier words to $`X^r`$ without dummies. For a first message $t$ let $`F_t`$ be its cell there. For each coordinate $j$ the projection of $`F_t`$ onto $j$ has a common protocol using the report $`B'(t,(j,y))`$ and decoding with question $`((j,z),2)`$.

Enlarge each projection to **all** original suppliers on which this rule is correct. Explicitly let $`G_{tj}`$ consist of questions $z$ for which some $y$ satisfies $`Q(y,z)`$ and

```math
D'\big(B'(t,(j,y)),((j,z),2)\big)\ne D_1(y,z).
```

Then the enlarged class $`C_{tj}`$ consists of suppliers missing every question in $`G_{tj}`$. The projection is contained by extending the supplier to a word in $`F_t`$. Correctness throughout the enlargement follows from the factorization of legality. The same report works everywhere in this class for each $y$.

For **every** probability $`\pi`$ on $X$, some cell has $`\pi^{\otimes r}`$ mass at least $`2^{-p'}`$. Since that cell lies in the product of its projections,

```math
2^{-p'}\le\prod_{j=1}^r\pi(C_{tj}),
\qquad \max_{t,j}\pi(C_{tj})\ge 2^{-p'/r}.
```

Finite minimax now gives a probability on the pairs $`(t,j)`$ with every supplier covered to probability at least $`2^{-p'/r}`$. To round it, the ranges of pairs containing each supplier have VC dimension at most $w$. Indeed, for each shattered pair choose a supplier excluded from that class alone among the shattered pairs. It admits some question of the corresponding $`G_{tj}`$ missed by the other chosen suppliers. These isolated incidences need disjoint units of fractional weight. This is why we enlarged the projections before rounding.

The [finite sampling estimate](https://github.com/amcnamara/research-complexity/blob/7136a487f10e3d50753f4182551f74229aacc842/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/sampling.md#a-sampling-fact) with error $`2^{-1-p'/r}`$ gives a public covering list of size

```math
O\big((w+1)(1+p'/r)2^{2p'/r}\big)\le 2^{p(w)} .
```

For the last inequality, $`2p'/r\le 2\cdot4^{3/4}r^{-1/4}w^{3/4}\lt w^{3/4}/2`$, leaving room for rounding and the polynomial factor. Send the first containing list index. The observer recovers $t$ and $j$, then sends just $j$ in sixteen bits followed by the prescribed report. The reader uses $j$ and its own question as above. This proves (13) for fixed maximum lengths. No private cell name enters the reader.

## Consequence at the original budget

Take $n$ even with $`4/n\le 1/L(4rw)`$ and $`\log_2 n\ge 4L(4rw)`$. Since $`3rw\le W\le4rw`$, the two restrictions hold at $W$. A uniform upper bound there and (13) give the desired order at $w$. Bounded $w$ costs at most $w$ report bits by greedy representatives. The reverse implication is immediate by restriction. In particular the reduction preserves an unbounded factor in a lower bound along a sequence growing in $w$, since the additive cost in (13) is constant.

This shows that small terms and a large integrality gap can be imposed on an arbitrary hard family. They need not explain the hardness. The restriction of a lifted task to two fixed colors can still carry its original difficulty.

## Sharpness of (8) with every term small

The [sharp example](tight.md) also admits the two restrictions **at the level of the class test itself**. We verify this separately, since (13) only concerns optimized costs. For growing $g$ use that construction with $`N=gl\lceil64g^3/l\rceil`$ slots. Append its disjoint indexing component with $`64g^3`$ rows and $g$ groups, omitting the all-dummy word. The weights before coloring are

```math
w_0=N+gl+2,\qquad w_1=64g^4,\qquad
\delta_i=\frac{w_i}{w_0+w_1}\longrightarrow\frac12 .
```

The extra slots in the first component are ordinary unused slots assigned equally to witnesses. They increase each witness's reciprocal sum exactly as in [the original derivative calculation](tight.md#completing-the-incidence-matrix-and-proving-optimality). Mix the two maximizing laws with probabilities $`\delta_0,\delta_1`$. Take the color product of the combined task, with $n$ even tending to infinity as fast as needed for both restrictions. Write $`\eta=1-1/n`$ and $`c=4\eta`$. Now

```math
W=c(w_0+w_1)\sim512g^4,\qquad p=p(W),\qquad
k=32W/p\sim32\cdot512^{1/4}g .
```

Use the optimal product cover with balanced cuts. Extend the global law and each class law independently by a uniform color. The global law is still a logarithmic maximizer. The mass of each product left side is half its base mass, and exactly half the cut weight includes any one color. Each reciprocal sum is therefore multiplied by $c$, as required. Extend each earlier class by all colors. Its description by complements still works, replacing each excluded question by all its colored copies. The color product preserves the class count and the first containing rule. The slot count and the number of indexing rows increased by constant factors, leaving the first length $`o(p)`$.

Check [condition (8)](gain.md#full-gain) at this actual $W$, with $`h\ge4\log_2\ln W`$ the number of scales. Let $a$ be the probability of the union of a set of question supports in one class, with $`a\le1/2`$. A question meeting every original member of the class now has probability at least $`\eta\gt1/2`$. So the original nonprivate representative classes are immediate, since any question incident there meets the representative, which carried the entire original law.

* For a private class no auxiliary question can contribute. Each original private supplier touched contributes at least $`\eta/(2g)`$ to $a$ and at most $`4c`$ to live weight. The total is at most $`32ga`$. On these terms $`r_i=k/(4g)`$ and $`b_i=k\delta_0/(2gl)`$ in the notation of (8). For $`a\gt0`$ apply the [upper bound on the gain](menus.md#every-test-in-8). The charge is at most
```math
32ga+\frac{144gl}{\delta_0 h}a\ln(1/a).
```
Since $`l\sim\ln\ln W`$, dividing by $`gH(a)`$ gives limit superior at most $`32/\ln 2+72\ln 2\lt 32\cdot512^{1/4}`$. This fits (8).
* In the indexing class let $u$ be the number of distinct uncolored indexing questions present. Under the uniform ordinary words let their union have probability $`a_0`$. Independence across rows gives $`1-e^{-u/g}\le a_0`$, and a supplier meeting any one of these questions survives at least a fraction $`\eta`$ of the colors. Thus $`a_0\le a/\eta\le 2/3`$ and $`u\le -g\ln(1-a_0)\le3ga/\eta`$. The live weight is at most $`cu\le12ga`$ with $`r_i/b_i=1/\delta_1`$. By $`d_a(r_i)\le r_i`$ the charge is at most $`12ga(1+1/\delta_1)\le k H(a)`$ eventually.

Zero mass in these cases gives no live terms. All first classes therefore pass (8). The conflict lower bound survives at fixed colors. The upper bound on this fixed map ignores colors and sends the observer vector or the requested table, with control. The fixed-map optimum remains $`\Theta(k\ln\ln W)`$. A free class name gives $`O(k)`$ bits. Optimizing the first map identifies the uncolored supplier on the first component when needed and uses the full table on the second. The projection lower bound on ordinary words is $`g2^{-p/(64g^3)}=\Omega(g)`$, so the optimized cost is $`\Theta(k)`$. Thus even on the restricted family the full gap in the class criterion survives and the same redesign removes it.

## Verification

[Projection.lean](Projection.lean) checks that the original projection lies in the canonical class after fixing colors, and proves the shattering bound from the missing-one-class witnesses and the complete rectangle cover hypotheses. It leaves the passage to a distribution on classes and the sampling theorem to the argument above. [The finite replay](transfer.py) tests the restrictions on both color projections including nonproduct rectangles, all incidences of a small product of two disequality matrices, canonical enlargements and product masses on all binary first maps on two three-symbol rows, and the coefficient in the rounding argument. It also tests the private charge estimate numerically on small parameters. These finite checks do not establish the asymptotic comparisons.

## Relation to prior work

[Watts, Theorem 5.3(1), PDF p. 12](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r74/pdf#page=12), [journal record](https://doi.org/10.37236/1100), gives multiplicativity of fractional biclique cover number for the weak bipartite product, which already implies the weight formula with the balanced cut calculation. [Haviv and Parnas, v2, Lemma 6 and Theorem 3, PDF pp. 8–9](https://arxiv.org/pdf/2102.07486v2#page=8), [journal version](https://doi.org/10.1016/j.dam.2022.04.001), give the projection of an ordinary cover and a lower bound using the area ratio. The ordinary estimate above follows from their lemma by using the multiplicities as a fractional cover. We include the color counts to see equality for every positive term. The additional communication argument uses one private earlier message, a choice of coordinate at the observer, and a common answer library after projection to a smaller first budget.

The [source audit](comparison.md#search-coverage) was supplemented on 28 December UTC with primary proofs, academic graph lookups and semantic search. Some local vector matches were stale. The Watts DOI returned four incoming and no outgoing S2AG links. The Haviv and Parnas preprint and [proceedings DOI](https://doi.org/10.1016/j.procs.2021.11.023) each returned two incoming and seven outgoing S2AG links and one each in the mined Crossref data. The journal DOI did not resolve to S2AG locally. The full title searches hit a temporary storage limit in the local academic graph. Direct identifier queries and the primary statements were available. Priority remains open.
