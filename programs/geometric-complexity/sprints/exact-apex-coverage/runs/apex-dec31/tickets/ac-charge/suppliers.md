# Sharp cost of the simultaneous stable supplier test

**Result.** Over **all** ordered histories in [winning.md](../../../../../parity-of-optimization/runs/parity-dec31/reports/winning.md), one physical union of $`O(k\log k)`$ newly strict winning maxima suffices, including the suppliers themselves. This order is necessary. If we charge the full ancestry through both inputs, even without requiring strictness, the sharp order is $`\Theta(k^2)`$ physical maxima. The latter upper bound includes additions as well.

These are minima of the specified charges, with the *whole* graph required to cover every generic simple apex wall. From any supplied full graph both upper bounds hold simultaneously after a polynomial-cost augmentation, with one assignment stable on **every** high chamber. The designated supplier at a step never needs the supplied graph as a predecessor. The supplied graph and the rest of the augmentation remain paid in full for $`L(k)`$. In particular the result makes no polynomial size claim for $`L(k)`$.

## Quantifiers and charges

Take [the exact graph model](../../../../SPRINT.md) and the [group prices](orders.md#statement). Words are subsets of the $k$ positions. Fix $`H_x=e-c_x`$ and $`X=\{w:H_x\cdot w\ge0\ \forall x\}`$. On every full closed chamber $T$ of the common wire fan on the high side use simultaneous identities

```math
 H_x\cdot w=\sum_i \lambda_{Tix} r_i(w),\qquad
 \lambda_{Tix}\ge0,\qquad w\in T,                                               \qquad (1)
```

where $`r_i`$ is the absolute input gap at physical maximum $i$. At a shared facet between high chambers require the set of words with positive coefficient at $i$ to agree whenever its gap stays positive in the facet's relative interior. The assignment must be fixed before the histories.

For each ordered sequence of disjoint nonempty groups use a chamber approaching the final price as $t$ tends to zero from above. This chamber contains every truncation for small positive $t$, by the first nonzero coefficient of each chosen comparison inequality. Once strict a comparison stays strict. Finitely many linear inequalities suffice, so the eventual statements also hold if the chamber was selected on a subsequence. At step $j$ fix the previous groups and one representative of each, say the least. Let $U$ be their union and $D$ their set of representatives. For any payload $a$ in the remaining positions let $`x(a)=D\cup a`$. At the current group $`b=A_j`$,

```math
 H_{x(a)}\cdot u_j=t^{j-1}(1-|a\cap b|)^2 .
```

Select any newly strict maxima whose positive coefficient sets together cover the payloads with $`|a\cap b|\ne 1`$. No singleton hit can occur in their sets. All newly strict rows together suffice by evaluating (1) at the last two truncations, starting at zero. Selection may use the whole history, with arbitrary overlap or multiple suppliers.

* **Winning charge.** Count the selected maxima and, from their winning inputs, follow winners at strict maxima and both inputs at ties and additions. Count only newly strict maxima reached.
* **Full ancestry.** Count the selected maxima and all maxima behind either input, on both branches of every predecessor. We also give a separate count including additions.

In each case count the union over steps and histories, once per physical label. Our upper bounds even work with the same prescription on every incident high chamber. The lower bounds allow all choices above.

## A lower bound on winning work

Here is the [partial assignment argument](../../../../../parity-of-optimization/runs/parity-dec31/reports/winning.md#completing-only-the-needed-choices) with the number of **actually selected names** in place of the size of the graph. This matters because a full graph may be arbitrarily large. Let $m$ be that number over all histories. We may assume $`m\le k^2`$ or the desired lower bound already holds.

At a fixed prefix with $n$ positions remaining and next group size $r$, choose for each possible next group $b$ one continuation and selection from the schedule with least step charge $`d_b`$. Use one simultaneous set of fair bits at all physical maxima, overriding the earlier forced choices. For each $b$ a fraction at least $`2^{-d_b}`$ of completions agree with every counted orientation. By induction the selected winning inputs then attain their true values. A common resolution gives a linear lower bound on a winning input and its competitor is convex. Consequently when the same supplier succeeds for two groups, the strict gap persists along their entire segment in $X$, in the same orientation.

Stability makes the supplier's positive set the same at those endpoints. Indeed one can perturb into the chosen chamber interiors, preserving strictness on the segment by the linear lower bound. Generic such segments cross only facets. More generally along a path in $X$ with a strictly positive gap the supports pass between incident high chambers. Cover the path by small balls preserving positivity, use nearby interior points in successive overlaps and traverse transverse segments inside each ball. The high chambers cover $X$ by closure. Thus at any point of the component a positively supported word has strictly positive reading by (1).

For a fixed completion the accepted groups and payloads therefore give at most $m$ rectangles covering all disjoint pairs and avoiding singleton intersections. If the groups shatter $h$ positions, restrict to a representative group for each trace on those positions and all payloads supported there. Each rectangle covers at most $`2^h`$ of the $`3^h`$ disjoint pairs by [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Hence $`(3/2)^h\le m`$. The elementary shattering bound gives at most

```math
 V=\sum_{0\le h\le k,\ (3/2)^h\le m}\binom kh
```

accepted groups. Indeed splitting off one coordinate counts a union with the same dimension bound and an intersection with the bound lowered by one, giving the binomial recurrence. Double counting yields $`\sum_b2^{-d_b}\le V`$. At every prefix some next group therefore costs at least $`\log_2\binom nr-\log_2 V`$ even with the most favorable continuation on the schedule.

Take $`r=\lceil(\log_2 k)^2\rceil`$ and $`l=\lfloor k/r\rfloor`$, choosing such a continuation group at each step. No new strictness repeats on one history. Since $`\log_2 V=O(\log^2 k)`$, the count is at least

```math
 \log_2\frac{k!}{(r!)^l(k-lr)!}-l\log_2 V
 = k\log_2 k-O(k\log\log k).
```

## A rank cost even when entire predecessor sets coincide

For any one history the number of full-ancestry maxima is at least $`\sum_j\binom{|A_j|}{2}`$. In particular the single group of all positions costs at least $`\binom k2`$. This uses stability and the full payload requirement, including multiple hits.

Fix any formal branch choices on the entire ancestral subgraph and take one input-difference row per maximum using those choices. On the common kernel of these rows, translation by $v$ changes every wire at every price by the evaluation of its fixed formal slope on $v$. This follows by induction since the two inputs of each maximum have equal increments. Every actual gap in this subgraph is invariant under these translations.

If the count were smaller, that kernel would contain a nonzero $v$ supported on pairs internal to the groups. Take the **last** group $`A_j`$ with a nonzero entry, orient the sign of $v$ to have a positive pair there, and write $`\nu(B)=\sum_{\{i,h\}\subseteq B}v_{ih}`$. Put

```math
 \rho=\min_{B\subseteq A_j,\ \nu(B)\gt0}\frac{(1-|B|)^2}{\nu(B)}\gt0 .
```

Move from $`u_j`$ to $`u_j+\rho t^{j-1}v`$. The endpoint remains in $X$ for all sufficiently small $t$. The contribution of group $j$ is nonnegative by the minimum. In each earlier group one hit has zero perturbation, and every other reading dominates its perturbation by the earlier power of $t$. Later entries of $v$ are zero. Convexity gives the entire segment.

At a minimizing $B$, the word $`D\cup B`$ has zero reading at the endpoint and is positively supported at some selected supplier at the start, since $`|B|\ge2`$. The supplier's gap is constant positive throughout, contradicting propagation. This proves the rank bound. If selections vary as $t$ shrinks, take a fixed selection on a subsequence first. The kernel argument uses full ancestry. A losing input can change without being traversed by the winning rule.

## One comparison per rank for all orders

Clip each single price to $`u_i=\max(0,y_i)`$ in this section. Denote the sorted clipped singles in descending order by $`z_1,\ldots,z_k`$. For one pair use $`u=u_i`$, $`v=u_h`$, $`f=y_{ih}`$ and define

```math
 q=|u-v|,\qquad F_m=(u+v-mq)_+,\qquad
 E_{ih}=|f+F_3|+F_3-F_4,\qquad E=\sum_{i\lt h}E_{ih}.
```

Since $`F_3-F_4=\min(q,F_3)`$, all terms are nonnegative. Install one maximum per rank $a$ with **signed** left-minus-right gap

```math
 b_a=z_a-16kE .                                                                \qquad (2)
```

The physical implementation below matters. On any ordered truncation $`E=0`$. Equal positive entries have internal price minus twice their value, while different positive entries are separated by a factor of at least four. Zero entries cause no error. At step $j$ use rank $`a=1+\sum_{h\lt j}|A_h|`$. Its comparison was tied at all earlier truncations and is now strict with $`b_a=t^{j-1}`$.

### Protecting a whole positive component

At any price with $`b_a\gt0`$ set $`z=z_a`$ and $`A=\{i:|u_i-z|\lt z/4\}`$. At least one index has single price $z$. Each member has $`|y_i-z|\le E`$. Indeed comparing to an index at $z$ gives $`F_3\ge z`$ even at the band boundary, so the minimum term forces $`|u_i-z|\le E`$. The boundary is impossible by $`16kE\lt z`$. In particular $A$ is constant along any path keeping the gap positive in this orientation.

For two members, $`F_3\ge2z-8E`$ implies $`y_{ih}\le-2z+9E`$. For one member and one nonmember, $`q\gt E`$ forces $`F_3\le E`$ and $`|y_{ih}|\le2E`$. Consequently on $X$

```math
 |x\cap A|\ne1\quad\Longrightarrow\quad H_x\cdot w\ge b_a.                    \qquad (3)
```

For zero hits the word augmented by an index priced at $z$ has base reading larger by at least $`z-2kE`$. For at least two hits the contribution of any one included member is at most $`z+E-2z+9E+2kE`$ by using one other member and bounding all further incident terms above by $2E$. Dropping that member gives the required comparison. These are inequalities between specified linear forms. There is no condition on scores outside $X$.

At the selected step $A$ is exactly $`A_j`$. Thus (3) ensures the entire positive component avoids every forbidden contact for a wrong-hit payload. Every one-hit payload has a contact at the tested truncation itself. In the [intrinsic test](../../../../../parity-of-optimization/runs/parity-dec31/reports/row-moments.md#one-supplier-at-a-time) the selected label therefore has disjoint-payload probability one.

### Putting the pairwise maxima on the losing branch

For each pair put

```math
 \begin{aligned}
 P_{ih}&=4\max\{f+4(u+v),\, f+6\max(u,v),\,6\max(u,v)\},\\[0pt]
 Q_{ih}&=2f+4q+|5u-3v|+|5v-3u|+12(u+v).
 \end{aligned}
```

Then $`2E_{ih}=P_{ih}-Q_{ih}`$. To see this, the maximum inside $`P_{ih}`$ equals $`(f+F_3)_++3q+3(u+v)`$. The two scaled absolute differences in $`Q_{ih}`$ sum to $`2\max(u+v,4q)=2F_4+8q`$ by nonnegativity. Substitution gives the identity.

Write $`P_*=\sum P_{ih}`$, $`Q_*=\sum Q_{ih}`$ over unordered distinct pairs. These are auxiliary scalars. $`P_*`$ uses ordinary positive wires. To realize $`Q_*`$, for a list $v$ let $`D(v)`$ sum the absolute differences over unordered pairs of **slots**, including separate slots with equal entries. In descending order it is a linear form with coefficient $`n+1-2i`$ at rank $i$ for a list of length $n$. With $u$ now the list of clipped singles and concatenation denoted by $`\sqcup`$,

```math
 Q_*=2\sum_{i\lt h} y_{ih}
     +D(5u\sqcup3u)-4D(u)+(12(k-1)-2)\sum_i u_i .
```

Indeed the two within-list contributions are $`8D(u)`$ in total and equal-index cross pairs contribute $`2\sum_i u_i`$. Use the signed two-wire implementation in [orders.md](orders.md#physical-contacts-and-predecessors) for the sorts and signed sums. A min uses negation and a maximum. Two comparison networks of sizes $`O(k\log k)`$ suffice by the [AKS theorem](https://doi.org/10.1007/BF02579338). Write $`Q_*=Q^+-Q^-`$ and $`z_a=z_a^+-z_a^-`$ for the two ordinary slots. Compare

```math
 W_a=z_a^++8k Q^+,\qquad L_a=z_a^-+8k(Q^-+P_*).
```

Both slots are physical wires and their difference is (2). Only the **losing** input $`L_a`$ needs the pairwise maxima of $`P_*`$ at the selected step. Thus every selected winning trace lies in the same set of $`O(k\log k)`$ physical maxima over **all** orders, including all multiple uses, both branches of internal ties and all $k$ suppliers. Adding the losing branches costs $`O(k^2)`$ maxima total. The sum of the pair fields uses $`O(k^2)`$ additions. Scalar multiples use binary addition chains, so even counting all gates in the full ancestry costs $`O(k^2)`$. For two orders of equal group sizes the selected physical label at each position and its **entire** predecessor subgraph coincide. Its winning branch at that position is always $`W_a`$. The subset of newly strict predecessors may vary, subject to the one union bound above.

## Reserving these coefficients under global stability

Adjoin the price comparisons just described to any full graph. Call this the old graph for the rest of the proof. On its high chambers give each rank label coefficient $`1/(2k)`$ for word $x$ if $`b_a\gt0`$ in the interior and $`|x\cap A|\ne1`$ there. Give it zero otherwise. The remaining functions on $X$ are

```math
 f_x(w)=H_x\cdot w-\frac{1}{2k}
   \sum_{\substack{a:\ b_a(w)\gt0\\ |x\cap A(a,w)|\ne1}} b_a(w).
```

By (3) they are at least $`(H_x\cdot w)/2`$. Each is continuous on $X$. Membership can change only where the corresponding term vanishes, since the band boundary is impossible at positive gap. The reserved supports are stable wherever the physical absolute gap stays positive, including the opposite orientation where both supports are empty. Each $`f_x`$ is a linear form on each closed high chamber, since comparison signs are fixed in its interior.

Here are details verifying that the [published stabilization proof](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/stability.md) works for these residuals. It is important that they agree across old faces. Extending arbitrary unrelated chamber identities would not justify the conclusion.

1. With $g$ old maxima, a full high chamber is defined by the $g$ comparison inequalities from its trace. Indeed they force attainment by induction. Conversely the slopes of all wires must attain throughout that chamber. Every chamber meeting the interior of $X$ in its interior lies in $X$, since a crossing would miss an open simple wall patch. The closed high chambers cover $X$. By polyhedral cone duality represent each $`f_x`$ there by a nonnegative linear combination of the old gaps $`r_i`$, with coefficients $`\alpha_i`$ depending on chamber and word, zero on identically zero gaps.
2. Choose a common integer $K$ so that for a price $w$ in two closed high chambers and a nonempty upper group $S$ with $`\min_{i\in S} r_i(w)\gt K\max_{i\notin S}r_i(w)`$, some price in that intersection has positive gaps **exactly** on $S$. Use zero for an empty maximum. For example with $s_0$ old gates, $`D_0=2^{s_0+1}`$, take $`K=1+gN!D_0^N`$. The intersection is pointed since the $`H_x`$ span, by empty, singleton and two-element words. Its integral primitive rays have coordinates bounded by $`(N-1)!D_0^{N-1}`$ by cofactors of active rows. The old gaps there are integers between zero and $`N!D_0^N`$. If a fixed upper row had no positive ray avoiding all outside rows, its gap would be at most $`N!D_0^N`$ times the sum of outside gaps on every ray, contradicting separation at $w$. Sum one such ray for each upper row. At that common price $v$, positivity of $`\sum_{i\in S}\alpha_i`$ is equivalent to $`f_x(v)\gt0`$ on **both** chambers.
3. Sort old gaps increasingly as $`y_1,\ldots,y_g`$, now local notation, and put $`y_0=0`$. Use the following auxiliary quantities with $`M=2g(K+1)^g`$.

```math
 \begin{aligned}
 d_j&=(y_j-Ky_{j-1})_+,& c_{ji}&=\min(d_j,(r_i-Ky_{j-1})_+),\\[0pt]
 p_i&=2g r_i-\sum_j c_{ji},&
 F_{ji}&=\min(p_i,Md_j),\qquad G_{ji}=Md_j-F_{ji}.
 \end{aligned}
```

Install dedicated comparisons of the slots of each nonnegative $`F_{ji},G_{ji}`$. All other new comparisons get zero coefficients. The polynomial bit lengths of $K,M$ suffice for polynomially many physical additions. On a refined chamber take $`S_j`$ to be the old labels at or above $`y_j`$ for $`d_j`$ positive in the interior, empty otherwise. Then $`c_{ji}=\mathbf1_{\{i\in S_j\}}d_j`$ and $`g r_i\le p_i\le2g r_i`$. For each positive old gap at rank $h$ there exists $`j(i)\le h`$ with $`i\in S_{j(i)}`$ and $`F_{j(i),i}=p_i`$. In fact $`y_h\le(K+1)^h\max_{j\le h}d_j`$ by induction. Choose the maximizing $j$ at an interior point. The comparison forming the minimum ensures the needed weak inequality throughout the chamber.

4. Give both dedicated rows at $`j,i`$ coefficient $`(\sum_{h\in S_j}\alpha_h)/(2g^2 M)`$. Add $`\alpha_i/(2g)`$ at $`F_{j(i),i}`$ for each positive old gap. Ignore identically zero gaps. The equal portions reconstruct $`\sum_i\alpha_i\sum_j c_{ji}/(2g)`$ and the extra portions reconstruct $`\sum_i\alpha_i p_i/(2g)`$, totaling $`f_x`$. A positive extra coefficient already implies a positive equal portion. Across any link with a positive dedicated gap, $`d_j`$ stays positive, hence the same upper group is separated. Step 2 proves stability there. The reserved labels keep their earlier coefficients. This gives (1) globally, with all additions, maxima, shared and bypassed gates charged once in the full graph.

At every step the designated rank is therefore a valid single supplier. This holds on every approaching high chamber by the strict sign and fixed group at the tested price. None of the new stabilization comparisons feeds back into those rank labels. This proves both upper bounds.

## Scope, checks and prior work

The proof uses the [exact controls](orders.md#exactness-controls-and-attribution) with earlier paths pinned at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. One can first apply the two-copy relabeling there and then this augmentation. Original witnesses, including a shared last switch, persist as physical gates. The new sums and additional witnesses all count for the total size. The $y$-only rank labels cannot witness a generic simple apex wall themselves. Retaining a full graph is essential, however small the margin. An approximation or a graph passing only the ordered tests is insufficient. Extraneous height breaks in a supplied graph can enter the residual stabilization but do not enter the reserved labels.

The component test in [row-moments.md](../../../../../parity-of-optimization/runs/parity-dec31/reports/row-moments.md#adverse-test-on-entire-positive-components) already uses adding or removing one member to certify a strict reading. The new parts here are the common error with a cheap winning slot, reserving its supports while stabilizing all residuals, and the joint cost bounds. The lower estimate for winning work is the published method restricted to actually selected names. The academic search described in [orders.md](orders.md#exactness-controls-and-attribution) also checked Kaibel and Weltge, [journal DOI](https://doi.org/10.1007/s00454-014-9655-9) and arXiv 1307.3543, including the 30 December OpenAlex citation snapshot. The CS graph listed no outgoing references for that paper. Editions and all related citations have not been exhaustively compared. No priority or independent confirmation is claimed.

[Lean](Suppliers.lean) checks nonnegativity, the pair identity, the member, internal and external pair estimates. All ten axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](suppliers.py) imports [transport.py](transport.py) for the group fixtures. It builds the auxiliary gates with insertion comparisons on five positions, checks 400 additional signed prices and signed perturbations of the 1,081 histories, and counts 56,135 visits but 65 distinct charged maxima over 3,601 steps. The graph has 647 gates including 95 maxima. All 30 pair-specific maxima lie outside the relevant winning ancestry. These finite checks do not implement a full cover. Stabilization, the counts, graph transfer and asymptotic work are written arguments.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge
python3 -B "$d/suppliers.py"
node graph/github_math.cjs "$d/suppliers.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Suppliers.lean")
```
