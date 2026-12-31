# How much can simultaneous wall incidences charge?

**WALL · Structural lower bounds · Author argument.** The [cubic question](../../../../SPRINT.md) is open. The failure here concerns a way of proving the lower bound. Even when the edge is selected after both lifts, the logarithms of **all chains of actual sum faces** in overlapping intervals cannot force cubic cost by controlling reuse through face containment alone. The bound is local enough to apply at a face retaining all but a few bits. It includes changes of the negative optimizer inside a single target wall.

Write $`C=C_n`$ for the hull of the binary singles and pair products $`p(x)`$, $`D=n(n+1)/2`$, $Q$ for any nonempty real polytope in this space and $`R=C+Q`$. Fix one real lift apiece with $`a,b`$ physical inequalities respectively. Equations are free. Allow affine outputs, unbounded fibers, degeneracy and arbitrary sharing within a lift. Prices range over the full space, with no error. Logs are binary. Only the **negative** lift is needed for the incidence estimate.

## 1. The incidence bound

For nonempty faces $`X\subseteq Y`$ of $R$, let $`\Phi_R(X,Y)`$ count flags from $X$ to $Y$ with one face at each dimension, including both ends. Let $`N_R(X,Y)`$ count all nonempty strict chains in this interval, including singletons. Both are one when $`X=Y`$. Define the same counts for $C$.

Write $`X=C_X+Q_X`$ for the exposure by a price giving exactly $X$. The two summand faces are determined by $X$. Indeed, in **every** decomposition of a point of $X$, both summands maximize, and every pair of maximizers works. Both assignments preserve inclusion. Take

```math
 k=\dim Y-\dim X,\qquad d=\dim C_Y-\dim C_X .
```

No inequality $`d\le k`$ is needed. Let $`A(X)`$ denote the set of negative rows tight on the entire preimage of $`Q_X`$, omitting rows tight on the entire lift. Set $`s=|A(X)\setminus A(Y)|`$. In the affine hull of the preimage of $`Q_Y`$, let $c$ be the rank of these $s$ rows on directions. Then

```math
 \boxed{\displaystyle
 \Phi_R(X,Y)\le
 \binom{s}{c}(c+1)^k(k+1)^d\,\Phi_C(C_X,C_Y).}                 \qquad (1)
```

In particular the cost of the first factor in bits is at most $s$. Those are actual negative rows between the two lifted faces. They can recur in other intervals.

### One basis can follow a whole flag

Work on the $k$-dimensional price space $H$ of linear forms on directions of $Y$ annihilating directions of $X$. The cone $K$ of prices making all of $X$ optimal in $Y$ is full-dimensional and pointed in $H$. By face and normal cone duality, a flag in (1) corresponds in reverse order to

```math
 \{0\}=F_0\subsetneq F_1\subsetneq\cdots\subsetneq F_k=K,\qquad \dim F_i=i.
```

Indeed the cone for each intermediate face is cut out by the additional equalities of its winning points. A price exposing precisely that face has strict gaps to the remaining vertices, giving the asserted dimension. A face of $K$ determines its span and conversely is the intersection of $K$ with that span.

In $H$, $K$ requires both $`C_X`$ optimal in $`C_Y`$ and $`Q_X`$ optimal in $`Q_Y`$. Restriction of prices to these summands is defined since the direction space of $Y$ contains both direction spaces. In the negative lift restricted to the preimage of $`Q_Y`$, pull the latter price back to the lift's direction space. Its optimality at a relative interior point of the preimage of $`Q_X`$ is equivalent to optimality on that entire preimage. The cone of such objectives is the nonnegative span of the $s$ tight outward normals by the polyhedral normal cone formula. This applies directly to unbounded polyhedra. Equivalently, a direction testing separation from that span would improve the objective while preserving feasibility for a short positive step.

A nonnegative combination can be reduced to an independent support by removing a dependence up to the first zero, then completed by zero coefficients to a basis of rank $c$. The linear pullback of **all** of $H$ lies in the tight span since the pullback of the spanning cone $K$ does. Consequently $K$ is covered by at most $`\binom{s}{c}`$ closed cones. Each is the intersection of the target condition with the $c$ coordinate inequalities of a single basis. At rank zero this is one member with no additional tests.

