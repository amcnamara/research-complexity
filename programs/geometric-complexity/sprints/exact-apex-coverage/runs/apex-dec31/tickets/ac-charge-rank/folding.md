# Independent wall columns that become dependent without a bypass

**There are full covers with independent columns in every original record table for which a common change of directions beats both of the following by an unbounded factor.**

* Coordinate deletion with arbitrary simultaneous bypasses followed by wall rank.
* Simultaneous bypasses after the very same change of directions.

The effect already occurs with one omitted bit. It also occurs for $`r=\lceil\sqrt k\rceil`$. Even within a single family of comparisons required after the change, the signed input gaps are pairwise nonproportional functions and the output columns are distinct modulo linear forms. They satisfy an arithmetic progression of linear dependencies. These examples separate tests on presentations. **They are larger than true comparison minima.**

Use the [model and rank theorem](transfer.md) with $`k=n+r`$, $`r\ge1`$, $`n\ge 2r+2`$. Write $`h_x=H_x\cdot w`$ for the linear price gap of the word $x$, and $`\bar x`$ for its bitwise complement. Define

```math
 \begin{aligned}
 \mathcal E&=\{(x,z):r\lt \mathrm{dist}(x,z)\lt k-r\},\qquad E=|\mathcal E|,\\[0pt]
 F&=2^n\sum_{r\lt d\lt n-r}\binom nd .
 \end{aligned}
```

These are **ordered** pairs and distances are Hamming. For each integer $`D\ge2`$ the comparison counts and rational ranks satisfy the following bounds. A pruning redirects every use of each bypassed comparison to one fixed input and allows discarding unused gates, without cloning or changing additions. Only full prunings are tested.

| Test | Number of physical maxima or rank |
|---|---|
| Full graph, every admissible wall record table | $`g=\rho=2^k+(D+1)E`$ |
| Any ordinary deletion, then any full pruning, then any record table | $`\rho\ge2^n+(D+1)F`$ |
| Rational change below, any full pruning, before taking rank | $`g_{\rm kept}\ge2^n+(D+1)F`$ |
| Same rational change, no pruning, least record rank | $`2^n+2E`$ |

