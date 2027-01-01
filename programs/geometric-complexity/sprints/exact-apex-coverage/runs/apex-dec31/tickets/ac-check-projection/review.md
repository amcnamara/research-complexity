# Independent review of wall rank after projection and pruning

**Confirmed jointly.** For every sufficiently large $k$, one graph satisfies all three requirements with $`N=2^k`$.

| Test | Verdict |
|---|---|
| Exact coverage and simultaneous pruning on the original prices | Every simple wall is covered. No cheaper pruning covers the whole family. |
| Original rank | Every admissible stacked table has rational rank $g$ modulo the stacked raw inputs. The two readings matter here. |
| Projected rank | After any allowed exposure, common map and simultaneous pruning that still covers, values alone have rank at least $`(1-2^{-\Omega(k)})g`$ on every dense wall sample, uniformly for $`k-\lceil\sqrt k\rceil\le n\le k`$. |

The physical count is $`g\sim N^{9/5}`$ maxima and $`O(Nk^2+N^{21/20}k^6+N^{9/5}k)`$ additions. This is a statement about pruning a supplied graph. It gives no conclusion about a minimum or a redesign.

**Scope and independence.** I checked `ac-escape-pruned-rank` at `c934d1e0d30bc7d91e5072061d61d592fdf33ef9` under the signed reuse obligation. The pin covers all six evidence files and the result record. I had previously reviewed `ac-check` and knew the support model, selector face restriction, slope count and sprint context. I had no prior sight of this construction or proof. Before reading it I froze tests of projection with collapsed fibers versus a tight subcube, oblique collisions, joint redirection and nearly equal readings on ties. The [independent controls](stress.md) exhibit both a collapse when incidence hypotheses are dropped and a case consuming the whole allowance of three dimensions per other group.

## The physical graph and the original table

