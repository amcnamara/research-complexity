# Clearance for all open winners

**Confirmed under the two cone hypotheses.** CHECK of [the full-list comparison](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/all.md) in `om-switch-outer`, revision `7aca51992ced687a54caaf81d0ca57e26d98addf`, for [pin](../../../../../../OBLIGATIONS.md). One polytope $Q$ keeps all open winners, at most $`2^{2r}n^{O(1)}`$ real inequalities suffice in a lift, and one finite dilation covers every point and every word. The factorization uses at most $`\mathrm{xc}(H)`$ components for all prices together. The exponential charge is for representing $Q$. Whether a suitable outer body $H$ exists is outside this review.

The vulnerable point is a new contact with a facet of $H$. Auxiliary data could be fractional away from the boundary. At contact, translated copies force the grouping to be integral, and a common set of slots then covers every residual subset for that particular grouping. This is why the bill has no multiplier for the number of groupings.

## Scope and independence

I froze my adverse test and exposure before reading the source. I had reviewed thirteen assignments here on mixed cuts, prices, signed rank, patterns, binary arrays, simultaneous ranks, redesign, local rank, coefficients, inheritance, lists, edges and counts. I knew the pair readings, support changes and slack arguments. Earlier searches and reports could overlap. I had seen no revision for this check. The linked review record preserves both frozen texts and the digests of the 18 pinned files. I checked those digests and assess only the comparison in the linked note. I take all geometric inputs as hypotheses.

I tried to force a full list by using prices near a pure mask and charging each possible choice of large coordinates. I also challenged the endpoint margins, lower dimension, a boundary-only winner, new vertices, arbitrarily small positive slack and a free line in the lift. The independent checks below use closed winner sets, successive deletion, a different binomial weight, forcing inequalities for finite tables and explicit lifted columns.

## Support and the sign of a shift

Take $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom{k}{2}`$. For pair coordinates $y$ put

```math
 M(y)=\frac{\sum_{i\lt j}y_{ij}}{\binom r2},\qquad
 P_i(y)=\frac{\sum_{j\ne i}y_{ij}}{r-1},\qquad
 D_T(y)=\sum_{\{i,j\}\subseteq T}y_{ij}-\sum_{i\in T}P_i(y),\qquad
 F_T=M+D_T .
```

For an arbitrary real law on the $r$-subsets, take $w$ to be its pair marginals. Counting incident pairs gives $`p_i=P_i(w)\in[0,1]`$ equal to the single-label probability, $`\sum_i p_i=r`$, and $M(w)=1$. In the [given model](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/menu.md#model-and-first-adverse-tests), the word $`x=(s,t,V)`$ reads

```math
 y^\top a_x=t(1-s)M(y)+(s-t)\sum_{i\in V}P_i(y)+\sum_{\{i,j\}\subseteq V}y_{ij}.
```

At $w$ this is the expectation of $`t(1-s)+(s-t)J+\binom J2`$ for the hit count $J$. All four modes have nonnegative loss, with a common zero. At a general nonnegative $y$ only mode $01$ needs checking, namely $`F_V(y)\ge0`$. Mode $00$ on each two-label set supplies the corresponding unit vector.

Let $`H\subset\mathbb R^d`$ be a nonempty polytope with a polynomial-size real lift, counting inequalities with equations free and allowing unbounded fibers. Let $Z$ consist of all its vertices maximizing on some nonempty relatively open set of laws. For each vertex, its maximizing laws form a closed subset of the simplex, by continuity. These finitely many cells cover the simplex. Fix any law, even a boundary point. Remove the cells missing that law, leaving a nonempty relatively open neighborhood covered by the cells containing it. One of those cells has interior, since a closed set with empty interior can be removed from a nonempty open set leaving a nonempty open set. Thus some member of $Z$ wins there. In particular $Z$ is nonempty, and every $`Z\subseteq Q\subseteq H`$ has $`h_Q(w)=h_H(w)`$ at every actual price. No uniqueness or strict exposure is needed.

At $`z\in Z`$ assume $`y^\top a_x\ge0`$ for every word throughout its maximizing normal cone $`N_z`$. The units put this cone in the nonnegative orthant. A proper affine hull for $H$ would supply a nonzero orthogonal direction with both signs in the cone. Thus $H$ is full dimensional.

For a test direction $u$, require $`q\in H`$ and $`q-\eta u\in H`$ with a fixed positive $`\eta`$, using separate fibers of a real lift. At any touching facet with outward normal $y$, this forces $`y^\top u\ge0`$. For retention choose one assignment of directions per $z$ that passes throughout $`N_z`$. To see that one step suffices, for a finite set of slacks $`s_i\ge0`$ and changes $`v_i`$ nonnegative whenever $`s_i=0`$, use

```math
 g=1+\sum_{i:\,s_i\gt0}\frac{|v_i|}{s_i},\qquad
 g s_i+v_i\ge0.
