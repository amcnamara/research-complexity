# Agreement can change on identical full sums

**Supervisor test · faces · candidate.** The [two-list test](agreement.md) can fail exponentially on a supplied lift even when the total row budget is exponential. This holds with fresh optimal duals and preimages at every contact. A second presentation of **the very same bodies**, with comparable row count, passes with one fixed partition into singletons. Thus agreement can measure the choice of description even after allowing every split of the dual payment.

## Claim

Fix a sufficiently large word length $n$, one prescribed list and its [first exposure and projection](../tickets/uw-cones/cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit) $u,P$. Put $`d=n-2\lfloor\log_2 n\rfloor-1`$. Start from any pair with $b$ positive and $a$ negative rows satisfying the entire eligible face identity (1). The projected first face has

```math
 P(R^u)=K+J,\qquad J=P(Q^u),\qquad
 K=\mathrm{conv}(0,b_X:X\subseteq[d]),\qquad b_X=(1,c_d(X)).
```

Here $`c_d`$ lists bits and unordered pair products. The identity follows by perturbations selecting exactly $k$ words. Nothing is assumed at an ineligible limit. There is a common addition and a presentation of total cost $`O(b+a+D_n+d^3)`$ preserving (1) everywhere required, also preserving a full sum if supplied, with these properties.