For each flag **one** member $B$ of this cover satisfies

```math
 \mathop{\mathrm{span}}(B\cap F_i)=\mathop{\mathrm{span}} F_i
 \quad(0\le i\le k).                                               \qquad (2)
```

To see this, start at zero. At step $i$ choose a point $z$ in $`F_i`$ belonging to a smallest number of members among points there whose membership list is contained in the preceding list. The preceding point qualifies. For any $`y\in F_i`$ a small step $`z+t y`$, $`t\gt0`$, stays in $`F_i`$ and retains every strict exclusion by finiteness and closedness. By minimality it belongs to every member containing $z$. Subtraction puts $y$ in the span of the intersection with each such member. The last nonempty list therefore suffices at every step. This argument allows many bases to be needed across different flags.

### Recovering the flag from the basis and the target projection

The projected target faces along the flag form a weak chain between $`C_X`$ and $`C_Y`$. Extend it to a full flag of that interval. The weak chain can be specified inside this flag by the first position at which each of the $d$ dimension thresholds is reached. All are reached or passed by the end, with several thresholds allowed at the same position. This gives at most $`(k+1)^d\Phi_C(C_X,C_Y)`$ descriptions.

Now descend from $`F_k`$ toward $`F_0`$. Suppose the preceding span of dimension $`i+1`$ is known. In $`B\cap F_i`$ pick a point in its relative interior. By (2) it is also in the relative interior of $`F_i`$. The target equalities there are known from the projected target face. Together with the tight basis coordinates there they cut out precisely $`\mathop{\mathrm{span}} F_i`$ inside $H$.

For the last assertion, all these forms vanish throughout $`B\cap F_i`$ by relative interior, hence on its span. Conversely any direction in their common kernel permits short steps of both signs in $`B\subseteq K`$. Since their midpoint lies on the face $`F_i`$, the direction belongs to its span. This also handles projected ties and redundant rows.

Within the preceding span, the drop is one. If the known target equalities give the drop, record zero. Otherwise record one tight basis coordinate nonzero on that preceding span. Its kernel there gives the drop. This costs at most $`c+1`$ choices per step. The recovered spans determine the entire original flag, which proves (1). In particular the proof never multiplies the number of bases once per rank.

## 2. Localization by the number of surviving words

For **every** nonempty face $F$ of $C$ with at least $`2^{n-h}`$ vertices, $`0\le h\le n`$ integral,

```math
 D-\dim F\le 6hn,\qquad
 \log\Phi_C(F,C)=O(hn\log(n+1)).                                    \qquad (3)
```

There is no requirement on which vertices survive. A projection onto $`C_{n-h}`$ suffices since its vertices must be images of vertices. The flag bound needs more than a small codimension because the directions divided out might in principle have very large integer coordinates.

### Finding integral differences

Start with the family of words of $F$. If a single coordinate or pair has no complete axis edge or square, respectively, erase those coordinates and keep the distinct projected words. For an erasure of $u$ bits every fiber has size at most $`2^u-1`$. The density in the remaining cube therefore grows by at least $`4/3`$. After $j$ erasures we have $`4^j\le 3^j2^h`$, so $`j\le 3h`$. At most $6h$ coordinates are erased. Let $m$ remain. Each singleton and pair among them now occurs as a complete edge or square with all other **remaining** bits fixed. The fixed bits can differ for different tests.

For each projected word select one original representative. In the projected display of singles and pairs, taking the alternating sum on a square gives exactly the unit pair vector. The same four original points with the same signs give a vector in $`\mathrm{dir}(F)`$ with every entry bounded in absolute value by two. For a singleton use a difference along an edge, then remove the incident pair coordinates by subtracting at most $`m-1`$ of the preceding vectors. Thus for each of the $`D_m=m(m+1)/2`$ retained display coordinates $i$ there is an integral $`u_i\in\mathrm{dir}(F)`$ projecting to the corresponding unit, with entries bounded by $2n$. This includes the empty list if $`m=0`$.

### Bounding the flag count

