# Independent wall values within an additive quadratic cost of the minimum

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** Let $`k\ge3`$, $`d=k(k+1)/2`$ and $`D=d+1`$. Given *any* exact cover with $g$ physical maxima and $s$ physical gates, there is a cover with

```math
              g+d+3\ \text{maxima},\qquad O(s+d)\ \text{physical gates}           \qquad (1)
```

whose maximum values are linearly independent modulo raw prices even on the single simple wall of the empty label. There is only one copy of the old graph. This improves the [two-copy count](independent-values.md) of $`2g+4`$.

In particular let $M(k)$ be the comparison minimum, with sums paid separately. Using the [general lower estimate](strict.md), the least comparison count with this independence property is between $M(k)$ and $`(1+O(1/\log k))M(k)`$. Hence an argument that requires a dependent column on **every** cover within any fixed factor greater than one of the minimum fails for all sufficiently large $k$. This leaves exact minima open. The precision of the relative estimate matters. It does not reach an additive budget $`o(k^2)`$.

## A guard on the empty wall

Use the [sprint model](../../../SPRINT.md). Write $`h_x(a,y)=a-p(x)\cdot y`$ with singleton and distinct pair indicators $`p(x)`$. The high cone has all gaps nonnegative. On a simple wall one gap vanishes and the rest are positive. Require a physical maximum with a nonpoint face at each such real price away from proper within-wire vertex equality cuts. There is no output. Count binary additions and maxima once each, at arbitrary depth with arbitrary reuse, including discarded and repeated inputs. Raw coordinates and zero are free.

In any fixed order take the successive partial maxima of the $d$ individual base coordinates, ending with $`l=\max_j y_j`$. Fix one raw pair coordinate $b$. Use four more comparisons, denoting $`[v]_+=\max(v,0)`$.

```math
 \begin{aligned}
           P&=[l]_+,\qquad T=P-l,\qquad U=[b]_+,\\[0pt]
           W&=[b+2T]_+,\qquad X=W-U,\qquad Z=\max(a,2U-P).
 \end{aligned}                                                         \qquad (2)
```

Use the [signed pair convention](wall-rank.md). A sum of signed values uses two sums, negation exchanges slots, and a comparison uses two cross sums, one physical maximum and a sum. The signed output of each comparison equals its physical maximum minus a linear combination of earlier physical values. Thus independence of the signed columns proves the same for the physical maxima by a triangular change. The comparison $Z$ is included without feeding any later gate.

Number all old gates topologically from one to $s$. Use $`Q=2^{2s+2}`$. In the single copy keep the additions and replace each old maximum at position $i$ with copied inputs $L,R$ by

```math
                   \max\big(L+256^i QX,\ R+512^i T\big).               \qquad (3)
```

The $`d-1`$ partial maxima and (2) account for $`d+3`$ comparisons. Successive doublings for $Q$ and at most seventeen more per old position, each on two slots, supply all multiples once. This proves the physical cost in (1). The original graph already requires all raw coordinates in the ancestry of comparisons, for instance by the normal of the all-ones wall. In particular $`s=\Omega(d)`$.

**Coverage.** Where $`l\gt0`$, both $T$ and $X$ vanish on an ambient neighborhood. At the first old bend the physical comparison in the copy has the same gap, unless an earlier maximum has already supplied the contact. Where $`l\lt0`$, all base coordinates are negative. The only possible simple contact is $`a=0`$ and $Z$ compares height and zero there. These two cases are dense on every simple wall because no base coordinate vanishes identically on its hyperplane. The finite union of simultaneous vertex attainments with different heights is closed, so the boundary between the cases causes no loss of coverage. In particular there is no margin assumption.

## Independent changes on one wall

Restrict to $`a=0`$, with every nonempty score strictly negative. For each comparison find a segment in this wall where its value bends and **all earlier** values are affine. This proves the claim over the reals by removing coefficients in reverse order in any putative dependence. The conclusion also applies on any dense sample by continuity.

* For a partial maximum take all coordinates negative. Vary its newest coordinate across the unique previous peak, keeping earlier coordinates fixed.
* For $P$, move a pair coordinate across zero with all others strictly negative and bounded away from zero. Every preceding partial maximum stays affine locally since no other coordinate is close to the varying one.
* For $U$, move $b$ across zero keeping a different pair coordinate fixed and positive. For $W$, keep the unique peak at $-1$ elsewhere and vary $b$ across $-2$ with all remaining coordinates below $-3$.
* For $Z$, keep a different pair coordinate at six and vary $b$ across three. Here $T$ vanishes and $`2U-P`$ changes sign. In the two tests with a positive pair take all singletons at $-10$ and all unspecified pairs at $-10$. For the test of $U$ use four for the positive pair and $`|b|\lt1`$. In the test of $Z$ take $`2\lt b\lt4`$. These choices keep every nonempty score negative.

