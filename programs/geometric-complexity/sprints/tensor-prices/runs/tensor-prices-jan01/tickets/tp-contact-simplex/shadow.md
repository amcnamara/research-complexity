# A counting-cost lift can force exponentially many records at the same tight prices

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [direct table](../../../../TRANSFER.md#1-the-actual-table) · author construction, 1 January 2027.

The [path lower bound](paths.md) at `64c27c17e3edf8e9b83e3c53816f8a5784f3e7ee` uses many distinct winners on a face where an entire family of word losses vanishes. This raises a question for a general lift. Can the number of records there be bounded by grouping the lift inequalities in a clever way?

**Adverse result.** Put $`k=3r`$, $`r=\lfloor n/12\rfloor`$, $`d=\binom k2=\Theta(D)`$. Use an integer $`p\ge d`$ and put $`N=2^p`$. There is a single real body $G$ with the following properties for large $r$.

* Its unrestricted lift cost lies between $p$ and $`O(d+p)`$. It has a face of dimension $`\Theta(d)`$ on which at least $N$ vertices are active arbitrarily close to a price given by an actual mixture. Here active means uniquely winning in pair readings on a relatively open set of prices.
* Given **any** list of at most $`2^{c_\delta r}`$ real linear spaces of codimension at least $`\delta d`$ in pair readings, some price $z$ has at least $N$ active winners as above. The whole difference space of its exposed face meets each listed space trivially. Here $`0\lt\delta\lt1`$ is fixed and $`c_\delta\gt0`$ can be sufficiently small. The list may be chosen after the body. The same assertion holds for the pair image of $`Q+G`$ for every starting body $Q$.
* These are the **tight prices of the direction test**. For polynomial lists one can retain $`m=\Theta(r/\log r)`$ logical bits there. For exponential lists one can retain $`m\ge A\log r`$ for any prescribed constant $A$, decreasing $`c_\delta`$ depending on $A$. Despite the number of winners, for $G$ alone, arbitrarily close to each of these prices **one** vertex keeps a direct fractional contact charge at least $`(3/2)^{m-3}`$. In fact $`f(G)=2^{\Omega(r)}`$.
* Every representation of the pair image of $`Q+G`$ by the hull of $H$ translates of sums from such a list requires $`H\ge N`$. In particular, in **every** real lift partitioned into that many groups or fewer, each with at most $`(1-\delta)d`$ slack coordinates, the number of different lists of partial equation values on chosen vertex preimages is at least $N$. The number of groups here is bounded by the list size. The bound even allows a fresh lift and fresh preimages for each partition.

Thus for $`p=\lceil d\log_2 d\rceil`$ the logarithm of the record count can reach counting order on a counting-cost lift even in the presence of all the required zeros. The path charge of $G$ **and of every** $`Q+G`$ is then $`\Omega(d^2)`$. Indeed for a path lift with at most $`d^2`$ arcs the [consecutive groups](paths.md#counting-the-partial-equations-in-a-flow-lift) give $`\log_2 H=O((1+a_{\rm path}/d)\log d)`$. Larger arc counts already suffice. Below I check why adding $G$ preserves any cheap contact solution as an upper bound, including its exact bill for losers up to additive $`O(d+p)`$.

## A family of prices and its movable labels

Use the notation of [the simultaneous restriction](directions.md#the-simultaneous-restriction) at `2e2a647e07ac3f50ff94697436a01aa85017322e`. Every mode $`01`$ word with active label set $S$ has loss
```math
 g_S(w)=\mathbb E_w g(|A\cap S|),\qquad g(h)=1-h+\binom h2 .
```
Here $w$ denotes pair frequencies for a law on masks $A$. The loss is linear in those frequencies. Write $`w_i`$ for singletons from incident sums, and $`w_{ij}`$ for pairs. All constructed scores are linear in pair frequencies and so are realizable in the physical space by negating their coefficients in the corresponding pair slots.

Start with a template having one pin, $`r+2`$ fillers and the other $`2r-3`$ labels free. The master word family includes the pin and **any** subset of the free labels, with no fillers. Its common tight masks consist of the pin with at most one free label and enough fillers. Let $`h=\lfloor k/8\rfloor`$. Fix two words $U,V$ in the family. Among free labels, give each of the types $`10,01,11`$ exactly $h$ positions, where the entries are membership in $U,V$ respectively. Let $E$ be the remaining free labels, of type $`00`$. Its size is linear in $r$.

Choose a positive law on all master tight masks with distinct singleton frequencies. This is possible because every pair of labels can be distinguished by a mask there. Number the template slots by **increasing singleton frequency** at this law. For each relabeling of the template the resulting law has that same slot order. The construction below works in a neighborhood of each relabeled law. Its size may depend on all parameters.

## A parabolic polygon and independent pair terms

First prescribe the part of the score that varies at a fixed relabeling. Use the abbreviations
```math
 u=g_U(w),\quad v=g_V(w),\quad t=u-v,\quad L=N(4t-u),\quad s=\binom{|E|}2,\quad \beta=1/(10s).
```
Take a point $`(x,y)`$ of the convex hull of $`(j,j^2)`$ for $`0\le j\lt N`$, and independent variables $`0\le b_{ij}\le1`$ for pairs in $E$. The prescribed variable score is
```math
              2xL-yu+\sum_{\{i,j\}\subseteq E} b_{ij}(\beta t-w_{ij}).                  \qquad (1)
```
It vanishes identically at every master tight law. In the lifted polygon start with $`x_0=0`$. For $`1\le i\le p`$ use
```math
 x_{i-1}\le x_i\le 2^i-1-x_{i-1},\qquad
 x=x_p,\qquad y=\sum_{i=1}^p (2^i-1)(x_i-x_{i-1}).
```
The two bounds on each new variable are strictly separated. An extreme point uses an endpoint at each step, by counting active inequalities. At either endpoint the summand for $y$ is $`x_i^2-x_{i-1}^2`$. The endpoints keep the earlier integers and reflect them onto the remaining integers. This gives precisely the stated polygon at cost $`2p`$.

Every polygon vertex and every binary choice in the box can win **together**. For index $j$ use a moving law with $`u=1`$ and $`t=1/4+j/(4N)`$. Assign mass $t$ to a mask with just one free label of type $`01`$, omitting the pin. For each pair in $E$ give the mask with just that pair among the free labels and no pin mass $`\beta t/2`$ to select its box variable and $`3\beta t/2`$ to deselect it. Fill all masks to size $r$ with fillers. Put the remaining positive mass on fillers alone. These choices give exactly the claimed $u,t$. The gap to another polygon index $i$ is $`(i-j)^2`$. Each box choice is strict. Perturb the master law by arbitrarily small positive fractions toward the moving law. All differences in (1) just scale. The $`s+2`$ score forms $`w_{ij},u,v`$ are linearly independent by the same empty, single and pair masks. Hence the entire exposed image at the master law, once we enforce the relabeling, has dimension $`s+2`$ and $`N2^s`$ vertices.

## One lift for every relabeling

Use a doubly stochastic matrix $D_0$ on physical labels and numbered slots. The primary score is
```math
                    \sum_i w_i\sum_j j(D_0)_{ij}.
```
At any of the chosen laws its unique maximizing matrix is the prescribed permutation. For instance, if two increasing singleton scores have positive assignments in reversed slot order, swapping equal positive amounts increases the objective. Absence of such inversions forces the increasing assignment successively from its first row in score order.

Let $`U_i,V_i,E_i`$ be the row sums into the corresponding slot classes. Use box variables on **all** pairs with $`0\le b_{ij}\le E_i,E_j`$. Collect the two coefficients in (1) as
```math
 c_U=6xN-y+\beta\sum b_{ij},\qquad c_V=-8xN-\beta\sum b_{ij}.
```
For each coefficient $c$ and its membership vector $a$ form the singleton coefficients $`c a_i`$ and the pair coefficients $`c a_i a_j`$ by one and two successive applications of the following linear constraints. For an input $q$ with $`|q|\le M`$ and membership $`0\le b\le1`$ use output $z$ with
```math
                 |z|\le Mb,\qquad |z-q|\le M(1-b).
```
Take $`M=20N^2`$. At binary membership these force exactly $`z=bq`$. Enter the constant, negative singleton and positive pair terms of $`c g_S`$ with these coefficients. Finally subtract $`\sum b_{ij}w_{ij}`$. These instructions define a linear output in the lift variables, interpreting constants by fixed mask mass. There are $`O(d+p)`$ inequalities altogether. All permutations allow their full polygon and indicated box. Fractional matrices use just the given constraints.

Add the resulting variable score times a single small positive number to the primary score. Before fixing that number the bounded lift already has a finite vertex set. At each of the finitely many relabeled master laws every lift vertex with a different matrix has a strict primary deficit. Choose the number to retain all these strict gaps, then shrink the neighborhoods to retain them there too. Thus in each neighborhood the winning face is given exactly by (1) at the assigned permutation, up to translation and scale. This also proves the claimed lower bound on unrestricted lift cost since $N$ distinct projected vertices give at least $N$ distinct lift faces and $a$ inequalities allow at most $`2^a`$ faces.

## Making the large faces pass the subspace tests

Fix any starting $Q$ and the list of spaces. Use [the two choices of words](directions.md#killing-a-fixed-list-of-spaces), with $T$ again the masks tight on **all** the chosen logical words. We need two of these words to be our $U,V$ after relabeling. Here are the details of this extra requirement.

* In the sparse choice take an even number of one-bit blocks, rounding down to even. Choose the all-zero logical word and the word turning on the first half of the bits. On each random label the probabilities of types $`10,01,11`$ are all $`1/8`$. Indeed with probability one half the label is a filler, and otherwise a uniformly chosen signed literal. Half the blocks see a change, and in the other half only the negative literal contributes.
* In the dense choice use all-zero and all-one logical words. Conditional on using a random subset of states, its memberships at those two distinct states are independent fair bits. The extra half probability of a filler gives the same three probabilities $`1/8`$. Choose sufficiently many constant blocks to reach the desired number of logical bits.

Reserve $`R_0=\lceil k/\sqrt{\log k}\rceil`$ additional positions for adjustment before either random experiment. This is $`o(k)`$, so the proof excluding the given list still works. In fact removing all equations touching these positions in addition loses at most $`kR_0=o(k^2)`$ more dimensions before the pivot step. Each chosen logical state and literal already has a separate reserved label as in that proof. Their total number plus the pin is $`o(R_0)`$. With probability tending to one, on the random positions each of the three counts is within $`o(R_0)`$ of its expectation, for example within $`k^{2/3}`$ by variance. There are also at least $`r+2`$ zero fillers. These events can hold together with the simultaneous rank conclusions by the same failure estimates.

Excluding the pin, the deficits of the three counts from $h$ are now each $`R_0/8+o(R_0)`$. Fill them exactly using subsets of the states in a block where the two logical choices differ. Make all remaining adjustments fillers. This preserves the state identities on every random pair and the rank proof, which used no equation involving the adjustment positions. Designate $`r+2`$ zero fillers as master fillers. The two words are exactly a relabeling of $U,V$ and **every** logical word belongs to that same relabeled master family.

Consequently $T$ contains every master tight mask for this relabeling. Take a generic strictly positive law on $T$ sufficiently close to the relabeled master law, with price $z$. This can be done in a relatively open part of its probability simplex, even if the master law is on its boundary. Avoid all nonidentical equalities on $T$ between vertices of the pair image of $`Q+G`$. Thus every difference of vertices winning at $z$ vanishes on all masks in $T$. The direction result applies to their **whole span**. It meets every listed space trivially. This step is also valid for $Q$ a point.

At $z$ both $u,v$ vanish, so the entire polygon still ties. Some box coordinates may have become fixed. The endpoint zero for every box coordinate is always allowed there. The moving laws with just the single $`01`$ label or no label besides fillers, mixed in proportions $`t,1-t`$ as above, still distinguish each of the $N$ polygon indices after arbitrarily small perturbations of $z$. Once the index is strict, perturb again into the relative interior of the price hull avoiding all distinct vertex ties of either image. This is possible because $d$ independent mask vectors span pair space. Strict gaps are open and the price hull is convex. The resulting winners come from the face at $z$ if the perturbations are small enough. This gives at least $N$ different active vertices also after adding $Q$. Indeed a vertex of a Minkowski sum has a unique decomposition into summand points, by taking a functional uniquely exposing that vertex. Distinct polygon indices give distinct winning points of $G$ by the independence in (1).

Suppose now that the sum image has a representation by $H$ translates of sums with summand differences in the listed spaces. At the price $z$, consider any translate contributing to the exposed face. Keeping all its other summands fixed at winners, two different winners in one summand would give a nonzero difference lying in the exposed direction space and in a listed space. Thus each translate contributes at most one point. The face has at most $H$ vertices and $`H\ge N`$. The [partial equation argument](directions.md#the-simultaneous-restriction) gives the claim for arbitrary lifts, including free equations and unbounded fibers. In particular it is immaterial how many different preimages the designer has to choose from.

## The expensive entries on that very face

Fix the vertex of $G$ from polygon index zero and the zero box at the prescribed permutation. It is a vertex by the master exposure. Use the representative labels of the logical bits. Force three positions whose bits change from zero to one in the two selected logical words, which is possible at both scales for large $r$. For each subset $I$ of the other $`m-3`$ bits use a mask consisting of the three forced representatives, the representatives in $I$ and zero fillers up to size $r$. The mask omits the pin. On these moving masks $`u=1`$ and $`v\ge1`$ because the second word has at least three hits. Hence $`t\le0`$ and all terms of (1) are nonpositive. The fixed vertex wins on **all** small perturbations from $z$ toward these masks, with ties retained.

Use the logical words with the three forced bits zero and remaining bits $Y$. They were tight on $T$. Thus on those perturbations their losses are exactly a common positive multiple of $`g(|I\cap Y|)`$. The [fractional rectangle proof](directions.md#the-simultaneous-restriction), using [Kaibel and Weltge, corrected v6, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3), gives $`f\ge(3/2)^{m-3}`$ on these contacts alone. At the master law use instead subsets of $`\min(|E|,r)`$ labels of $E$ and words consisting of the pin and any of those labels. Both $u,v$ are one on the moving masks, and the same vertex works. This gives the exponential statement in $r$. No claim is made that this lower bound on $f$ survives adding an arbitrary body.

## What addition preserves

For the one new body $`Q'=Q+G`$ the exact bounds are
```math
 \begin{aligned}
 a(Q')&\le a(Q)+a(G),& b(Q')&\le b(Q)+a(G),\\[0pt]
 f(Q')&\le f(Q),& \eta(Q')&\le\eta(Q),& e(Q')&\le e(Q).
 \end{aligned}
```
The first bound uses the product lift. At each new vertex fix the unique decomposition $`q+g`$ into old vertices. Its deficit is the sum of the two deficits. Thus a tie implies both ties, and the new closed winning cell is contained in the old one at $q$. This even preserves containment in simplices of the **same** colored triangulation when available. Extend old contact witnesses to the continuum first by cell interpolation, preserving all ties. Pull their columns back by the selected $q$ for every word. All required numerical bounds, permitted excess and exact equalities persist, and unspecified values remain finite. For the exact table including losers use
```math
                M+T_{Q'}=(M+T_Q)+T_G .
```
Use the old shared factors and at most $`a(G)`$ additional factors for the last term by lift duality. No duplicated word cost occurs. One also has $`\mathrm{xc}(C_n+Q')\le\mathrm{xc}(C_n+Q)+a(G)`$ by product, separately from the direct bill.

This proves a limitation on charging many directions or lists **even when their location is specified by the simultaneous restriction**. A positive counting-order solution could be augmented to exhibit all the lower bounds on those counts here. The construction of $G$ by itself makes no such solution. A useful next distinction is whether the many winners at a tight price can separate the hard subset rows **at every further restriction within that face**. Counting all active vertices regardless of which rows they win misses the common vertex exhibited above. The unrestricted $`a+\eta`$ decision remains open, as do an improvement of the direct minimum $B$ and the separate virtual price $V$.

## Checks and attribution

The polygon recurrence is the power-of-two case of Bogomolov, Fiorini, Maksimenko and Pashkovich, [v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3), [journal](https://doi.org/10.1007/s00454-015-9682-1), via Kaibel and Pashkovich, [Proposition 2 and Corollary 1](https://arxiv.org/pdf/1011.3597#page=5), [proceedings](https://doi.org/10.1007/978-3-642-20807-2_23). [The earlier wall refinement](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/continuous-walls/refinement.md) at `2066b59d2b7bf42fabbb9e9a8386a68531e142cc` already adds such polygons to any body on an independent box. [DENSE on triples](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/projection.md) at `c458f12f5b10af9fd7189ddad128f38151a58c61` already gives a common lift with large faces at many tight prices and high joint cost using conditional permutation transport. Here two scalar coefficients suffice. The additional result is the arbitrary prescribed exponential number of active vertices on the full direct restrictions, with a bound on **every** equation partition after adding the construction to any body. There is no need for a sorting network size bound.

I checked the primary polygon proofs, the program and history records on projection, hidden directions and refinements, and [the same partial academic snapshots](polar.md#checks-and-priority). The polygon paper under both identifiers gave two S2AG citations, twelve cached OpenAlex citations and no S2AG references or Crossref matches. The reflection paper under both identifiers gave eight S2AG citations, no S2AG references and no Crossref matches. The local graph warned of staleness. Priority and independent review are open.

[Shadow.lean](Shadow.lean) checks the parabolic step, strict objective gaps, endpoint and three-hit inequalities, transmission at both binary values, exchange, coefficient collection and payment identity. The eight declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [shadow.py](shadow.py) verifies 62 parabolic points across five levels, all 2,048 master polygon and box choices, 72,000 permuted scalar readings, 64,832 sparse and 14,352 dense tight entries, 220 order tests and 68 hard entries. These are exact finite examples. The simultaneous choice, geometry and asymptotic conclusions are hand arguments.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact-simplex
python3 -B "$d/shadow.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shadow.lean")
node graph/github_math.cjs "$d/shadow.md"
```
