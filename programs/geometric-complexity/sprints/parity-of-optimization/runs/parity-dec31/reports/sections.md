# A single wall can require exponentially many continuous choices of height

**Supervisor adverse test for [signed reuse](../../../../../OBLIGATIONS.md).** The [paired restriction](anchor.md#a-consequence-even-for-the-balanced-family-alone) forces agreement of two support functions. Could one see the agreement on a small list of adjacent horizontal sections? Even allowing **continuous real choices** of height and a different subset of physical maxima at each price, the answer for arbitrary valid graphs is no.

Let $`n=2m+1`$, $`m\ge2`$, $`d=2\lfloor m/2\rfloor`$ and $`E=\binom{2m}{2}`$. From **any supplied valid graph** of size $s$, even padding at total cost $`O(s+m^2)`$ gives one valid graph with the following property for **every** paired restriction, including every choice of representatives. Inside one actual apex wall of the projected target, near one relative interior price, any finite list of continuous functions meeting the requirement below has at least

```math
                         2^{\binom d2}
```

members. This is a failure of a proposed accounting step. It does not bound the size of a minimum graph.

## What a section can certify

Use the [common center and paired price](paired-test.md) in succession. Keep the anchor single, one ordinary position from each pair and their mutual products. The target becomes the [pyramid](shared-face.md#prices-and-physical-rows) with apex $`(1,0)`$ and base $`\{0\}\times C_d`$. For each physical wire take its two successive exposed faces and apply this projection. Write $H$ for either the projected output or the Minkowski sum of the projected faces of any subset of physical maxima, counted once. The first coordinate of $H$ is called height.

At a price $`(t,y)`$ with $`t=h_{C_d}(y)`$, let $`I_H(y)`$ be the height interval of the exposed face of $H$. It has integral endpoints. For the output its length is at least one by the lattice characterization, since taking successive faces and projecting preserve Minkowski sums. For the sum of **all** physical maxima this also follows from the [two-hull criterion](anchor.md#a-test-of-all-directions-using-two-convex-hulls). Two maximizing tuples have opposite height parities, hence distinct heights in that sum. Width alone loses the parity information. A single doubled pyramid has width two at the wall and only even vertex heights.

For each available integer height $k$ take the actual section $`B_k=\{z:(k,z)\in H\}`$. If $k$ and $`k+1`$ are available, then

```math
 [k,k+1]\subseteq I_H(y)
 \quad\Longleftrightarrow\quad
 h_{B_k}(y)-h_{B_{k+1}}(y)=h_{C_d}(y).
```

Indeed the upper boundary of the image $`(u,z)\mapsto (u,z\cdot y)`$ has only integral abscissas at its vertices. Its height at $u$ plus $ut$ is a concave function, affine between consecutive integers. Equal values at $k$ and $`k+1`$ make this whole interval maximal. A larger value outside would contradict concavity at the nearer endpoint. The reverse implication is equality of the two scores. Integrality matters, since a higher kink at a half integer would defeat the argument.

Thus a single fixed pair of sections works for every $y$ exactly when $`B_k=B_{k+1}+C_d`$. The width-one case was already in [the anchor calculation](anchor.md). No assumption on the total width is needed here. No bound on the cost of the sections is used.

**Weakened requirement.** Fix the paired chart. Give a finite list of real functions of the projected wall price, continuous on a relative neighborhood including the central price of the test below. At every generic point there, at least one function must take a value **anywhere** in $`I_H(y)`$ for some allowed $H$ of exposed height width at least one. Both choices can vary freely with price. Even a dense set of successful prices in that neighborhood suffices for the lower bound. A list of discrete section indices working throughout would certainly meet this weaker requirement.

## One even translation for all charts

Use only the original signed inputs, zero, exact binary maximum and addition. Write $a$ for the anchor single, $s_j$ for ordinary singles and $f_e$ for ordinary pairs. Fix any one position $z$ of the second bank, and number the $E$ ordinary pairs from zero. Set

```math
 b=\binom m2-1,\qquad
 U=\max_{j\text{ in the first bank}}\{m s_j+b f_{jz}\},\qquad
 P_e=\max(a,U+f_e).
```

At the first price $`a=m^2,\ s_j=2m-1,\ f_e=-2`$, every term of $U$ equals $`m^2+2`$. So both arms of every $`P_e`$ survive. At the second price $`a=m`$, each paired ordinary single has price one, and each within-pair field has price minus two. The first-bank spare, if any, has price minus one. All cross-bank fields have price zero. Every paired first-bank position survives in $U$ with value $m$. In $`P_e`$ only the anchor survives for a within-pair field, and both arms survive otherwise.

In each resulting chart choose **one retained second-bank singleton** as the base winner. Give it price one, all other retained singles price $`-L`$ with $`L=2b+2E+1`$, and all retained pair prices one. Give the apex price one. This lies inside the required wall. In fact each negative single costs more than the total possible contribution of all pairs even at pair prices strictly between zero and two. The empty word loses too.

Vary each retained pair price independently just below or just above one. In the projection $U$ has value zero. A discarded paired first-bank position contributes zero, whereas a retained first-bank position contributes at most $`-mL+2b\lt0`$. All discarded pair coordinates vanish. Thus each retained pair chooses the anchor arm exactly on the lower side, while every other $`P_e`$ takes the anchor. These strict choices persist on relative open patches, all accumulating at the **same** central price. Allow the winning singleton price and apex to move together, and compare each pair with that moving value. This gives full relative dimension. Avoiding any additional proper tie hyperplanes still leaves the same limit.

On each patch let $q$ be the integer whose bit $e$ is one when $`P_e`$ chooses the anchor and zero otherwise. All $`2^{\binom d2}`$ codes are distinct within the chart. Define the common even translation

```math
 A=2^{2s+1},\quad R=2^{2s+E+1},\qquad
 T=R\left(a+A\sum_{e=0}^{E-1}2^e P_e\right).
```

Its exposed height is the single number $`R(1+Aq)`$ on that patch. Its value is even at every integral price. All coefficients are nonnegative integers. Each term in $U$ costs $`O(\log(m+1))`$ additions by binary scaling. Use a binary tree or a chain for its maximum. The digits cost one shared $U$, one addition and one comparison per pair, then one descending sequence of doublings and additions. The two remaining powers use $`O(s+E)`$ doublings in total. Every gate of this padding has been charged. Its own maxima have exposed height zero in $U$ and either zero or one in the $`P_e`$, always of width zero on the patches.

## Changing the paying subset cannot restore continuity

Use the degree balancing idea of [LATTICE](../tickets/po-lattice-flags/reuse.md) with the following accounting. Translate every original input, including zero, by $T$ and assign it coefficient one. For a gate with children carrying coefficients $i,j$, keep coefficient $`i+j`$ and also keep a wire for $`(i+j)T`$ by one addition. At a sum add the translated children. At a maximum add $jT$ to the first translated child and $iT$ to the second before comparing. Thus the old comparison is unchanged and each original wire $v$ now has value

```math
                            v+c_v T,\qquad 1\le c_v\le 2^s.
```

This takes constantly many gates per original gate and at most one addition per distinct input. It works with repeated inputs and arbitrary fan-out. The new output is valid at every signed integer price, including ties. No new maximum occurs outside the padding and the translated original maxima. At the level of polytopes the translation adds $`c_v`$ copies of the padding polytope. This identity holds through both face restrictions and projection.

Every old vertex has height between zero and $`2^s`$, since the coordinate bound can at most double at each addition. Any allowed $H$ of positive height width on a patch must involve the translated output or at least one translated original maximum. Consequently its entire exposed height interval lies in

```math
 \left[ R c(1+Aq),\ R c(1+Aq)+W\right],
 \qquad 1\le c\le s2^s\lt A,\quad W=s2^s+E\lt R .
```

Here $c$ is the output coefficient or the sum over the chosen original maxima. The extra $E$ covers all chosen padding maxima. A valid graph at these lengths has $`s\ge1`$. The degree and height bounds follow from $`s\lt2^s`$ and $`E\lt2^E`$.

For each code take the closed union of these intervals over all permitted $c$. Different codes give disjoint unions. In fact equal left endpoints first force equal $c$ by reduction modulo $A$ after dividing by $R$, then equal $q$. Unequal left endpoints differ by at least $R$.

For each patch the inverse images of its closed union under the finitely many continuous functions together form a closed set. They cover the successful points on the patch, so they contain the common limit. At that limit each function belongs to at most one code's union. This proves the stated lower bound even with changing subsets. The argument requires continuity of the proposed readings at the common limit, **without** requiring success there.

## Scope and checks

The comparison revision is `4748a37064da48bab74982547bc536078c10d755`. The [earlier section argument](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-winner-count/review.md) interpolates between parallel cuts for a volume estimate. Here the relevant quantity is the location of an exposed interval. [Earlier degree balancing](../tickets/po-lattice-flags/reuse.md) supplies a common even shift. The additional point is separation across all subset coefficients and juxtaposition of all sign patches at one price for every pairing.

This obstruction concerns absolute heights. The displayed translation can be removed by returning to the supplied graph. A charge invariant under common even translations, or a proved normalization for size minima, would require a separate argument. Neither the original two-hull test nor the whole-face rank test is refuted. The unrestricted lower bound remains **Open**. No class or priority claim is made.

The [exact replay](sections.py) checks 3,784 paired charts including spare choices and representatives, 239,696 sign patches for $`2\le m\le5`$, 229,504 tagged intervals, and an integral section fixture with a fractional control. [Lean](Sections.lean) checks the scalar section identities, centering, strict margins, bit and coefficient separation, maximum balancing, size of the guard interval and the finite continuous-cover argument. The wire geometry, simultaneous pairing argument and overall cost are written proofs. Independent review is open.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/sections.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/Sections.lean")
node graph/github_math.cjs "$r/sections.md"
```
