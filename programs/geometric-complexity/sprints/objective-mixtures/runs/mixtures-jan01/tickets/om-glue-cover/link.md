# New optimizer vertices after fixing the edge order and all singles

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. All cells below are closed. Use [the actual triple prices, direct mixture transfer and contact definition](contacts.md). Assume a negative body $R$ on $N$ labels with a lift of size $a$ and $`a,H(R)=O(N^2\log N)`$. The price of the lift alone suffices here. The conclusions are necessary conditions.

Fix **any** two-sided labeling by $`3b=\Theta(N)`$ free bits, with both signs of every bit present and no constants. Divide the bits into three banks of size $b$. Let $T$ be the permanently nonmonochromatic physical triples. Fix any generic positive law $`\mu`$ on $T$ and the whole face $G$ winning there.

* In an arbitrarily small affine copy of the triple price domain on the bits, with **all physical singleton frequencies fixed** and **one fixed strict edge order**, the actual winning regions must have at least $`\Omega(N^{22/7}/(\log N)^{1/7})`$ distinct new price vertices. This holds for every choice of the orientations of the bits. At a new vertex in the count, if $k$ is the unique number of supporting residual triples, the whole winning face has dimension at least $`k-1`$, already visible on these price changes.
* Each counted vertex also lifts to a **full-domain** price vertex in a specified face of the triple price polytope. Distinct signed normalized edge arrays require distinct full vertices. The full vertices need not themselves have the original singles or lie close to $`\mu`$. They give the same changes on $G$.
* There are restrictions on how these full vertices can be shared across assignments. In particular, write $`\mathcal Z`$ for all distinct non-pure full optimizer-region vertices. Let $`\nu(z)`$ be the largest number of disjoint physical triples in the support of a representing law for $z$, allowing all laws giving the same edge frequencies. Then

```math
       \sum_{z\in\mathcal Z}4^{-\min(\nu(z),\lfloor N/12\rfloor)}
             =\Omega\left(\frac{N^{22/7}}{(\log N)^{1/7}}\right).     \qquad (1)
```

The last statement takes $`b=\lfloor N/6\rfloor`$ and uses arbitrary physical assignments. The [edge permutation control](order.md) on its own cannot supply the asserted changes inside a strict order, even though it can supply exponentially many full-domain vertices.

## The residual copy

All tight readings are individually constant on $G$ by genericity. Distinct physical edges have distinct occurrence lists on $T$. A pair of opposite labels appears with any third. A cross edge between different variables has at least two possible third labels, one opposite each endpoint. A same-sign pair on one variable can have just one possible third, but the other two edges on that triple are opposite pairs with many occurrences. In every case the list determines the edge. Avoid the finitely many equality hyperplanes as well. Thus the strict order exists for arbitrary such multiplicities.

Choose one orientation $`\tau_i\in\{\pm1\}`$ for each bit and a physical representative of that sign. Project $G$ on the edges between these representatives to obtain $P$. Then $`\mathrm{xc}(P)\le a`$ and $`H(P)\le H(R)`$. To see the second inequality, use any labeling on the representatives and extend to all physical labels by following the original sign relations, complementing a constant if appropriate. All of $T$ stays tight. At a common winner of $P$ use one fixed preimage in $G$. Small moves from $`\mu`$ toward the witnessing laws preserve every strict external gap and every contact. This argument allows the tight parts to vary from row to row.