```

Index by vertex, facet $`y^\top q\le c`$ and test, taking $`s_i=c-y^\top z`$, $`v_i=y^\top u`$ and $`\eta=1/g`$. A disabled test has zero direction. The choices below are independent of the size of this step. Only finitely many inequalities enter the ratio, with no precision bound required.

## Which tests must hold at contact

Use the $k+1$ pieces indexed by $`a=0,\ldots,k`$. Put $`h=\lceil\log_2 k\rceil`$, $`\alpha=1+a/(4k)`$ and, for $`3\le j\le h`$, set $`\beta_j=\alpha 2^{-j}`$ and $`\delta_j=2^{-j}/(32k)`$. In each piece use unit tests and two shifts per threshold and label with readings

```math
 b_{ij}\big(P_i-(\beta_j+\delta_j)M\big),\qquad
 (1-b_{ij})\big((\beta_j-\delta_j)M-P_i\big).
```

Impose $`0\le b_{ij}\le1`$ and monotonicity in $j$. The directions are affine in the lift variables. At contact the units give $`y\ge0`$, hence $`M(y)\gt0`$ since the facet normal is nonzero. A fractional flag would put $`P_i(y)/M(y)`$ on both sides of a positive gap. Thus the first level with flag one assigns the group, with a last group for all zeros. Differences of successive flags and the two end values give the indicators.

For retention at $z$, choose any winning price $w$. For one $`p_i`$, at most one pair $`(a,j)`$ has $`|p_i-\beta_j|\le2\delta_j`$. At fixed $j$ the spacing is $`8\delta_j`$. Across adjacent levels the larger end of the lower band in units of $`2^{-j}`$ is $`(5/4+1/(16k))/2\lt1-1/(16k)`$. Discard at most $k$ choices of $a$ in total. In a remaining piece, use the actual comparisons at $w$. Every enabled test has margin at least $`\delta_j\ge1/(64k^2)`$, which can only increase upon dividing by $`\|w\|_\infty\le1`$.

Use the second hypothesis, diameter at most $2/C$ for unit infinity norm points of $`N_z`$, with $`C=32dU+2`$ and $`U\ge(n+2)^2`$. The coefficient one-norms are $`(k-1)/(r-1)\le4`$ for $`P_i`$ and $`d/\binom r2\le12`$ for $M$. The change on the entire normalized cone is bounded by $`32/C\lt1/(64k^2)`$ since $`d\ge36`$ and $`n\ge4k`$. Thus even equality in the diameter hypothesis is safe. Homogeneity covers the zero normal as well.

Put $`m_j=4\cdot2^j`$. Group 3 is active, a later threshold group of size $N$ is active for $`N\ge8m_j`$, and the final group is inactive. For each active group require tests for $`D_T`$ on all its $`m_j`$-subsets. At the retention assignment their hit counts have mean $`\mu\ge m_j2^{-j}=4`$. Variance nonnegativity gives

```math
 D_T(w)=\frac{\mathbb E[J^2]-3\mu}{2}\ge\frac{\mu^2-3\mu}{2}\ge2 .
```

After normalization the loss of margin is at most $`2(d+4k)/C\lt2`$. These tests therefore pass throughout the cone. This step uses no independence between labels.

At a contact with a normal that need not be an actual price, remove exactly $`m_j`$ selected labels $T$ from any active group where possible. Then

```math
 F_V(y)-F_{V\setminus T}(y)=D_T(y)+
 \sum_{i\in T,\ l\in V\setminus T}y_{il}\ge0 .