* At each nonempty measurement $`z_A`$ of height coefficient $-1$, single prices one on $A$ and pair prices $-2$ inside $A$ (all others zero), only a **single fixed set of at most $`p=a+O(d^3)`$ positive rows** can have a nonzero weighted change on the first face, for any optimal dual and any two preimages there.
* At $`s=\lceil d/\lfloor\log_2 d\rfloor\rceil`$, the two separate readings of [agreement (2)](agreement.md#both-separate-readings-on-one-pair) coexist on one choice of witnesses. Each gives a constant unit on each disjoint probe. One grouping depends only on $A$, the other only on $X$.
* For lists of lengths $`l_1,l_2`$, the probability of successful agreement under the uniform disjoint law is at most

```math
 \sqrt{l_1 l_2}
 \left[\min\left\{1,\left(1+4T((p+1)2^s)^{hL}\right)(2/3)^d\right\}\right]^{1/4},
 \qquad T=2^{\lfloor d/8\rfloor}.                                      \qquad (1)
```

Here one common partition into blocks of at most $s$ physical rows must work on that probe. For each $`C`$ with $`|C\cap X|=1`$, choose any crossing of direction $`b_X`$ in the projected contact face at $`z_C`$, and any two lifts on a subsegment of positive rise. Use the differences of inequality slacks from bottom to top weighted by **one** optimal dual at $`z_A`$ for that difference, divided by the rise. Everything including this dual may change for the next contact. Allow fewer than $T$ deleted contacts, up to $L$ classes, signed or positive-part readout after grouping, and in each class affine dimension at most $`h-1`$ up to a common envelope of absolute coordinate errors of sum below half. Count only nonempty disjoint probes among the $`3^d`$ pairs. The two lists can use the entire fixed presentation, but see respectively only $A$ and only $X$.

In particular $`h=L=1`$, the displayed $s$, polynomial $a$ and $`l_1l_2=2^{o(d)}`$ give exponentially small probability **regardless of $b$**. The concrete comparison below needs no hypothesis about either minimum.

## A small family inside the first face

Use a linear section $B$ of $P$ into $`\ker u`$ from [boundary, Section 3](../tickets/uw-cones-boundary/boundary.md#3-which-costs-survive). Let $M$ be a centered unit box in a basis of $`\ker u\cap\ker P`$. Take the [moving horizontal box](block-contacts.md#restricted-requirements) $`Z(v)=2\sum_i v_i((d+1)e_i-\sum_j e_j)`$ on $`[0,1]^d`$. Write $e_0$ for the height axis. Let $Y$ be the sum of intervals from zero to the following vectors, using $`c_j=1`$ on single coordinates and $`c_j=-2`$ on pairs.

```math
               e_0,\qquad e_j,\ e_j+c_j e_0\quad\text{for each tail coordinate }j.
```

Add $`B(Z+Y)+M`$ to both bodies. The face formula for sums preserves the two eligible inclusions. The new first positive face is $`F=R^u+B(Z+Y)+M`$, with projected image $`K+Z+Y+J`$. It fills its affine hyperplane since the generators span $`\ker u`$.

We need a compact inner polytope $`E\subset F`$ meeting every measurement face and touching no other facets. Use all points of $`R^u`$ whose projection belongs to $J$, costing $`b+a`$ by a common output equation. Every point of $J$ occurs by the apex identity. Add $`B(Z(v)+y(w))`$, with the $M$ component at zero. Here $w$ has single coordinates $v_i$ and pair coordinates $`w_{ij}`$ subject to

```math
 0\le v_i\le1,\quad \sum_i v_i\ge1,\qquad
 \max(0,v_i+v_j-1)\le w_{ij}\le\min(v_i,v_j).
```

The point $`y(w)`$ takes height interval coefficient zero. On the two successive generators at coordinate $j$ take respectively

```math
 ((1+w_j)/2,w_j/2)\quad(c_j=1),\qquad
 ((1-w_j)/2,1-w_j/2)\quad(c_j=-2).                                    \qquad (2)
```

Thus $E$ has cost at most $`b+a+O(d^2)`$. At $`v=1_A`$ these choices maximize every interval at $`z_A`$, as does the unique corner $`Z(1_A)`$ of $Z$. Taking a maximizing point of $J$ gives contact.

Conversely any relative facet normal at any such point annihilates the directions of $M$ since its center was used. On $`\ker u`$ it therefore factors through $P$, say with price $`(t,x)`$. It must maximize separately on every interval. The height coefficient satisfies $`t\le0`$. On coordinate $j$ the prices are $`x_j,x_j+c_jt`$. If $`w_j=0`$ the first interval is interior, so $`x_j=0`$. If $`w_j=1`$ the second is interior, so $`x_j=-c_jt`$. If $`0\lt w_j\lt1`$ both are interior, forcing $`x_j=t=0`$. Thus $`t=0`$ would kill every coordinate, impossible for a relative facet. All bits are binary, the inequalities force their pair products and the single set $A$ is nonempty. The price is exactly $`(-t)z_A`$. This proves the required exclusion. In particular the fractional description adds no spurious facet contacts. At a binary contact the tied intervals span the orthogonal hyperplane by their distinct tail coordinates.

## Which rows can change?

Apply the strict-witness argument of [CUT (21)](../../../../price-of-reuse/runs/reuse-dec31/tickets/pr-cut/reserve.md#sufficiency) **inside the first face**. Its cost here depends on the following specific description of the measured inequalities. Let $G$ be the slot description of [agreement (2)](agreement.md#both-separate-readings-on-one-pair) built from [the pivot identity](block-contacts.md#the-lift-and-the-shared-coordinates). It contains $`K+Z`$ and agrees on supports at every $`z_A`$. Hence the condition

```math
                          P y\in G+Y+J                                \qquad (3)
```

holds on $F$ and enforces every facet touching $E$. It takes at most $`a+O(d^3)`$ inequalities. With $D$ a centered basis cube in $`\ker u`$ form

```math
                F_*=\mathrm{conv}(F\cup(E+\epsilon D)).
```

Choose $`\epsilon\gt0`$ small enough that every facet of $F$ missing $E$ still holds on $`E+\epsilon D`$. This is possible by compactness and finite positive gaps. Intersect $`F_*`$ with (3) by an output equation. The result is exactly $F$, since all its relative facets hold and both sets contain it.

Use the lifted convex hull with two nonnegative weights summing to one and scale the affine constants in each branch by its weight. At zero weight a recession direction projects to zero by boundedness of the projected branch, also for unbounded fibers. The expense is the sum of the two widths plus two. In this hull block turn inequalities tight everywhere into free equations. Each measured price has a winner $`q\in E`$. Average feasible witnesses in the hull block to obtain a point with every remaining row strict, of output $y$. Mix with a preimage of $`q+\tau(q-y)`$ for small $`\tau\gt0`$ using weights $`\tau/(1+\tau),1/(1+\tau)`$. This gives output $q$ with every such slack positive. Attach (3) at $q$. Every optimal dual of the intersection must therefore vanish on all those rows by the nonnegative gap identity. This conclusion uses just one strict optimum per price and applies to arbitrary subsequent preimages.

To restore the entire ambient positive body $R'$ after common addition, take the lifted convex hull of this first face and

```math
         R'\cap\{y:u\cdot y\le h_{R'}(u)-\delta\}.
```

Choose $`\delta\gt0`$ no larger than the smallest positive vertex gap. Omit the second branch if there is no such vertex. Every vertex is retained and no new point is introduced. On the first face the weights are fixed at one and zero. Any zero-weight branch recession choice available there can be attached to **every** measured optimum. If it gives a positive slack its row has zero multiplier in every optimal dual. Otherwise that row has zero slack throughout this restriction. The weight rows have constant slacks. Thus even after this last hull, on the lift restricted by the first face equation only (3) can pay a change. All hulls, intervals and copies together cost $`O(b+a+D_n+d^3)`$. All arguments concern real size. No bound on coefficient bits is used.

## Agreement and its erasure

For favorable witnesses at each hit, expose a crossing near $`z_C`$ by the [unit-segment argument](exact-variation.md#proof-on-the-true-sum) with $`Y+J`$ in place of $J$. The tail perturbation strictly selects $X$ at a tie with the apex. The exposed summand is a point or a parallel segment. Hold its lift fixed on the unit subsegment and take the slot witnesses in (3). The price certificate there extends by zero on the expanded face rows. To lift it through the last convex hull, homogenize that certificate at the first weight. On the lower branch take the same price with a sufficiently large positive multiple of $u$ added. Its maximum there is at most the corresponding first-face maximum, by the uniform gap $`\delta`$ and boundedness. Use any lower-branch certificate with the remaining surplus on its weight. The added multiple on both branches is absorbed by the first face equation. The lower certificate pays zero on the restriction, since each positive multiplier has zero slack at weight zero by its homogeneous gap identity. The only nonzero changes are the three entries $`1,1,-1`$ of [agreement (2)](agreement.md#both-separate-readings-on-one-pair). The price and word groupings there give the two separate unit readings on exactly these witnesses.

For the other direction, restrict all partitions to the $p$ positions of (3), discarding empty blocks. This can only make agreement easier, and it preserves the class test by coordinate projection. Let $`I_A`$ be the **union** of dual supports there over all optimal splits at $`z_A`$. Every vector for a disjoint probe sums to one since $`-z_A\cdot b_X=(1-|A\cap X|)^2`$. It is supported on $`I_A`$ and vanishes on $`I_C`$, since both endpoints attain the contact optimum and hence have zero slack on every member of that union. These facts survive a new dual at every hit.

For a fixed induced partition the [Helly and thinning proof](grouped-variation.md#which-rows-must-be-identified) now uses $`((p+1)2^s)^{hL}`$ certificates. Each class needs at most $h$ blocks meeting every surviving vector, and the active subset within each named block costs at most $s$ bits. For this probe's column, any singleton hit among rows whose support contains that certificate must have been deleted. There are fewer than $T$ such hits. The thinned rectangles and Kaibel–Weltge give the bracket in (1). For one partition named with marginal probabilities $`p_1,p_2`$, its joint naming probability is at most $`(p_1p_2)^{2/3}`$ by the [product inequality](agreement.md#how-often-can-two-lists-agree). Taking the smaller bound and summing by Cauchy–Schwarz gives (1). No choice of dual needs to be announced in either list.

**Same bodies.** Start at $`R=U_n`$ with the word simplex lift and $`Q=\{0\}`$. The preceding lift of the padded full sum costs $`O(2^n+D_n+d^3)`$ with polynomial $p$. Keep the very same addition on both sides and use instead the direct product of the word simplex and interval lifts. At every hit keep the added component fixed on the unit segment. Use a fixed apex word and one fixed completion of each base label $X$. In the simplex dual the apex word has zero gap and the base word has gap one on the disjoint probe. Only the base word weight pays, independent of $C$. One singleton partition passes exactly on every nonempty disjoint probe. This presentation costs $`2^n+O(D_n+d^2)`$. The exponential separation concerns achievable agreement probabilities with short lists on supplied presentations. It does not bound an optimized cost on redesigned pairs.

## Decision and verification

Retire the implication from separate readings to common agreement even on a genuine full sum with unrestricted witness changes. Reopen on a reason why an arbitrary **small** pair permits a low-cost redesign forcing successful agreement on a constant fraction of probes with subexponential lists and $`hL(s+\log_2(p+1))=o(d)`$. Both original minima remain open.

Compared main `708d591150f80ec9d92c00cbd24b0b7136b909b3`. The strict extension is prior CUT, the slots, product inequality and counting are from the linked work including the external [Kaibel–Weltge rectangle estimate](https://arxiv.org/pdf/1307.3543v6#page=3). The fractional contact family and use of the effective rows on identical full sums are supervisor deductions. The [linked review](../tickets/uw-check-02/review.md) covers a different payment hull. Priority and independent review here are open.

[Exact replay](agreement_faces.py) checks 1,890 interval cases, 246 binary anchors, 21,588 gaps, 124,728 probe contacts, 3,820 half-grid price tests and 3,388 convex corrections. [Eight Lean statements](AgreementFaces.lean) check the interval implication, binary products, facet slack, strict correction, complementary slackness, contact zero and simplex unit with standard axioms. The polyhedral argument, quantifiers, counting and asymptotics are by hand.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/agreement_faces.py"
python3 -B "$d/agreement.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/AgreementFaces.lean"
)
```