In the other $`r=D-D_m\le6hn`$ coordinates take the residue of $`v-\sum_i v_i u_i`$, summing over retained coordinates. Its kernel is precisely the span of the $`u_i`$, contained in $`\mathrm{dir}(F)`$. Every price exposing a face containing $F$ annihilates the kernel. Thus each such face is the full pullback in $C$ of its image face, and inclusion and distinctness survive. A saturated flag above $F$ maps to a chain with fixed dimensions, since every face dimension drops by $`D_m`$. Different such chains extend to disjoint sets of full flags of the image.

All image vertices are integral in the box $`[-L,L]^r`$ with $`L=1+2nD`$. The image has full dimension $r$ because $C$ is full-dimensional, as witnessed by the words of weight at most two. Triangulate it using its vertices alone, for instance by pulling. Each top simplex has volume at least $`1/r!`$ by its integer determinant. There are at most $`(2L)^r r!`$ top simplices. Every full flag is represented by a simplex flag, extending within the triangulation of each successive face by purity. The smallest original face containing each simplex recovers that level. There are $`(r+1)!`$ flags per top simplex. This gives (3), including the point case. The residue is used solely to bound incidences.

## 3. The simultaneous obstruction

Use $`U(X)`$ and $`P(X)`$ on the **actual** face poset of $R$, with

```math
 \begin{aligned}
 U(X)={}&(2+\lceil\log(1+a)\rceil)(D-\dim X)\\[0pt]
 &+(1+\lceil\log(1+D)\rceil)(D-\dim C_X)
 +\lceil\log\Phi_C(C_X,C)\rceil,\\[0pt]
 P(X)={}&|A(X)|+U(X).
 \end{aligned}
```

Both are nonnegative integers, nonincreasing under inclusion and zero at $R$. For every interval at once,

```math
 \log N_R(X,Y)\le P(X)-P(Y)
 =s+U(X)-U(Y).                                                      \qquad (4)
```

Indeed $`N_R\le 2^{2k}\Phi_R`$ by extending chains to flags and marking ranks when $`k\ge1`$, with equality of counts at $`k=0`$. In (1) use $`\log\binom{s}{c}\le s`$, $`c\le a`$ and $`k\le D`$. Concatenation through $`C_Y`$ bounds $`\Phi_C(C_X,C_Y)`$ by $`\Phi_C(C_X,C)/\Phi_C(C_Y,C)`$. The extra $d$ in the potential pays the rounding loss if $`d\ge1`$, and if $`d=0`$ the two target faces coincide.

Suppose $`a\le n^3`$, as eventually on the hypothesized sequence. Then $`U(X)=O(D\log(n+1))`$ globally and **$`U(X)=O(hn\log(n+1))`$** whenever $`C_X`$ has at least $`2^{n-h}`$ words, since $`\dim X\ge\dim C_X`$. The constants are absolute.

### What an additive lower bound would need

For a physical positive row its tightness on **whole** preimages defines an order ideal, a set of faces closed under passage to smaller nonempty faces. Its charge on an interval can be counted when it is tight on the smaller face and is released at the larger one. Suppose a nonnegative weight $`\lambda_i`$ is put on each of any finite list of intervals $`[X_i,Y_i]`$, after seeing the lifts if desired. A reuse bound based solely on containment imposes

```math
 \sum_{i:X_i\in J,\ Y_i\notin J}\lambda_i\le 1
 \quad\text{for every order ideal }J.                              \qquad (5)
```

Then (4) gives

```math
 \sum_i\lambda_i\log N_R(X_i,Y_i)
 \le \max_i P(X_i)\le a+O(D\log(n+1)).                              \qquad (6)
```

Only the ideals $`\{X:P(X)\gt t\}`$ at integer levels $`0\le t\lt\max_i P(X_i)`$ are needed. Each interval crosses exactly its potential difference in levels. The empty sum is zero. Thus even granting one inequality of lower bound per bit, this approach cannot contradict $`a+b=o(D^{3/2})`$.

