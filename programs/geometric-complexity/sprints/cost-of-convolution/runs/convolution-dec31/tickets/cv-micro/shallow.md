# Many large contact faces at one prescribed edge

**Author candidate for [faces](../../../../../../OBLIGATIONS.md).** With a polynomial positive lift, every edge of $`C_n`$ forces exponentially many different contacts of **small ambient codimension** on both visible bodies. In particular both bodies need $`2^{\Omega(n/\log^2 n)}`$ actual relative facets. The extra information over previous counts is the simultaneous dimension bound on the negative and positive sides. There is a separate price for hiding these facets inside a lift. No unrestricted improvement in the order of the row bound is claimed.

## Quantifiers

Write $`C_n=\mathrm{conv}\{p(x):x\in\{0,1\}^n\}`$ where the entries are singles and products of distinct unordered pairs, $`D=n(n+1)/2`$. Take any one real pair $`R=C_n+Q`$ of nonempty compact polytopes in this space. For $R$ allow an affine image of an arbitrary polyhedron described with at most $b$ inequalities. The bound on visible faces imposes no size restriction on $Q$. In charging both lifts write $a$ for the negative inequality budget. Equations are free and fibers may be unbounded. All signed real prices and all ties use this same pair. There is no approximation, distribution of inputs or restriction on redesign.

Use $`P^w`$ for the entire maximizing face, $`\mathrm{dir}P=\mathop{\mathrm{span}}\nolimits(P-P)`$. For a price $w$ the visible contact in [the linear test](contact.md) has closed support $`R^w\times Q^w`$ before subtraction. Given any $`z\in C_n^w`$, it includes every $`(z+q,q)`$ for $`q\in Q^w`$. For the actual test stalk use $`q\in\mathrm{relint}(Q^w)`$ on the visible negative side. Over any such $z$ the negative motion has dimension $`\dim Q^w`$. These are consequences of the lower calculation there and of (6), which works directly with the original polyhedra. The PL microsupport upper inclusion alone would not give the charge below.

Choose positive integers $`g,k,t,h,\ell,r`$ with

```math
 (3/2)^g\gt b,\quad k=g(g+1)/2,\quad h\ge k,\quad \ell\ge2,\qquad
 r=\lceil\log_2(t+1)\rceil,\quad t+h\ell+1+r\le n-2 .
```

Set $`m=h\ell`$ and

```math
 E=D-\binom t2-tm-\binom h2\ell^2,\qquad
 K=E+9tk+9hk\ell^2+t(k-1)\ell .
```

**Claim.** Fix any edge $e$. Arbitrarily near a fixed joining price $`w_0`$ for $e$, in the closure of the open wall exposing $e$ alone, there are at least

```math
                         N=(\ell!)^{t(h-k+1)}                       \qquad (7)
```

prices with pairwise distinct $`Q^w`$ and pairwise distinct $`R^w`$. Each of those faces has dimension at least $`D-K`$. They lie in the respective faces at $`w_0`$. On the target each tie contains all of $e$. The claim concerns the closed wall, including its higher ties. No assertion places all incident facet normals in that patch.

## Reading a cube through a contact