The ordinary lower bound includes every preliminary legal exposure followed by coordinate deletion. As in the [origin argument](../ac-charge-pruning/traces.md#what-the-origin-permits), a choice of strict bypasses can also be made at the origin as a pruning. All costs for a ranking argument use the original fixed residual graph. No separate choices of physical circuits at different prices are permitted.

Here $`E\le4^k`$ and $`F=(1-o(1))4^n`$ for either specified regime, by bounding the two excluded binomial tails by $`2(r+1)n^r`$. Thus $`D/4^r\to\infty`$ suffices for the unbounded factor even with **no** preliminary trimming in the last row. At one omission, arbitrary growth of $D$ suffices. An additional version below keeps only a few more comparisons before taking rank and then permits arbitrary growth of $D$ in both regimes.

## One fixed network of shared inputs

Give each edge $`e=(x,z)\in\mathcal E`$ its own integer $`B_e`$ by enumerating the interval

```math
        W+1,\ldots,W+E,\qquad W=8(D+1)^2 E.
```

In edge formulas abbreviate $`a=h_x`$, $`a'=h_{\bar x}`$ and $`b=B_e h_z`$. Use one comparison for each of the following functions, represented physically with the opposite sign.

```math
          Q_e=\min(a',2b),\qquad
          R_{ej}=\min((1+j)a,\ b+jQ_e),\quad 1\le j\le D.           \qquad (1)
```

The endpoints of $`Q_e`$ are $`\bar x,z`$. The endpoints of each $`R_{ej}`$ are $`x,z`$. Let $`I_y`$ be the sum of **all** terms with endpoint $y$, using the same physical comparison for both endpoints. At every full word $y$ include the terminal

```math
                         \max(0,-h_y-I_y).                           \qquad (2)
```

These signed descriptions use only positive integer combinations of the raw signed gaps $`-h_y`$ and the **negative** terms from (1). Use the [two-slot arithmetic](transfer.md#counting-physical-gates), placing height in the second slot of $`-h_y`$ and the singleton and pair sum in the first. The second slots throughout are raw linear sums. Thus each physical maximum differs from its indicated signed output by a linear form. This remains true with any fixed bypasses, since even a bypassed arm contains the other input's second slot. Paid additions, including all shifts, sums and binary integer multiples, cost

```math
              O\big(2^k k^2 + ED(k+\log(2D))\big).
```

All terms (1) are nonnegative on the high cone, also under bypasses. On a simple full $y$ wall, the terms incident to $y$ vanish. Before pruning, each is locally a positive multiple of $`h_y`$. Indeed $`x,\bar x,z`$ are distinct, so the used endpoint choices are strict. The terminal has a nonzero contact with the correct direction. Every other terminal is strict. The construction is an exact geometric example with no designated output.

## Which comparisons cannot be bypassed?

Ordinary projection uses $`u=x_I,\ v=z_I`$ on any $n$ retained positions $I$. The alternative uses an omitted position $t$ and

```math
                         \pi(x)_i=x_i\mathbin{\rm xor} x_t,\quad i\in I .
```

This is one integer linear pullback of prices. Indeed each new single is $`x_i+x_t-2x_ix_t`$ and each new pair is $`x_ix_j+x_t-x_ix_t-x_jx_t`$. Hence $`T^\top H_x=H_{\pi(x)}`$. Every smaller label occurs, and $`\pi(\bar x)=\pi(x)`$. In cut coordinates this is a change of reference vertex and a deletion.

In either projection let $u,v$ be the resulting labels of $x,z$. They are distinct and noncomplementary. Otherwise the original distance would be at most $r$ or at least $`k-r`$. For ordinary deletion the alternate label is $`\bar u`$, and for the other map it is $u$. In both cases it is different from $v$.

We use that any at most seven different word normals are linearly independent. In a dependence supported on distinct labels with nonzero coefficients, split at a bit taking both values. Each side has coefficient sum and every singleton moment zero by the rows for that bit, the pair rows, and subtraction from the totals. This would give an affine dependence of cube points on each nonempty side. No three distinct cube points are collinear. Both sides would therefore have at least four labels. The constant row excludes a dependence with no varying bit.

Consequently, on a dense relatively open subset of each smaller simple wall, no comparison in (1) can have a nonpoint face, even after arbitrary bypasses. For ordinary deletion the possible dividing forms, with $`B=B_e`$, are

```math
 \begin{aligned}
        &H_{\bar u}-2B H_v,\\[0pt]
        &(1+j)H_u-B H_v-jH_{\bar u},\\[0pt]
        &(1+j)H_u-(1+2j)B H_v.
 \end{aligned}                                                      \qquad (3)
```

For the alternative replace $`\bar u`$ by $u$. None is proportional to a single word normal. A terminal at a different projected label has negative second signed arm since all penalties are nonnegative. Thus for each smaller label a full pruning needs some terminal of a representative above it with all its incident terms zero at a generic contact.

Choose one such representative per smaller label. For any two chosen representatives $x,z$ forming an ordered edge, **all** $D$ comparisons $`R_{ej}`$ must survive. A fixed bypass to the first argument in (1) is positive on the $v$ wall. A bypass to the second is positive on the $u$ wall, regardless of earlier choices. Also $`Q_{(\bar x,z)}`$ is compulsory since its endpoints are $x,z$. The edge exists by complementary distances. Both slots of these compulsory gates are marked by the corresponding [first-contact traces](../ac-charge-pruning/traces.md#which-traces-suffice). At the two respective contacts the other arm is strictly positive. This proof permits arbitrary shared suppliers and many terminals on a projected wall.

For every ordered pair of smaller words at distance $`d`$ strictly between $r$ and $`n-r`$, their representatives form an edge. Their retained distance is $d$ or $`n-d`$, with at most $r$ additional disagreements. This proves the lower count $`2^n+(D+1)F`$ under both projections. At full size the same endpoint argument forces all terminals and all suppliers. Trimming unused additions makes the graph irredundant under global pruning.

## Why ordinary deletion retains the rank

In the ordinary projection, even after any fixed bypasses the value columns of **all remaining suppliers** are independent on the smaller simple walls modulo raw linear forms. The same proof works before deletion, with $`u=x,\ v=z`$. We give the details since independence on the ambient price space alone would be insufficient.

The possible pair ratios have a useful separation property. For positive integers $`i,j,i',j'\le 2D+1`$, equality

```math
                          B_e\,i/j=B_f\,i'/j'
```

forces $`e=f`$ and $`i/j=i'/j'`$. Indeed the cross multipliers are at most $`(2D+1)^2`$, and $`(W+E)m\lt W(m+1)`$ throughout that range. In what follows the weighted ratios are all greater than two, so reversing an ordered pair cannot match them.

Take a surviving $`R_{ej}`$. On the simple wall with label $`w=\bar u`$ the comparison has a genuine change of tangent slope on the cut

```math
                 h_u=\gamma h_v,\qquad
     \gamma=\begin{cases}
                B_e/(1+j) & Q_e\text{ retained or bypassed to its first input},\\[0pt]
                B_e(1+2j)/(1+j)&Q_e\text{ bypassed to its second input}.
             \end{cases}                                            \qquad (4)
```

In the first case $`Q_e`$ reads zero there. The cut meets the open wall. Prescribe gaps by a positive weighted Hamming distance from $w$. The positions in which $v$ differs from $w$ form a nonempty proper subset. Give it total weight one, and the remaining positions total weight $`\gamma-1`$. This yields $`h_v=1`$ and $`h_u=\gamma`$. The restricted dividing form is nonzero, so one may move transversely on the wall and also vary in a relatively open part of the cut.

No other supplier has a dividing form in (3) inducing this same cut. Indeed coincidence requires the form to belong to $`\mathrm{span}(H_w,H_u-\gamma H_v)`$. By independence of at most six normals it must use only $`w,u,v`$ and must use both $u,v$. For a two-label form the ratio must match, which the separation property rules out except for the same comparison. For a three-label form consider the three possible placements of $w$.

* If $w$ is the label in the positive term, the other two terms cannot sum to zero on the simple wall.
* If $w$ carries the term with coefficient $`-B_f`$, the ratio or its reciprocal is $`(1+i)/i\le2`$ for that comparison index $i$.
* If $w$ carries the term with coefficient $`-i`$, the ratio up to reversal is $`B_f/(1+i)`$. It matches (4) only for this very edge and index, since $`1/(1+i)\lt1`$ and $`(1+2j)/(1+j)\gt1`$.

Avoid the finitely many remaining proper cuts. A relation of value columns modulo linear forms would persist by continuity on the whole simple wall. The isolated change forces this comparison's coefficient to be zero. This holds for each surviving $`R_{ej}`$. Now the $`Q_e`$ alone have distinct pair cuts of ratios $`2B_e`$ on appropriate walls by the same separation. Use the wall $u$ opposite $`\bar u`$ in the Hamming construction. Their coefficients vanish too.

All terminal values on the simple walls are raw linear after adding back the physical shifts. However, at a generic sample on each wall, only terminals of that projected word can have different readings. By admissibility some such terminal differs. Subtract the two rows of readings there. The difference vectors from different labels are nonzero with disjoint supports, zero on all suppliers and raw inputs. Thus they add at least $`2^n`$ more dimensions, even with arbitrary rational mixtures. This proves the ordinary rank bound. At the original size equality with the total number of maxima follows. Full column independence therefore survives the original comparison-minimum test on **every** table.

## What the rational map changes

After the alternative projection $`a'=a`$. With $`P_e=\min(a,b)`$, one has

```math
                   Q_e=\min(a,2b),\qquad R_{ej}=P_e+jQ_e .           \qquad (5)
```

The second identity holds if $`a\le 2b`$ or $`b\ge0`$. In the first case subtract $ja$ from both inputs. In the remaining case $`a\gt2b\ge0`$, the second input is smaller. Every simple wall price lies in the interior of this union because $u,v$ are distinct and cannot both be tight. Thus (5) holds even in a neighborhood with arbitrarily small margins. It need not hold on the whole price space.

Use dense samples avoiding the pair cuts and take opposite terminal choices at every terminal tie. Equation (5) holds for both readings as well as values, with the linear shifts removed. Each terminal contributes, modulo its shift, zero in values and a fixed vector of the two readings supported on its own projected label. Indeed the incident terms near that wall equal fixed positive multiples of the corresponding gap, and one choice takes the zero arm. All terminals for that label thus contribute only one dimension. This gives the upper rank $`2E+2^n`$. Conversely the $`P_e,Q_e`$ are independent in values modulo raw linear forms by their unique pair cuts with ratios $`B_e,2B_e`$. They are in the span of supplier values by (5). The disjoint terminal reading differences still apply, so this is the least rank.

In particular even on the common projected high cone no two gaps within the family $`R_{ej}`$ are proportional. At $`a=0,b=1`$ all first-minus-second gaps are $`-1`$. At $`a=3,b=1`$ they are $`2+j`$. These cases occur at the $u$ wall and on the opposite wall to $u$, respectively, by scaling and weighted Hamming prices. The output columns $`P_e+jQ_e`$ are pairwise independent modulo raw forms. For three or more they obey second-difference relations. The rank drop is available even though each compulsory family uses both slots, every edge has distinct weights, and no two of these outputs can simply be merged.

**With preliminary pruning.** For a version using at most $`3\cdot4^n+2^n`$ rank after the alternative projection, take one representative per projected word. Keep their terminals, every $`R_{ej}`$ whose two endpoints are representatives, and every $`Q_e`$ with two representative endpoints or needed by those retained $`R_{ej}`$. Bypass other $`R_{ej}`$ toward their sole representative endpoint when present. If this uses the second arm for the representative $z$, the corresponding $`Q_e`$ must supply zero there. Keep a comparison already required and otherwise bypass each $`Q_e`$ to its sole representative endpoint when present. All remaining unused terms can be discarded. At each kept terminal's contact every incidence still gives the appropriate positive multiple of its gap locally, with coefficients possibly changed by bypassing. This proves full coverage. There are at most $`4^n`$ ordered pairs of representatives, contributing at most two sets of $`Q_e`$ and one set of $`P_e`$ through (5). The rank estimate follows. Arbitrary $`D\to\infty`$ now separates both preceding lower bounds for either regime. This last version applies the transfer to the smaller full pruned graph. The table's last row already works without any pruning.

## Allowing interior images as well

For $`r\ge2`$ let $t'$ be another omitted position and $`d(x)=x_t+x_{t'}-2x_tx_{t'}`$. Modify the alternative map to

```math
                     T^\top H_x=H_{\pi(x)}+d(x)U
```

with a common rational interior vector $U$ of the smaller normal cone. This is still linear on the original row coordinates. All smaller normals occur using $`x_t=x_{t'}=0`$, while half the images are interior. This map does not just permute and identify word rays. Complementary labels still have equal images, so (5) continues to hold around every simple price.

Choose $U$ to avoid spurious generic supplier contacts even after bypasses. The possible dividing forms up to scale now read

```math
         H_u-\lambda H_v+(d(x)-\lambda d(z))U,\quad
         \lambda\in\{2B_e,B_e,(1+2j)B_e/(1+j):1\le j\le D\}.
```

All $`\lambda\gt1`$. When either indicator is one the coefficient of $U$ is nonzero. Exclude the finite collection of proper affine subspaces giving a multiple of any smaller normal. Rational interior choices remain. With both indicators zero the previous argument applies directly. A terminal with an interior image cannot tie on a simple smaller price. Representatives must therefore have indicator zero. The same endpoint proof forces $`2^n+(D+1)F`$ comparisons under pruning. With no pruning the dense pure records again have rank at most $`2E+2^n`$. No corresponding equality for this variant is needed.

## Scope and checks

The [earlier pair control](../../reports/wall-rank.md#a-test-against-simultaneous-bypasses) at `7f71c903cfc97f875f0634547ac8c871c8c4bb04` uses separate copies with identical inputs. Here the full graph passes both global pruning irredundancy and independence of **every** original admissible table. The rational rank effect persists against the best ordinary coordinate deletion, including its choice of strict and later bypasses. This does not prove optimality under comparison redesign. For example independent terminal segments alone give a comparison count at most $`2^k`$. Nor does the comparison with ordinary deletion forbid first changing the full presentation by a signed coordinate symmetry. The [transfer estimates](transfer.md#counting-physical-gates) pay separately for additions and do not show that $L$ contracts.

All statements use the [exact controls](transfer.md#controls-prior-work-and-replay). The supporting equalities are valid on open wall patches and at arbitrarily small margins. The projected test uses a common graph and shared slots even in the presence of several terminal witnesses. The general transfer accommodates one last comparison and exponentially many irrelevant breaks. Appending unnecessary components could of course invalidate an independence claim about *all* columns. No enumeration of irrelevant breaks, approximation premise or cost bound for the intersection polytope is used.

The elementary coordinate change is part of the classical relation between the Boolean quadric and cut polytopes, see [De Simone, 1990, pages 71–75](https://doi.org/10.1016/0012-365X(90)90056-N). The contribution tested here is the simultaneous comparison and rank separation after that change. On December 31, 2026 I checked the published program index, the current sprint, semantic papers on the affine equivalence, the primary journal record and the offline graph under its journal DOI using the [same snapshots](transfer.md#controls-prior-work-and-replay). The CS subset returned 25 citing records and no outgoing references. The December 29 supplement lists 171 citing records and five references. I found no preprint identifier for that article and did not reconcile every edition or check each citing paper. Priority and independent verification are open.

[Lean](Folding.lean) verifies the complementary and quadratic identities, (5) in the stated region, the two gap evaluations, endpoint constraints, the integer separation step and the two forms of (4). Ten reports list only `propext`, `Classical.choice` and `Quot.sound`. The full coverage, independence, simultaneous pruning, rational map and asymptotic arguments are written proofs.

[Finite checks](folding.py) test 4,374 visits under all local bypass masks at three prescribed endpoints and two scales, and 2,880 instances of (5), including exterior perturbations. For $`k=5,n=4,D=4`$ there are 640 ordered pairs. For all five coordinate deletions, both possibilities in (4) for every term give 25,600 cuts. Every tested cut is unique among all the potential dividing forms restricted to its wall, using exact integer coordinates and proportionality up to sign.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge-rank
python3 -B "$d/folding.py"
node graph/github_math.cjs "$d/folding.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Folding.lean")
```