```

Repeat on the smaller set. This proves sufficiency of the residual tests by strict descent on cardinality, even when the number selected is one short of a second block. It avoids needing a further estimate for arbitrary large subsets. A check on the need for residual tests is the normal with unit entries on three disjoint pairs and zeros elsewhere at $r=3$. It passes every $`F_V`$ with at most two labels. Taking one endpoint of each edge gives $`F_V=-1/2`$.

## Counting all candidates and sharing the slots

For $`8m\le N`$ let $`S=\sum_{i=0}^m\binom Ni`$. Weight the binomial sum by $`4^{-i}`$. Then

```math
 S\le4^m(5/4)^N,\qquad S^{12}\le 2^{3N}2^{28N}2^{-24N}=2^{7N}.
```

Here $`5^3\le2^7`$. This includes the endpoint. Charge every candidate for the conditional tests. Activate its direction only when the group is active and all its labels belong to that group. The first level costs at most $`k^{32}`$ subsets. Subsequent levels with $`8m_j\gt k`$ need none. For each other level use $N=k$ to get at most $`2^{7k/12}\le2^{2r}`$ candidates.

Order the labels of each group $B$ naturally. List all subsets of its positions if inactive, and all with fewer than $`m_j`$ elements if active. For list size $`Z_B`$, put $`l_B=\lceil\log_2 Z_B\rceil`$. Let $`L=\lceil\log_2(2k)\rceil`$. The following bounds use the marginals **only at a chosen retention witness**, with $`p(B)=\sum_{i\in B}p_i`$.

* In group 3 a sorted list with zero padding gives $`l_B\le32L`$.
* At every later threshold, $`p(B)\le(5/4)2^{1-j}N\le5N/32`$ by failure at the previous threshold. If active, $`l_B\le7N/12+1\le N-p(B)+1`$. If inactive, $`p(B)\lt(5/4)2^{1-j}8m_j=80`$ and $`l_B=N`$.
* In the last group $`l_B=N`$ and $`p(B)\le(5/4)k2^{-h}\le5/4`$.

Summing $`N-p(B)`$ gives $2r$, with all summands nonnegative. The excess is bounded above by $`32L+80(h-3)+5/4\le120L`$. Thus one may impose $`\sum_B l_B\le b_*=2r+120L`$ in every piece. At a new contact this imposed constraint supplies the budget even if the normal has no probability interpretation.

Use all $`2^{b_*}`$ fixed strings. Read successive intervals of lengths $`l_B`$ in group order as indices. An invalid index returns the empty choice for that group. A zero length has just the empty choice. Every residual selection occurs by concatenating its indices and padding, regardless of repeated offsets. Each slot tests the direct $`F_V`$ for its decoded selection. These pass at the retention assignments by the first cone hypothesis.

**Dependence on the flags.** A table with a bounded number of polynomial-range inputs has polynomially many tuples. Use simplex indicators $`X_{i,j}`$ for the input fields and $`Y_j`$ for the output. One direct check of a deterministic table $f$ is the family

```math
 1\le Y_{f(t)}+\sum_i(1-X_{i,t_i})\qquad\text{for each input tuple }t .
