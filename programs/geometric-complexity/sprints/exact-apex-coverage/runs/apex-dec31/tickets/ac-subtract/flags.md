# What a common exposed face can charge

**Author result for [faces](../../../../../../OBLIGATIONS.md).** In the [apex model](../../../../SPRINT.md), any sequence of common face restrictions and linear images that retains an expensive target also retains a base of comparable extension complexity. If the target still adds a point outside the base, the residual loses at most **one** dimension of the paid aggregate. With at most one additional gate per physical maximum, it can be made to lose none, simultaneously for every such sequence. This decides the direct common-face test. The general size bound remains open.

## Budget and identity

Use one graph at size $k$ with $s$ binary additions and maxima in total. There are $g$ physical maxima. The inputs are zero and the coordinates of $`(a,y)\in\mathbb R^{1+d}`$, $`d=k(k+1)/2`$. As in the brief, $`C=\mathrm{conv}\{(0,p(x))\}`$ for the singles and distinct pair products of binary words, $`e=(1,0)`$ and $`K=\mathrm{conv}(C\cup\{e\})`$. Write $P$ for the Minkowski sum of all maximum-wire polytopes, each once, including unused gates. Exact coverage means a nonpoint exposed face on some physical maximum at every generic simple apex contact. All prices are real, with unrestricted sharing, depth and repetitions. No output, randomization or accuracy loss is allowed.

