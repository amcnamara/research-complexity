# The cost of covering an apex wall from one side of a comparison

**Restricted lower bound for [faces](../../../../../../OBLIGATIONS.md).** Suppose at each physical maximum we can choose one child whose edge directions lie in a union of at most $`(s+k)^p`$ linear subspaces of dimension at most $`(1-\epsilon)d`$, with $`p,\epsilon\gt0`$ fixed and $`d=k(k+1)/2`$. Choices and spaces may differ from gate to gate. Any exactly covering graph then has

```math
                             s\ge 2^{\Omega_{p,\epsilon}(\sqrt{k})}.              \qquad (1)
```

The other child has no restriction. This also holds if a menu of such polytopes inside the gate polytope meets the required exposed faces, with a polynomial bound on total entries in $`s+k`$. Even products of many independent low-dimensional factors are allowed. An unrestricted graph can have two suppliers that escape this test. The theorem does not bound unrestricted $`L(k)`$ at this rate.

## 1. An endpoint at a paid polytope

Use the [fixed graph and generic prices](../../../../SPRINT.md) with $`H_x=e-c_x`$, $`C=\mathrm{conv}\{c_x\}`$, $`K=\mathrm{conv}(C\cup\{e\})`$. Count each physical binary addition or maximum once, without any output, depth, reuse or disjointness assumption. Prices are real and no error is allowed. As in [exact subtraction](flags.md), for the sum $P$ of the physical maxima once each, coverage is equivalent to $`P+C=Q+K`$ where $`Q=P\cap(P+C-e)`$. Here we restrict the **paid** polytopes and work with the unit apex direction directly. We never assign a lift budget to $Q$.

Use $H$ entries $`(M_i,S_i)`$ of nonempty real polytopes in the slope space, with $`S_i\subseteq M_i`$. Each $`M_i`$ has a real lift of at most $b$ inequalities, with free equations and affine readout. Take $`b\ge1`$. Require, on a dense subset in the relative topology of **each** simple apex wall, some entry with

```math
                M_i^w\text{ nonpoint},\qquad S_i\cap M_i^w\ne\varnothing.       \qquad (2)
```

For this statement use prices where every tied vertex difference within each $`M_i`$ is parallel to $`H_x`$. It suffices to have (2) at all prices off a finite union of proper hyperplanes in the wall. A single entry may serve many prices. At the end of the proof $`S_i`$ exposes one fixed point on all the prices where we use it. That point can be anywhere on an exposed segment.

