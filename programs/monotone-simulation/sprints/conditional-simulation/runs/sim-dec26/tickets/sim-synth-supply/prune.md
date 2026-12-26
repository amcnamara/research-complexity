# How much random erasure an ordinary redesign can tolerate

Use [the orders and populations](mark.md#orders-and-populations) and [the actual TABLE experiment](mark.md#the-response-required) with erasure rate $\alpha$. Take logs to base two. Assume only eventual ordinary HC size $`n^A`$ on native edge length $n$. I obtain a polynomial **exact** physical circuit and one menu, fixed before the old family and challenge, with the following guarantees.

1. For every fixed $`C_0\gt0`$, if
```math
 \alpha s\le C_0(\log v)^3,\qquad
 s=\lfloor\sqrt{t}\rfloor=\Theta(v^{1/4}),
 \qquad (27)
```
the mean on **every** tested invariant family is at least $`v^{-O_{C_0}(1)}`$ for **every fixed** challenge of size at most $`2G`$, including the empty one. This extends to independent challenge distributions. The success set can vary with the challenge.
2. On one qualifying planted family, the mean for every fixed challenge at TABLE's original $`\alpha=2^{-G}`$ is at least $`a/r-o(1)`$. One graph-dependent challenge of size $G$ defeats this same circuit on almost every word even with new polynomial menus and polynomially many old vertex relabellings. A further redesign covers that plant for **all** such challenges on each word.

Neither result supplies [the empty-challenge hypothesis (13)](copies.md) at that higher erasure rate across all tested families. In fact exactness prevents this by [(21)–(23)](copies.md#a-single-later-false-layer-rules-out-the-mean). This separates the limitation of exact redesign from the last control's limitation of a particular circuit.

## Counting the exceptional vertices at the required density

Use [the description count (14)–(18)](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/weight.md#counting-bad-descriptions). Here are the roles. In the intrinsic core $C$ the set $A_0$ of degree at least $`k-1`$ has size $`k+s`$. Let $`R=C\setminus A_0`$. Choose any $p$ universal padding vertices and a $k$-clique $T$ containing them. Let $`L_1`$ be the $l$ nonpadding members of $T$ and $`B_0=A_0\setminus T`$ the $s$ extras. Each missing edge in $`A_0`$ touches $`B_0`$. Let $e$ be the number of missing pairs inside $`B_0`$, $`d_i`$ their degree at $i$ and $`a_i`$ the number missing from $i$ to $`L_1`$. Then $`d_i+a_i\le s`$. Put
```math
 b=\lceil1000\sqrt s/\log s\rceil,\quad
 M_0=e+\sum_{i\in B_0}a_i,\qquad
 D_1=\binom t2-\binom{l+s}2 .
 \qquad (28)
```
The panel has $`M_0-s`$ edges touching $R$, excluding mandatory padding links. For fixed roles the multiplicity of a fixed internal missing graph and row counts is proportional to $`\prod_i\binom l{a_i}F(M_0-s)`$, where $`\binom{D_1}j/2\le F(j)\le\binom{D_1}j`$ for $`0\le j\le s^2`$, and $F$ vanishes for negative arguments. These are the earlier counts under the residual degree cap, with a common exterior factor. The mode and union bound giving the lower estimate also show that some vertex of $R$ has degree above $`p+l/2`$ in $C$ on at most an $`\exp(-\Omega(t))`$ fraction. Indeed $`j=O(t)`$ out of $`\Theta(t^2)`$ positions, and only $`t-1`$ can touch one vertex.

Outside a fraction at most $`2^{-2s^{3/2}}`$ of **distinct graphs** in $W$, there exists a description satisfying the residual degree bound just given and the following three conditions.

* Fewer than $b$ extras have $`a_i+d_i\lt 3s/4`$.
* Fewer than $b$ members of $T$ have more than $`s/4`$ nonneighbors in $`A_0`$.
* Fewer than $b$ extras have $`d_i\ge s/8`$.

For the first, conditional on all other counts and the missing graph inside $`B_0`$, the probability for any one row is at most $`2(s+1)(s/(l-s))^{s/4}`$ by raising its count to $`s-d_i`$. Condition successively for any $b$ rows. For the second, given the counts the missing neighborhoods in $`L_1`$ are independent uniform subsets of their indicated sizes. The probability for any $b$ specified vertices is at most $`2^{bs}(s/l)^{bs/4}`$, by choosing the missing incidences and sampling without replacement. Sum over the at most $`v^b`$ choices in each case. As $`l\sim s^2/2`$, each bound is $`2^{-(1/4-o(1))bs\log s}`$, including for growing $b$.

For the third, erase the internal missing graph from the description and replace each row count by $`a_i+d_i`$. These counts are feasible. The new missing total is $`M_0+e\le s^2`$ and the completion weight loses at most a factor two since the binomial counts are increasing throughout this range. For each fixed internal graph the vector map is injective. The ratio of old to new row weights is at most $`(s/(l-s))^{2e}`$. If $b$ internal degrees are at least $`s/8`$, then $`e\ge bs/16`$. Comparing with all descriptions having no internal missing pairs gives a fraction at most
```math
 2\sum_{j\ge bs/16}\binom{\binom s2}j
       \left(\frac{s}{l-s}\right)^{2j}
 \le 2\sum_{j\ge bs/16}(C_1/j)^j
 \le 2^{-(3/32-o(1))bs\log s}
 \qquad (29)
```
for an absolute $`C_1`$. The first two estimates with fixed bound one in place of $b$ also give that a $`1-o(1)`$ fraction of descriptions have **no** exceptional row or column of those two kinds. In those descriptions $T$ is recovered by cutting the missing degrees at half $s$. The core and $`A_0`$ are intrinsic. There are only $`O(s^2/|R|)=O(1)`$ universal vertices beyond the required $p$, since each costs $`|R|`$ residual links. Thus there are at most $`v^{O(1)}`$ such descriptions per graph. The total description count is at most polynomial times the graph count. This absorbs the change to distinct graphs at the claimed exponent, by (28)–(29). Conditioning on any tested $U$ loses at most $`2^{s^{3/2}}`$.

## The circuit and its honest behavior

Use the fixed outside of TABLE. On each data group use $`H_i`$ for at least $`d+1`$ positive rails and $`Z_i`$ for at least $d$ negative rails. These are complementary on genuine bits and always disjoint after suppressions. On a compatible copy at weight $a$, the first vector is exactly the old word. A zero has its $`Z_i`$ mark precisely when outside the erasure or fixed genuinely in the guessed set $J$. Use all $r$ high guesses and $`J=\varnothing`$ for the positive conclusions.

A paired cut tests a count at least $j$ by the supporting flags and its opposite by the complementary flags reaching at least the total minus $j$ plus one. Require one mark per vertex, which forces the true partition on any passing branch. For example to count missing neighbors in a previously marked set, count a member other than the tested vertex with $`Z_i`$. The opposite evidence on that position is equality with the tested vertex, nonmembership, or $`H_i`$. There are $v$ positions including the diagonal. For present degrees interchange the two edge marks. Restrict later cuts to the intended vertices and mark the rest outside. These are all positive gates on the signed rails.

1. Recover $C$ by the degree cutoff $p$ and then select $`A_0`$ within it by internal degree at least $`p+\lceil3l/4\rceil`$. The latter cutoff is valid on the good descriptions since $`k-1=p+l-1`$ and residual degrees are at most $`p+l/2`$.
2. Inside $`A_0`$ take the low side $D$ of a **missing** degree cut $`j_1\in[3s/8,s/2]`$. Keep the subset $`A_1`$ of $`A_0`$ with fewer than $`j_2`$ missing neighbors in $D$, where $`j_2\in[s/4,3s/8]`$. OR over all integer pairs of cuts, with later tests on each branch.
3. Let $`A_2`$ consist of vertices of $`A_1`$ with at most $`2b`$ missing neighbors there. On all pairs inside $`A_2`$ require $`H_i\vee Z_i`$. Pass the induced graph on $`A_2`$, isolating all other vertices, to one ordinary old HC circuit on two rails. Positive and negative inputs use respectively membership of both ends AND $`H_i`$, and the OR of either outside mark or $`Z_i`$. Dualizing internal gates costs at most a factor two. On a passing branch the signs are genuine and any resulting clique exists in the original threshold word.

Require the fixed outside for these branches using both signs off the varying layout coordinates. For exactness everywhere, OR in an ordinary physical HC copy, also in two-rail form, guarded by $`\bigwedge_i(H_i\vee Z_i)`$. This guard holds on every genuine input. Thus the full circuit is exact, regardless of how the cuts behave on graphs outside the intended population. The final test of complete signs on the residual graph lets us reuse **any** ordinary HC representation there.

All thresholds have binary prefix recurrences. A coarse price including the check of the outside, signs, thresholds, branches and ordinary copies is
```math
 O\big(N^A+N+r(2d)^2+v^2(v^3+r^A)\big) .
 \qquad (30)
```
Both ordinary copies are on allowed native lengths. The high-guess menu costs $`O(r\log r)`$ description bits. No guesses of the witness clique or of unspecified masks need to be implemented.

## Why a short list of negatives suffices in the residual graph

Take a good description. At every first cut the set $D$ includes all but fewer than $b$ of $T$, and fewer than $b$ extras. Thus a vertex of $T$ misses fewer than $b$ members of $D$. All but at most $`2b`$ extras miss at least $`3s/4-s/8-b`$ members, using (29). Every allowed pair of true cuts therefore leaves $T$ and at most $`2b`$ extras in $`A_1`$.

Choose cuts for the analysis before erasure. Let $`d_0=\lceil s/(100b)\rceil`$. For a true missing count $D_i$, at most $`d_0`$ integer thresholds can leave an unclassified vertex after losing up to $`d_0`$ signs, namely cuts in $`(D_i-d_0,D_i]`$. At the first cut only the at most $`2b`$ exceptional vertices can affect its range. After fixing that cut the same bound holds for the second. Each range contains more than $`2bd_0`$ integers eventually. Thus a pair survives all such losses. These analytical choices are among the implemented branches.

Under (27), $`G=o(d_0)`$ and $`\alpha s=O((\log v)^3)=o(d_0)`$. Each vertex in $`A_0`$ has at most $s$ missing positions there. By a binomial tail and union bound even after any $`2G`$ forced erasures the probability of exceeding $`d_0`$ losses anywhere is smaller than every inverse polynomial. For the first two present-degree cuts, the opposite margins on exterior and residual vertices are respectively of order $v$ and $l$. There are at most $v$ and $t$ relevant missing positions respectively, so the same conclusion holds there.

For each of the at most $`2b`$ extras in $`A_1`$, protect all its missing pairs in $`A_1`$ if there are at most $`2b`$. Otherwise protect any $`2b+1`$ of them. Let $P$ be their union. Thus
```math
 |P|\le 2b(2b+1),\qquad
 (1-\alpha)^{|P|}\ge \exp(-2\alpha |P|)\ge v^{-O_{C_0}(1)} .
 \qquad (31)
```
The last inequality uses $`b^2=O(s/(\log v)^2)`$. Every member of $T$ has at most $`2b`$ missing pairs, so the positive evidence for low missing degree is automatic there. When $P$ survives the last cut resolves every other vertex, and every remaining missing pair touches a retained extra and is protected. Thus every required sign in the residual circuit is available.

For a **fixed** forced set $I$, sample a word of $U$, make the analytical choices and apply an independent uniform relabelling to everything. The law of the word is unchanged. By the union bound $`\Pr[I\cap P\ne\varnothing]\le 2G\cdot2b(2b+1)/r=o(1)`$. The product mask follows independently. Subtract the negligible earlier cut failures from (31) and use the $`a/r`$ chance of a compatible high guess. This proves the claimed fixed-challenge mean at one polynomial price. For $`I=\varnothing`$ the success bound holds on each good graph without averaging relabellings.

## A fixed challenge and a graph-dependent challenge on the same plant

We now return to $`\alpha=2^{-G}`$. Use the circuit above unchanged. Take base descriptions with **no** exceptional row, column or internal degree in the three tests preceding (29), and with the same residual degree bound. Such descriptions have fraction $`1-o(1)`$ by the proofs there with the exception count one in place of $b$, including (29). Since their multiplicity per graph is at most polynomial, at least $`v^{-O(1)}|W|`$ distinct bases admit them.

Apply [the old embedding (19)–(21)](https://github.com/amcnamara/research-complexity/blob/bcdfa632b62987abbb8ac6602c4b153212cd31c7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-one-gap/weight.md#small-changes-around-every-word-of-the-same-family) with
```math
 q_1=\lceil(\log v)^2\rceil,\qquad
 y=\lfloor q_1/2\rfloor,\qquad h=\lceil y/2\rceil,\qquad d_1=h+1 .
 \qquad (32)
```
Here $`q_1`$ replaces the earlier width, and $`G=o(q_1)`$, $`q_1=o(b)`$. Call the block taken from the extras $I_1$ of size $`q_1`$ and the block taken from the clique $J_1$ of size $`d_1`$. Use a **minimum** true graph on the $y$ variable vertices. Make one choice per base. Take all their images and all relabellings, denoting this union by $`U_*`$. It is an invariant family of simultaneous misses. The edit bound gives
```math
 \frac{|U_*|}{|W|}\ge v^{-O(1)}(r+1)^{-14s q_1}\ge 2^{-s^{3/2}}.
 \qquad (33)
```
The old embedding removes contacts of the blocks with $R$ and balances the residual count by deletions or additions among vertices with panel degree at most $`l/4`$. Thus all residual degrees stay at most $`p+l/2`$.

### Fixed challenges

Each remaining extra initially misses at least $`5s/8`$ members of $T$. The embedding can restore links to the $`d_1`$ moved members and at most one more link from this extra to $T$ during the reservation step. A restoration for another extra touches this one only if the restored pair lies within the extras. Thus each remaining extra still misses at least $`5s/8-d_1-1`$ of $`T\setminus J_1`$. Members of $`T\setminus J_1`$ miss at most $`s/4+1`$ others in $`A_0`$ because the new reserved partners are distinct. Members of the two new blocks miss at most $`q_1`$.

Consequently every pair of cuts in step 2 has
```math
 D=A_1=A_2=T\cup I_1
 \qquad (34)
```
on genuine inputs. The first two missing-degree cuts now have linear margins in $s$, so they remain valid with probability $`1-o(1)`$ at the new rate, even with $`2G`$ forced exceptions. The same holds for the earlier core and selection cuts with their own margins. The last cut keeps everyone in $`A_1`$ by positive evidence. The only missing edges in $`A_2`$ lie within the two new blocks. Thus the protected set for the final sign check needs at most $`q_1^2`$ labels. On the distinct uniform law on $`U_*`$, choose a description per graph, then relabel uniformly as before. Any fixed $I$ hits a protected pair with probability at most $`2G q_1^2/r`$, and the random erasure hits one with probability at most $`\alpha q_1^2`$. Both vanish. Hence for this **one** entry
```math
 \min_{|I|\le 2G}\ \mathbb E_{x\in U_*}P^\alpha_e(x,I)
 \ \ge\ a/r-o(1).
 \qquad (35)
```

### A common failure of all retained-sign copies

On a rigid word choose a matching $`D_x`$ of $G$ missing pairs within $`A_2`$, using its canonical labelling and the first allowed cuts. Take the empty set if the choice is impossible or the graph is nonrigid. This rule can be defined on all inputs using genuine old signs and deterministic cutoffs. Use the first $G$ pairs of a greedy maximal matching when available. On the plant, every two vertices of $`J_1`$ make a missing pair, so even a maximal matching has size at least $`\lfloor d_1/2\rfloor\ge G`$. The rule is equivariant by unique transport on rigid words. The [ordinary relabelling bound](mark.md#the-game) pays for it within the marking degree of (3). The nonrigid probability here is $`\exp(-\Omega(v))`$ by [the exterior estimate](mark.md#orbit-masses-and-rigidity).

Any branch passing on suppressed rails must have the genuine cuts and therefore the same $`A_2`$ by (34). Both the fallback and this branch require $`H_i\vee Z_i`$ for every $`i\in D_x`$. On challenge $`D_x`$, a compatible guess must therefore have
```math
 D_x\subseteq J,\qquad J\cap x=\varnothing .
 \qquad (36)
```
An extra random erasure can only decrease acceptance. To see the cost of (36), put $`b_1=\lceil(\log v)^2\rceil`$. If $J$ contains a matching of size $`b_1`$, compatibility has probability at most $`(v+1)(3/4)^{b_1}`$ by the uniform planted clique argument in [the exterior comparison](copies.md#preserving-enough-blank-zeros). Otherwise the endpoints of a maximal matching cover $J$ with fewer than $`2b_1`$ vertices. On the rigid subfamily $`D_x`$ is a uniform matching by equivariance. Each successive pair must touch this cover, giving probability at most $`(4b_1/(v-2G))^G`$.

Both bounds are smaller than every inverse polynomial. They remain so after a union over any polynomial number of new guesses for the supplied DAG, and even polynomially many copies under fixed relabellings of the old vertices with the same transport of the challenge. For every such list $\mathcal L$,
```math
 \mathbb E_{x\in U_*}\max_{e'\in\mathcal L}P^\alpha_{e'}(x,D_x)
 \le v^{-\omega(1)} .
 \qquad (37)
```
In particular even the words admitting a compatible guess with a chance of success on **all** challenges have negligible mass. This obstruction comes from the verified signs on a residual graph. The exact ordinary HC circuits used after verification may be changed without affecting the argument.

### What redesign can restore

On the same $`U_*`$ replace the final complete-sign check and HC call on $`A_2`$ by the following test inside $`A_1`$. In (34), the missing degrees of $`T\setminus J_1`$, $`J_1`$, the planted $h$-clique in $`I_1`$, and the rest of $`I_1`$ are respectively
```math
 0,\qquad d_1-1,\qquad q_1-h,\qquad q_1-1 .
 \qquad (38)
```
Use paired cuts above the integer midpoints between consecutive values. Require the first and third classes together to have at least $`k-1`$ vertices. Verify all their internal edges with the positive edge or an outside-class flag for one of its endpoints. Require a vertex of the second class adjacent to all these vertices, using the same flags. This certifies an actual clique on any genuine layout. Keep the outside check and the ordinary fallback for exactness on the full cube.

Here the gaps between classes are of order $`q_1`$, and even a word-dependent challenge can erase at most $`2G=o(q_1)`$ signs. A random erasure among the within-block missing labels occurs with probability at most $`\alpha q_1^2=o(1)`$. The earlier cuts have the larger margins checked above. On every word in the plant, $`k-d_1+h=k-1`$ required vertices and every member of $`J_1`$ pass on this event. Hence **one common entry** after this change has $`P^\alpha(x,I)\ge a/r-o(1)`$ uniformly for every $x$ of the plant and every allowed $I$. The additional cuts and edge checks fit (30). This affirms the scope of (37) and does not affect the different family used for (22).

## Checks

[Prune.lean](Prune.lean) proves the disjoint-mark inference, existence of a clear cut, the bound on protected edges, coverage of residual missing edges and the forced-guess implication. With [the pinned setup](mark.md#verification) on `Prune.lean` only `propext`, `Classical.choice` and `Quot.sound` occur. Run `python3 -B prune.py` for [the local tests](prune.py) on 67,977 cut rows, 5,323 residuals with lost signs, 5,404 row comparisons for (29), 368,640 guess contacts and 47,469 class checks. Distributional conditioning, circuit prices and the asymptotic transfers are hand arguments.