```

At unit inputs the matching tuple forces the prescribed unit output. All other tuples permit it. The pinned convex hull of the local table also has this property, since a unit marginal forces support on its designated value.

Use successive counts for sizes and within-group ranks, then sizes for activation and lengths, then prefix sums for offsets. All ranges are polynomial, including partial offsets since $`l_B\le N`$. For a **fixed** string, group and label, size, offset, rank and membership determine the output bit. The string is constant and the lookup returns a bit, so the exponential list index never becomes a field needing that many indicators. Impose the unit interval on the sums of memberships over the groups, which are disjoint at unit inputs. Use binary conjunctions for pair products and for each conditional test, with $`0\le c\le u,v`$ and $`c\ge u+v-1`$. Long conjunctions use successive pairs. This gives affine directions with only polynomially many inequalities per slot or candidate, including its own copy of the outer lift. Unit inputs propagate at contact and the intended data are feasible at each retained point. No correctness assumption on fractional data in the interior is used.

## Assembly and price

Each piece projects to a polyhedron contained in $H$, hence is bounded in the displayed coordinates. Omit empty pieces and take the convex hull of the projections by homogenizing every constraint, including equations, with nonnegative weights summing to one. A positive weight permits division by it. A zero weight permits only a recession direction of the corresponding nonempty lifted piece, with zero projection by boundedness. Conversely each convex combination lifts by scaling witnesses and filling unused systems with zeros. Thus this gives a polytope $Q$, containing $Z$ by the common step argument. The $k+1$ pieces, candidate tests and $`2^{b_*}=2^{2r}n^{O(1)}`$ slots per piece meet the stated price.

At equality on any facet of $H$, every positively weighted summand has the same equality. By the contact argument its normal reads every word nonnegatively. This excludes all [marked facets](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/gates.md), including at extra vertices. Apply the finite slack bound again, now indexing by vertex $q$ of $Q$, facet and word, with $`s_i=c-y^\top q`$ and $`v_i=y^\top a_x`$. Take $`\gamma=g`$. Then $`y^\top(\gamma q-a_x)\le\gamma c`$ for every facet. Convexity gives the required translation at **every** point of $Q$.

Fix one lift $`Au\le b,\ Eu=f`$ of $`\gamma H`$ with linear projection $`\pi`$ and $`\mathrm{xc}(H)`$ inequalities. Scaling and adding projection equations are free. For each pair $`(q,x)`$ choose once a preimage $`u_{q,x}`$ of $`\gamma q-a_x`$. For each actual $w$, the supporting inequality with normal $`\pi^\top w`$ is a nonnegative combination of lift inequalities modulo the equations. Indeed Farkas gives a possible nonnegative constant slack, which must vanish at a lifted maximizer. Such a point exists since the projected polytope attains support. Thus with multipliers $`\lambda_w\ge0`$ the equality is

```math
 \lambda_w^\top(b-Au_{q,x})
 =\gamma h_H(w)-w^\top(\gamma q-a_x)
 =w^\top a_x+\gamma\big(h_Q(w)-w^\top q\big).
```

The equation terms vanish at every fixed column. A line in a fiber causes no difficulty. The same column slacks serve the continuum of prices, retaining the exact positive gap for a loser and zero gap for a tie. The support multipliers may depend on the price alone. This is an exact existence claim with real data and no randomness or approximation.

## Adverse checks and limits

[Exact controls](check.py) isolate the clearance step from the diameter assumption. Adapt the segment in the earlier [facet control](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#adverse-check-and-limits) to triangle coordinates. Use nine labels numbered from zero, $r=3$, $`\tau=10^{-50}`$, $`v=e_{01}-e_{02}`$, $`f=\{3,4\}`$, and

```math
 \begin{aligned}
 H_0&=\{u:u_e\ge-\tau\ \text{for every edge},\ \sum_{e\subset A}u_e\le0\ \text{for every triple }A\},\\[0pt]
 H&=H_0+[0,v],\qquad
 Q=\mathrm{conv}\{0,-\tau e_f/2,-\tau\mathbf 1/2\}+[0,v].
 \end{aligned}