For the physical application, at each generic price take the first maximum with a nonpoint face in a topological order. Its two input faces are points by induction, even with sums and repeated inputs. They must be distinct and both attain the maximum. Thus for $`M_i`$ the gate polytope, **either** child qualifies as $`S_i`$. When there are several such comparisons, any one suffices. There is no requirement that the same gate works along a whole wall. With $g$ physical maxima, take $`H=g`$, $`b=2g`$. For an individual wire use the [merged loads](flags.md#budget-and-identity) with a single direct unit there and no other direct units. This is a bound on each available lift. The proof uses a union bound and does not charge a graph separately per wall or per occurrence.

## 2. Finite theorem

Let $`n\ge4`$ be a multiple of four, $`t=2n+1`$. Suppose all edge directions of all $`S_i`$ lie in the union of $J$ fixed linear spaces in $`\mathbb R^{1+d}`$, each of dimension at most $`d-128(k+1)h`$. Require integers $`t\le h`$, $`t\le k+1`$ and

```math
                4Jt^2\exp(-h/(16t))\lt1,\qquad J\lt2^n .                     \qquad (3)
```

Then (2) forces

```math
               2H(n+1)\big(8b\exp(-n/(8\cdot58^2))+2^{-n}\big)\ge1.           \qquad (4)
```

For point sets $`S_i`$ that are singletons, (4) holds for any such multiple $`n\le k`$, without (3). The spaces and entries are chosen **before** selecting a common exposing price. The theorem also applies to a set of candidate endpoint flats of the stated dimension by using their nonempty intersections with $`M_i`$ as the inner polytopes.

### First exposure and the extra height direction

Use the published [simultaneous signed partition lemma, equations (1)–(2)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/blocks.md#simultaneous-restriction) with $`N=k+1`$, its rank parameter equal to $h$, and $t$ blocks. Specifically, identify the horizontal space with edge coordinates of the complete graph on $`k+1`$ labels via

```math
             z_{0j}=x_j,\qquad z_{ij}=x_i+x_j-2x_{ij}.
```

This map is invertible. Intersect each listed space with the horizontal space, then apply this map. The codimensions in the cut space are at least $`128(k+1)h`$. By (3) there is one face of $C$ whose direction space $W$ meets every listed space trivially. Its cuts have one free side per block up to global reversal, with fixed relative signs within each block. A negative sum of internal violation indicators exposes the face. Choose representative $0$ in its block and a representative of positive relative sign in each other block by flipping the sign convention of that block. The $`2n`$ ordinary representative bits are free, with all their products present. This is the principal-coordinate version of the [published face map](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/image.md).

Give the apex the same price as this face. The resulting face of $K$ has direction space $`W'=W+\mathbb R H_{x_0}`$ for any surviving word $`x_0`$. For each listed space $V$, height is injective on $`V\cap W'`$, since the horizontal kernel is $`V\cap W=0`$. Thus at most a line remains.

Fix any $n$ of the free representatives and leave the other $n$ free. For each fixing $`\beta\in\{0,1\}^n`$, the restricted base and apex give a subface, by the negative mismatch penalty on the fixed bits with the apex tied. Every vector in its direction space satisfies

```math
                z_i=-\beta_i z_{\rm height} \qquad(i\text{ fixed}) .
```

Indeed these equations hold on each generating $`H_x`$. A line of nonzero height can satisfy them for at most one fixing. By $`J\lt2^n`$ choose one fixing eliminating every remaining intersection. Call the final direction space $L$. The signed partition controls horizontal directions. The second fixing is needed here because the apex adds a dimension.

In $`L^\perp`$ the prices exposing exactly this last face contain a relative open set. Choose $u$ there avoiding orthogonality to every edge direction of each $`S_i`$ outside $L$. All those directions are outside $L$ by construction. A positive-dimensional exposed face would contain an edge, so **each $`S_i^u=\{p_i\}`$ is a point**. This works simultaneously even if some $`M_i^u`$ have large dimension. In the singleton version just fix $`k-n`$ bits and tie the apex with that face. If $`n=k`$ use $`u=0`$.

### Limiting prices without any fixed margin

Label the free representatives by $`[n]`$. A tail set $X$ determines a unique full word $`x(X)`$ on the face. Write $`H_X=H_{x(X)}`$ in this section. Set $`r=n/4`$. For each $`A\subseteq[n]`$ take a price $`v_A`$ with height $`r^2`$, single coefficients $`2r-1`$ on $A$, pair coefficients $-2$ within $A$, and all other coefficients zero. Thus

```math
       \langle v_A,H_X\rangle=(|A\cap X|-r)^2,\qquad
       \langle u,H_X\rangle=0.                                                  \qquad (5)
```

Use $`w_A=u+\tau v_A`$ for one sufficiently small $`\tau\gt0`$. Finiteness gives strict exclusion of the discarded words and $`S_i^{w_A}=\{p_i\}`$ simultaneously. For every marked pair $`|A\cap X|=r`$, $`w_A`$ is a limit of generic simple contacts for $`x(X)`$. Indeed perturb toward a price tying that word alone with the apex, then avoid the finitely many proper tie hyperplanes within the wall. Equivalently one can use the dense hypothesis (2). On approaching prices the inner point is still fixed.

Pass to a subsequence with the same entry and same nonpoint exposed face, possible by finiteness. This entire face persists inside $`M_i^{w_A}`$, contains $`p_i`$ and is parallel to $`H_X`$. Hence, for each marked pair, some entry admits **one** of the following tests for some positive length $`\lambda`$.

* An upper point $`p_i`$ and $`p_i-\lambda H_X`$ both lie in $`M_i^{w_A}`$.
* A lower point $`p_i`$ and $`p_i+\lambda H_X`$ both lie in $`M_i^{w_A}`$.

This limiting step permits arbitrarily small positive margins. The length need not be bounded uniformly, since each chosen segment was retained exactly. Support accuracy on a sequence of graphs would not give this step, as [the simultaneous adverse test](caps.md#2-a-simultaneous-adverse-test) illustrates.

## 3. Charging the rectangle from a single endpoint

Assign each marked pair any admissible entry and sign. For a fixed entry and sign take all rows $A$ and columns $X$ that occur in that group. Use their full Cartesian product. For each column retain one of its positive lengths $`\lambda_X`$ and corresponding point in $`M_i`$. Each row still exposes the same $`p_i`$. Thus the support slack on the **whole rectangle** is

```math
                   \pm\,\tau\lambda_X (|A\cap X|-r)^2,                           \qquad (6)
```

positive sign for the upper group. In a lower group nonnegativity forces every intersection size to equal $r$. In an upper group a single preimage of each retained column and a dual optimum at each row factor the slacks into at most $b$ nonnegative rank-one terms by linear programming duality. An equation costs nothing, and there is no constant loss by attainment on $`p_i`$. This works for unbounded fibers. Each term's positive support is a rectangle avoiding intersection size $r$, and these rectangles cover all off-level pairs.

Use [Karamanlis and Dodos, Theorem 1.1, (1.3)](https://doi.org/10.1017/fms.2025.10067), with both biases $`1/2`$ and forbidden size $`n/4`$. Every such rectangle has at most $`2\cdot4^n\exp(-n/(8\cdot58^2))`$ pairs. This is the same external estimate and sign count as [the affine readout test](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/contacts.md#counting). Here the columns come from actual segments and the choice of endpoint may switch from contact to contact.

For a group rectangle of size $`s'`$ with $a$ off-level pairs, the sum of $`(-1)^{r+|A\cap X|}`$ is at least $`s'-2a`$. By orthogonality of the full sign matrix and Cauchy–Schwarz the sum is at most $`\sqrt{2^n s'}\le (2^n+s')/2`$. Thus $`s'\le4a+2^n`$, giving at most $`4^n(8b\exp(-n/(8\cdot58^2))+2^{-n})`$ pairs for either sign. The marked pairs number $`\binom nr3^{n-r}\ge4^n/(n+1)`$ because $r$ is a mode of the binomial distribution with parameters $`n,1/4`$. Sum over at most $`2H`$ groups to get (4).

## 4. What follows for the graph

Take $`h=\lfloor\epsilon d/(128(k+1))\rfloor`$ for $`0\lt\epsilon\le1`$. In (1) we have $`H=g`$, $`b=2g`$ and $`J\le g(s+k)^p`$. Choose $`n=4\lfloor\sqrt{h}/4\rfloor`$. For large $k$ this satisfies $`t\le h`$ and $`t\le k+1`$. Failure of either inequality in (3) implies $`\log(1+J)=\Omega(\sqrt{k})`$. Otherwise (4) gives $`\log(1+Hb)=\Omega(\sqrt{k})`$. Both imply (1), also if $H$ and $J$ are polynomial in $`s+k`$ and the lifts have polynomial budgets in $`s+k`$.

* If the **global** list of spaces has size at most $`k^p`$, take $n$ of order $`h/\log k`$ rounded down to a multiple of four with sufficiently small fixed coefficient. Then (3) holds and the graph costs $`2^{\Omega(k/\log k)}`$ for polynomial $`Hb`$ in $`s+k`$.
* If the total menu consists of at most polynomially many points in $`s+k`$ with polynomial lift cost, take $`n=4\lfloor k/4\rfloor`$ in the singleton test. The bound is $`2^{\Omega(k)}`$.
* For polynomial-size graphs, even spaces of dimension $`d-Ck\log^2 k`$ cannot suffice for any fixed polynomial bound on the number of entries and spaces if $C$ is sufficiently large depending on the polynomial budgets. Take $n$ a sufficiently large multiple of $`\log k`$ so that (4) fails and then take $`h`$ of sufficiently large order $`\log^2 k`$ for (3).

### Shared suppliers, padding and the remaining failure

A common Minkowski addend can be removed from both inputs of a comparison **if the remaining comparison hull is paid for**. Indeed the difference of supports is unchanged. At a first nonpoint maximum the old inputs expose different unique points, so the difference vanishes with nonzero local slope. The reduced inputs also expose distinct points there by the face formula for sums. Either input of the reduced comparison can be used inside its hull. The theorem can use original and reduced entries together, with the declared lift costs. It applies, for example, to removing identical additive wires leaving actual child wires. No general bound on the cost of extracting a summand is implicit.

The argument tolerates many simultaneous witnesses and one last comparison with arbitrary reconvergence. If that comparison is the only useful one, its suppliers must pass the same endpoint test. The [last-maximum review](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md) only concentrates odd switches. Earlier even witnesses also count here. Irrelevant breaks, even exponentially many, leave a first comparison to test at every covered price. Adding new witnesses whose suppliers both evade the hypothesis is outside the restricted conclusion.

**Why the restriction matters.** A single inexpensive supplier can have too many edge directions. In $`1+d`$ slope coordinates take the hull of zero and $`\{1\}\times[0,1]^d`$. Its support uses the coordinate hinges, their sum with $a$, and a maximum with zero, at $`O(d)`$ cost. All $`2^d`$ apex directions occur as edges. A space of dimension $j$ contains at most $`2^j`$ such vectors, by projecting injectively to $j$ coordinates. This is the [cube-pyramid control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/tests.md#a-small-lift-that-violates-the-edge-cover-hypothesis) in a physical graph. A shared addition of this supplier to both children preserves their comparison and carries its edge directions into both child polytopes. An edge direction persists by generically exposing the edge within its wall so any other tied directions are parallel. This padding can be stripped when explicit. It defeats an inference from small gate count to a small subspace list for the supplied children.

For unrestricted $`L(k)`$ the missing operation is to force an affordable collection satisfying (2) and the direction bound after redesign, or to charge a different resource for escaping every such collection. A sufficient quantitative route would take $H,b,J$ polynomial in $`k+s`$ at fixed fractional codimension for every covering graph. An argument based solely on the guaranteed apex differences also faces the [elimination theorem](elimination.md). No class consequence or unrestricted lower bound is claimed.

## Evidence and dependencies

All earlier project sources above are read at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The signed partition estimate is used as a published **project candidate**, with its own verification limits. The forbidden-intersection bound is **EXTERNAL-PUBLISHED**, [Forum of Mathematics, Sigma, 26 June 2025](https://doi.org/10.1017/fms.2025.10067), also [arXiv v4, Theorem 1.1](https://arxiv.org/pdf/2303.16015v4#page=2). Only its uniform-measure specialization is used. The extra fixing, two-sided choice of actual wall segments and physical application are author arguments pending independent review. The [Lean check](Ends.lean) proves uniqueness of the bad fixing from horizontal transversality, simultaneous avoidance, the square slack and sign tests and the last discrepancy inequality. Six axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The signed partition input, geometry, compactness, lift factorization, sign-matrix norm and asymptotics remain outside this file.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Ends.lean")
node graph/github_math.cjs "$d/endpoints.md"
```
