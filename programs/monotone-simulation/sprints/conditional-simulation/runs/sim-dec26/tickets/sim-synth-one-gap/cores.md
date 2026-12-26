# An unconditional positive separator for the intrinsic family

Use [the intrinsic family (29)–(32)](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/result.md#a-single-explicit-family-for-the-last-three-tests). No ordinary circuit hypothesis is needed here. At order $v$ let $`r=\binom v2`$, $`a=\lfloor r/2\rfloor`$, $`k=\lceil v/2\rceil`$ and fix $`0\lt\eta\lt1`$. Write
```math
 t=\lfloor v^\eta/16\rfloor,\quad l=\lceil t/2\rceil,\quad
 m=\binom t2,\quad h=\binom l2,\quad
 p=k-l,\quad c=p+t .
 \qquad (1)
```
Use the prescribed $`g=\lceil\sqrt{\log_2 N}\rceil`$ at a fixed polynomial enlargement $N$ of $r$. All gates here are binary positive AND and OR with constants, wires and fan-out free. HC means the clique predicate at ceiling half the order.

Let $`U_D`$ consist of all labelled old words of weight $a$ with a core of $c$ vertices, in which $p$ padding vertices form a clique joined to a $t$-vertex panel. The panel is true for HC and has $`u=h+D`$ edges. Exterior vertices have degree at most $`\lfloor3v/8\rfloor`$. Thus $`0\le D\le m-h`$ and $`U_0`$ is exactly the earlier $U$. For every fixed panel the admissible exterior fills are nonempty eventually, uniformly in $u$. Their density before the cap tends to $`1/3`$ since $`t=o(v)`$. Conditioning independent edges on a binomial mode and taking a union bound on the exterior degrees discards a vanishing fraction, as in [the spread count (25)](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/masks.md#count-and-extract-a-uniform-population). Uniform on $`U_D`$ means on **distinct graphs**.

## Finding the core and counting edges

For a vertex test high by $`[\deg\ge p]`$ and low by $`[B+p\ge a+g+1]`$, where $B$ counts present edges **not** incident to it. At weight at most $`a+g`$ both cannot pass. Require at least $c$ high and at least $`v-c`$ low. Then the two marks give an exact partition on every passing word under that cap. They recover the core and exterior throughout every $`U_D`$, since $`\lfloor3v/8\rfloor+g\lt p`$ eventually. In what follows $C$ denotes the set of high marks.

For the chosen $D$ impose both of the following positive requirements.
* At least $p$ members of $C$ meet every other member. For each other vertex use its low mark OR its incident edge to the tested vertex.
* At least $`a-J_D`$ edges meet a low vertex, where $`J_D=\binom p2+pt+h+D`$.

For a graph at weight at most $`a+g`$ passing these guards, remove **any** $p$ universal core vertices in the analysis. The remaining $t$ vertices span at most $`h+D+g`$ edges. Let $A$ be the core members with at least $`k-1`$ neighbors in $C$. On the remaining panel they have at least $`l-1`$ panel neighbors. Thus
```math
 |A|\le k+\left\lfloor\frac{2(D+g)}{l-1}\right\rfloor .
 \qquad (2)
```
The gates need not choose the universal vertices. A clique of size $k$ inside $C$ lies entirely in $A$.

## The exact first false displacement

At $`D=0`$ require in addition $`\binom k2`$ or more edges with both endpoints in $A$. Call this circuit $`G_0`$. It accepts **every** member of $`U_0`$, and rejects every false input through weight $`a+g`$ by (2), since $`2g\lt l-1`$. All cuts use positive counts. In fact the same reasoning with the fixed guards works on weights through $`a+g`$ only. Above that weight the two marks need not remain disjoint.

On the specified **panel substitutions** the first false displacement is exactly
```math
 d_*=\lceil(l-1)/2\rceil=\lfloor l/2\rfloor .
 \qquad (3)
```
For this claim keep the exterior edges from a low fill, or add some of the [reserved exterior-to-padding edges](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/result.md#the-same-proof-on-the-false-side) while keeping exterior degrees below $p$. At any panel setting the high marks are exactly the core. The low marks of all exterior vertices still pass when the total is at least $a$ and exterior degrees are at most $`3v/8+v/10`$. Below $a$ use the original soundness. At displacement $`0\le d\lt d_*`$ the panel has at most $`h+d`$ edges. Count degrees there to see $`|A|\le k`$ regardless of the low marks. This proves rejection on false words there.

For equality take a clique on $`l+1`$ panel vertices minus a maximum matching, with other panel vertices isolated. It has $`h+d_*`$ edges, maximum clique size $`\lceil(l+1)/2\rceil\lt l`$ eventually, and minimum degree at least $`l-1`$ on those $`l+1`$ vertices. Thus $`|A|=k+1`$ and the edge test passes. With the original exterior fill all the other guards also pass. The very same accepting proof persists as exterior edges are raised, through displacement $`\lfloor r/12\rfloor`$. This is an actual false hit of the branch used for the true inputs.

## Arbitrary panels with limited excess

For each fixed $L$ one positive separator of polynomial size accepts **all** of
```math
 \bigcup_{0\le D\le L t\log_2 t}U_D
 \qquad (4)
```
and rejects every false old word through $`a+g`$. Use the guards at $`D_{\max}=\lfloor L t\log_2 t\rfloor`$. The exterior count still passes on (4). Now (2) gives $`|A|\le k+s`$ with $`s=O_L(\log t)`$.

Apply [the small excess test (14)–(15)](https://github.com/amcnamara/research-complexity/blob/e7cc664c152609d341016cf34676791d04f94b6a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-exceptions/control.md#a-local-score-on-colors) to the positive membership wires of $A$. For clarity, color the vertices with $`2(s+1)`$ colors. For each subset of colors take the active count there minus the minimum vertex cover size of the missing-edge graph on those colors, with loops. This score bounds clique size there from above. Its thresholds are positive by the cited recurrence. A missing pair requires deletion of one of its colors. For each endpoint take the score without that color plus the count of other active vertices of its color. For an absent edge require at least one of the two resulting scores to pass, implemented by OR with the actual edge bit. An inactive endpoint cannot lower the score. Also enforce the active count cut. Subsets share wires.

A missing graph on $A$ of cover number above $`|A|-k`$ has a vertex-minimal such induced subgraph of order at most $`2(|A|-k+1)`$ when $`|A|\ge k`$, by [the maximum independent set argument](https://github.com/amcnamara/research-complexity/blob/e7cc664c152609d341016cf34676791d04f94b6a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-exceptions/control.md#two-lists-of-necessary-tests). A fixed list of $`v^{O(1)}2^{O(s)}`$ colorings separates every such set in at least one coloring. Require the full-palette score at least $k$ for every coloring. This is exact under (2), and its price $`v^{O(1)}2^{O(s)}`$ is polynomial here. This reuses the earlier positive vertex-cover calculation. The new step is imposing its surplus bound on the hidden panel via (2).

## Uniform heavier layers and a simultaneous miss

There is also one positive separator at the same old cap that covers almost every word under **each uniform** $`U_D`$ satisfying
```math
 q=\frac{m-u}{m-h},\qquad qt\ge C_1\log_2 t ,
 \qquad (5)
```
for a sufficiently large absolute $`C_1`$. The price is polynomial for the entire list of weights. It works on all of (4) as well by including that branch.

Keep the core partition. For each (5) use $`b=\lfloor 3qt/4\rfloor`$ and $`j=c-1-b`$. Call a core member selected if its degree inside $C$ is at least $j$. Give it the opposite mark when at least $`a+g+1-j`$ present edges are **other** than pairs from this vertex to another member of $C$. Count all nonincident edges and those incident to a low vertex on the other end. This is a positive count. For members of $C$ the marks cannot both hold under the cap. Also give the opposite mark to exterior vertices. Require at least $k$ selected and at least $`v-k`$ opposite. Require for each pair the OR of its edge and its two opposite marks. This certifies an actual $k$-clique on every passing word through $`a+g`$. Take the OR over the choices.

To check coverage, plant a uniform $l$-clique in the panel and take a uniform set of $`m-u`$ missing edges among the $`m-h`$ remaining positions. On the planted clique and off it the means of the missing degrees are respectively $`q(t-l)`$ and $`q(t-1)`$. With probability $`1-\exp(-\Omega(qt))`$ all planted members have at most $b$ missing and all other panel vertices have at least $`b+g+1`$ missing. Indeed the deviations are fixed fractions of the means eventually, since $`g=o(qt)`$. Use independent missing bits at rate $q$, condition on the total at a mode and union over the vertices. The polynomial factors are absorbed by (5), increasing $`C_1`$ if needed. On this event precisely the padding and planted clique are selected at weight $a$. The remaining panel vertices have the opposite mark.

Here the distinction between planting and the uniform law matters. With the same error estimate there is no universal panel vertex, since even a planted vertex needs all $`t-l`$ other possible links. A second $l$-clique replacing $j'$ planted vertices would need $`j'(l-j')+\binom{j'}2\ge j'(l-1)/2`$ unforced edges. Sampling at fixed size gives probability at most $`(1-q)^{j'(l-1)/2}`$ for each such choice. Sum over at most $`t^{2j'}`$ choices for each $`1\le j'\le l`$. Under (5) the sum is $`\exp(-\Omega(qt))`$.

Choose the core, padding and planted set as unordered classes, and sample the exterior uniformly as in (1). Every description has identical probability. On the good event the core is intrinsic, the padding vertices are exactly its universal members, and the panel clique is unique. Thus each good graph has just one description. Every graph has at least one. The ratio of bad graphs to good graphs is at most the corresponding description ratio. The stated coverage follows on the uniform law of distinct graphs.

**An adversarial subfamily.** For any fixed $`0\lt\kappa\lt1`$ take $`s=\lfloor t^\kappa\rfloor`$. On the panel use a clique on $`l+s`$ vertices minus $s$ disjoint edges, and isolate the rest. Then
```math
 D_s=s(l-1)+\binom s2=\Theta(t^{1+\kappa}).
 \qquad (6)
```
It is true, with largest clique exactly $l$. The nonisolated panel degree classes have sizes $`l-s`$ and $`2s`$, higher degree first. No single degree threshold selects exactly $l$ panel vertices after including the padding. All the branches of (5) fail. The exterior count floor for (4) fails since $`D_s\gt D_{\max}`$ eventually. Thus the whole circuit, even with $`G_0`$ included, misses **every** such graph under every relabelling. Even taking ORs of translates cannot repair this miss. This is an obstruction to transferring the supplied coverage. It is no lower bound against a redesigned separator. In fact $`G_0`$ alone misses every changed $`U_D`$ with $`D\gt0`$ because of its exterior floor, despite the redesign (4).

## Verification

[Core.lean](Core.lean) checks disjointness and exhaustiveness of the positive cuts, the surplus implication and first-displacement arithmetic. With Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings fatal the only axioms reported were `propext`, `Classical.choice` and `Quot.sound`. [cores.py](cores.py) checks 342,510 cut rows, 100,416 panel graphs including first false hits and planted multiplicities, and 2,345 tied examples. The general combinatorics, distributional estimates and circuit prices are hand arguments. Run from this directory with the sibling Mathlib checkout.

```sh
python3 -B cores.py
sourceFile="$PWD/Core.lean"
(cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```
