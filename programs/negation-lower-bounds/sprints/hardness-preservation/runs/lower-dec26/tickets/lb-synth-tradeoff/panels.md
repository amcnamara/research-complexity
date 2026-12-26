# What one control per matching costs

The [selector](selector.md) settles the size comparison without a decomposition into induced matchings. There is a sharper test of whether that result was already a matter of choosing different parameters in the older proof. Separate the **published finite theorem** from generalizations which share verification across matchings.

## A boundary in the finite theorem

Use exactly the hypotheses of CF [`packs_clique` at 377e003c](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/CliquePacking.lean#L329-L351). Let $D$ be the number of positions per side, $J$ the number of matching indices, $a$ the group count per side and $m$ the number of inputs per seed. The seed need not be matching. The projection has $`b=a^2J`$ copies. Assume a positive number of copies, $`m\ge1`$ and constant density $`v^2\le Cmb`$ for a fixed $C$. These are necessary at the full single-block scale $`m=\Theta(N/2^q)`$ with $`b\ge2^q`$ and $`N=\binom v2`$.

The matching colors must be injective along each of the $m$ positions of a matching on either shore. So at least $m$ colors and positions are needed. Even after dropping constants and **all** charges for the certificate, the two vertex charges include $`aD\le v`$ and $`mJ\le v`$. Hence

```math
v^2D^2\le C(aD)^2(mJ)\le Cv^3,\qquad m^2\le D^2\le Cv.
```

[Clone.panels](Clone.lean) checks the cancellation. If $`m\ge c_0\sqrt v`$ along an unbounded subsequence with $`c_0\gt0`$, then $`D=\Theta(\sqrt v)`$ and $`J=\Theta(\sqrt v)`$. Indeed $`J\le v/m`$, while $`mJ\ge v^2/(Ca^2)\ge D^2/C`$. The $J$ matchings on two shores of size $D$ are edge-disjoint and induced in their union by the theorem's `inj` and `cross` hypotheses. Add a third part of matching names and join each name to all endpoints of its matching. The only triangles are the $mJ$ triangles of designated pairs with their own names. They are edge-disjoint. Their count is quadratic in the total order and hence subcubic, contradicting [triangle removal, Fox 2011, Theorem 1](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n1-p17-p.pdf#page=3).

Thus constant density in **this theorem** requires $`m=o(\sqrt v)`$. In particular, for $`q=\lfloor\gamma\log N\rfloor`$, simply retuning this theorem cannot give the full block scale at $`\gamma=3/4`$, nor for any smaller fixed fraction in the unsaturated range. At half-log the linear block would already violate the vertex charge. The argument says nothing against sharing the control, replacing the geometry or using other hard functions directly. Compare [NATIVE's obstruction on individual witnesses](https://github.com/amcnamara/research-complexity/blob/20bffa4cacf4727d29f5dccbaa43d6eb68111e35/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/obstruction.md), which reasons in the physical graph and does not assume these charges.

## The other side is attainable from prior ingredients

Fix $`0\lt\delta\lt1/2`$ and $`m\to\infty`$ with $`m\le v^{1/2-\delta}`$. Choose fixed $`0\lt\eta\lt1`$ so $`(2+3\eta)(1/2-\delta)\lt1`$. There are two shores of size $`D=\Theta(m^{1+\eta})`$ with $`J=\Theta(D^2/m)`$ edge-disjoint induced matchings of length exactly $m$ in their union.

To see the uniformity in $m$, use [Alon, Moitra and Sudakov, JEMS 2013, Theorem 2.6](https://people.math.ethz.ch/~sudakovb/induced-matchings.pdf#page=6). Take the base in that theorem sufficiently large **and fixed**, then the next even dimension giving $`D\ge m^{1+\eta}`$. Consecutive such orders have a bounded ratio. The simple graph has $`\Omega(D^2)`$ edges in at most $`D^{1+\epsilon}`$ induced matchings for fixed $`0\lt\epsilon\lt\eta/(1+\eta)`$. Put each ordered version of an edge between left and right copies of the graph. For each matching both orientations together give a matching. The only edges between its endpoints in the double cover are the two orientations of its own pairs, by inducedness and absence of loops. Split into chunks of $m$, losing at most $`mD^{1+\epsilon}=o(D^2)`$ edges. Each chunk is still induced. The assertion uses the finite order choices in the source, without substituting a shrinking exponent into its asymptotic guarantee.

Use identity colors and the three-slot certificate in the CF theorem. The target count $`2m+\lfloor m/3\rfloor+2D+1`$ is $o(v)$. All the separate controls together cost

```math
J\left(3\lfloor m/3\rfloor+2D+1\right)
=O(D^3/m)=O(m^{2+3\eta})=o(v).
```

With $`a=\lfloor v/(12D)\rfloor`$, the data cost $`3aD\le v/4`$ leaves room for the ceiling threshold. Hence $`b=\Omega(v^2/m)`$. Taking $`m=\lfloor c_1N/2^q\rfloor`$ for a sufficiently small fixed $`c_1\gt0`$ gives the required copies, including the factor six for the vote. This recovers the full scale for every fixed $`3/4\lt\gamma\lt1`$, and whenever $`N/2^q`$ grows but stays within the stated power range. It is a deduction from existing ingredients. The [previous choice of CF parameters](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/degree.md) alone stopped at a subpower block size. This comparison does not settle every subpower factor at the transition.

## A discarded alternative with a shared control

Before the selector update I tested whether describing each matching arithmetically was necessary. **One vertex per matching** can suffice if the matching is allowed to number the seed bits in the order supplied by a fixed routing. This gives a second distinction between separate and shared controls.

Keep the two shores and chunks above. For any fixed $`0\lt\delta\lt1`$, now allow $`m\le v^{1-\delta}`$ with $`m\to\infty`$, choosing $`(1+2\eta)(1-\delta)\lt1`$. Both $D$ and $J$ are $o(v)$, though $JD$ may exceed $v$. Give the data parts the [original active and inactive choices](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/shared.md#2-the-control-information-fits-once), with $`g=\lfloor v/(12D)\rfloor`$ groups on each shore. At a left position choose inactivity or a group and a bit. At a right position choose inactivity or a group. Enforce group equality among active choices on each shore. One selector part of $J$ vertices prescribes the entire active set on each shore by constant compatibility edges.

[Pippenger, 1977, Superconcentrators](https://doi.org/10.1137/0206022) supplies a fixed directed graph on $D$ input and $D$ output terminals with at most $`40D`$ arcs. For each selector fix vertex-disjoint paths from its $m$ active left positions to the first $m$ output terminals. Their bijection may depend on the selector. **Number the matched pairs by the output terminals reached** before assigning any variable edges. There is no demand for a prescribed permutation.

* Make a binary part per network node. A part for each arc has three choices, unused, carrying zero or carrying one. The selector forces the exact used/unused pattern. If used, compatibility requires both endpoints to match the carried value. The data choices at active left positions fix their terminal bits. Unused arcs impose no equality.
* A single set of up to $m$ matching-witness vertices checks the first $m$ outputs by the same valid-row and distinct-partner constraints as in the selector proof. A chosen slot requires its output bit high. The edge between an active left one and its active right mate reads the corresponding flag of their group pair and chunk. Unmatched active crosses are constant one by inducedness. All other unconstrained pairs between parts are present.
* The core uses at most $`3gD+2D+J+2(2D+80D)+3\cdot40D+m\le\lfloor v/2\rfloor`$ eventually, after removing unused isolated network nodes. Pad the transversal to the required clique size with universal vertices and then isolates. A passing block lifts by sending its flags along the fixed paths. Conversely the output word of a transversal is bounded by the selected flags, so monotonicity gives a passing block. This yields $`g^2J=\Omega(v^2/m)`$ and covers all fixed $`1/2\lt\gamma\lt1`$.

[Routing.lean](Routing.lean) checks the three-choice arc constraint, transmission and extension given disjoint paths, the flag implication given correct labels, and the core count. Use the project Lean commands in [the replay](verification.md#replay-from-the-repository-root). Its five printed declarations use subsets of the same three axioms. `python3 -B fixtures.py` here checks 32 displays and 64 Boolean OR rows. Forgetting the chosen order breaks 12 rows. Releasing one forced arc breaks ten. These are finite checks. The geometry, network existence and graph compilation are hand arguments.

This alternative still demands induced matchings. A linear number of linear-length matchings is impossible by the same triangle argument. The one-center restriction supersedes it for the matching seed.
