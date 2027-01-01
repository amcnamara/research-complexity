# Pure price vertices cannot suffice at the counting scale

**GLUE · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** In the [direct model](../../../../MODEL.md), if the closed optimizer cells in **price space** have only original mask prices as vertices, then the joint width is

```math
                b=\Omega\!\left(\frac{n^3}{\log^4 n}\right)
                 =\Omega\!\left(\frac{D^{3/2}}{\log^4 D}\right).          \qquad (1)
```

There is a stronger alternative without a subdivision hypothesis. Write $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`D=n(n+1)/2`$. For sufficiently large $n$ take $`H=128\lceil\log_2 r\rceil`$, $`m=\lfloor r/(4(H+1))\rfloor`$, $`L=\lceil4\log_2 m\rceil`$. For **any** polytope $Q$ and any simultaneous nonnegative width $b$, at least one of the following holds.

* $`b\ge m^3/(128(L+8))`$.
* In each of $`\binom{2r}{r-3-H}`$ pairwise disjoint simplex faces, the negative optimizer subdivision has a vertex other than an original mask price. In particular there are $`2^{(2-o(1))r}`$ or more distinct additional vertices.

In the second alternative each witness can be taken on a simplex face of the price domain. On that face its representation by masks is unique. The result thus also applies if the proposed pure-vertex condition is in the probability simplex. The alternatives charge **width or new vertices**, not the sum of their logarithms. No lower bound above counting order for the unrestricted minimum follows.

## What would force a shared negative winner