By the [exact subtraction review](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md#exact-subtraction), coverage is equivalent to

```math
 P+C=Q+K,\qquad Q=P\cap(P+C-e).                                      \qquad (1)
```

This uses lattice steps at generic contacts, including those arbitrarily close to other walls. The full identity includes the nongeneric limits.

Use ordinary real extension complexity $`\mathrm{xc}`$, counting inequalities with affine maps and equations free. There is a paid bound $`\mathrm{xc}(P)\le 2g`$. In the [load description](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/moves.md#exact-load-accounting), give each maximum one direct unit. A sum sends its merged total to both children, counting both occurrences. A maximum splits its merged total into two nonnegative variables summing to it. Return the loads at coordinate inputs. These are two inequalities per maximum. For inclusion, mix the child slopes by the splitting proportions in forward order, arbitrarily at zero load. Multiplying by each total and summing telescopes to the output loads. Conversely a price exposing a vertex of $P$ admits coherent choices maximizing at every gate, so every vertex is attained. The description works with any number of simultaneous witnesses and charges a last comparison and each shared supplier once.

## Common restrictions

Apply any finite sequence of the following operations to the four bodies of (1), using the same operation on each at each step.

* Take the face maximizing one fixed linear functional, with all maximizers retained.
* Take a linear image in any dimension.

Choices may depend on the graph and the preceding bodies. Translations for coordinates can be handled separately. Denote the resulting bodies by $A,B,D,T$ respectively in the order $P,C,Q,K$. Always

```math
                 A+B=D+T,\qquad \mathrm{xc}(A)\le 2g .
```

Faces of sums add, and imposing the face equation on a lift costs no inequalities. There are only three possibilities for $T$.

1. It is a point.
2. It equals $B$. Then $A=D$ by cancellation of support functions.
3. It is $`\mathrm{conv}(B\cup\{t\})`$ with $`t\notin B`$.

Indeed an image just carries the extra point along. On exposing a face, that point wins alone, loses, or ties with the base face. The first two alternatives are permanent up to overlap. Consequently

```math
                \mathrm{xc}(T)\le \mathrm{xc}(B)+2 .                        \qquad (2)
```

For case 3 homogenize the lift of $B$ at weight $`0\le\lambda\le1`$ and add $`(1-\lambda)t`$ to the homogenized output. At zero weight all recession directions have zero output since $B$ is bounded. If $T$ has a face projecting to a correlation hull on $m$ bits, the [C1 bound](../../../../../../LITERATURE.md) therefore gives $`\mathrm{xc}(B)\ge (3/2)^m-2`$. This includes an arbitrary number of common restrictions before the final reading.

### How much can the residual collapse?

In case 3 the intersection is still exact,

```math
                   D=A\cap(A+B-t).                                           \qquad (3)
```

Both inclusions of $D$ into the right side follow from the sum identity by support cancellation and $`t\in T`$. Conversely a point in the intersection plus $T$ lies in $A+B=D+T$, which implies membership in $D$ by the supporting halfspaces. This derives (3) anew. General projections need not preserve intersections.

Write $`V_E=\mathrm{span}(E-E)`$. Then

```math
 V_T\subseteq V_A,\qquad V_D\subseteq V_A,\qquad
 \dim V_A-\dim V_D\le 1 .                                                     \qquad (4)
```

To see the first containment put $`f=h_A-h_D=h_T-h_B=(\langle t,\cdot\rangle-h_B)_+`$, using support functions. Take $u$ with $`f(u)\gt0`$ by strict separation. For $`w\perp V_A`$ the value $`f(u+rw)`$ is constant for all real $r$, since $`D\subseteq A`$. Thus $`\langle t-b,u+rw\rangle\gt0`$ for every $`b\in B`$ and every $r$. This forces $`w\perp V_T`$.

For the dimension claim project modulo $`V_D`$, writing bars for the images. If $`\bar t\in\bar B`$ then $`\bar A=\bar D`$ is a point. Otherwise $`\bar T`$ is a translate of $`\bar A+\bar B`$. On the nonempty open convex cone

```math
        U=\{u:\langle\bar t,u\rangle\gt h_{\bar B}(u)\}
```

the face of $`\bar T`$ is a point. So $`\bar B`$ has a unique exposed vertex there, locally constant and hence a single vertex $`b_*`$ on all of $U$. On the boundary of $U$ continuity gives $`\langle\bar t-b_*,u\rangle=0`$. Therefore $U$ is the entire open halfspace $`\langle\bar t-b_*,u\rangle\gt0`$. Otherwise a segment inside that halfspace from $U$ to a missing point gives a boundary violation. For each $`b\in\bar B`$, $`\bar t-b`$ is positive on that halfspace, hence a positive multiple of $`\bar t-b_*`$. Thus $`\dim\bar T\le1`$ and the same holds for $`\bar A`$. This proves (4).

If $`t\notin\mathrm{aff}(B)`$ the base directions themselves survive in the residual. Take $v$ constant on $B$ and strictly higher at $t$. Writing superscripts for maximizing faces gives $`D^v=A^v+B-t`$. Even when $`A^v`$ is a point, the expensive base face is now on the unpaid side.

### Simultaneous masking at physical cost

In a covering graph $`g\ge1`$. Add the maximum wires by $`g-1`$ physical sums to form a wire with polytope $P$. Feed it twice to a new maximum. The aggregate becomes $2P$ and the residual becomes $Q+P$ by (1) and uniqueness. The new comparison has no independent switching requirement. At every sequence ending in case 3 the new residual is $D+A$, so it spans all the directions of $T$ by (4). The same construction with an additional $j$ doublings before the repeated maximum adds $`2^jP`$ to both terms. The residual width in each direction then dominates $`2^j`$ times the old aggregate width there. This is a supplied-graph control, with an explicit cost increase. It makes no assertion about a minimum graph or about trimming a recognizable common summand.

## The missing payment

[CONES, sections 3–4](../../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones/cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit) obtains a full pyramid identity after restriction from a model supplying a lift of the **positive sum itself**. It charges that one lift for all translated base columns, allowing their translations to depend on the row. Here (1) supplies a lift only for $A$. The direct product charges $`2g+\mathrm{xc}(B)`$ for $A+B$ and two copies of the paid lift plus $`\mathrm{xc}(B)`$ for the intersection in (3). Equation (2) shows exactly why dropping that base term in this accounting loses the lower bound. It gives no lower bound on the best joint lift of $A+B$. Nor does a small lift of a sum in general price a summand, as [Hertrich and Loho, v4, Theorem 4.7](https://arxiv.org/pdf/2411.03006v4#page=15) illustrate for a permutahedron.

The first missing implication is a way to pay for the desired columns or the residual face **from the original physical wires**, avoiding the full base lift. Case 2 cancels the target from the identity. In case 3 collapsing $D$ while retaining a target of dimension at least two is impossible even before padding. A lower bound obtained directly on a face of $A$, or a different joint representation, would evade the direct product objection.

## Provenance and checks

Internal links above refer to published revision `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The [positive-body addition](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) is an earlier control for a paid full sum. Here the added body omits the base and the direction test uses (4). The flag analysis and dimension argument are hand proofs, with no independent or formal verdict claimed. The quantitative illustration uses [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) for the ordinary correlation hull, affinely equivalent by retaining the upper triangle including the diagonal. No compilation premise is used. Priority remains open.