I used [the graph and original claims](https://github.com/amcnamara/research-complexity/blob/c934d1e0d30bc7d91e5072061d61d592fdf33ef9/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-escape-pruned-rank/pruned-rank.md#L23-L100) with the following checks. Put $`D=N`$, $`m=\lceil N^{4/5}\rceil`$. Each group has two disjoint nonempty sides. Use the ticket normals $`H_z=(1,-p(z))`$ and gaps $`h_z=H_z\cdot w`$. A leaf is a positive integer multiple of its gap. In each pair the signed block is

```math
 B(x,y)=4(x+y)-|x-3y|-|y-3x|.
```

Resolving both signs in any order gives $`8x,8y,2(x+y),6(x+y)`$. Thus on nonnegative gaps even arbitrarily fixed signs preserve nonnegativity and strict positivity when both gaps are positive. With both signs free, near $`x=0,y\gt0`$ the block is $8x$. At the opposite contact it is $8y$. The signs needed for the two zeros are unique and opposite.

Represent the negative quantities by a physical wire minus a raw linear shift. For two such slots $`U-L,V-M`$, the physical maximum has inputs $`U+M,V+L`$ and shift $`L+M`$. Bypassing it in either direction gives exactly the corresponding signed choice. This also realizes the absolute values after shifting both opposite rows. No shift depends on a nonlinear wire. Thus the side minima $`f_i,g_i`$, the $D$ comparisons per group at ratios $`1\le j\le D`$ giving $`P_{ij}=\min(f_i,jg_i)`$ and the terminal comparisons

```math
  \max\left(0,-h_z-\sum_{i:z\in G_i}\sum_{j=1}^D P_{ij}\right)
```

use only the allowed operations. Here a supplier is any comparison before the terminals. A side of size $s$ uses $`2\lfloor s/2\rfloor`$ sign comparisons and $`\lceil s/2\rceil-1`$ joins. The shared ratio sum is formed once per group. Each of the $N$ full labels has one terminal and the graph has no designated output. With group size at most $`b=O(N^{1/4})`$, there are $`mD+O(N+mb)`$ comparisons. Building raw gap slots costs $`O(Nk^2)`$, weighting occurrences and combining side slots costs $`O(mbk^6)`$, forming and adding ratio slots costs $`O(mDk)`$, and the terminal accumulations cost $`O(N+mb)`$. Integer multipliers use repeated doublings and additions. The incidence count is paid once per use of a group sum, even with overlapping groups.

On a simple $z$ wall every incident unpruned ratio locally equals a positive multiple of $`h_z`$. Only the unique zero path matters and it has strict choices along it. The terminal has a genuine slope difference, including a nonzero height component. Thus coverage holds and distinct readings are available even where unrelated comparisons tie.

For an arbitrary simultaneous pruning, each possible nonterminal dividing row involves two to four distinct labels with nonzero coefficients. No such row lies on the line of one gap. Indeed [SmallSupport.lean](SmallSupport.lean) proves that vanishing total, bit and distinct-pair coefficient sums on a nonempty support require at least eight words. Splitting at a varying bit leaves two nonempty slices with zero mass and zero bit sums, and splitting each again gives four nonempty zero-mass sets. Each needs at least two terms.

Consequently a relatively open part of each simple wall avoids every supplier cut, including cuts after the changes. Generic prices for the remaining graph are dense there, since the excluded equalities form only a finite union of proper hyperplanes in the wall. The first nonpoint face at such a price must be the terminal for that very label. Every incident penalty must be zero. At opposite walls the opposing side is strictly positive under **any** bypasses. Both arms of each ratio are therefore needed. Continuing down the tree using a label from each child forces each join, and the two unique sign patterns force both maxima per pair. All terminals and maxima survive. After trimming sums outside the comparison ancestries, all remaining additions are required dependencies.

On a dense sample of each original wall there is a point avoiding all supplier cuts. Only that wall's terminal can have differing readings there. Consistency per physical gate and subtraction of the two rows force its coefficient to vanish in any relation, however small the nonzero difference. Terminal values alone would vanish modulo shifts. Supplier value relations extend by continuity to every simple wall.

To check those relations, remove coefficients in reverse dependency order. At a join or ratio comparison take a leaf $u$ from one arm and a leaf $v$ from the other. For a sign comparison take its two leaves. Pick $t$ outside every group meeting either leaf, excluding at most $`2\Delta b=o(N)`$ words for the incidence limit $`\Delta`$ below. A triple contact with all other gaps positive exists. Two coordinates separate the three words. Flip bits so the omitted pattern is $11$, penalize that pattern by their product, and add squares of errors of affine interpolants for the remaining bits at the other three patterns. This gives a quadratic gap, with an open set of such contacts in the common annihilator.

Any cut involving a fourth label can be avoided there by independence on at most seven words. Cuts left on the nearby simple $t$ wall use just $u,v$. Within a group these arise either at two distinct sign ratios, at the first common join or at the distinct ratios between sides. The other leaves have positive gaps. Across groups the weights separate cuts on the same pair. The two gaps vary independently on this wall. Crossing only the chosen cut forces the coefficient to be zero since all descendants have already been removed. This gives independence of all comparison columns modulo raw inputs. Every other wire is in their span with the raw columns, including its readings, so the rank is exactly $g$.

## Uniform choice before the map or the pruning

I checked [the incidence estimates](https://github.com/amcnamara/research-complexity/blob/c934d1e0d30bc7d91e5072061d61d592fdf33ef9/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-escape-pruned-rank/incidence.md) with the **stronger** threshold in [the wall count](https://github.com/amcnamara/research-complexity/blob/c934d1e0d30bc7d91e5072061d61d592fdf33ef9/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-escape-pruned-rank/pruned-rank.md#L125-L147). Write $`A=T^\top`$, $`v_z=AH_z`$, and $`I_z`$ for the support of a nonzero image expressible on at most three smaller normals, empty otherwise. This includes slack labels in the accounting. Short representations are unique by independence on at most six words. At most $`3N^{19/20}`$ smaller labels occur more than $`N^{1/20}`$ times. Call the rest light.

Memberships in all spans of size at most three, including the zero space, are determined by vanishing of $`2^{O(k)}`$ fixed linear forms on the $`d=D_kD_n=O(k^4)`$ map entries. A basis of the vanishing forms determines the entire pattern, giving $`2^{O(k^5)}`$ possibilities. This controls maps chosen after the graph. The cone equality forces surjectivity because the empty word, singletons and pairs span the smaller space. The full words killed by $A$ span at most $`D_k-D_n=O(k^{3/2})`$ dimensions in their normal vectors. Realizing all patterns on $r$ bits would require $`D_r`$ dimensions. Hence $`r=O(k^{3/4})`$. Splitting at the last bit preserves the shattering bound on the union of the two slices and lowers it by one on their intersection. Adding their sizes and using Pascal’s identity bounds the number of killed words by $`\sum_{j\le O(k^{3/4})}\binom{k}{j}=2^{o(k)}`$.

Choose each membership independently by group and word, with probability $`\pi=N^{-3/4}`$ for each of the two exclusive sides. Put $`h=\lceil mN^{-1/100}\rceil`$, $`h_0=\lceil N^{3/5}\rceil`$ and $`J=2^{k-\lceil\sqrt k\rceil-1}`$. I get the following failure estimates.

* Size and degree caps $`b=\lceil4N\pi\rceil`$, $`\Delta=\lceil4m\pi\rceil`$ are twice the respective means before rounding. For mean $`\mu`$ the upper tail is at most $`(e/4)^\mu`$ by bounding $`\mathbb E[2^X]`$. These tails and the empty-side probability survive a union bound since even $`m\pi`$ grows as $`N^{1/20}`$.
* For a side to miss a set of at least $J$ words in $h$ groups costs at most $`2^{1+N+m}\exp(-\pi Jh)`$ after union. The exponent $`\pi Jh=N^{1.04-o(1)}`$ dominates the subset count. The representatives can thus depend on every subsequent choice.
* For a fixed pattern, the chance of a shared light entry within a group is at most $`3N^{1+1/20}(2\pi)^2`$. At $`h_0`$ groups the binomial union bound gives $`(O(N^{-1/4}))^{h_0}`$.
* For repeated pairs of distinct light singleton supports, separate group names by a bit and reveal one half. With the revealed sizes bounded, at most $`mb^2`$ ordered pairs are present. Each unrevealed group hits one with probability at most $`mb^2 N^{2/20}(2\pi)^2=O(N^{-1/10})`$. These trials are conditionally independent. At $h$ hits their tail is $`(O(N^{-9/100}))^h`$. This conditions only on the revealed half. Counting both orientations and all bits excludes at most $`2\lceil\log_2 m\rceil h`$ groups.

Both pattern-dependent tails absorb all sizes and patterns. A bound of $h$ groups for shared entries alone would be insufficient for the later wall count, since $`bh`$ can exceed $N$.

Next fix these groups. Every formal dividing row before the terminals is on a prelisted support of size two to four. A join selects one expression from each subtree and a ratio scales one by $j$. Thus there are polynomially many rows in $N$ per group even with joint bypasses. Choose each occurrence weight independently and uniformly in $`[1,2^{k^6}]\cap\mathbb Z`$. For unwanted alignment with a smaller normal, specify the row, the normal and one term outside its line. Some coordinate minus the corresponding multiple of the first detects this term and kills that line. This gives a linear equation on the common map.

If this happens in $d+1$ different groups, one equation is in the span of the others. Its distinguished weight coefficient, itself a linear form, lies outside that span by evaluation at the map. Conditional on all other weights, at most one value gives that membership, even allowing a different map for every weight. This uses separate occurrences even when groups overlap. A union over the dependent index and all specifications costs $`2^{O(k^5)}2^{-k^6}=o(1)`$. Likewise a proportional pair of rows with the same two-word support across two groups fixes one weight. The polynomial number of such pairs is harmless. This verifies simultaneous existence with no randomness at a price.

## What a simultaneous pruning can still supply

For [the projected argument](https://github.com/amcnamara/research-complexity/blob/c934d1e0d30bc7d91e5072061d61d592fdf33ef9/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-escape-pruned-rank/pruned-rank.md#L102-L187) fix any center $c$ with nonnegative gaps and a single rational map $T$ whose transpose sends the cone of tight normals onto the smaller normal cone. A label is tight when $`h_z(c)=0`$. A smaller simple wall exposes exactly its ray in the cone of normals. Each ray therefore has a nonzero tight lift by cone equality. At the center all branch expressions contributing to a zero supplier are nonnegative sums of gaps, so attaining expressions there use only tight labels. Each tight image lies in the smaller cone. Slack images can be arbitrary.

Strict bypasses remove losing expressions. Optional bypasses can further restrict each surviving list. A block is the lower envelope of the sign choices still allowed. At a join take the union of the two lists or the chosen list. Repeated use of the same side in a positive multiple just scales its minimum. This description gives the actual new functions, with nonempty lists at every retained dependency. Every incident penalty of an originally tight label was zero at the center, so each surviving expression for it uses only tight labels. In particular all penalties of a retained terminal are nonnegative on the smaller high cone. A slack terminal has already lost its comparison.

Without optional pruning, a tight representative $`v_z=\lambda H_x`$, $`\lambda\gt0`$, still has in each incident ratio list a positive multiple of $`v_z`$ from the original pure leaf choice. This choice attained zero at the center. Hence on the simple $x$ wall each penalty vanishes. The signed terminal's second arm contains an attaining slope differing from its zero arm by a nonzero multiple of $`H_x`$ because its own gap contributes $`\lambda`$ and the chosen penalties add with the same sign. The physical shift translates both slopes together. This gives coverage directly. With further pruning I assume coverage of the actual residual, as required.

To test whether accidental switches can serve most smaller walls, omit the following labels.

| Reason | Bound on labels omitted |
|---|---|
| Not light | $`3N^{19/20}`$ |
| A nonzero dividing direction of an exceptional group in the weight bound | $`O(k^4b^2)`$ |
| Singleton support in a group with a zero image | $`2^{o(k)}\Delta b`$ |
| Shared light entry inside a group | $`3bh_0`$ |

The second row counts spans, avoiding a factor $D$. In one group there are $`O(b)`$ projected basic expressions, and a comparison lies in the span of two, with leaf spans also included for the signs. Each such plane contains at most two smaller word lines. The third row includes zeros among slack labels. The last row is $`O(N^{17/20})`$. The total is $`o(2^n)`$ uniformly.

On each remaining wall take a generic point avoiding proper cuts of the residual. The earliest nonpoint comparison has point predecessors and a nonzero dividing vector parallel to that wall's normal. In a nonexceptional supplier group all participating images must be on its line. A zero among them would trigger the third exclusion. Otherwise at least two members share the same light singleton support. Thus the comparison is a terminal.

At that tie its gap and every incident penalty vanish separately. A zero-image terminal would need a nonzero participating vector in some attaining penalty expression for the two slopes to differ. By nonnegativity that vector is on the wall ray, giving a singleton support in a group with the zero label. So each remaining wall supplies a retained terminal with a nonzero lift on its ray. Choose one per wall. The resulting set $E$ has distinct full labels and size at least $`2^{n-1}\ge J`$. No fixed terminal has been assumed to cover an entire projected wall.

Keep groups hit by $E$ on both sides with no zero image, no shared light entry and no repeated light singleton pair. Their count $q$ satisfies

```math
 m-q\le 2h+2^{o(k)}\Delta+h_0+2\lceil\log_2 m\rceil h.
```

Choose representatives with projected labels $u,v$ on the two sides of such a group. Both sides were zero at the center. On the first contact every surviving expression on the opposite side is positive. Otherwise a nonzero member there would share $u$. The reverse holds at the second contact. Since every ratio must vanish at both, neither fixed redirection works for **any** ratio. Discarding it is impossible because the terminal additions require it. Each new side list must contain a positive multiple of its own representative gap.

## Rank of the changed functions

For a retained group $i$, choose a third light label $t$ outside all support entries in groups meeting $u$ or $v$ in any support. The extra cost is at most $`6N^{1/20}\Delta b=O(N^{7/20})`$ labels. At a triple contact a nonzero tight image vanishes precisely when its small support is nonempty and contained in the triple. A conic expansion proves necessity, and uniqueness of the short expression rules out spurious supports.

Among the **tight** members of $i$, only the chosen two can vanish there. Slack members cannot occur in the surviving lists of these two sides, which were zero at the center. Thus near the contact on the positive part of the simple $t$ wall the new side functions are $`a_i h_u,b_i h_v`$ with positive constants. Use the least coefficient among vanishing forms on each side. Every form strictly positive at the contact stays above the chosen form in a sufficiently small patch. In any other counted group, zeros on both sides would require two disjoint nonempty supports inside the triple. The choice of $t$ rules out its presence together with either other label. This leaves the forbidden repeated singleton pair. Hence at most one ratio ties in that group at the contact.

Here is my independent dimension check. Test the $D$ ratios of group $i$ on a line with $`b_i h_v=s\gt0`$ fixed and $`a_i h_u`$ varying. Use a linear section of the two gap coordinates in the $t$ hyperplane translated to the triple. All probes at $`js,js\pm\epsilon`$ fit in the patch for sufficiently small $s$ and $`0\lt\epsilon\lt s/2`$. Twice the middle minus the neighbors divided by $`\epsilon`$ kills every raw linear column and returns the coordinate vectors for this group. Shrink the patch for the finitely many strict choices of other counted groups. Each of their ratio columns then equals a multiple of one side or the single potentially tied ratio, modulo raw shifts. The [oblique control](stress.md) realizes three independent contributions.

Map the real column space modulo linear inputs into $q$ blocks of $D$ observations. For each ordered pair of distinct groups adjoin three vectors supported in the observing block, spanning the contributions from the other group. Subtracting these contributions from a tested column recovers each coordinate vector of the full observation space. Thus, writing $r$ for the real quotient rank,

```math
 qD\le r+3q(q-1),\qquad
 r\ge (1-2^{-\Omega(k)})g .
```

Indeed $`(m-q)/m=O(kN^{-1/100})`$, $`m/D=O(N^{-1/5})`$ and $`(g-mD)/(mD)=O(N^{-3/4})`$. No independence between observing blocks is required. Signed ratios differ from physical columns by sign and a raw linear form. Continuity extends any dense-sample relation to all probe locations. Real independence modulo all linear inputs implies rational independence modulo the supplied raw columns. This proves the bound after pruning without identifying old and new value spans.

## Verification boundary

[Replay](replay.py) with `python3 -B replay.py` in this ticket directory, with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` built in the adjacent math checkout. I verified all seven file digests from Git. The parent fixtures reproduced $59157$ masks, $196$ double contacts and $3528$ centered differences. The nine parent axiom reports and three new reports use only `propext`, `Classical.choice` and `Quot.sound`.

The parent's formal results check the adaptive weight count and local contact implications. [SmallSupport.lean](SmallSupport.lean) checks the dependence bound. [ProbeRank.lean](ProbeRank.lean) checks the scalar probe and the global dimension inequality assuming the stated diagonal and other-group observations. The graph realization, probability estimates and union bounds, geometric premises, original table argument and asymptotic comparisons are written proofs. The [finite tests](stress.md) are diagnostics. Scope is limited to the pinned statement. I made no independent priority determination or assessment of other tickets.