For the affine copy with fixed singles use the correction from [the matching example, section 5](../om-dense-triples/projection.md#5-the-missing-cost-on-this-projection) at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. Fix a physical reference label $o$ and a tight atom $f$. For each $`i\ne o`$ choose an opposite pair $`L_i`$ disjoint from $`i,o`$. Put

```math
 \begin{aligned}
 d_i&=\delta_{L_i\cup\{i\}}-\delta_{L_i\cup\{o\}},\qquad d_o=0,\\[0pt]
 \beta_e&=\delta_f+\sum_{i\in e}d_i-\sum_{i\in f}d_i .
 \end{aligned}
```

The signed correction is supported on $T$, with mass one and the same singles as the moving triple $e$. Replace its law by $`\mu+\eta(\delta_e-\beta_e)`$. One sufficiently small $`\eta\gt0`$ works simultaneously at all atoms and their convex combinations, preserving positivity where required, strict order and strict gaps outside $G$. On $G$ every comparison of winners is exactly the projected comparison multiplied by $`\eta`$. The map on price space is affine, since the average correction depends only on singleton frequencies, which are half the incident sums. Injectivity follows also from the projection below. On individual simplex faces one may use the [four-atom changes](contacts.md#all-contacts-at-the-matching-face) instead. For the full affine domain use the displayed correction.

Apply [the weighted vertex bound](boxes.md#result) to $P$ on these three banks. For $`\rho=2\beta`$ of that bound, using $`H(R),a`$ as upper bounds and $b$ as its bank size, we have $`\rho=O((\log N/N)^{1/7})`$. The optimizer regions restricted to the copy are exactly the projected regions, with the usual shared faces at ties. A vertex of $P$ has a preimage vertex of $G$, and every nonvertex gives an intersection of closed regions. Thus the weighted count and in particular its distinct-vertex consequence apply within this one strict order.

At a vertex $v$ in that count, let $A$ be its unique support of size $k$ and let $E$ be its maximizing face in $G$ using the chosen representatives. On the $`k-1`$ dimensional space of variations of law on $A$ of total mass zero, the readings on differences in $E$ separate all directions. Indeed otherwise take small steps of both signs along a nonzero undetected variation. Both remain feasible since all weights in $A$ are positive. Strict gaps outside $E$ persist and all of $E$ stays tied. This would give a nontrivial segment through the region vertex in its cell, impossible since $A$ is affinely independent. The rank assertion follows.

## An exposed face that transmits the vertex

Use sign words $`x_i\in\{\pm1\}`$ and physical signs $`s_j`$ at labels of bit $`i(j)`$. On a physical law of edge price $w$ write $`M_w(x)`$ for the probability of monochromaticity at the physical values $`s_j x_{i(j)}`$. It is affine in $w$ by the [edge loss formula](contacts.md#applied-price-and-resource). Consider the zero set of the nonnegative affine reading

```math
                       4\mathbb E_x M_w(x)-M_w(\tau),                \qquad (2)
```

with independent uniform sign bits. A tight triple contributes zero. On three distinct bits the mean is one quarter, giving zero precisely for the triples whose sign vector agrees with $`\tau`$ up to simultaneous reversal. Every other nontight triple uses one or two bits and has mean at least one half, hence contributes strictly positively. The zero set is thus exactly the face generated by $T$ and all these aligned representatives. Every decomposition of a point in it uses only these atoms.

Put $`\alpha(w)=4\mathbb E_x M_w(x)`$ and for distinct bits $i,j$ set

```math
  B_{ij}(w)=\sum_{i(u)=i,\ i(v)=j} s_us_v w_{uv}.
```

Use unordered physical edge frequencies. Tight atoms have zero cross contrasts. On the face (2) the mass of the aligned triples is $`\alpha(w)`$. When positive, their conditional edge price on the bits is

```math
                \pi_\tau(w)_{ij}=\tau_i\tau_j B_{ij}(w)/\alpha(w).    \qquad (3)
```

This follows term by term. In particular it holds for every permitted choice of representatives and recovers the original price of every law in the affine copy at mass $`\eta`$. On point differences in $G$, all aligned representatives of the same pattern have the same reading by [the opposite-copy equations](contacts.md#a-criterion-using-the-whole-polytope). Hence an aligned physical price acts on $G$ like (3) times its positive mass, up to an additive constant.

Take the physical price in the copy corresponding to $v$. Choose a winning vertex $q$ in $G$ over a projected winning vertex whose region has $v$ as a vertex. Decompose that physical price into vertices of the **full** winning region $`K_q`$. Every term with positive weight lies on the face (2). Drop terms of zero $`\alpha`$ after projection and reweight the remaining coefficients by their masses, dividing by $`\eta`$. The projected points average to $v$ by (3). All are in the same projected winning region because $q$ wins against every competitor in $G$. Extremality forces every projected point to equal $v$. At least one has positive mass. This supplies a full price vertex $z$, necessarily non-pure since its projection is non-pure, with the prescribed image. Its full maximizing face meets $G$ exactly in $E$.

This distinction between vertices of a slice and vertices of the whole region matters. No claim that the corrected physical price was already a full vertex was used.

## Oriented and physical incidence charges

For each orientation and each counted $v$ retain the signed array with entries $`\tau_i\tau_j v_{ij}`$. Let $`\mathcal A`$ be the set of distinct arrays so obtained. Its entrywise absolute value recovers $v$ and hence its unique support size $`k(A)`$. Let $`d(A)`$ be the number of incident bits of its nonzero edge graph minus the number of connected components on those incident bits. Each edge prescribes the relative signs of its endpoints. Thus at most a fraction $`2^{-d(A)}`$ of orientations give a particular array, with all other choices and ties allowed. Averaging the bound of [boxes](boxes.md#result) yields

```math
            \sum_{A\in\mathcal A} 2^{-d(A)}\rho^{k(A)-1}\ge b^3/2 .
```

For this fixed physical labeling all arrays have distinct full vertices witnessing them because $`B(z)/\alpha(z)`$ is single-valued. This conclusion need not hold between different labelings.

To account for different labelings, take $`b=\lfloor N/6\rfloor`$. Assign two opposite slots per bit and distribute the at most five spare labels to distinct bits of these banks in advance. Then uniformly permute all slot identities among physical labels. Use just the all-positive orientation. For each assignment at least $`b^3/(2\rho)`$ distinct members of $`\mathcal Z`$ must qualify. At such a member every physical triple in **any** representation must be tight or have all signs equal on three distinct bits in three different banks. This follows from (2), then (3) and uniqueness of the transversal support of $v$.

For each $z$ fix a representation attaining $`\nu(z)`$ before assigning slots. Reveal the disjoint triples in it successively for at most $`\lfloor N/12\rfloor`$ steps. With $t$ unexposed slots left, $`t\ge3N/4`$, the probability of an opposite pair in the next triple is at most $`6/(t-1)`$, since each slot has at most two opposites. The probability of like signs across the three banks is at most $`12(b+5)^3/(t-2)^3`$ by the two signs and six orders. For large $N$ their sum is below one quarter, uniformly over earlier outcomes. Multiplication gives the weight on the left of (1) as an upper bound on the qualifying probability. Summing expectations proves (1). This is a statement about geometric witnesses with arbitrary real coordinates and exact equality, with no randomness in the prices supplied to the lift.

## Evidence and remaining charge

[Link.lean](Link.lean) checks the single-coordinate correction, the sign identity, positive rescaling and the existence of a positive-mass constituent attaining the projected exposing value. Lean 4.19, trust zero and warnings as errors report only `propext`, `Classical.choice` and `Quot.sound`. [link.py](link.py) checks the zero set on all triples and sign words for four labelings including repeated copies, the fixed-single adjustments and orders, and the sign multiplicities for 255 nonempty transversal supports. Use [the same commands](contacts.md#evidence-and-scope) with these filenames. Other steps are hand proofs. The [earlier matching computation](../om-dense-triples/projection.md#5-the-missing-cost-on-this-projection) supplies the affine correction. The [source limits](parity.md#checks-priority-and-boundary-of-the-result) for the vertex count apply. Priority is open.

At a generic tight law the [rank permutation addition](order.md) has a single winner, so that addition makes no contribution to these changes. An arbitrary inexpensive projection can have many changes even within a single order. The weights count full **price vertices**, and no bound by the number of **lift inequalities** has been established for this weighted sum.
