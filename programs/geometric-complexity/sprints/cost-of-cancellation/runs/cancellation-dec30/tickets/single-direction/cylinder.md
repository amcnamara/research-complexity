# An exact finite test perpendicular to a chosen line

Use the [centered table (1)](ends.md) on a finite nonempty menu of prices $`w_i`$. Assume $X$ spans $U$, as in the fractional box. Before centering and projection the zero word, singleton words and two-label words already affinely span the singles and pairs. Fix a unit direction $v\in U$. The transverse radius of an addition is the least $R$ such that after translation it lies in

```math
 \mathcal Z(v,R)=\{tv+p:t\in\mathbb R,\ p\perp v,\ \|p\|_2\le R\}.
```

This is a constraint on visible points. Axial positions, multiplier maps and extension fibers have no bounds.

## Fixed rows

Prescribe the nonnegative row factors $`f_i\in\mathbb R^r`$. Put $`L=\mathrm{span}\{f_i\}`$, $k=\dim L$ and $`K=L\cap\mathbb R_+^r`$. Require a linear map $\pi:L\to U$ taking $`f_i`$ to $`w_i`$. If there is none these rows are already impossible by subtracting two word columns at the same translate and using the spanning hypothesis.

As in [balance (6)–(8)](../finite-diameter/balance.md) at `6f1ef588c3cd80fb4a1dee7e9e9d72e1b6391693` take finite lists $`u_{ij}\in K`$ and weights $`\beta_i\ge0`$. Define

```math
 a_i=\sum_j u_{ij}-\beta_i f_i,\qquad
 H=\sum_{i,j}h_C(\pi u_{ij}),\qquad T=\sum_i\|\pi a_i\|_2 .
```

**Cylinder criterion.** These rows work with transverse radius at most $R$ in direction $v$ if and only if

```math
 H\le RT
 \quad\text{whenever}\quad
 \sum_i a_i=0,\qquad v\cdot\pi a_i=0\ \text{for every }i.               \qquad (9)
```

The second condition is individual. A zero total axial component alone follows already from balance. In particular a certificate that forced large diameter in the earlier test may disappear entirely.

**Proof.** By translation invariance center the cylinder at the origin. Feasibility is equivalent to the existence of a linear functional $\lambda$ on $L$ and one point $`z_i\in\mathcal Z(v,R)`$ per group with

```math
 \lambda(u)-z_i\cdot\pi u\ge h_C(\pi u)\quad(u\in K),\qquad
 w_i\cdot z_i-\lambda(f_i)\ge0 .                                      \qquad (10)
```

For necessity choose maximizers $`z_i`$ of the given addition. The added support values extend linearly from the rows by using the zero-word column at any fixed translate and adding back its evaluation through $\pi$. This gives $\lambda$. For each $x\in X$ the column at $`x+z_i`$ restricts on $L$ to $`\lambda-(x+z_i)\cdot\pi`$, giving the first inequality. Conversely these functionals are nonnegative on $K$, so each extends to a nonnegative vector by Farkas' lemma on the coordinate inequalities defining $K$ in $L$. Taking $`u=f_j`$ in (10) gives $`\lambda(f_j)=w_j\cdot z_j=\max_i w_j\cdot z_i`$ since $`h_C(w_j)=0`$. Take the hull of the $`z_i`$ and interpolate the columns once per visible sum. This proves (10).

It suffices in (10) to use one generator per extreme ray of the pointed polyhedral cone $K$, by subadditivity and homogeneity. Denote these by $`u_j`$. Form the array of all left sides with these generators, then subtract the nonnegative orthant. This range is closed and convex. Indeed the transverse variables give a compact convex image, while the unrestricted functional, unrestricted axial coordinates and subtracted orthant give a polyhedral cone. A compact set plus a closed set is closed in finite dimensions.

If the array of right sides is outside, strict separation gives nonnegative coefficients $`c_{ij},\beta_i`$ with finite supremum on the range, below their value on the right sides. Set $`u_{ij}=c_{ij}u_j`$. The weighted left sides sum to

```math
 \lambda\left(\sum_i a_i\right)-\sum_i z_i\cdot\pi a_i .
```

Finiteness on $\lambda$ forces balance. Finiteness on the independent axial coordinates forces $`v\cdot\pi a_i=0`$ separately. The remaining supremum is exactly $RT$ by maximizing on each transverse ball. The weighted right sides sum to $H$, contradicting (9). In the other direction sum (10) for any lists obeying the two conditions to obtain (9).

The scalar equivalence for an unrestricted axial coordinate is `freeAxis` in [Ends.lean](Ends.lean), checked with the [same command](boundary.md#reproduction-and-coverage) and axioms `propext`, `Classical.choice` and `Quot.sound`. The separation and compactness arguments here are written proofs.

## At most twice the row dimension plus one prices

If a violation exists, write $`H_i`$ for the contribution to $H$ from group $i$. Preserve the sum of the vectors

```math
 (a_i,H_i-R\|\pi a_i\|_2)\in L\times\mathbb R
```

by a nonnegative combination of at most $k+1$ of them via conic Carathéodory. Scale all pieces and $`\beta_i`$ in each retained group by its coefficient. Balance, strict violation and **each** orthogonality constraint persist. Add any fixed basis of $k$ menu rows, with empty groups where needed. The same $L,K,\pi$ now apply on the sublist, so it still fails. Thus at most $2k+1\le 2r+1$ actual prices detect a failed bound. Conversely any witness restricts. If linear compatibility itself fails, a basis and one dependent row suffice. All sublists must retain the prescribed rows and the same axis, while their additions may differ.

**Check against the sharp example.** In the [three-row test (11)–(12)](../finite-diameter/example.md) write $`L_0`$ for the low weight there. With the two imbalances $\pm\varepsilon d$ and reward $`L_0`$, any unit axis perpendicular to $d$ still forces

```math
 R\ge L_0/(2\sqrt{2}\varepsilon).
```

The old attaining segment is centered along $d$ and has exactly this half-length. For an axis parallel to $d$ its transverse radius is zero. This also shows why retaining the old violation without the individual axial conditions would give a false lower bound. After redesign the corner factors have zero radius for every axis.
