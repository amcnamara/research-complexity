# Adding the rank losses across faces

**DUAL · structural lower bound and a limit on its use · author argument.** The [translation test](defect.md) finds variation in the kernel of a projection. These dimensions can be charged once along successive faces. Even with all real prices and both marginal slacks, the resulting numerical tests cannot exclude a subcubic sequence. The obstruction below applies to every negative lift, to adaptive choices of faces and to arbitrary ties.

The key distinction is between the number of small supports needed **at each face** and the requirement that their entries be coordinates of **one physical lift throughout**. The bound here retains the first condition. A proof using the second one needs additional information.

## The charge

Work in the [sprint model](../../../../SPRINT.md) with $`C=C_n`$, $R=C+Q$, and $a,b$ inequalities in the two real lifts. Equations are free. Write $J=F+T$ for any nonempty face of $R$, including $R$ itself. The two summand faces are uniquely determined. Indeed $p+q$ maximizes a price exactly when both components maximize it. Thus one can recover $F$ from $J$ by testing which $p$ have $`(p+Q)\cap J\ne\varnothing`$, and likewise for $T$. Inclusion of faces implies inclusion in both summands.

Restrict the positive lift to the preimage $`Y_J`$ of $J$. Let $`m_J`$ count the original inequalities whose slacks are not identically zero there. Take affine coordinates on the affine hull of $`Y_J`$. Let $L$ be the linear part of the output map and $S$ the linear part of the slack map, retaining all $b$ coordinates including zeros. Define

```math
 H_J=S(\ker L),\qquad g_J=\dim H_J.
```

For every proper nonempty subface $J'$ we have

```math
 \begin{aligned}
 &H_{J'}\subseteq H_J,\qquad d(J,J')=g_J-g_{J'}\ge0,\\[0pt]
 &m_J\ge \dim J+g_J,\qquad
 m_J-m_{J'}\ge \dim J-\dim J'+d(J,J').
 \end{aligned}                                                        \qquad (5)
```

The common kernel of the slacks consists of lineality directions. Each projects to zero since $J$ is bounded. Thus the slack image of the direction space has dimension $`\dim J+g_J`$. Passing to $J'$ cuts that image by setting the newly tight coordinates to zero. To see equality of direction spaces, at a relative interior point of $`Y_{J'}`$ every other remaining slack is strict. Both signs of a small step annihilating the newly tight coordinates stay feasible, so they stay in the face. This proves (5) even with unbounded fibers. Along any descending chain we obtain

```math
             b\ \ge\ D+g_R\ \ge\ D+\sum_{J\to J'} d(J,J').               \qquad (6)
