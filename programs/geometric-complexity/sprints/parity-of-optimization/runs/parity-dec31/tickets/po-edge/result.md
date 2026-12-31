# One physical maximum can be the only odd comparison on every required wall

**Author counterexample to counting earliest gates. The size question is open.** This concerns [the gate rule](../../../../TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change) for the [signed obligation](../../../../../../OBLIGATIONS.md). The [control calculation](controls.md) gives exactly $`2^{n-1}`$ attainable pair walls for the comparison in the brief. The following stronger failure needs neither a favorable topological order nor a doubled occurrence of the distinguished gate.

## Statement

Start with **any supplied** graph of size $s$ in the brief, with output $F$ valid for a given $`n\ge2`$. There exists a parity-equivalent graph of size $`O((s+D+1)^6)`$ using just the prices, zero, binary addition and binary maximum. Its last gate is a single maximum. For **every** pair of words and **every** generic point of its actual wall, simultaneously,

* every earlier physical gate has even exposed length, including gates outside the reached computation,
* the two inputs of the last maximum have equal even lengths and are translates on the exposed face,
* the last maximum switches strictly between them across the wall and has odd exposed length.

Thus **all $`\binom{2^n}{2}`$ pairs** must use this same physical gate. This is the sharp unrestricted maximum over supplied valid graphs with no size cap. The relative overhead is polynomial even if the starting graph has extensive sharing, repeated comparisons, arbitrary depth or large invisible terms. No existence of a small starting graph is assumed. For $`n=1`$ the single hinge in the brief already gives the sole pair.

The result is an audit of [signed wall concentration](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/concentration.md) at `c691460ccd4b460f8770211cf61912e67aab2ca0`. That argument controls the **net** change after subtracting signals. Such cancellation alone could leave earlier odd physical switches. The extra steps here are integral scaling, doubling before all radius tests, and tracking the two physical parts of every signed wire. The argument works for any supplied homogeneous positive lattice graph at its odd walls with a unit transverse coordinate. The correlation hypothesis only specifies the walls and their residues.

## Why the prescribed walls are present

