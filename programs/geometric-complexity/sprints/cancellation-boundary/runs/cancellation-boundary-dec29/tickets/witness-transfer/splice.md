# When one affine map transfers every witness

RED · Sufficient conditions for [R2](../../../../../../SECOND-LOOK.md) · [Finite tests](splice.py)

## A known scalar criterion and the feasibility correction

Consider only path presentations realized by [bipartite matching](../redesign-control/result.md#matching-common-addition-and-coordinate-controls). The source is unit flow $Y$ on a finite acyclic network from $s$ to $t$ with all arcs on such paths. The destination is a bounded lift $Z$ in this matching comparison. The observations $`\pi`$ and $`\rho`$ are affine with common image $B$. For each source path $P$ consider an assigned feasible destination witness $z(P)$ satisfying $`\rho z(P)=\pi P`$, identifying paths with incidence vectors. The assignment is made once, independently of prices and translations.

At an intermediate node $v$ consider all prefixes $I,J$ ending there and suffixes $H,K$ starting there. Write

```math
\delta_v=\max_{I,J,H,K}\|z(IH)+z(JK)-z(IK)-z(JH)\|,\qquad D=\max_P\sum_{v\ \text{internal on }P}\delta_v.
```

The statement that a **scalar** reading extends linearly iff all these differences vanish is [Çela, Klinz, Lendl, Woeginger and Wulf, Proposition 1 and Theorem 1](https://doi.org/10.1007/s10107-024-02086-z) on path-covered acyclic digraphs. This already implies the exact coordinate test. Below we need the whole witness to stay in its polytope. The small defect case must treat feasibility even when the paths lie on facets.

Choose a fixed prefix $`I_v`$ and suffix $`H_v`$ at every node, allowing empty end paths. On flows $f$ use the affine interpolation

```math
R(f)=z(H_s)+\sum_{e=uv} f_e\big(z(I_u e H_v)-z(I_u H_u)\big).
```

On each path, replacing the reference prefix by the actual one changes each increment by at most $`\delta_u`$, with zero change at $s$. The replaced sum telescopes to $z(P)$. Thus $`\|R(P)-z(P)\|\le D`$. The affine hull equations of $Z$ hold identically. Moreover $`\rho R(f)=\pi f`$ **exactly**. Projecting the differences replaces them by differences of path observations, for which the splice cancels identically. Check first on paths and then take convex combinations.

* For $D=0$ this sends every feasible flow to the corresponding convex combination of feasible witnesses. Conversely the four incidence vectors obey the splice equality, so any affine map taking the prescribed values forces $D=0$. With nonunique lifts, an affine map exists iff some simultaneous choice satisfies these identities. Choosing independently per path without the identities proves less.
* For $`D\gt0`$, let $`c\in Z`$ have a ball of radius $`r\gt0`$ inside $Z$ relative to its affine hull, in the norm used above. Use
  $T(f)=(rR(f)+Dc)/(r+D)$.
  At a path this combines $z(P)$ with the feasible point $c+(r/D)(R(P)-z(P))$ with weights $r/(r+D)$ and $D/(r+D)$. Convexity proves feasibility on all flows. In any chosen output norm the error is at most $`D\,\mathrm{diam}(B)/(r+D)`$. For a destination unit flow with $a$ arcs, the average of one path through each arc gives $r=1/a$ in the sup norm. The corrected projection can lose ties. The exact transfer sends each entire exposed source face into the corresponding destination face. Equality of individual labels needs their inclusion in the observation or their prescribed correspondence.

An affine transfer works on each vertex's rule without changing any common domain. Thus $`K_Z\le K_Y`$ for an exact one-way transfer, with equality given both directions. Uniform output errors add along feasible compositions. The multiplier in R2 still uses the destination inequality count. If the source has $b$ arcs and the lift has $a$ coordinates, the table of coefficients needs $O(ab)$ entries. It uses at most $2b+1$ witness evaluations, once prefixes and suffixes are supplied. With $`B_0`$-bit rational data for those values, the center and the radius and defect bound, each entry uses $`O(B_0)`$ bits by constant-size arithmetic. Use a supplied upper bound on $D$ throughout for the correction. The cost of obtaining the evaluations and proving the uniform defect bound remains separate. No free lookup of an exponential witness table is assumed.

**Why an interior correction matters.** Take $l$ binary selectors and an additional hidden selector of price zero in the destination, all realized by independent two-arc networks. For a binary word $w$ assign hidden mass $`\lambda`$ only at the all-zero word and zero elsewhere, $`0\lt\lambda\le1`$. With zero reference prefixes and suffixes the interpolated mass is $`\lambda(1-\sum_i w_i)`$. Its worst defect from the prescription is $`(l-1)\lambda=D`$ and it can be negative. The cube center repairs it as above. Forgetting this particular prescription would allow a constant hidden selector.


## Deterministic path presentations

Let both networks have a start state and a merged final sink, sharing a layer-dependent alphabet of at least two letters at every layer. A letter at an available state specifies exactly one outgoing arc. Keep every arc distinct even when its endpoints agree. Suppose the path with a given word must map to the path with the same word. This is automatic for the [two observations](squares.md) by uniqueness of the exposed fibers.

**Criterion.** One affine transfer exists exactly when every two prefixes giving the same source state also give the same destination state at the same proper depth.

Indeed, if the implication holds, relabel each source arc at its determined destination state, preserving the letter. Sum coincident flows. This works first on paths, hence everywhere. If it fails, choose two such prefixes and two suffixes starting with different letters. On the source, exchanging the suffixes leaves the sum of the two incidence vectors unchanged. At the destination the first suffix arcs are now indexed by two distinct states and two distinct letters. One of those four arcs occurs just once in the splice, a contradiction. Both directions hold exactly for coincident reachable state partitions. In that case the relabelings are inverses on reachable flows.

If every word is exposed with price of dual norm at most $M$ and gap at least $`\gamma`$ to every different word, a failed implication also rules out one affine map with output error $`\epsilon\lt\gamma/(2M)`$. Each destination flow must put more than half its mass on the correct word. Give the four tested arcs alternating signs on the two diagonals and all other arcs zero. Their readings have the required strict signs, contradicting the splice. This variant uses feasible destination flows throughout.

**Asymmetry.** The [synchronized network](squares.md#matching-upper-bounds-with-reuse) maps affinely to either component. Any section from one component to that network respecting the other observation would give a transfer to the other component by projection. Hence each reverse section needs exponentially many joint pieces below the half-unit threshold. The synchronized network is a single cheap refinement of the same label family.

## Charging the remaining ambiguity

For each reachable source state $q$ before a layer, let $`r_q`$ count the destination states paired with it by common prefixes and $`d_q`$ its letter count. These pairs are precisely the reachable states of the synchronized network. Put

```math
W=\sum_q r_q d_q,\qquad g=\sum_q (r_q-1)(d_q-1).
```

The criterion corresponds to $g=0$. In general the synchronized lift uses $W$ nonnegativities and $O(W)$ incidences. It accepts every word. At each $q$ couple the $`r_q`$ incoming paired masses and the $`d_q`$ prescribed letter masses. Partition the same interval in their respective cumulative orders. Send each intersection length along the corresponding paired arc. These lengths recover both margins, even at coincident endpoints. They are second differences of the array of minima of the two cumulative sums, since each lower left subarray sums to the intersection length of two initial intervals. Boundary values are zero or prescribed sums. Only $`(r_q-1)(d_q-1)`$ internal minima are needed.

The result uses at most $g$ binary minima and $O(W)$ affine gates and wires, with $`O(W\log(W+1))`$ sparse bits for the reachable graph and wiring. Traversing reachable pairs and looking up their two transitions suffices given the two letter dictionaries. This counts word operations with logarithmic indices in the input and generated lists. Common-denominator masses retain that denominator, with at most a constant number of guard bits for intermediate sums. Thus $`g=O(\log W)`$ suffices even for a polynomial list after expansion. Branch inequalities with explicit wiring variables cost $O(W)$ per joint chart. This conclusion alone does not bound the number of **common** charts after the translated vertex is substituted.

## Checks

Run `python3 -B splice.py` here. On 4,096 ordered pairs of three-layer binary controls the interpolated path values agreed with the state criterion throughout. Of these, 944 allowed only the forward map and 944 only the reverse. The hidden selector example gave 1,398 negative uncorrected values among 1,524 tests. All repaired values were feasible. The general feasibility estimate and state criterion are hand arguments without independent review.
