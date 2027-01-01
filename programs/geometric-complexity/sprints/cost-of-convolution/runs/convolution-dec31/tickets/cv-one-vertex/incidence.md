# One vertex forces many singleton labels and many incident rows

**Author candidate for [transfer](../../../../../../OBLIGATIONS.md).** Let $`C=C_n`$ in dimension $`D=n(n+1)/2`$ be the hull of singles and distinct pair products of binary words. Fix $z$ before seeing the pair. Use [the model of (1)](cone.md) with $`b\le n^A`$ for a fixed $A$ and all sufficiently large $n$. One pair $`R=C+Q`$ is exact for all signed real prices including all ties. Count both real affine lifts, $b$ positive and $a$ negative inequalities. Allow free equations, unbounded fibers, arbitrary $a$, and complete redesign. Only the local equality with one fixed vector of coefficients near $z$ is required. Write $K$ for the $k$ marked indices, including any unused marks. All logs are binary.

## Claims

Take **any** edge $e$ starting at $z$. In any sufficiently small ball around its joining price, use the projected vertex list $V$ of [visible chains, Sections 1–2](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) at `818a7b2b4290e21e407b4fead4c8ea82230b19ee`. For each member $v$ let $`F_v`$ be its entire projection fiber in $Q$. Choose the endpoint $`q_v`$ toward $z$ as explained below. Put $`h=\log |V|`$. Then

```math
 \Omega_A(D)\ \le\ h\ \le\ k_e\ \le\ k ,
 \qquad (10)
```

where $`k_e`$ counts the union of marks on **just the nonzero terms whose negative image is a singleton $`\{q_v\}`$** for some $v$. The stronger exact counting inequality is $`|V|\le\binom{k_e}{\lfloor k_e/2\rfloor}`$. This uses no approximation preprint. It improves the unconditional one-point order in [local.md (23)–(25)](../cv-translate/local.md) at `00eb0698031175440f45d71683aa99e186926eb5` for the fixed linear hypothesis. The earlier bound applies to arbitrary rules on membership bits.

There is also a restriction at the $`D\log D`$ scale. For any fixed $`0\lt\alpha\lt1`$, put

```math
 L_\alpha = \tfrac12(1-\alpha)^2 n^2\log n
           -O_{A,\alpha}(n^2\log\log n).
 \qquad (11)
```

There are at least $`2^{L_\alpha}`$ distinct boundary traces, each containing $`2^{\Omega_{A,\alpha}(D)}`$ or more members of $V$. On at least half of these traces, **every** $v$ in the trace satisfies both of the following.

* At least $`L_\alpha-h-2`$ different positive inequalities are tight at **every** preimage of the entire positive edge $`e+F_v`$.
* At least $`L_\alpha-h-k-2`$ different **unmarked** negative inequalities are tight at **every** preimage of the entire fiber $`F_v`$.

In both counts the rows can be taken with distinct nonconstant tightness patterns across the projected list, with further restrictions in the proof. The estimates remain true in an irredundant description obtained by retaining facets from the original lifts in their affine hulls. They are separate incidence estimates, with no summation of charges over vertices, edges or lifts. Taking $`\alpha=0`$ keeps the leading coefficient without guaranteeing an exponential size for every trace in that family. One still gets a nonempty trace.

Consequently, if $`k=o(D\log D)`$, exponentially many interior-visible vertices on **one** trace must each force order $`D\log D`$ omitted rows. The corresponding positive edges simultaneously force that order of positive rows. For any fixed $`\epsilon\gt0`$ the leading coefficient in both row bounds can be taken as $`1/2-\epsilon`$ in units of $`D\log D`$ by choosing $`\alpha`$ small. The constants in the cardinality exponent may depend on $`\epsilon`$.

## Moving from the wall to the chosen vertex

Put $`W=(e-e)^\perp`$ and $`U=\{u:C^u=e\}`$. The join price exposes $e$ together with a full base $`C_{n-2}`$. Use the height $H$ and the base readings $`\beta`$ of the cited Section 2, vanishing at both endpoints, equal to one and the displayed base word on the base respectively. Affine constants drop on differences. Use the documented permutation, complements and invertible affine change if needed. Projection modulo the line of $e$ and its dual wall are intrinsic under these changes.