More precisely, if the largest load in (5) over the **actual negative rows pulled back by** $`X\mapsto Q_X`$ is $M$ and the largest load over the levels of $U$ is $T$, the same proof gives the bound $`Ma+T\max_i U(X_i)`$. Empty maxima here are zero. An argument normalizing weights only on actual positive rows and obtaining a cubic charge must therefore allow either unbounded negative reuse or a level of $U$ with load of order at least $`n/\log(n+1)`$ along a subsequence. Containment alone excludes both. A level set need not be an actual row.

### Use at record sizes

Take the [launch inequality](../../reports/2026-12-31-063034-startup.md) at `0d59c9391e62a2940e636c7e09af15873fcf95e4` as the shared record observation. At positive record minima of $`V(n)/n^3`$ tending to zero, use any pair attaining **total separate cost** $`V(n)`$. If a common restriction at $X$ projects its target onto a translate of $`C_{n-h}`$, $`1\le h\lt n`$, then $`|A(X)|\le3hV(n)/n`$. Indeed the active rows on both sides can be made equations and the smaller size has cost at least $`V(n)(1-h/n)^3`$. Consequently for any family of such starts with loss at most $h$, (6) is bounded by

```math
 3hV(n)/n+O(hn\log(n+1))=o(hn^2).
```

This is exactly the scale at which the attempted net charge must instead be $`\Omega(hn^2)`$. Even choosing the whole family simultaneously and allowing every negative optimizer does not close this gap by (5). With varying losses the bound applies separately at each cap. It also gives a global ceiling for every choice of edges, with no common start required.

The record statement is used only at that exact cost. The [separate-lift minimum](../sf-normalize/normalization.md) at `b1c9622dd37546b3a21435f5d6c463856e921cd1` would qualify. Its opposite signed support changes are additional information absent from (5). No property of the joint-factor minimum is transferred. The [padding challenge](../sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8` concerns a different claim about comparable-cost bodies. Equation (1) and the global obstruction apply again with the actual negative lift after any padding or replacement. They require no shared factor.

### Projected walls

An affine image of a face has an inclusion-preserving injection of its face poset back into that face, by taking whole inverse images there. Indeed a price on the image pulls back to a price on the source, and the image of the maximizing set is the full maximizing set. A face of a face is a face. Iterate for any chosen sequence of exposures and images. Each interval on the resulting body gives an interval upstairs, the chains inject, and the row tests are precisely those on the pulled-back faces if the lifts are retained. This justifies applying (6) to many different projected walls with (5) tested in the original poset. It does not identify tight rows across changes of lift.

## Checks and comparison

The [reviewed wall incidence argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-incidence/review.md) at `284975aebb9755f68ebe889f6e1a7004b269d9bd` uses a basis cover on the positive side for one rank. Here a **negative** basis follows all ranks of one flag in an arbitrary interval of the sum. The [image-face review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-image-faces/review.md) at `20bf9a4e5e37dbabfead626cb746d9746ed077b2` counts faces of a single image. The [binary flag ceiling](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` uses simplex volume and forward rules on a binary target. The actual sum can be nonbinary. Equations (1) and (3) localize the new comparison to its intervals and to the number of surviving words. The [overlap calculation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/overlapping-bases/reuse.md) at `41ee758ad98f337c4dda2796f23a0521f84c839b` uses extra structure on reused rows, outside (5).

[Flags.lean](Flags.lean) proves (2) for a finite homogeneous linear cover of a nested chain of cones, the one-step density calculation from fiber bounds, the deletion arithmetic and the level-cut sum. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all seven printed statements. The geometric reduction to that cover, recovery of the flag, integral differences, volume estimate and application to $V$ are hand proofs.

[check.py](check.py) checks all 65,535 nonempty families of four-bit words, including families that are not faces. It verifies density gains, the integral differences and coordinate bounds. For the price cone obtained by intersecting the positive octant with the cone on the diamond with section vertices $`(1,-1),(3,1),(1,3),(-1,1)`$ at height one, exact signs test all ten flags. Each of four three-ray bases serves five flags and two suffice together. The test uses a point on the ray, a step toward the adjacent ray and a smaller step toward the center. It illustrates why (2) chooses a member separately for each flag.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-wall
python3 -B "$t/check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Flags.lean")
node graph/github_math.cjs "$t/flags.md"
```