Use $`P=\mathrm{conv}\{u_A\}`$ and closed cells $`K_q=\{u\in P:h_Q(u)=u(q)\}`$ as in [the finite test](cells.md#which-finite-test-is-exact). The masks are vertices by their distinct binary singleton readings. If a simplex face $S$ of $P$ has no new cell vertex in it, then all its prices have a common maximizing vertex of $Q$. Indeed choose any vertex $q$ winning at a relative interior point. The vertices of $`K_q\cap S`$ are vertices of $`K_q`$, because this intersection is a face of the cell. A relative interior point of a simplex needs all its vertices when expressed using only those vertices. Hence $`S\subseteq K_q`$. The converse also holds on that face, since a common maximizer makes the height affine there and every competing equality cuts out a face.

It will suffice to force a violation for a particular family of simplex faces. Every real row multiplier may depend on the whole mixture. Take the row coefficients at pure prices in any factorization, including one given only on the exact cell vertices. Every pure price is among them.

## Triple masks with extra labels

Use three banks of $m$ labels and $H$ additional banks of $`3m`$ labels each. They fit in $r$ labels in total. Reserve another $`2r`$ labels exclusively for padding. Fix any $`r-3-H`$ of these to be included. All other unused labels are excluded. A triple $`x=(x_1,x_2,x_3)\in[m]^3`$ takes label $`x_i`$ of main bank $i$. At additional bank $h$ take the label numbered

```math
              c_h(x)=\pi_{h1}(x_1)+\pi_{h2}(x_2)+\pi_{h3}(x_3)
```

for fixed permutations of $`[m]`$. Every mask has size $r$.

These $`m^3`$ prices alone span a face of $P$ in the sense that their convex hull is a face with exactly these vertices. Indeed require one selected label per bank and the padding and exclusion equations. Impose the label-number equations above as linear equations in the one-hot variables. Each squared residual is a quadratic on binary masks, hence an affine reading of price space by the [direct specification](cells.md#which-finite-test-is-exact). The sum of the squares exposes exactly the stated face at its minimum zero. We can further forbid any particular pair of labels by requiring zero for its nonnegative joint inclusion reading.

Choose the permutations so any two different triples have equal numbers at **at most seven** additional banks. For independent uniform permutations the collision probability per bank is at most $`1/(m-1)`$. Condition on all permutations except in one differing coordinate, where a specified difference of two distinct uniform images has this upper bound. Independence across banks and a union bound give failure probability at most $`m^6\binom H8/(m-1)^8=o(1)`$.

## A large family with two simultaneous properties

Call two triples near if they agree in any corresponding coordinate. A matching is a set of triples pairwise not near. We need a set $`T\subseteq[m]^3`$ of size at least $`m^3/128`$ with the next two properties.

**Private pairs.** For any center $a$, triple $`z\ne a`$ and coordinate $i$ with $`z_i\ne a_i`$, at least eight additional banks $h$ have the following property. No $`y\in T`$ near $a$ and different from $z$ has both $`y_i=z_i`$ and $`c_h(y)=c_h(z)`$.

**Few bad centers.** For every matching $I$ of triples, fewer than $L$ centers $`a\in I`$ satisfy

```math
        \#\{y\in I:(a_1,a_2,y_3)\in T\}\ \ge\ |I|/2 .                  \qquad (2)
```

To prove simultaneous existence, include each triple independently with probability $`1/64`$. The size requirement holds with probability tending to one by the variance bound.

For private pairs fix $`a,z,i`$. At each additional bank there are at most two possible obstructing triples even before choosing $T$. Their coordinate $i$ is fixed and they must agree with $a$ in one of the two other coordinates. Each choice fixes the remaining coordinate by injectivity of its permutation. Any particular candidate different from $z$ occurs at at most seven banks by our collision bound. Greedily retain $`g=\lfloor H/14\rfloor`$ banks with disjoint candidate sets. Choosing one bank rules out at most fourteen including itself. On these banks the obstructions are independent, each with probability at most $`1/32`$. Having at most seven free banks has probability at most $`2^g(1/32)^{g-7}`$. Multiply by at most $`3m^6`$ choices, still $`o(1)`$.

For (2), fix a matching of size $u$. Its third coordinates are distinct. For each center the probability of (2) is at most $`2^u(1/64)^{u/2}=2^{-2u}`$. The events for different centers are independent because their first two coordinates differ. We have **not** conditioned on the matching itself lying in $T$. Summing over at most $`m^{3u}`$ choices and at most $`2^u`$ subsets of centers, the failure probability is at most

```math
            \sum_{u=1}^m (2m^3\,2^{-2L})^u=o(1).
```

Thus fix one such $T$. All subsequent assertions are deterministic, even for supports chosen after seeing $T$.

## The simplex faces

Fix $`a\in T`$ and write $`N(a)`$ for the other triples of $T$ near $a$. Let $F$ be **any** matching of triples none of which is near $a$. Then the masks for

```math
                        \{a\}\cup N(a)\cup F                            \qquad (3)
```

span a simplex face. To see this, for any $`z\ne a`$ take a differing coordinate $i$. The private pairs give at least eight banks with the pair $`(z_i,c_h(z))`$ unused by $`N(a)\setminus\{z\}`$, and $a$ cannot use it. At most one member of $`F\setminus\{z\}`$ has this same coordinate and it can collide at no more than seven banks. Thus one pair is private to $z$ against all the other triples of (3). Bank names are part of the pair.

For each outsider forbid its private pair. The intersection still contains all of (3) and removes every outsider. For each member except the center its private pair reads one on that member and zero elsewhere in (3). These readings, together with the constant, give affine independence. This proves the assertion. In particular deleting the center gives another simplex face whenever the remaining set is nonempty.

## A charge to the common dictionary

For each factor index $j$ write $`U_j\subseteq T`$ for the positive support of its row coefficient among the indicated pure prices. Put

```math
             I_j=\{a\in U_j:N(a)\cap U_j=\varnothing\}.
```

The isolated members $`I_j`$ form a matching. Discard from consideration as centers all the bad centers in (2) for each $`I_j`$, at most $`Lb`$ in total. Also discard those with

```math
             w(a)=\sum_{j:a\in I_j}\frac1{|I_j|}\ \ge\ \frac18 .
```

These number at most $`8b`$ because every nonempty matching spends exactly one unit over all its members. If the first alternative fails there remains a center $a$. Fix it.

For each $j$ with $`a\in I_j`$, in nondecreasing order of $`|I_j|`$, choose a triple $`f_j\in I_j`$ so that

* $`(a_1,a_2,(f_j)_3)\notin T`$, and
* $`f_j`$ agrees in no coordinate with any earlier choice.

Indeed for size $u$ fewer than $`u/8`$ earlier choices have been made since each contributes at least $`1/u`$ to $`w(a)`$. They forbid at most three members each by matching. Fewer than $`u/2`$ fail the first requirement. The center itself fails that requirement since it lies in $T$. Thus some choice remains and differs from the center in all three coordinates. Write $F$ for all the choices. It is a matching as required in (3).

Take the word with special bits $`(0,1)`$, the first two bank labels $`a_1,a_2`$ on, and third bank labels $`a_3`$ and $`(f_j)_3`$ on for all choices. All other bits are zero. At the center the loss is $`g(3)=1`$. Every member of $F$ has exactly one hit. Every neighbor has at least one hit and cannot have three. A third hit at a new label would violate the first requirement, and at $`a_3`$ it would be the center.

Every $`U_j`$ containing $a$ meets $`N(a)\cup F`$. An index not isolating the center meets its neighbors, and an isolating index meets its chosen triple. The center has at least one positive row entry because its target loss is positive. Hence this union is nonempty. If one negative vertex $q$ won on every row of the union, the indicated word at $q$ would have joint loss zero on that union. By nonnegativity its column factor would vanish on **every** positive index of the center. This contradicts joint loss at least one there, even if $q$ loses there.

So the simplex face on $`N(a)\cup F`$ cannot have a common winner. It contains a new cell vertex by the first argument. Different padding choices are separated by singleton coordinates and give disjoint faces. This proves both alternatives and (1). The argument puts no bound on the lift of $Q$, allows ties throughout, and uses the actual losing column at the center. It counts the union of factor indices only once, after any signed changes in their kernel.

## Evidence and precise limit

The [earlier cubic charge](pairs.md#lower-bound-for-common-cells) needs a common vertex on an entire list. Here each test needs a common vertex only on one simplex face, chosen **after** the row supports are supplied. The [price reduction](cells.md) permits arbitrary redesign. It does not promise such a common vertex.

For comparison, [Fiorini, Kaibel, Pashkovich and Theis, v2, Proposition 5.16, 9 July 2012](https://arxiv.org/pdf/1111.0444v2#page=22) use subset nonincidence for neighborly polytopes ([publication](https://doi.org/10.1016/j.disc.2012.09.015)). [Maksimenko, 2013](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper) studies highly neighborly faces of Boolean quadric polytopes ([translation](https://doi.org/10.1007/s10958-014-2171-x)). Here we use only the particular centered sets augmented by matchings, with a simultaneous zero test chosen from the prescribed columns. The exposed masks have one fixed weight and require their own proof. Internal and public comparisons included neighborliness, simplex faces and pure optimizer vertices. The [index limitations](cells.md#verification-and-attribution) apply. Both identifiers for the first paper returned citations with incomplete references. The translation identifier did not resolve an S2AG record. Independent review and priority remain open.

[Lean](Simplex.lean) checks the one-coordinate and three-coordinate matching bounds, existence of the next choice under the cardinality bounds, and the final common-column contradiction for arbitrary nonnegative factors. All four axiom reports use only standard axioms. [Exact checks](simplex.py) tested 190 enlarged faces, 11,970 private pairs, 1,968 hits, 4,617 matching bounds and four simultaneous choices. The small face test directly checks pair availability on its fixtures with extra permutations. It does not certify the asymptotic random choice. That choice, the exposed-face argument, the global charging and the subdivision conclusion are hand proofs.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue
python3 -B "$d/simplex.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Simplex.lean")
```

**Missing implication.** The condition fails as soon as negative faces split on the required simplices. Even a small lift can have very many cells. The alternatives say neither that the new vertices have large support nor that adding their rows to the same dictionary has superlinear marginal cost. The second alternative must itself be charged to actual width to obtain an unrestricted advance.