For a copied maximum at position $p$ put one singleton at $-1$, $`b=-2+v`$ and all other base coordinates at $-3$. On the interval

```math
                    \tfrac34\,2^p\le Qv\le\tfrac54\,2^p
```

we have $`0\lt v\lt1`$, $`T=1`$ and $`X=v`$. All earlier auxiliary forms are affine. The [two-copy band calculation](independent-values.md#independent-changes-on-one-wall) applies with no opposite graph needed. Specifically, in units of $`2^p256^i`$ each earlier input to gate $`i\le p`$ has magnitude at most $`3/256`$, by induction from the raw bound three. An addition sums two such quantities. The shifts at a maximum are at most two each in these units, so the magnitude bound three propagates. For $`i\lt p`$ the normalized left shift is at least $`3/4`$ and the right at most $`1/2`$. Thus every earlier copied comparison chooses the left arm strictly. At $p$ the normalized shifts differ by $`-1/4`$ and $`1/4`$ at the two endpoints. This gives a genuine bend. Even an old maximum comparing two identical inputs receives its own independent change.

## A cost floor for this method

Here is a limitation specific to isolating a region and paying separately for its coverage. Allow any subgraph with $q$ comparisons producing a signed signal $A$ nonnegative on **all** prices. Let $S$ be the labels on whose simple walls $A$ is positive somewhere, assumed nonempty. Use $`H_x=(1,-p(x))`$. Let $E$ be the span of one formal input-difference row per comparison, using any one consistent resolution through this subgraph. Then

```math
                E+\mathrm{span}\{H_x:x\in S\}=\mathbb R^D.            \qquad (4)
```

Indeed for $`v\in E^\perp`$ every wire has constant increment along $v$, equal to its formal slope applied to $v$. The two arms of every comparison have equal increments, so the induction holds regardless of actual choices. This is the [common kernel argument](../tickets/ac-charge/suppliers.md). Since $A$ is nonnegative on entire lines, its increment vanishes.

Suppose also that $`H_x v=0`$ for $`x\in S`$. Take a price with $A$ positive on a simple wall in $S$. If $v$ is nonzero, some $`H_zv`$ is nonzero by the empty, singleton and pair evaluations. Orient $v$ to make some evaluation negative. Move along the ray to the first time any gap with negative increment closes, the minimum of $`h_z/(-H_zv)`$ over negative increments. The price is still high, $A$ is still positive, and this newly tight label lies outside $S$. Approach along its simple wall by adding a small Hamming distance penalty to the other gaps. The penalty is affine in the bits and zero at the chosen label. Continuity contradicts the definition of $S$. This proves (4).

Consequently a signal positive on exactly one wall in this sense needs at least $d$ comparisons. The signal $T$ in (2) attains this exactly with the partial maxima and $P$. More generally, if a subgraph including the guard already provides genuine contacts on an open patch for every label in $S$, the union needs at least $D$ distinct comparisons. The common kernel of that larger subgraph annihilates $A$'s increment and all those normals, since a genuine slope difference is parallel to the normal at a generic point. Apply the same first-exit argument. This counts shared gates only once. The auxiliary part of (1) uses $`D+2`$ comparisons. This floor does not apply to every method of making values independent.

## Verification and scope

The [earlier independence proof](independent-values.md) at `c8ed1347c1233d7c2182f7c023a9c0ac01e4a06d` supplied the shifts and their [local inequalities](IndependentValues.lean). Compare [GLUE's guard](../tickets/ac-glue-layer/layer.md) which makes every old input vanish on selected missed patches. Here there are no deliberately missed patches. The protected label has its own comparison with an independent value change elsewhere. [ESCAPE's hole test](../tickets/ac-escape/holes.md) concerns the radius of an untested region. It does not require independent values. All comparisons refer to published work through `c63c0db70ac2c896ec94ceb1677568f07158b53d`. No independent verdict or priority claim attaches to this extension.

[LocalGuard.lean](LocalGuard.lean) checks the two guard cases, the active interval, equal increments, vanishing on lines and the exit calculation. Seven Lean 4.19 axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The [integer replay](local_guard.py) includes 19 triangular second differences in one three-bit example with 29 old gates including a repeated and a zero comparison. It also tests 66 wall cases including vanishing normalized margins. These check signed values and selected gaps. Coverage, the general rank and gate counts and the common kernel application are written arguments.

The comparison count is close to a minimum when starting from a minimum. The addition cost can increase and no analogous near equality for $L(k)$ is claimed. Exact subtraction still leaves the intersection unpaid. Multiple witnesses, a common last supplier and arbitrary irrelevant breaks are allowed in the supplied graph. The conclusion is structural only.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/local_guard.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/LocalGuard.lean")
```