```

There is an actual use of the subcubic hypothesis here. If $`a+b=o(D^{3/2})`$, every such sum is $`o(D^{3/2})`$. A cubic sum on one chain would suffice.

For instance, apply the reasoning of [equations (2)–(4)](defect.md#subtracting-affine-motion) inside $J$ whenever the target tests are available on $F$. The active coordinates $P$ at a row all vanish on the lifted child. Therefore

```math
             \dim\pi_P H_J\le d(J,J').
```

A forced dimension on the left is an additive loss even when successive multipliers have overlapping supports in the original descriptions. The individual choices of preimages need no consistency from one step to the next.

## A stronger local test using both slack tables

At $J$ let any real price $w$ expose $J'=F'+T'$ inside $J$. Define its two marginal functions on the full parent summands by

```math
      s_F(w,p)=h_F(w)-w\cdot p,\qquad s_T(w,q)=h_T(w)-w\cdot q.
```

Their sum is the slack on the translated columns. A test may request all $p,q$ and both functions separately. For any integer $`d\ge0`$, all prices with $`d(J,J')\le d`$ must admit nonnegative expansions in at most

```math
                 B(m_J,d)=\sum_{i=1}^{d+1}\binom{m_J}{i}                \qquad (7)
```

distinct pairs of supporting slack functions on $F,T$. Each pair must come from one price for both bodies. A row uses the same coefficients on the two sides. The constant zero row costs nothing. One list ordered by support size works for all thresholds at the parent.

**Proof.** The support slack at $w$ on $`Y_J`$ is a nonnegative combination of the $`m_J`$ slacks by LP duality. Its coefficient vector $`\lambda`$ annihilates $`H_J`$ and has support $P$ zero on $`Y_{J'}`$. In the cone of nonnegative vectors annihilating $`H_J`$ decompose $`\lambda`$ into extreme rays. Every ray used is supported in $P$. For a ray with support $I$, the space of signed annihilators supported in $I$ has dimension one. Otherwise a sufficiently small perturbation of the ray in both signs, supported there, contradicts extremality. Hence

```math
            |I|=1+\dim\pi_I H_J\le1+d(J,J').
```

There is at most one ray per support. Its combination of slacks descends to an affine function of the output because the linear part kills the output kernel. It is nonnegative on $J$ and zero on $J'$, so it is a supporting slack, possibly identically zero. For any $`(p_*,q_*)\in F'\times T'`$ each used term vanishes at $`p_*+q_*`$. Holding $`q_*`$ fixed recovers the identity on $F$, and holding $`p_*`$ fixed gives the identity on $T$. This proves (7).

**Exact strength of the numerical test.** With all rows allowed, the least count of such distinct pairs is exactly the number of relative facets $U$ of $J$ with $`d(J,U)\le d`$. Each such facet price is tested. A nonzero supporting slack used at that price must vanish on the whole facet, so it is a positive multiple of the facet slack on $J$. Conversely every tested row lies in the normal cone of its child. Modulo the affine hull, that cone is generated by the normals of the parent facets containing the child. Those facets have loss at most the child's loss by (5). The same zero at a common maximizing pair splits the equality into the two marginal equalities. This characterization also covers repeated prices, arbitrary positive row scales and lower-dimensional summands. For a point there are no facets.

**Implication for translations.** At the root write $`J_A`$ for the maximizing face on $R$ of the [nonempty row](defect.md#set-up-and-bound) $`w_A`$. Given any integer $`d\ge0`$, one obtains

```math
 \sum_{\substack{A\ne\varnothing\\[0pt]d(R,J_A)\le d}}2^{n-|A|}
       \le 2^n B(m_R,d).                                                \qquad (7a)
```

Indeed take one rectangle per term in (7). Use all tested rows giving it strictly positive weight and all words where its first marginal slack is strictly positive. By nonnegativity and equality on the first marginal, no row meets a column exactly once. Every disjoint cell of a tested row occurs since its first slack is one. Apply the [same rectangle bound](defect.md#why-one-more-negative-row-matters). Thus almost all disjoint cells force a large first loss, for example at least $`\lfloor n/(32\log_2 n)\rfloor`$ for $`b\le n^3`$ and large $n$. This implication for the **available** dimensions no longer needs a bound on the negative lift. It says nothing about the nonlinear variation actually needed for any response. The argument works with a fresh list at any parent whose first summand admits the corresponding price and word test.

### Previously used supports need not be nested

One can instead retain a set $K$ that is the union of supports of previous nonnegative multipliers whose maximizing faces intersect in $J$. Include the empty set at the root. The sum of those multipliers is strictly positive on $K$ and zero elsewhere. Its combination of slacks exposes $J$. Use $`m=b-\lvert K\rvert`$ and $`H^K=\{v\in H_R:v_K=0\}`$. Every price inside $J$ can be extended to a price on $R$ exposing exactly its child by adding enough of the old exposing price. This follows from the finite vertex gaps. The change is constant on $J$.

For any optimal multiplier of this extended price, let $P$ be its support outside $K$. The new dimension loss is $`\dim H^K-\dim H^{K\cup P}=\dim\pi_P H^K`$. These losses still telescope, and (7) holds with $m$ and these losses. In fact the restricted multiplier annihilates $`H^K`$. Each extreme ray in that annihilator cone extends by signed coefficients in $K$ to annihilate $`H_R`$, since the missing linear functional on $`H_R`$ factors through the coordinates $K$. Adding a sufficiently large multiple of the old multiplier makes it nonnegative and leaves its readings on $J$ unchanged. Thus the same descent to a supporting slack and the two marginal identities hold. This version needs no inclusion between the actual supports of successive multipliers. The exact facet characterization above uses the full lifted faces. The numerical obstruction below also tests whole families of prices at each child, without requiring a particular support to be chosen by the designer.

## Why all these numerical tests fall short

Consider the following precise inference. Keep the actual sum and all its face incidences. Demand the numerical inequalities in (5)–(6) for nonnegative integers, retaining dimension monotonicity in place of subspace inclusion. Require the supporting slack counts (7) for every parent and all its thresholds, including all possible subfamilies of the prices. Allow arbitrary choices of later tests based on earlier ones. At a given parent the support count can use the full numerical slack functions with common coefficients. The inference retains no particular placement of the terms in physical rows and no constraints on their coefficients from a shared matrix across parents.

**Claim.** For every $Q$ and every negative lift, the numerical conditions alone are consistent with a total budget at most

```math
          2a+3D+1+\lfloor\log_2(D!(D+1)!)\rfloor .                    \qquad (8)
```

This is a limit on the lower-bound inference. It supplies no positive lift or virtual pair of that size.

Write $`\phi(F)`$ for the number of complete flags of nonempty faces of $F$, one face at every dimension, with $`\phi=1`$ for a point. Let $`a_T`$ count inequalities of the original negative lift with some strict slack over $T$. For every $J=F+T$ evaluate the numerical conditions at

```math
 \ell(F)=2\dim F+\lfloor\log_2\phi(F)\rfloor,\qquad
 g^*_J=a_T+\ell(F),\qquad m^*_J=g^*_J+\dim J+1.                          \qquad (9)
```

Use $`m_R^*`$ for the positive budget. All the dimension comparisons in (5)–(6) hold numerically because the counts in (9) are monotone under inclusion. In particular the loss assigned between two faces is their difference, so the same numbers apply along all paths. For support counts that ignore the positions of the previously paid rows, all prices at a child are included at this one assigned loss.

**Flag estimate.** For any integer $`r\ge0`$, the number of nonempty faces $G$ of $F$ with $`\ell(F)-\ell(G)\le r`$ is at most $`2^{\min(r,\ell(F))}`$. At any fixed rank the sum of $`\phi(G)`$ is at most $`\phi(F)`$ by extending flags. Hence for $`f=\dim F`$,

```math
 \sum_{G\subsetneq F}2^{\ell(G)}
 \le \phi(F)\sum_{i=0}^{f-1}4^i
 \lt \tfrac23\,2^{\ell(F)} .
```

Here and below only nonempty faces enter. Every proper face loses at least two. For $r=0,1$ only $F$ occurs. For $`r\ge2`$ the count is at most $`1+(2/3)2^r\le2^r`$. Truncate $r$ at $`\ell(F)`$ since all values are nonnegative.

**Negative rows.** At most $`\binom{a_T}{t}`$ subfaces $`T_1`$ of $T$ have $`a_T-a_{T_1}=t`$. The newly tight indices determine the full lifted face within the preimage of $T$, and projection recovers $`T_1`$. No uniqueness of lifted points is necessary.

**Joint count.** Consider all parent facets that contain at least one child of assigned loss at most $d$. Each such facet $`G+T_1`$ itself has loss at most $d$. Write $`l=\ell(F)`$. By uniqueness of the two faces and the preceding estimates their number is at most

```math
 \begin{aligned}
 \sum_{t=0}^d \binom{a_T}{t}\,2^{\min(l,d-t)}
 &\le \sum_{t=0}^d\binom{a_T}{t}\sum_{j=0}^{d-t}\binom lj\\[0pt]
 &=\sum_{i=0}^d\binom{a_T+l}{i}
 \ \le\ \sum_{i=1}^{d+1}\binom{m_J^*}{i}.                              \qquad (10)
 \end{aligned}
```

The first inequality counts subsets on $`\min(l,d-t)`$ positions. The equality is Vandermonde's identity. The last inequality uses $`m^*_J\ge a_T+l+1`$. The parent facet count therefore passes even the common affine test (7) for all thresholds at once. The family of incident facets grows with $d$. In particular (7a) passes with the same assigned losses, because the facet list itself gives the requisite rectangles. Taking subsets of prices or adapting the choices cannot increase the count needed at any threshold.

Finally $`\phi(C_n)\le D!(D+1)!`$ by the [binary flag argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md#a-limit-on-iterating-these-bounds). A vertex triangulation of the binary hull has at most $D!$ top simplices by integer volume in the unit cube. Every face flag extends through a flag of simplices by purity on each successively larger face. The minimal containing faces recover the original flag, and each top simplex has $(D+1)!$ flags. The empty, singleton and doubleton words span the required full dimension. Applying this to (9) gives (8).

Thus if the negative cost is $`o(D^{3/2})`$, the numerical conditions admit $`o(D^{3/2})`$ total cost. Replacing either lift, using separate factors, or testing the [padded pair](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) leaves this limitation in force whenever the new negative cost is still subcubic. The result is uniform over actual choices of $Q$.

## What remains undecided

The [individual translation bound](defect.md) concerns the **required** variation of choices of preimages. Equation (5) budgets the **available** directions. Replacing the former by the latter discards information. For example, when $Q$ is a point the required nonlinear variation is zero whatever hidden directions the positive lift may have. The numerical values in (9) are not asserted to be realized dimensions. In particular the claim does not cover an argument using the actual intersection of supports, the feasibility of one collection of hidden directions at different parents, or a separate obstruction imposed by the negative lift on which directions can be used.

For a cubic inference from (6) it would be necessary to force large actual losses beyond the numerical tests or combine incomparable faces by controlling repetitions. Counting each projection of the same kernel separately has no justification. This leaves the unrestricted decision open.

## Verification and attribution

[Budget.lean](Budget.lean) checks the scalar proper-rank estimate from the flag bounds, the truncated binomial sum, its convolution and the final inequality (10) from the per-rank counts. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound` on the four printed declarations. The polyhedral arguments, face inputs to these estimates and the scope of the inference are hand proofs. No independent review.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-dual
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Budget.lean")
node graph/github_math.cjs "$d/charge.md"
```

[The initial lower bound](defect.md) is pinned at `acf620323f55b72e0a7ed621503951e82cf54574`. Older repository links use `7640c81f7cd1f9186b8feccc37c0f4814f85907b`. The [projection argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) already budgets flags for scalar comparison trees. The [joint-feature argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/joint-feature/span.md) already counts extreme rays by their supports. The additional steps here are the loss in the physical slack kernel across successive faces, the two simultaneous marginal identities and the joint numerical obstruction using actual losses on the negative lift.

[Fukuda, Proposition 2.1](https://www.cs.mcgill.ca/~fukuda/download/paper/minksum031007jsc.pdf#page=5) gives the common-price and uniqueness theorem for faces of a sum, citing Gritzmann and Sturmfels. The [journal article](https://doi.org/10.1016/j.jsc.2003.08.007) is from 2004. [Braun et al., v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) concern nonnegative rank for a pair of polyhedra. Here each term has to be an affine supporting slack on an actual sum face. In addition to the [earlier searches](defect.md#verification-and-attribution) I compared face flags, projection cones and common refinements in the program and paper indexes. Offline citation checks included the Fukuda DOI, 1104.1023, 1204.0957 and its publication DOI. Coverage remains partial, particularly for earlier references and non-CS material. Priority is open.