We use the real extension lower bound $`(3/2)^g`$ for $`C_g`$ from [Kaibel and Weltge, Theorem 1, pp. 1, 3, v6 of 25 February 2016](https://arxiv.org/pdf/1307.3543v6#page=3). The full symmetric matrix presentation is affinely equivalent by copying or deleting repeated entries. The definition allows polyhedral extensions and affine images. Taking an exposed face in an extension adds just an equation. This uses the [corrected preprint](https://arxiv.org/abs/1307.3543), whose revision history flags an error in the [journal version](https://doi.org/10.1007/s00454-014-9655-9) concerning the definition used in Lemma 2.

Fix $w$ and put $`V=\mathrm{dir} Q^w`$. An affine reading is a list of affine functionals with linear parts annihilating $V$. On any subface of $`C_n^w`$ it is impossible to read $k$ independently free bit coordinates up to a fixed translation. Here free means all assignments are present on generating words. Indeed, designate $g$ of the bits as singletons and the rest as their product slots. On binary inputs the quadratic

```math
                         ab-2ac-2bc+3c
```

is nonnegative and vanishes precisely at $`c=ab`$. Requiring zero for the sum of these penalties is an exposed restriction since all the monomials are coordinates. All assignments of the $g$ singletons survive. At this further face the reading gives a translate of $`C_g`$.

For clarity, each nested target restriction is exposed by adding a sufficiently small positive multiple of its price to the preceding price. Finitely many strict losers stay out on all three visible polytopes. All subsequent negative faces stay inside $`Q^w`$. The same reading on the corresponding positive face therefore gives a translate of $`C_g`$ by additivity of faces and constancy of the negative contribution. The preimage is a face of the original positive lift and violates the cited lower bound. Fixed affine changes of readings and pinning raw bits by exposed restrictions are allowed throughout.

### A rank estimate on quadratic readings

Suppose on a subface there are $p$ free raw bits $`z_i`$ and a reading has values on the generating words of the form

```math
                  c+\sum_i r_i z_i+\sum_{i\lt j}r_{ij}z_i z_j.
```

The span of all nonconstant coefficient vectors has dimension at most $`9pk`$. This statement needs no restriction on the other coordinates of the words. The indicated reading must have the given values on all of them.

For an index $i$ call the span of its incident pair columns its star. If the bound fails, greedily take $`2k`$ distinct stars, each adding at least $`6k`$ dimensions modulo the preceding ones. Early termination would bound pair rank by $`2kp+6kp`$ by summing the remaining increments in the quotient, and singles add at most $p$. Write $S$ for the selected indices. Pass to the quotient by all pair columns internal to $S$ and all its singles. This costs at most $`\binom{2k}2+2k=2k^2+k`$ dimensions in total. The decreases of the successive star increments are nonnegative and telescope to at most that cost. At least $k$ stars still add at least $`2k`$ dimensions each, since every failure costs more than $`4k`$.

Keep $k$ of the good stars. Pin the unused indices of $S$ to zero. To see that one simultaneous pinning works outside $S$, give all outside bits independent fair values $`\alpha_j`$. For each kept star, modulo the internal quotient and **all** its preceding stars, the column

```math
                      \sum_{j\notin S}r_{ij}\alpha_j
```

vanishes with probability at most $`2^{-2k}`$. Condition on the outside bits except for $`2k`$ whose corresponding columns are independent in this quotient. At most one assignment to those bits can cause vanishing. The union bound over the $k$ tests is strictly below one. With a successful common pinning the effective columns are independent in the internal quotient by considering the last nonzero coefficient of a dependence. The quadratic terms among the free bits vanished there. A linear left inverse reads all $k$ free bits up to translation, the contradiction above. This is a dimension estimate by existence. It does not require sampling any price or calculating any optimum.

## The family of prices

Use the edge normalization in [the earlier wall argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md) and [the chain count](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md). Complement and permute bits to give the endpoints the form $`(1,0,a')`$ and $`(0,1,c')`$ on coordinates $`(s,d,z)`$. If they differ in just one coordinate $j$, first replace each other bit by its XOR with bit $j$. This involution is affine on the display since the product of two replaced bits is $`x_i x_l+x_j-x_i x_j-x_l x_j`$ and a replaced bit times $`x_j`$ is $`x_j-x_i x_j`$. Apply any translation only to the target and positive body, transporting the negative body by the linear part. The joining price is the linear part of

```math
                 -sd-s\,d_H(z,a')-d\,d_H(z,c'),
```

where $`d_H`$ is Hamming distance. Its maximizing words are precisely the endpoints and the base $`s=d=0`$ with arbitrary $z$. Every affine score on the base extends with value zero at both endpoints by using

```math
           H=1-s-d,\qquad \beta=p(z)-s p(a')-d p(c')
```

for the constant and the base coordinates. Use linear parts for prices and for directions. The base coordinate coefficients remain independent by restriction to the base space. Every price retaining both endpoints belongs to the closed wall, by perturbing toward a price exposing just the edge.

Among $z$ use $t$ selectors $`y_i`$, $h$ blocks each of $`\ell`$ payload bits $`x_{jv}`$, a switch $`\sigma`$, and $r$ binary digits of an unsigned integer $u$. First extend the negative of the following nonnegative quadratic and call its price $f$.

```math
      \left(\sum_i y_i-\sigma-u\right)^2+\sigma u
          +(1-\sigma)\sum_{j,v}x_{jv}+\sum_{\rm unused} z_l .
```

Squares of bits reduce to singles. In the zero set with $`\sigma=0`$ the selectors are free, $u$ records their count and all payload bits vanish. With $`\sigma=1`$ exactly one selector is on, $`u=0`$ and all payload bits are free. In both cases unused bits vanish.

For each selector and block independently let $`\pi_{ij}(v)`$ be the position of label $v$ in a permutation of the $`\ell`$ labels. Extend the score

```math
   \sum_j\left(\sum_v x_{jv}\right)^2
       -\sum_{i,j,v}(2\pi_{ij}(v)-1)y_i x_{jv}
```

and call its price $`g_\pi`$. It vanishes in the selector-only mode. With selector $i$ alone in the payload mode, the score is at most zero with equality exactly at an arbitrary prefix in each block. The first $l$ odd numbers sum to $`l^2`$ and any other $l$ positions give a strictly larger sum.

Use $`w_\pi=w_0+\epsilon f+\delta g_\pi`$ for common small positive $`\epsilon`$ and then sufficiently small positive $`\delta`$. All the asserted ties, including both endpoints, now hold on the target. The same small choices give nested faces of the other two visible bodies by finiteness. No separation bound is assumed on their real coefficients.

## Counting distinct contacts

Fix an array and set $`V=\mathrm{dir} Q^{w_\pi}`$. In the span of the mixed forms $`X_{ijv}=\beta_{y_i x_{jv}}`$ take a reduced row basis of the subspace annihilating $V$, with one unit pivot column per row.

For every fixed $i$, pivots occur in at most $`k-1`$ different blocks. Otherwise choose a pivot in each of $k$ blocks. On the target retain only the base and pin the payload mode with selector $i$. In each chosen block allow exactly the two adjacent prefix lengths immediately before and at its pivot position. This is done by fixing every other bit to its common value there, making all unchosen blocks empty. These restrictions are exposed by raw coordinates, including $`s=d=0`$. The chosen pivot rows read the $k$ independent remaining bits up to constants. This contradicts the cube test. Thus the mixed annihilator has dimension at most $`t(k-1)\ell`$.

For a **fixed direction space** $V$ shared by several arrays, subtract their prices. Every difference annihilates $V$ and is a common scalar times the difference of the position arrays in the mixed coordinates. The unit pivot columns above determine such differences uniquely. Reading the complete permutations in the pivot blocks thus distinguishes all the arrays sharing $V$. There are at most $`(\ell!)^{t(k-1)}`$ of them. Dividing the total $`(\ell!)^{th}`$ gives (7), even for distinct negative direction spaces. Distinct negative faces imply distinct positive ones. The preimage of a positive face under addition on $`C_n\times Q`$ is the product of the two corresponding nonempty faces, by (6) of [the contact calculation](contact.md).

## Codimension at those same prices

For $`V^\perp`$ discard all but the base pair forms $`\beta`$ of three kinds, selector pairs, mixed pairs, and payload pairs from different blocks. Intersecting with their span costs at most $E$ dimensions. Denote this intersection by $L$.

1. Project $L$ to the coefficients of selector pairs. On the selector-only subface just those terms survive. Apply the rank estimate to a basis of readings with $`p=t`$. Column rank equals row rank, so the projection has rank at most $`9tk`$.
2. In its kernel project to the cross-block payload coefficients. Take a reduced row basis of this projection and lift those rows back to the kernel. Fix any one selector in payload mode. Independently choose a uniform position in every block and restrict to the two adjacent prefixes straddling it. These are $h$ free bits. Only the chosen pair from each two blocks supplies a quadratic coefficient in those bits. All other entries give constants or singles. Each pivot survives as such a coefficient with probability $`\ell^{-2}`$. Surviving pivot columns are independent. On **every** restriction their number is at most $`9hk`$ by the rank estimate. Taking expectations bounds the projection rank by $`9hk\ell^2`$.
3. The remaining kernel is mixed only. The pivot argument already bounded its dimension by $`t(k-1)\ell`$.

This proves $`\dim V^\perp\le K`$. Each $`R^{w_\pi}`$ contains a translate of $`Q^{w_\pi}`$, giving the other bound. The omitted dimensions include singles, pairs internal to one block and interactions with all auxiliary bits. No independence of those bits was used in the rank estimate.

## Actual facets

Fix $`b\le n^A`$ for a constant $A$, take $`g=O_A(\log n)`$ satisfying the strict inequality, $`t=\lfloor n/2\rfloor`$ and $`h=\lfloor(n-3-t-r)/\ell\rfloor`$. For $`\ell=2`$ we have $`\log_2 N=\Omega(n^2)`$ and $`K=O_A(n\log^2 n)`$. A polytope with $F$ relative facets has at most

```math
                      \sum_{j=0}^K\binom Fj\le(F+1)^K
```

nonempty faces of relative codimension at most $K$. In its affine hull take an independent basis of the normals tight at a relative interior point of the face. Their equalities give all tight equalities by consistency, which determine the face. Zero codimension includes the whole polytope. Relative codimension never exceeds ambient codimension. Consequently **each** of $Q$ and $R$ has at least $`2^{\Omega_A(n/\log^2 n)}`$ relative facets for all large $n$. The same argument applies to the two faces at $`w_0`$ as polytopes in their own right. For $`\ell=\lfloor\sqrt n\rfloor`$ instead, $`\log_2 N=\Theta(D\log D)`$ with $`K=o(D)`$.

The price family adapts the earlier chain argument linked above. For related rank tests on a whole cut face see the [signed partition](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/rank.md) and [simultaneous star restriction](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/blocks.md), all compared at `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`. The selector-only mode, rank accounting on adjacent prefix slices and simultaneous ambient facet conclusion here are author deductions pending review. Previously counting many traces does not by itself control these ambient dimensions. This hand proof uses the established extension theorem above. Priority remains open. A lift can lose dimension within its fibers, so the displayed facet bound alone is insufficient to exclude polynomial total row cost.