Each $`v\in V`$ is uniquely exposed on the projection to $W$ by some $`u\in U`$ in the ball. Thus $`Q^u=F_v`$ is a point or segment parallel to $e$ and $`R^u=e+F_v`$ is an edge. Perturb $u$ toward a price strictly preferring $z$ on $e$. All previous strict losses persist and the new face of $Q$ is a singleton $`\{q_v\}`$, the endpoint of $`F_v`$ in that orientation. The target has unique winner $z$. Hence $`\{q_v\}`$ is interior-visible. At every price in $W$ the whole fiber has one value, so choosing this representative does not change any trace.

By [the criterion (2)](cone.md), some nonzero term must have $`P_I=\{q_v\}`$. Choose one such $`I_v`$ per $v$. Inclusion between two lists implies reverse inclusion of their nonempty images, so the chosen lists form an antichain. In a uniform order of the $`k_e`$ rows, the events that the first $`|I_v|`$ rows are exactly $`I_v`$ are disjoint. Their probabilities are $`1/\binom{k_e}{|I_v|}`$. This proves the upper estimates in (10).

## Why each retained free base supplies exponentially many vertices

Use any exposed refinement of this join still containing $e$ and a free base copy of $`C_m`$, $`m=\Theta(n)`$, on which height and base readings work as above. Extra bits may be fixed. Let $w$ be the price in the ball exposing that refinement, and put $`T=V\cap Q^w`$, identifying projected vertices with their representatives. Every successive refinement retaining $e$ can be performed by sufficiently small perturbations preserving all previous strict losses on both polytopes. At such a price one can still refine to $e$ by decreasing height, then to a unique projected winner by genericity in $W$. Thus a member of $T$ wins at every such refinement, even for arbitrarily small original balls.

We detail the **exact** specialization of [the separated locations argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-065327-separated-locations.md) at `31df2766e923f1da56f984eebdd359cd444ee1bf`. The earlier proof concerns a larger common winner and robust affine covers. Its two-point idea comes from [COVER](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/tied-parity-cost/locations.md) at `818a7b2b4290e21e407b4fead4c8ea82230b19ee`. Here only nonzero differences matter. A disjoint-pair marginal replaces the shifted matrix and the row selection step. All refinements below are tests of a supplied equality of polytopes.

### The spread premise at zero tolerance

Take $`g=\lceil c_A\log n\rceil`$ with $`n^A(2/3)^g\le1/8`$ and $`r=g(g+1)/2`$. The cited real displacement lemma uses $`n^{o(1)}`$ auxiliary bits and homogeneous linear equations. Every binary $r$-tuple extends. On every real solution a nonzero input forces at least a $`1/256`$ fraction of the last list to be nonzero.

For completeness the following check suffices here. Start with list length $`l=r`$ and support fraction at least $`1/K`$ with $`K=r`$. While $`K\gt256`$, consider sums of $K$ uniform entries with replacement, each occurrence independently retained with probability $`1/2`$. A fixed input of the indicated density gives a nonzero sum with probability at least $`(1-e^{-1})/2`$, by conditioning on all choices except retention of the first sampled nonzero entry. Among at most $`(l+1)^K`$ possible forms the zero set on an input is determined by at most $l$ forms spanning its vanishing forms. There are $`2^{O(l^2\log l)}`$ patterns since $`K\le l`$. On $`l^3`$ independent draws the probability of fewer than an eighth nonzero is at most

```math
 \left[2^{1/8}\left(1-(1-e^{-1})/4\right)\right]^{l^3},
```

by averaging two to the negative number of successes. The bracket is less than one, so a union bound gives a single list of forms valid for every input of this density. Equate each form to a sum of $`s=\lceil\log(K+1)\rceil`$ fresh bits with binary place weights. All binary inputs extend, and every nonzero sum forces a nonzero entry. The next parameters are $`l'=s l^3`$, $`K'=8s`$. For $`K\gt256`$, $`K'\le K^{7/8}`$ and $`l'\le l^4`$, so there are $`O(\log\log r)`$ steps, using $`\exp((\log r)^{O(1)})=n^{o(1)}`$ total positions. Repeating last-list entries with multiplicities differing by at most one gives $`u=\lfloor m/4\rfloor`$ output positions with at least a $`1/512`$ nonzero fraction when the input is nonzero. This is a structural existence argument for the published exposing equations.

### Two projected winners separate many slots

