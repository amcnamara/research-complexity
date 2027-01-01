# Almost full rank after arbitrary simultaneous pruning

**Yes.** For all sufficiently large $k$ there is one exact cover with $g$ physical maxima such that

1. no cheaper simultaneous pruning covers the full cube,
2. every admissible original wall table has rank $g$ modulo raw coordinates, and
3. even **after** exposing at any high center, pulling back by any common admissible rational map, bypassing any further maxima simultaneously and discarding unused gates, every residual that covers the smaller cube has wall **value** rank at least

```math
                         (1-2^{-\Omega(k)})g.                         \qquad (1)
```

The same graph works for every $`k-\lceil\sqrt k\rceil\le n\le k`$. In particular (1) bounds $`R(G)`$ from below, independently of both height readings. The statement applies also with no optional pruning. The distinction matters since pruning can change the boundary value span.

This is an adverse example for the [signed reuse obligation](../../../../../../OBLIGATIONS.md). It tests the full combination of operations in one step. It has many more comparisons than a comparison minimum. Independent segments already give $`M(k)\le 2^k`$. The growth of $`L(k)`$ remains open.

## Model and first test

Use the [exact apex walls](../../../../SPRINT.md) and [record and exposure conventions](../ac-charge-rank/transfer.md#statement). Write $`H_z=(1,-p(z))`$, $`h_z(w)=H_z\cdot w`$, $`p(z)`$ listing singleton bits and distinct unordered pair products. The high cone has all gaps nonnegative. A simple $z$ wall has $`h_z=0`$ and all other gaps positive. Coverage requires a nonpoint physical maximum face on the entire generic part of every such wall. There is no output. The table stacks values on dense wall samples and two height readings, using the chosen arm at a strict comparison and consistent rational convex combinations at ties. Some reading must differ at each sample. We take rational column rank modulo the raw linear inputs. Relations on dense values extend to whole simple walls by continuity.

At the origin with one position omitted, each smaller gap has two lifts. The [earlier direct example](../ac-charge-rank/survival.md#what-extra-freedom-still-buys) illustrates the danger of a cheap representative in each fiber. Its explicit uncolored-fiber guarantee was for the square-root drop. To see the new test with just one omission, suppose every smaller wall needs a terminal of one of its two lifts. Whatever the choices, the full labels then include a set of size $`2^{k-1}`$. Our [incidence bound](incidence.md#simultaneous-incidence-bounds) puts representatives on both sides of nearly every group. Except for sparse collisions these sides contain **different projected labels**. Each side demands a different input of every comparison in a large common family. Retaining one terminal per fiber therefore still requires those comparisons. We prove the premise up to a negligible exceptional set, allowing the available terminals and other contacts to vary between open patches. With general directions the difficult cases are accidental supplier contacts, zero images and loss of slope changes after pruning.

## A fixed graph with small supports in each branch

Use $`N=2^k`$, $`D=N`$, $`m=\lceil N^{4/5}\rceil`$ and the [fixed groups](incidence.md) $`G_i=A_i\sqcup B_i`$, of size at most $`b=O(N^{1/4})`$ and incidence at most $`\Delta=O(N^{1/20})`$. Give each occurrence in group $i$ a separate positive integer weight $`w_{iz}`$ as specified below.

Use the following geometric descriptions of the comparisons. Signed functions are represented by two slots. At a supplier the first slot minus the second is the **negative** of the quantity displayed for the supplier. All second slots can be taken raw linear, including after any bypasses.

* In each side separately, partition the members into pairs and at most one singleton. A singleton gives $`w_{iz}h_z`$. In each pair, with weighted gaps $x,y$, use the block

```math
                  B(x,y)=4(x+y)-|x-3y|-|y-3x|.
```

Use one physical maximum for each absolute value. The block uses a sum of their outputs with a raw shift. On resolving the two maxima in any way, including fixed bypasses, the possible expressions for $B$ are

```math
                      8x,\quad 8y,\quad 2(x+y),\quad 6(x+y).          \qquad (2)
```

* Form one binary tree of hulls per side, joining the blocks and singleton there. A join of quantities $U,V$ gives $`\min(U,V)`$ by one maximum on the negative side. Call the two resulting quantities $`f_i,g_i`$ in the order $`A_i,B_i`$.
* Use the same two roots in $D$ comparisons per group, giving

```math
                     P_{ij}=\min(f_i,jg_i),\qquad 1\le j\le D .
```

* Give each full label one terminal, the signed comparison

```math
                 \max\left(0,-h_z-\sum_{i:z\in G_i}
                                      \sum_{j=1}^D P_{ij}\right).   \qquad (3)
```

The inner sums are shared. A terminal has no successors.

For physical realization a raw signed row is a difference of two sums of nonnegative integer multiples of coordinates. Absolute values use the maximum of opposite rows with the same raw shift added to each, then carry that shift in the second slot. Add their first slots and adjust by the raw row for $`-4(x+y)`$, putting its two parts in the respective slots. For two signed quantities with slots $`(u^+,u^-),(v^+,v^-)`$ use

```math
             (\max(u^++v^-,v^++u^-),\ u^-+v^-).
```

This applies at joins, ratio comparisons and terminals. Thus each signed branch choice is precisely a physical input choice up to the same raw linear shift. There is no hidden maximum in a shift, even for a discarded branch. The only free sources are coordinates and zero. All comparisons are fixed before the price is known.

For a side of size $s$ there are $`2\lfloor s/2\rfloor+\lceil s/2\rceil-1`$ maxima before the common ratios. Hence

```math
 \begin{aligned}
 g&=N+mD+\sum_{S}\left(2\lfloor |S|/2\rfloor+
                         \lceil |S|/2\rceil-1\right)
       =mD+O(N+mb),\\[0pt]
 \text{additions}&=O(Nk^2+mb k^6+mDk).
 \end{aligned}
```

The sum counts the two sides of each group with multiplicity. Share raw gap slots, use binary doublings and additions for weights of at most $`k^6+1`$ bits, and pay $`O(k)`$ additions per ratio including its shifts. Sum those pairs once per group, then use one pair addition per incidence in (3), up to the raw terms. Trim all additions outside comparison ancestries.

**Dividing rows.** List all differences of the two signed inputs at each nonterminal comparison in every possible formal resolution of earlier choices. At a block the row is up to sign $`2(x-3y)`$ or $`2(y-3x)`$. Above the blocks it is a difference of two expressions on disjoint sides of a join or ratio comparison, one expression of type (2) or a singleton on each side, with the appropriate ratio. Thus each listed row has two to four distinct members, fixed nonzero coefficients times their occurrence weights. There are polynomially many in $N$ per group. Choose the weights by [the independent weight lemma](incidence.md#independent-weights-against-adversarial-maps) for exactly these lists.

There is also a bound **independent of $D$** on how many smaller wall directions a single group could supply. There are $`O(b)`$ basic expressions in (2) and the singletons over one group. After projection, all their pairwise two-dimensional spans, allowing lower dimension, cover every possible dividing row above blocks, including all ratios. Add the spans of the two leaves of each block for its own comparisons. A span of dimension at most two contains at most two distinct smaller word lines, by three-normal independence. Thus only $`O(b^2)`$ smaller wall directions can occur as nonzero dividing rows in that group. The count does not restrict the number of other breaks.

## Exactness and both original tests

On the high cone all four terms (2) are nonnegative. They are positive if both inputs are positive. The unpruned block near $`x=0,y\gt0`$ is $`8x`$, with both comparisons strict, and likewise with the roles interchanged. On a simple $z$ wall the unpruned side containing $z$ therefore reads a positive multiple of $`h_z`$ locally. Each join along its path strictly favors the unique zero block, and each incident ratio comparison strictly favors this side. Consequently (3) has a nonzero change of slope with normal $`H_z`$. This proves coverage at arbitrarily small positive margins. Other terminal comparisons are strict in their signed inputs.

**Simultaneous full-size bypasses.** Even after arbitrary bypasses a nonterminal cannot be the first nonpoint maximum at a generic simple wall price. Its dividing row has at least two terms and cannot be proportional to a single normal, by independence of up to seven normals proved in [small supports](incidence.md#small-supports). One can always avoid all proper cuts from the finite formal rows. Every terminal except the wall's own is strict since its gap is positive and the penalties remain nonnegative. Hence all terminals must remain. Each of its incident $`P_{ij}`$ must vanish at that terminal's contact. On the respective walls from $`A_i,B_i`$ the opposite side is strictly positive under all bypasses. This requires both arms of every ratio comparison, so each must remain. At a join both child subtrees have labels and the same argument forces both arms. In a pair, producing zero at $`x=0,y\gt0`$ forces the unique two signs yielding $`8x`$. The opposite wall requires both signs reversed. Thus both physical maxima in every block are needed. All retained dependencies are charged, so after the initial trimming there is no cheaper global pruning.

**Full original rank.** We include the argument since the groups overlap. First, any three distinct labels $u,v,t$ admit relatively open joint contacts in their common annihilator, in either dimension. Choose two bits distinguishing the three words. Indeed one nonconstant bit leaves a pair together and a second bit separates that pair. After flips and reordering the three patterns are $`10,01,00`$. Use gaps given by the product of these two transformed bits plus the sum, over other bits, of squared deviations from the affine functions of those bits interpolating the three words. This is quadratic on bits and vanishes at exactly the three labels. Strictness elsewhere persists in a relative neighborhood. On the $t$ wall one can vary $`h_u,h_v`$ independently near this contact by independence of the three normals.

Take a relation of original **supplier** values modulo raw linear forms. Work in reverse order of dependence. For a block comparison take its two leaves $u,v$. For a join or ratio comparison take one leaf from each input subtree. Choose a third word $t$ outside every group incident to $u$ or $v$, possible since $`2\Delta b=o(N)`$. At a generic joint contact all dividing rows using a leaf outside the triple are nonzero. Indeed with at most four terms none can belong to the triple span by seven-normal independence. Avoid finitely many proper cuts. Rows using only the triple must use just $u,v$ by the choice of $t$.

In a group containing both words the cuts on positive $`h_u,h_v`$ near that contact are as follows.

* If the words are paired in a block, there are the two distinct ratios three and one third in its weighted inputs.
* In different blocks of one side only their first common join compares them. Its two inputs locally read their respective weighted gaps, times eight for a paired leaf and one for a singleton.
* In opposite sides these same local multiples give the $D$ distinct ratio cuts.

For the last two cases the other leaves in each input are strictly positive at the contact. Across groups no two of these cuts coincide by the pair clause of the weight lemma. Thus on the simple $t$ wall, taking both varying gaps small and positive, the chosen comparison has an isolated switch of its own two linear inputs. Maxima depending on it could inherit its switch, but their coefficients have already vanished. Every other remaining column is locally linear at that switch. The transverse change forces the chosen coefficient to be zero. This applies also to either absolute value comparison in a block, since neither uses the other. Induction proves independence.

Modulo raw shifts, terminal values vanish on the high boundary. On each wall take a sample avoiding all proper supplier cuts. Only its own terminal can have different height readings there. Admissibility forces that difference to be nonzero, even with mixtures. Subtracting the two reading rows therefore kills that terminal's coefficient in any table relation. Using every wall and then the supplier argument proves full rank $g$ on every original table.

## What exposure and pruning can change

Fix any admissible high center $c$ and common rational map $T$. Put $`A=T^\top`$, $`v_z=AH_z`$, $`S=\{z:h_z(c)=0\}`$. Admissibility means

```math
               \mathrm{cone}\{v_z:z\in S\}
                   =\mathrm{cone}\{H_x:x\in\{0,1\}^n\}.
```

Hence $A$ is onto. Tight images belong to the smaller cone. Each smaller ray has a nonzero tight representative by pairing a conic expression for its normal with a simple price on its wall. Only images on that ray or zero can contribute. On the other hand images of slack labels can be completely unrestricted.

Exposure at $c$ keeps only attaining expressions, with strict comparisons forced to one arm. Project their slopes by $A$. Then fix **any** legal simultaneous bypasses and deletions giving smaller coverage. This order matters. At a tie an optional bypass can remove expressions, but cannot restore any expression lost at exposure. More explicitly, at a surviving sum, formal slopes come from sums of the two surviving lists. At a surviving maximum they come from the union of the two lists, or just the selected list on a bypass. Before projection each surviving term was attaining at $c$ by induction. All lists used by a retained dependency are nonempty. Using convex hulls gives the same support functions even with repeated or reconverging inputs. Raw shifts pass through these operations unchanged except for projection.

In particular, each surviving signed supplier quantity above the blocks has the form of the minimum of a nonempty sublist of **projected** expressions of the indicated types. Each expression is a positive combination of at most two images from its side, times the ratio if applicable. This follows for the blocks from their two independent maxima, and for the higher comparisons by union or bypass. When the quantity was zero at $c$, each such expression uses only labels in $S$, since all full gaps at $c$ were nonnegative. Its new value is nonnegative on the smaller high cone. Conversely a slack subtree might have its own new breaks in this cone, even though none of its expressions can occur in a quantity exposed at zero.

For $`z\notin S`$ comparison (3) is forced to the zero arm at exposure. For $`z\in S`$, every incident $`P_{ij}`$ was zero at $c$, and (3) was tied. Thus at every retained terminal the signed arms are zero and

```math
                     -v_z\cdot y-\sum_{i:z\in G_i}\sum_j P'_{ij}(y),
```

where primes denote the quantities actually supplied **after** the fixed changes, including the chosen arm of a redirected comparison. Here $y$ denotes a smaller price including its height. Every subtracted term is nonnegative on the smaller high cone. In particular a tie requires each term to vanish. This conclusion does not require all comparisons to have kept their original values.

## Most walls still need a nonzero representative

Use the supports $`I_z`$ and light labels from [the incidence bounds](incidence.md#small-supports), including all slack labels when counting them. Disregard the following smaller labels.

* The at most $`3N^{19/20}`$ that are not light.
* All possible nonzero wall directions supplied by the at most $`d_kd_n`$ groups exceptional in the weight lemma, in total $`O(k^4 b^2)`$ labels by the two-dimensional span count.
* Every singleton support in a group with a zero image. There are at most $`2^{o(k)}\Delta b`$ such occurrences by the kernel bound, **including** zeros from slack labels.
* For each group in item (3) of the incidence bounds, all light labels shared between supports of two distinct members of that group.

There is a counting subtlety in the last item. Merely removing $h$ groups of size $b$ would cost up to $`hb`$, too large here. For this item we use the following sharper consequence of the same probability estimate. In the proof of item (3) impose the stronger threshold $`h_0=\lceil N^{3/5}\rceil`$ instead of $h$. Indeed

```math
 \binom{m}{h_0}(12 N^{-9/20})^{h_0}
        \le \big(O(N^{-1/4})\big)^{h_0}
```

since $`4/5-3/5-9/20=-1/4`$. The union over all sizes and patterns still succeeds. Use this stronger simultaneous choice from the outset, before the weights. The last item thus costs at most $`3b h_0=O(N^{17/20})`$. In total we disregard $`o(2^n)`$ labels.

On a remaining simple $x$ wall choose a generic point also avoiding all proper cuts of the finite formal rows. Consider a first nonpoint maximum in topological order there. All its predecessors have point faces, so its two slopes differ by a nonzero multiple of $`H_x`$. A nonterminal would give a listed dividing row. In a nonexceptional group all its participating images would have to lie on the line of $`H_x`$. At least one is nonzero. If one is zero we removed this label in the third item. Otherwise at least two distinct members share the light label $x$, excluded in the fourth. Thus only a terminal can be first.

If a terminal has $`v_z=0`$, a nonzero difference at its tie requires a nonzero projected term from some incident quantity. Indeed both arms have point faces, so choose attaining expressions in each summand and subtract the common raw shift. Every participating tight image in such expressions must pair to zero at this price, by positivity. At least one is on the nonzero ray of $`H_x`$. This would again be a singleton support in a group with a zero image. It follows that a retained terminal at some $`z\in S`$ with $`v_z=\lambda H_x`$, $`\lambda\gt0`$, is required. At this price all of its incident quantities vanish.

Take **one** such full label per remaining smaller wall and call the set $E$. These labels are distinct and $`|E|\ge 2^{n-1}\ge J`$. This argument needs only one contact per remaining wall. In particular it allows different terminals or other witnesses to take over on other parts of the same wall. It places no restriction on the number of irrelevant breaks.

## Two forced arms and a third wall

Keep for the rank estimate those groups which meet $E$ on both sides, contain no zero image, have no two members sharing a light support entry, and have no repeated light singleton pair as in item (4) of the incidence bounds. Write $q$ for their number. Then

```math
             q\ge m-2h-2^{o(k)}\Delta-h_0
                            -2\lceil\log_2 m\rceil h
                =(1-2^{-\Omega(k)})m .                              \qquad (4)
```

Fix such a group $i$. Choose a representative on each side from $E$, giving distinct light labels $u,v$ on the first and second side respectively. Each side quantity was zero at $c$. Hence all $D$ comparisons of the group were tied there. At the chosen $u$ contact every expression on the second side is strictly positive since every term is in the smaller cone, none is zero and none can have singleton support $`\{u\}`$. All $`P'_{ij}`$ must be zero there. At the chosen $v$ contact the first side is strictly positive and again all $`P'_{ij}`$ must vanish. The same comparison therefore cannot have been redirected in either direction. Its two arms are present because the incident terminals and the sum additions use it. This proves survival under the entire simultaneous pruning.

Moreover $`f'_i`$ contains in its surviving list a positive multiple of the $u$ gap. Indeed an expression attaining zero at the first contact can use only nonzero images on this ray. There is just one such member in the group. Likewise $`g'_i`$ contains a positive multiple of the $v$ gap. The rest of each list can have changed.

Choose a third light label $t$ distinct from $u,v$. Avoid all support entries of every group having any member with $u$ or $v$ in its support. This excludes at most $`6N^{1/20}\Delta b=O(N^{7/20})`$ labels in addition to the nonlight ones. At the smaller joint contact $`y_0`$ for $u,v,t$ constructed above, a nonzero tight image vanishes exactly when its support is nonempty and contained in $`\{u,v,t\}`$. This follows by conic expansion, positivity off the triple and independence. In group $i$ only the chosen two members can do so. In particular possible images in the interior of the cone or in a two-ray or three-ray face introduce no extra zero there.

In any **other** group counted in (4), at most one of its two side quantities vanishes there. Otherwise two distinct members, one on each side, have nonempty supports in the triple. Those supports must be disjoint since all three labels are light. If their union contains $t$ it must also contain $u$ or $v$, contrary to the choice of $t$. The only alternative is two singleton supports $`\{u\},\{v\}`$, contrary to the exclusion of repeated pairs.

## Rank on the pruned graph

On the simple $t$ wall near $`y_0`$, with the two other gaps positive, there are fixed $`a_i,b_i\gt0`$ such that

```math
              f'_i=a_i h_u,\qquad g'_i=b_i h_v,\qquad
              P'_{ij}=\min(a_i h_u,j b_i h_v).
```

Here $`h_u,h_v`$ are the smaller gaps. Indeed every surviving expression positive at $`y_0`$ stays above the vanishing expressions sufficiently near it. Among positive multiples of a single gap the smallest coefficient works on this patch. No uniform size of neighborhood is needed. In any other group $l$ counted in (4), at most one ratio comparison can tie at $`y_0`$ since the two values there are nonnegative and not both zero. Thus throughout a sufficiently small common neighborhood all its $D$ functions belong to the span of $`f'_l,g'_l`$ and at most one more function.

Now consider the map sending an array of $`qD`$ coefficients to the linear combination of these $`P'_{ij}`$ on the smaller simple walls modulo raw linear forms. We can work over the reals for a lower bound on rational rank. In the patch for $i$ take an affine line with $`b_i h_v=s\gt0`$ fixed and $`a_i h_u`$ varying. Use one affine section based at $`y_0`$ of the two independent gap coordinates on the $t$ hyperplane. Take $s$ small enough for all tests below. For each $j$ evaluate twice the central value at $`js`$ minus the two neighbors at $`js\pm\epsilon`$, divided by $`\epsilon`$, with $`0\lt\epsilon\lt s/2`$. This vector of $D$ observations kills raw linear forms and sends the $D$ functions of group $i$ to the coordinate basis.

For an array in the kernel, the row of coefficients of group $i$ must therefore lie in the space contributed to its observations by all other groups, of dimension at most $`3(q-1)`$. These row constraints hold simultaneously. The kernel lies in the product of these spaces, of dimension at most $`3q(q-1)`$. The argument does not require independence between observations made on different walls. Because the surviving ratio outputs differ up to sign from physical columns by raw linear forms, density and (4) give

```math
      \rho\ \ge\ \text{value rank}\ \ge\ q(D-3(q-1))
                    \ \ge\ (1-2^{-\Omega(k)})g .
```

Indeed $`m/D=O(N^{-1/5})`$ and $`(N+mb)/(mD)=O(N^{-3/4})`$. This proves (1) for every residual that covers. The observations apply to the **new** side functions, with no claim that the old boundary span was preserved.

## Limits, controls and prior work

The unpruned case does give smaller coverage. At a simple smaller wall take a nonzero tight lift of its ray. At the stepped price $`c+\eta Ty`$ for sufficiently small $`\eta\gt0`$ it is tight with all full gaps nonnegative. Approach this price on the simple wall of that lift by adding a vanishing Hamming distance penalty. The full terminal there has a pair differing by a fixed nonzero multiple of the lift normal. Finiteness gives an attaining pair in the limit. Taking the step sufficiently small ensures both slopes were in the center face. The difference projects nontrivially. Width descends through strict bypasses and sums if necessary. This is the [direct transfer argument](../ac-charge-rank/transfer.md#why-a-projected-direction-survives). With no optional pruning we already have (1). After optional pruning we used coverage of the actual residual to prove a new incidence and rank statement.

The [sprint controls](../../../../SPRINT.md#three-controls-to-run-immediately) apply to the full cover. For the sum $P$ of **all** physical maximum polytopes once, exact subtraction gives $`P+C=Q+K`$ with $`Q=P\cap(P+C-e)`$. No cheap realization of $Q$ follows. Prescribed approximation can miss every generic wall of weight at least two. The proof needs exact zeros even at arbitrarily small positive margins. The argument charges shared comparisons once and works with multiple projected witnesses. The many terminals and their incidence sums are features of this example. No general necessity of separate terminals is inferred, particularly for a last maximum with shared suppliers. Exponentially many extraneous breaks are compatible with the finite proper-cut argument. Appending unused gates could destroy the irredundancy and full original rank assumptions.

The comparison is to [transfer](../ac-charge-rank/transfer.md), [folding](../ac-charge-rank/folding.md) and [direct survival](../ac-charge-rank/survival.md) at `c884a727c16f60abc1847e5d6f18caa3695ab425`, as author evidence. We use their record model, small-set independence, triple contacts, the two-comparison block and local dimension argument. Folding separates ordinary deletion from a particular change of coordinates. The direct example permits a small postprojection pruning. The new features here are simultaneous hits for **all** large representative sets, independent occurrence weights handling accidental contacts even from slack labels, and persistence of independent changes after the remaining choices of branches. [The incidence proof](incidence.md) includes the uniform estimates.

This does not give a verdict on any other ticket or a bound on the deficit for a true comparison minimum. The missing implication for the proposed growth argument is still a saving of $`M(k) f(k)/\sqrt k`$ with $`f(k)\to\infty`$ on at least one comparison minimum at each sufficiently large $k$. A further test should use a consequence of actual minimality beyond full original rank and simultaneous pruning irredundancy, or permit a stronger redesign. The claims here have written proofs and await independent verification.
