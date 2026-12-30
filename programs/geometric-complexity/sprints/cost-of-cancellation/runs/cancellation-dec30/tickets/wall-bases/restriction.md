# Fewer negative winners, charged to the original active rows

In a face restriction followed by a projection, the projected negative term may have far fewer winners. One can use that smaller count without assuming that simplicity, active ranks or bases pass to the projection. Dimension in the application below stays asymptotic to the full correlation dimension.

## One edge above each projected witness

Write $P+Q=R$. Expose all three polytopes at the same price $u$ and apply the same linear map $M$. Use primes for the resulting polytopes, so $`P'=M F_P(u)`$ and similarly for the other two. Translations are immaterial if applied consistently. Suppose $P'$ spans the $d$-dimensional output affinely. Fix an edge $e'$ there. Choose an edge $e$ of $`F_P(u)`$ above $e'$ whose image is nonconstant. More precisely $`M e\subseteq e'`$. Such an edge exists by connectivity of the edges in the pullback face of $e'$, which maps onto the full segment. It is an edge of $P$.

For **each** witnessing edge $f'$ of $R'$ with summand $e'$ there is one witnessing edge $f$ of $R$ with summand $e$, chosen independently of the positive lift, such that

```math
 f\subseteq F_R(u),\qquad M f\subseteq f',\qquad
 K_{f'}=\{w:u+\epsilon M^\top w\in K_f
     \text{ for all sufficiently small }\epsilon\gt0\}.           \qquad (10)
```

Here $K$ denotes a closed cone of prices making the indicated whole edge optimal. Distinct $f'$ yield distinct $f$.

To verify this, take a price exposing exactly $f'$ with summand $e'$. After the first exposure at $u$ use its pullback as a secondary price on all three terms. The remaining target face is the pullback of $e'$ inside $`F_P(u)`$. Use a tertiary price exposing $e$ inside it. The choices contain a relatively open set in the hyperplane perpendicular to $e$. Avoid the finitely many equalities there between negative vertices whose difference is not parallel to $e$. The entire tertiary negative face is then a point or a segment parallel to $e$. Thus the sum is an edge $f$ as required. Each successive exposure can be implemented by a sufficiently small perturbation, by finiteness of the vertices. All ties in the actual maximizing faces at each stage are kept.

The image of $f$ is nonconstant since the image of its summand $e$ is. Therefore it meets the relative interior of $f'$ and cannot belong to another edge. For an arbitrary $w$ the membership on the right of (10) is equivalent to maximizing on all of $M f$ in $R'$. This follows by ignoring strict first-stage losers for sufficiently small steps. A maximizing face containing $M f$ must contain all of $f'$. This proves (10) everywhere, including on the boundary. In particular the choice of the original witness made at just **one** secondary price works throughout the projected cone.

## Accounting without changing lifts

Let $F$ be the number of selected distinct faces of $P'$ containing $e'$. Apply the [test law](walls.md#prices-ties-and-witnesses) in the projected space. Write $`\pi'`$ for its weights and $J'$ for the projected local count, measured after projecting $Q'$ once more perpendicular to $e'$. For the **original** positive lift use the notation of (2). Then

```math
 F\pi'_{f'}\le N(K_{f'})
 \le\min\{\kappa_f U_d(c_f),\ B_f(s_f+1)^{q_f}\}.                \qquad (11)
```

To see the first cover bound, take a smallest original cover at $f$. Each member in original price coordinates has at most $`c_f`$ inequalities, with possible equations. Keep the members containing $u$ and take in each only the inequalities tight at $u$, tested on $`M^\top w`$ along with the homogeneous equations. Each resulting cone lies in $`K_{f'}`$ by (10). They cover it since for a sequence of steps decreasing to zero one member recurs infinitely often and is closed. Its tight inequalities hold on the direction too. Apply the section count to these cones, now in dimension at most $d-1$.

For the other bound use $`N(K_{f'})\le N(K_f)`$. Indeed in **any** inequality description of $`K_f`$ its rows tight at $u$ describe (10) on the pulled directions. At each point in a relative face interior of $`K_{f'}`$ take a small enough step that every strict row at $u$ is still strict. The resulting active pattern in $`K_f`$ recovers the original minimal face in $`K_{f'}`$. Equation (1) now applies to the original rows. There is no assertion here that a basis upstairs becomes a basis of a lift of $R'$.