```

Each edge in $`H_0`$ is bounded above by $`2\tau`$. At a full-support law every maximizing base point has every triangle sum zero, forcing $u=0$. Indeed on at least five labels, fix two of them. Subtract triangles differing in just those labels. The differences of their incident entries at the remaining labels have pairwise sum zero, so all differences vanish. Hence the edges are constant and the triangles force zero. The segment slope takes both signs on full-support laws, and every nonempty relatively open set contains such a law. Hence $`Z=\{0,v\}`$.

Now use all triples avoiding edge $f$, doubling the mass of triple $`\{0,2,5\}`$. The slope is negative. Apply the same triangle argument on the two sets of eight labels obtained by excluding either endpoint of $f$. Only $`u_f`$ can vary, from $`-\tau`$ to zero. The endpoint $`-\tau e_f`$ therefore wins only on the boundary and defeats every dilation by the unit word for $f$. The segment direction is independent of $`e_f`$ and $`\mathbf 1`$, so the triangle times the segment has all six vertices. The new vertex $`-\tau e_f/2`$ of $Q$ needs $`\gamma\ge4/\tau`$ since mode $10$ can subtract two on that coordinate. Equality suffices for all words. Their edge coefficients are at most two and their triangle sums are nonnegative. Keep the segment coordinate fixed in the scaled representation, with any free line coordinate set to zero. This example makes no small-diameter claim.

The script uses the triangle slacks with the law weights and the segment upper and lower slacks with the positive and negative parts of the slope. It clears denominators and checks 2,048 words, six vertices and 88 laws, including the uniform tie, nearly equal positive weights on all triples, and the boundary law. Of 1,081,344 equalities, 622,592 are on winning columns and 458,752 on strict losers. A smaller scale fails the sharp coordinate test.

Separate tests check 178 closed exclusion endpoints. These marginals are feasible since a vertex of the unit cube sliced at integer sum $r$ cannot have two fractional entries by a compensating perturbation, or just one by integrality. At $r=1024$, both a pure mask and its mixture with $`10^{-60}`$ uniform weight leave 2,048 unrestricted bits, using 2,245 bits in total. Moving the two intermediate group sizes across 512 and 1,024 gives totals of 2,245, 1,771, 2,005 and 1,531 in lexicographic order of the size pairs. The tests check margins, counts, empty intervals and end codes. They do not construct the full lifted polytope.

[Independent Lean proofs](Clearance.lean) check the finite closed cover, forcing by unit inputs, subset induction, the weighted binomial inequality including the endpoint, its exponent, and the common scale for finite lists. I also replayed [the pinned arithmetic](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/all_rows.py) and [six pinned lemmas](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/All.lean). The arithmetic covered 18,432 small slots, 1,058 dense checks, 824 grouped choices and 476 unused codes. Lean 4.19.0 at zero trust with warnings fatal reported only `propext`, `Classical.choice` and `Quot.sound` in the two sets of six axiom reports. The geometry, use of the cone hypotheses, matching of the tables to the slots, total lift cost, homogenization and supporting multipliers remain hand arguments.

## Comparisons and remaining question

The earlier [list argument](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-exposed-list.md#one-dilation-and-its-precise-limit) covered retained vertices. The [facet test](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column) describes the obstruction at extra points. The [class budget](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/prefixes.md#what-the-lift-retains) gives a polynomial bound on a restricted union, and the [partition argument](https://github.com/amcnamara/research-complexity/blob/7aca51992ced687a54caaf81d0ca57e26d98addf/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/cone.md#2-the-cone-for-a-partition) contains the dense pair test. Here all open winners survive at once. Charging every subset directly would cost $`2^{3r}`$ copies before polynomial factors. The savings come from bounding the length after deletion and sharing fixed slots across regroupings.

For the convex hull compare Conforti, Di Summa and Faenza, [Theorem 1 and its proof, pp. 1–2, v1](https://arxiv.org/pdf/1711.00891v1#page=1), recalling Balas for two polytopes. The extra check here is zero projection of recession directions in potentially unbounded lifts. For the factorization compare Braun, Fiorini, Pokutta and Steurer, [Theorem 1 proof, pp. 7–8, v3](https://arxiv.org/pdf/1204.0957v3#page=7), for finite slack matrices of polyhedral pairs. Here rowwise attainment removes the possible constant term for each price without changing any column.

I searched the program and history indexes for facet translations, shrinking, dense pair groups and disjunctive lifts, and the academic graph for the two titles, references and citations under both preprint identifiers and the journal identifiers for [Conforti et al.](https://doi.org/10.1007/s10107-018-01358-9) and [Braun et al.](https://doi.org/10.1287/moor.2014.0694). Coverage included the November 10, 2026 S2AG computer science graph with citing years from 2020, December 29 arXiv metadata, selected July 2026 Crossref links and a December 30 OpenAlex check. S2AG returned 7 and 17 citations respectively, with no outgoing references for these queries. Crossref returned zero and one citation, with no references. I sampled the OpenAlex results (9 and 66 citations). The historical search index warned of staleness. A current correction search revealed no change to the two geometric steps. The graph has missing links, the journal editions were not collated against the preprints, and priority remains open.

The price bound leaves a specific question. Can one retain all open winners with polynomial lift size despite the unrestricted last group? The near-pure test counts slots in this representation only. It provides no lower bound for other lifts. This review makes no inference about any external construction of $H$.

## Replay from the checkout root

```sh
set -eo pipefail
git show 7aca51992ced687a54caaf81d0ca57e26d98addf:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/all_rows.py | python3 -B -
git show 7aca51992ced687a54caaf81d0ca57e26d98addf:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/All.lean | (cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-clearance/check.py
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-clearance/Clearance.lean")
```
