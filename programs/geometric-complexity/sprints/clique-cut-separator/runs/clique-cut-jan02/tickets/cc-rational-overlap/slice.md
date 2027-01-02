# Signed coefficient fields for the two saturated labels

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · common interface for the overlapping literal tests. The [real comparison (3)](../cc-parabola-section/transfer.md#a-full-direct-test-inside-the-same-section) at `98e856a905a3a1964928070379668c56a2c70b9c` uses the two saturated labels. [The exposed face](../cc-parabola-overlap/crossings.md#what-a-genuine-reading-forces) at `a7ba3a4553fee305b3237cf906459a92a0477cf7` and [the box embedding](../cc-marginal-coupling/choice.md#the-whole-smaller-grid-fits-inside) at `46c51760fcdda8cb89da0e0135eb0dc4e315a793` already give the relevant identities. Here is the exact interface we use, with a list cost in both directions. This comparison alone gives no small list on the whole grid.

## Forward map and signs

Take mask size $`s\ge3`$, $`k=3s`$, $`m=k+2`$, $`q=s+2`$, field width $`w=w_s`$ and total bit length $N$ from [the registered test](../../../../MODEL.md#the-registered-test). Write $Y$ for the differences of unsigned fields, $`E=s(s-1)`$, $`M=2\sum_{i\lt j}Y_{ij}`$ and $`B_i=s\sum_{j\ne i}Y_{ij}`$. Form the ordinary bit coefficients of
```math
 P=M(1-u-v+uv)+(u+v-1)\sum_i B_i x_i+E\sum_{i\lt j}Y_{ij}x_ix_j. \qquad (1)
```
Use two unsigned fields of width $`w+\lceil\log_2(4k^2)\rceil`$ per coefficient. Sum the two sides separately and swap them on negative multipliers. For instance the two fields on a data pair are exactly the two original fields multiplied by $E$. The width follows by bounding each output by $`2k^2 2^w`$. All signed names remain distinct. Any dependence of a prospective list on the actual input name is allowed.

The formula is the homogeneous direct loss scaled by $E$, on setting $u$ to the first mode bit and $v$ to one minus the second. In particular the empty data with one control gives the common zero word. The following comparisons use no positive precision threshold.

* One selected control and the endpoints of any negative entry give $`E Y_{ij}\lt0`$.
* With no negative entry, the one- and two-control readings are nonnegative. With neither control the reading on a set $S$ is $E$ times the homogeneous cut loss. At positive total, dividing by $M$ gives the normalized loss. At zero the whole polynomial is identically zero.
* If $`Y=\sum_A w_A v_A`$ for $s$-mask pair indicators $`v_A`$ and nonnegative weights, then
```math
               P=\sum_A E w_A\,g\left(u+v+\sum_{i\in A}x_i\right),
               \qquad g(j)=(j-1)(j-2)/2.
```
Thus all mixtures, simultaneous ties and strict losses have their actual readings.

Conversely let (1) be a nonnegative combination of $g$ of sums of literals, at most one per axis, allowing both signs, all lengths and the empty choice. The functional from the exposed-face proof is
```math
 \Phi_q(P)=q^2P(0)+(2q-1)\sum_i [x_i]P+2\sum_{i\lt j}[x_ix_j]P ,
```
including controls in both sums. It is nonnegative on these generators and vanishes only on all-positive generators of length $q$ for $`q\ge4`$. On (1) the two coefficient sums are $`-qM`$ and $`\binom q2 M`$, so every positive summand has that form. Both control inclusions equal the total mass $M$, hence every positive summand uses both. Delete the controls and divide the masses by $E$ to recover **one** genuine representation of $Y$. This includes the empty representation. Safe nongenuine points remain in the gap between the two conditions.

## Lift price

Given $`P_0`$ proposed ternary terms and $C$ bounded fan-in Boolean gates for their generation, use a nonnegative mass in each position and require the sum of all their coefficient vectors times the masses to equal (1). A term has a polynomial-size coefficient circuit. With $a$ complemented literals, slopes $`z_i\in\{-1,0,1\}`$ and bits $`x_i`$ including the controls, its constant is $`g(a)`$, linear coefficient $`(a-3/2)z_i+z_i^2/2`$ and mixed coefficient $`z_i z_j`$. These are integers of magnitude $`O(m^2)`$. The mean of a term of length $j$ is $`1-j/2+j(j-1)/8\ge1/4`$. A cap of $`4(1+m)^2 2^{w+\lceil\log_2(4k^2)\rceil}`$ per mass suffices. For a coefficient bit $b$, mass $p$ and cap $L$, the four inequalities
```math
                    0\le y\le p,\qquad p-L(1-b)\le y\le Lb
```
force $`y=bp`$ at the corner. Combine bits linearly with signed powers of two. This works even for superfluous proposals. All slots can be ignored on zero.

A generous inequality count is $`O(N\log(k+1)+C+P_0m^2\log^2(m+1))`$, with $`O(w+\log k)`$ coefficient bits aside from the specified generator. This includes the cube, wires, equations at no cost, mass bounds and bit products. The forward fields use $`O(N\log(k+1))`$ gates by shift and addition and the same order of bit operations to output the names, up to addressing costs. Given a gate generator, row generation takes polynomial bit work in these counts and the field width. Conversely a readout of pure smaller masks on this image can be converted to ternary proposals by appending the controls. Recover the original names by division by the known $E$ on the data pairs using polynomial bit cost. Thus at polynomial or quasipolynomial scale, pricing **pure lists** on this signed image already prices pure lists on all original inputs. The reverse direction requires the specified image.

A second version permits the [continuous support slots](../cc-rational/support.md#an-explicit-joint-lift) at `e164d7cda9791564bddd32837af59085c47966dd` directly on the data labels. For each positive normalized slot use nonnegative pairs bounded by one, the total and singleton equations, singleton floor $`1/b`$ on the proposed support, zero elsewhere, singleton upper bound one and nonnegative losses through size $`2b`$. Scale back by the slot mass and sum exactly to $Y$. The same positive linear scaling (1) applies to these components. All their readings are nonnegative by the small-cut implication even when they have no pure explanation. They have separate rational certificates of base degree at most $`4b+2`$. With $`C'`$ including all computation and decoding, pay
```math
              O\left(N+C'+P_0\left(k^2+\sum_{j=0}^{\min(2b,k)}\binom kj\right)\right).
```
Use a mass cap $`\binom k2 2^w`$, giving $`O(w+\log(k+b))`$ coefficient bits with the same row generation convention. This version can accept gap points. The inverse via $`\Phi_q`$ is for actual ternary decompositions only.

## If physical boxes are used

There is no need for a larger physical grid in the preceding cost. To use the [ternary box construction](../cc-rational-ordered/boxes.md#an-exact-description-of-the-genuine-arrays) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf` take its mask size $`R=2m`$, two markers, one pair of opposite literals per variable and $`3R-2-2m`$ fillers. Use no pins. Add (1) to its base $H$ through four-edge trades. A constant uses two markers, a linear term one marker and one positive literal, and a pair term the two positive literal labels, always with the same two fillers. Sum the two unsigned sides separately with the trade signs. Only the associated data product changes each positive data-data edge, up to its known base. Thus even these names can retain both smaller fields.

The base entries are at most $`2^{3R}B^{14}`$ with $`B=2^{\lfloor w_R/32\rfloor}`$. Each separate perturbation field is at most $`\mathrm{poly}(R)2^{w_s}\lt B^9`$. Indeed the registered formula gives $`w_j=(3j)\binom{3j}2^3(1+o(1))`$ by expanding $`\log_2 H_0`$, so $`w_R/w_s\to6^7`$. Both sums fit. Count base entries by the binomial procedure in the cited box proof. All new constants, fields and additions use polynomial bit work. The center is positive on every pair. Every off-family cut has base loss at least $`B^{14}`$ and loses at most $`\mathrm{poly}(R)B^9`$ by the homogeneous formula. The designated cuts read exactly (1). The box result gives genuineness exactly for the ternary cone, and lifts any paid pure term list by adding its priced base and correction masks. In particular no sign or boundary is inferred by discretizing a real support-function comparison.

## Checks

Run `python3 -B slice.py`. The [exact tests](slice.py) cover 4,096 parity readings, every one of 36 negative pair positions, cancellation names for zero, and 1,848 block readings including the tie, the $`-2^{-j}/8`$ neighbor through $`j=2048`$ and the free point. The [shared four-bit example (2)](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) at `40d790857fd93590e367000b2fee15cab73212bc` gives 24 neighbor checks at unchanged mass and singleton profile, with transported losses $`\pm20`$. [Slice.lean](Slice.lean) checks the scalar expansion, vanishing face expression, direct mode identity and negative-pair implication. It reports only `propext`, `Classical.choice` and `Quot.sound`. The face inequality and physical box result are inherited. Costs and the assembled transfer are manual.