Let $`p(x)`$ list the singles and all pair products, $`D=n(n+1)/2`$, $`C_n`$ their hull, and $`h_n`$ its support. As in [the pre-launch note](../../../../TRANSFER.md#2-what-equality-modulo-two-means-geometrically), a wire is the support of a lattice polytope. Addition takes Minkowski sums and maximum takes the convex hull of a union. In particular $F$ is convex, homogeneous and subadditive.

The negative product of the Hamming distances to distinct $x,y$ is quadratic on words. Dropping its constant gives a price exposing just this pair. Their normal cone has relative interior in the hyperplane normal to $`d=p(y)-p(x)`$. On a full-dimensional common linearity cone with winner $x$, the slope of $F$ is congruent to $`p(x)`$ coordinatewise. Scale a rational interior point to a deep integer point so that adding any coordinate vector stays inside, and subtract the two output congruences.

At a generic point of the pair wall, the two adjacent linear pieces of $F$ have slopes $`a,b`$ on the $x,y$ sides. Continuity and convexity give

```math
 b-a=\lambda d,\qquad \lambda\in\{1,3,5,\ldots\}.
```

Indeed a changed singleton coordinate of $d$ is a unit and the slopes have the prescribed distinct residues. Orient a transverse coordinate vector $e$ so that $`d\cdot e=1`$. Near a generic wall point every wire is linear on each side. Its exposed face is a point or a segment parallel to $d$, and its length is the right slope minus the left slope along $e$. We first exclude all extraneous hyperplane intersections for both graphs. The last paragraph of the proof removes the extra exclusions.

## Two continuations

Use the fixed integer vector $v$, positive integer $K$ and continuous homogeneous $`\rho`$ from the [radius audit](radius.md). These depend on the supplied graph, with one choice covering the entire price space. For either sign $`\sigma`$ let $`z_\sigma=Ku+\sigma\rho(u)v`$ at price $u$. The following form of the published two-sided extrapolation avoids scaling the slope difference.

```math
 A_\sigma(u)=F(z_\sigma+u)-F(z_\sigma),\qquad
 \max(A_-(u),A_+(u))=F(u). \qquad (1)
```

The upper bound on each difference is subadditivity. If $`\rho=0`$, both differences are exact by homogeneity. Otherwise at least one half of the radius segment is linear, by the one-cut property. On that half, $u$, $`u+\sigma\rho v/K`$ and $`u+\sigma\rho v/(K+1)`$ have a common supporting slope. Rescaling the last two directions gives equality for that sign. This proves (1) everywhere, including nongeneric ties and zero.

At a generic pair wall the cut is central. On either side both shifted samples have stable comparisons, strict or identically tied, on neighborhoods of their respective locations. By continuity of the shifts these choices persist for nearby centers, even when the center crosses the wall. The same slope applies to both terms for a fixed sign and the two displacement terms cancel. Thus on a full neighborhood of this wall point the two $`A_\sigma`$ are precisely the linear forms with slopes $a$ and $b$, in some order. The radius can itself have a kink there.

For comparison the original midpoint form with samples $`2F(Ku+\sigma\rho v)-F(Ku+2\sigma\rho v)`$ has envelope $`KF(u)`$ and local slopes $`Ka,Kb`$ by the same affine-half argument and convexity. Our $K$ is odd so this too preserves parity. Equation (1) keeps the actual unscaled difference $`\lambda d`$ between continuations.

## What the physical gates do

Represent a signed scalar as $`P-N`$ with two positive-circuit wires. Here “positive” specifies the allowed operations, and the values can have either sign. Add pairs componentwise. Negation swaps the two entries. The pair for a maximum of $`P-N`$ and $`R-S`$ is

```math
 \big(\max(P+S,R+N),N+S\big).
```

These are the [published conversion identities](../../../../TRANSFER.md#1-the-two-algorithmic-implications). Use one pair per shared signal. Below the final comparison every physical gate has even jump at the wall, for the following separate reasons.

1. The radius part uses only zero and **doubled** coordinates. Thus every physical slope in that part after doubling is even coordinatewise, by induction on sums and maxima. The initial doublings are linear. Doubling only the final radius would not justify this step.
2. The shifted inputs add linear forms to multiples of those signals. Linear wires have zero jump. Sums preserve even jumps. The raw multipliers and all partial sums implementing them obey the same rule.
3. Every signed comparison in a shifted copy is locally strict or an identical tie. The physical comparison has exactly the signed slot difference. In the strict case it inherits a single slot locally. For an identical tie the two cross sums coincide as functions on a neighborhood, so either gives its one-sided slopes. Both cases preserve even jumps. In particular no assumption about the number of coincident comparisons enters.
4. Subtraction in (1) only swaps and adds pair entries. This proves the assertion for all physical predecessors including the wires used in closing the pairs.

Write $`A_-=P-N`$, $`A_+=R-S`$ and $`B=N+S`$. Before the final maximum the two cross sums are $`A_-+B`$ and $`A_++B`$. Add $B$ to each first. The physical output is then

```math
 \max(P+S+B,R+N+B)=F+2B. \qquad (2)
```

The two slots are $`A_\sigma+2B`$. All costs are paid in the graph, and $B$ is itself a support function of a lattice polytope. Hence (2) preserves all integer residues and merely enlarges the allowed even summand. At the wall let $J$ be the jump of $B$, even by the preceding argument. Both child faces are the same exposed face of $`2B`$ translated by $a$ or $b$. Their lengths are both $`2J`$. Their respective slopes reduce to the two prescribed words on **both** sides nearby. The maximum has length $`2J+\lambda`$ and is the only odd comparison. It is reached and switches, since the slot difference crosses transversely. The two slots also certify which word wins on each nearby side.

If a nonterminal gate is desired, leave the one addition of $B$ **after** the maximum. That fixed maximum has length $`J+\lambda`$, the inputs have length $J$, and the sole consumer adds even length $J$. Its contribution to the odd jump is used once. The two placements have the same function and the same polynomial cost bound.

The proof so far holds on a dense relatively open subset of each actual wall. At every point generic in the sense of [the sprint's rule](../../../../TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change) for the resulting graph, the exposed vertex sets at all its wires are locally constant relative to the wall. All strict inequalities persist and any equality of distinct optimizing vertices contains the wall hyperplane. A tied comparison stays tied along that neighborhood. Both input faces lie on the exposed point or segment of their maximum, hence their optimizing vertices differ only in the wall-normal direction. Likewise the one-sided slopes are the extreme points of these locally fixed faces. Thus the face and switch assertions extend to every such generic point. In stating a specific $`\lambda`$ and $J$ one may use any nearby common generic point. No claim is made at a higher-dimensional exposed target face.

## What would force many gates?

For any one fixed eligible gate and generic wall, record the residue of either endpoint in each of its two even child faces. Their unordered pair determines the requested word pair, because their sum modulo two gives $`p(x)+p(y)`$. Choose a changed bit. Its pair coordinates recover all other bits of the word containing that bit, and the singles recover the other word. This bounds the gate's multiplicity by the number of distinct such child residue pairs realized on the reached walls. It does **not** bound the number of those pairs by a small function of the gate count.

For example, a bound of $`\binom{2^n}{2}/2^{c n^\delta}`$ per gate on some choice of generic witnesses in **a size minimizer at each length**, for fixed positive $`c,\delta`$, would force $`2^{c n^\delta}`$ gates by counting. The proof above defeats any smaller-than-total bound asserted for all valid graphs irrespective of size. Even the most favorable assignment of witnesses cannot spread these obligations over several gates in (2).

More precisely, let $`T(n)`$ be the least total size of a valid graph whose final maximum is the only odd gate at every generic pair wall. Then

```math
 S(n)\le T(n)\le C(S(n)+D+1)^6
```

for an absolute $C$. Thus a stretched-exponential lower bound on the shared work **below** that single gate would suffice, and has the same force up to constants in the exponent. A size-dependent bound for polynomial graphs has not been logically refuted. Excluding this one-gate pattern for every polynomial budget would itself exclude polynomial size. The test removes a proposed shortcut via the number of distinct earliest labels.

**Reopening test.** A sufficient stronger inequality would lower-bound the cost of producing the two simultaneous local continuations, allowing arbitrary even changes in the earlier wires, all the way to a single closing comparison. Any such argument must price the shifts and their shared predecessors in the [radius calculation](radius.md), or use an independent reason they cannot occur at a minimum. The [matching control](controls.md#matching-has-the-same-problem) rules out relying only on a large set of distinct differences. No new unrestricted size bound, solver, or conclusion about general real lifts follows. See [verification and credit](checks.md).