Consequently both inequalities in (3) hold with the negative entropy of $`\pi'`$, original positive parameters indexed by the chosen $f$ and $d$ in the section estimate. In particular small $J'$ can suffice even if the original count is uncontrolled. There is one original witness per projected winner, without any uniform assumption over other original witnesses.

## Two choices for an arbitrary original correlation edge

First use the [two-label join](walls.md#face-supply) to expose $e$ joined to the base $`C_{n-2}`$. The chosen endpoints are the only words of the exposed face outside the base. In recoded coordinates read the two selector bits and the desired base coordinates, subtracting their two endpoint readings times the corresponding selector bits. Thus the endpoints map to the two unit tags with all other entries zero. The base has both tags zero. This is an affine readout and can be made full dimensional by deleting dependent coordinates. Its linear part acts on all summands, with the constant on target and positive side. In the following versions $e'=M e$ up to this translation.

1. Keeping the full base gives $d=2+(n-2)(n-1)/2=D-O(n)$. The proof of (5) on the base now yields **all rates in (4) on the original positive lift**, testing the block hypothesis just on the original $f$ selected above and the small-winner hypothesis just at $e'$ of this one projection. To see the face bound for $q=0$ use $`N(K_{f'})\le N(K_f)`$ and the original extra cone. The [earlier restriction](../merged-fan/reversals.md#the-geometric-counting-input) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` applied the incidence test to a lift of the projected sum. Here the active blocks belong to the one unreduced lift.
2. Inside the base first select the [tagged face](binary.md#realization-on-correlation-labels) on $n-2$ labels, keeping both endpoints by adjusting the two selector scores. This is a face of a face, hence can be exposed by a single $u$. Use only the tagged projection on the base, with the same correction at the endpoints. The image is the join of $e'$ and the tagged binary polytope, with $d=(1-o(1))D$. From (7)–(8) it has at least $`2^{(1/2-o(1))D\log D}`$ faces containing $e'$. Thus at $`b=O(D\log D)`$ with $`\log J'=o(D\log D)`$ the same minimum-cover and growing-block obstructions hold on **original** witnesses. This particular image itself has an ordinary $`O(D\log D)`$ lift by adjoining the two tag weights in the sorting lift, and its scalar support adds at most two comparisons. Even pricing every direction of this projection in isolation cannot rule out that budget.

The two choices use the join only once per test and keep one lift fixed inside the test. The original price paths and the selected witnessing edges may differ across different projections. No sum of separate lower bounds is inferred.

## Stress test for the negative charge

The two counts $J$ and $J'$ can differ by an arbitrarily large factor **on the same edge test**, without any change at all in the projected pair. In the first correlation restriction $D-d=2n-3$ for $d=2+(n-2)(n-1)/2$, so the following test applies for large $n$. More generally assume $`D-d\ge5`$. Choose a price $v$ exposing precisely $e$ and a two-plane in

```math
 \ker M\cap u^\perp\cap v^\perp\cap W_e ,
```

where $`W_e`$ is perpendicular to the edge direction. The dimension count subtracts at most three more constraints. On this plane add the same centered regular $N$-gon to both sides of the original identity. At $u$ it ties entirely and $M$ kills it, so the projected pair and $J'$ are unchanged. In the original open wall, arbitrarily small perturbations of $v$ within $`W_e`$ can select each polygon vertex strictly, since $v$ vanishes on the plane. The strict choices are relatively open. Within each, avoid all ties between distinct old projected negative vertices. The new projected winners are different for different polygon vertices by the maximizing decomposition rule for a sum. Thus $`J\ge N`$.

By [Kaibel and Pashkovich, v1, Theorem 3 and its regular polygon specialization](https://arxiv.org/pdf/1011.3597v1#page=8), this independent addition costs at most $`2\lceil\log N\rceil+2`$ inequalities per term, plus linear output wiring, with real coefficients. Taking $`N=2^{\lceil D\log D\rceil}`$ can mask a counting-scale test on the original wall. Keeping $J'$ in (11) avoids charging even this many new winners. Deleting the whole printed factor restores the original budgets. No claim about small rational encodings of regular polygons enters the example.

The [finite replay](rows.py) also tests (10) in a five-dimensional cube with a triangular negative factor and two hidden or parallel intervals. It checks 250 cone memberships with the two selected original edges, including projected boundary ties.