Use the supplied refinements in [the same report](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-065327-separated-locations.md#many-choices-inside-one-fixed-join). On the free base use $`t=\lfloor m/4\rfloor`$ selector bits $`s_i`$ summing to one. Use $r$ separate input positions $X$ for $g$ bits and all their pair products, and the preceding equations with outputs $`Y_j`$. Take another $u$ positions $`Z_j\le Y_j`$ and set unused bits to zero. The first exposure uses squares of linear residuals and the nonnegative binary penalties $`ab-2ac-2bc+3c`$ for $`c=ab`$ and $`Z_j(1-Y_j)`$ for the inequality. For each $`\sigma\in\{0,1\}^{t\times u}`$ the next exposure minimizes

```math
 \sum_{i,j}s_i\big[\sigma_{ij}(Y_j-Z_j)+(1-\sigma_{ij})Z_j\big].
```

All scores are quadratic on binary positions, hence affine in the free display. Extend them via $`\beta,H`$ retaining $e$ at value zero. All $g$-bit words survive for each selector. Write $`X_i,Y_{ij},Z_{ij}`$ for the linear readings of the products with selector $i$. On differences of this target face the slot versions of all homogeneous spread equations and $`Z_{ij}=\sigma_{ij}Y_{ij}`$ hold, by the vertex check. Take a generic exposing price for this face, preserving strict losses on both sides. Then the same equations hold on all differences of the corresponding negative face $G$. Indeed within the relative interior of the target normal cone avoid the finitely many tie hyperplanes of negative vertex differences outside the span of the target differences. Each forbidden hyperplane is proper in the orthogonal complement of that span.

For every menu of subsets $`I_i\subseteq[g]`$, refine by a common small positive multiple of

```math
 \sum_i \eta_{I_i}(X_i)-H ,
```

where $`\eta_I`$ is the sum on the bits of $I$ minus twice the sum on their internal pairs. The target increment is zero on $e$ and $`-(1-|I_i\cap J|)^2`$ on a base word of support $J$ in slot $i$. Choose one winning member of $T$ per menu. All chosen points lie in $G$.

For any collection of menus admitting a **common** negative winner in $G$, the possible rows $`I_i`$ in one slot have total mass at most $`b(2/3)^g\le1/8`$ under

```math
 \mu(I)=2^{g-|I|}/3^g .
 \qquad (12)
```

To see this, add that winner to one surviving base word per support $J$ in this slot and fix positive lift preimages once for all rows. At the menu price the positive slacks, divided by the common step, are exactly $`(1-|I_i\cap J|)^2`$. Finiteness and attainment give nonnegative dual multipliers for the $b$ inequalities with free equation multipliers cancelling, even for unbounded lifts. Thus at most $b$ nonnegative rectangles cover the positive entries while avoiding singleton intersections. By [Kaibel–Weltge v6, proof of Theorem 1, pp. 2–3](https://arxiv.org/pdf/1307.3543v6#page=3), each such rectangle contains at most $`2^g`$ disjoint pairs. There are $`2^{g-|I|}`$ of them on row $I$, giving (12) upon division by $`3^g`$. The whole disjoint-pair count is $`3^g`$. No shift or estimate of an unknown optimum is used.

Fix a first chosen point. Group the menus by the set $B$ of slots where the $`X_i`$ readings of their chosen point differ from the first point. Condition on the rows indexed by $B$ under the product distribution with marginal $`\mu`$. Within the group with these fixed rows all chosen points have the same $`X_i`$ outside $B$. In comparing any two such points, the difference of their perturbation scores is therefore independent of all outside rows, including when the heights differ. Each wins at its own menu, so they tie and one serves every menu in the group with these fixed rows. Thus (12) in each outside slot bounds the conditional probability of that group by $`8^{-(t-|B|)}`$. If all $`|B|\lt t/2`$, the total probability is at most $`2^t8^{-t/2}\lt1`$. This is impossible.

Some pair of points in $T$ therefore has nonzero input differences on at least half the slots. On its difference, $`Y_{ij}\ne0`$ for at least $`tu/1024`$ positions. At each such position the equality $`Z_{ij}=\sigma_{ij}Y_{ij}`$ uniquely fixes the array bit. There are at most $`|T|^2`$ ordered pairs, so

```math
 2^{tu}\le |T|^2\,2^{tu-tu/1024},
 \qquad \log |T|\ge tu/2048 .
 \qquad (13)
```

First take $w$ to be the joining price, with $`m=n-2`$. This proves the lower bound in (10). All tests are finite for a fixed size. The probabilities count exact finite sets and give no error allowance.

## Large traces with an unpaid incidence cost

Reserve $`m=\lfloor\alpha n\rfloor`$ base positions and apply [visible chains, Sections 3–5](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md#3-a-face-with-many-independent-chains) on the remaining $`n-m-2`$ positions. Specifically leave the reserved bits free, with no terms involving them in the exposing scores. This use of the published bound needs two checks.

1. All tag equalities on differences persist, since their readings ignore the reserved bits. At a generic price for each tagged face those equalities still hold on the negative face. In the published bad-chain contradiction, one can first fix the reserved bits to zero, retaining the edge and all old choices. All negative winners of this refinement stay in the previous negative face. The further restrictions and disjoint-pair bound therefore apply unchanged. The positive budget is polynomial also in $`n-m`$. Thus the same trace count with $`n-m`$ in place of $n$ gives (11). For $`\alpha=0`$ this is the original bound.
2. For $`\alpha\gt0`$ instead fix all nonreserved base positions to any surviving tagged pattern, keeping $e$ tied. This is an exposed refinement by a Hamming disagreement penalty on the base. Every reserved word is present with the required affine chart. Formula (13) for this smaller join counts members of the **original** trace, since no strict loss is reversed. This proves the size assertion for each trace.

Choose one witnessing price per distinct trace. Let $`\mathcal T`$ be this family and $`N_*=|\mathcal T|\ge2^{L_\alpha}`$. For a negative inequality $i$ define $`Z_i^-`$ to be the members $v$ of $V$ for which **every** preimage of $`F_v`$ is tight. Define $`Z_i^+`$ the same way on the positive side with $`e+F_v`$. For every trace $T$, on each side separately,

```math
 T=\bigcap_{i:\,T\subseteq Z_i^\pm} Z_i^\pm ,
 \qquad (14)
```

where an empty intersection means $V$. Indeed, the maximizing face in the corresponding lift is an intersection of tight inequalities. All points over the indicated fibers or edges for $`v\in T`$ are in that face. For $v$ outside $T$ they are all strictly losing, since the objective is constant on each fiber and both endpoints of $e$ still win. This proves (14), also if we first pass to the affine hull and retain one original row per facet. Use any such fixed selection. Marked rows in a selection always mean retained members of $K$.

Let $`M_T`$ be the set of retained marked indices with $`T\subseteq Z_i^-`$. There are at most $`2^k`$ such sets. Call the number of traces containing $v$ its degree, and also count its degree restricted to $`M_T`$ (other traces $`T'`$ containing $v$ with $`M_{T'}=M_T`$). On at least half the traces, **simultaneously at all their members**, these two degrees are at least

```math
 \frac{N_*}{4|V|},\qquad \frac{N_*}{4|V|\,2^k},
 \qquad (15)
```

respectively. Indeed low-degree vertices exclude at most $`N_*/4`$ traces by a union bound, and low-degree vertex and marked-set pairs exclude at most another $`N_*/4`$.

For the first degree, all traces through $v$ are intersections of positive patterns containing $v$, by (14). At most $`2^d`$ such intersections are available with $d$ distinct nonconstant patterns. For the second degree, first restrict $V$ to the common intersection of the marked patterns indexed by $`M_T`$. Now all those traces are intersections of **unmarked** negative patterns on this restricted list that contain $v$. Again discard constant and repeated patterns. Taking logarithms in (15) proves both incident row estimates. These inequalities are forced throughout the stated preimages, including unbounded fibers.

For instance, if every projected fiber has at most $`r_0`$ distinct nonconstant unmarked patterns containing it, then $`2k+r_0\ge L_0-2`$ already for $`\alpha=0`$. Thus a subleading bound on those omissions would imply the desired order of marked indices. Polynomial size alone does not bound the omissions this way. See [the controls](star.md). The many inequalities at different fibers can overlap arbitrarily in this argument.

## Verification

[Incidence.lean](Incidence.lean) checks the common-winner implication from equality of score differences, the two uses of the low-degree union bound in (15) by one general lemma, the degree outside the discarded set, and the power-set estimate from separating patterns. [Replay](replay.py) uses the pinned setup in [cone.md](cone.md#verification). The four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The geometry, incidence interpretation, use of the external rectangle lemma, probability and asymptotics are hand arguments.

[Exact checks](incidence.py) via `python3 -B incidence.py` count 9,840 disjoint pairs for one through eight bits, test 100 menu union bounds, and check (14)–(15) with repeated and constant rows on 8,128 marked families. These include every nonempty family of nonempty traces and every ordered pair of marked patterns on three members with the specified complement rows. An asymmetric nine-member example discards two rare traces. There is no independent verdict on the combined claim.
