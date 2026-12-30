# One set of reversing ancestors with high rank on one cell

**Author result for the signed obligation.** This is the geometric part. [The column test](columns.md) forces many of the eligible terminals with negative influence at the **same** price under the **same** mask. No compilation result is used for correlation.

## The test

Use an arbitrary exact scalar graph for the support of $`C_n`$, with $`G\le n^a`$ physical binary maxima for fixed $a$, real affine operations including biases, skips and fan-out. In any fixed orientation of the slots let $`z_i`$ denote their difference. A compatible mask assigns the weight of the first slot at each maximum, taking one for a positive difference, zero for negative and any fraction in $[0,1]$ at a tie, once across all uses. Influence $`\lambda_i`$ is the scalar coefficient of a perturbation just **after** maximum $i$ with this whole mask. A terminal is a named comparison. It can have successors.

Use the [prescribed edge and center](../negative-ancestors/statement.md#a-correlation-paths) at `6c18518e07d87c2706aa58bc3aeeab0b7771faaa`. Two distinct words specify the edge and $W$ is their equality hyperplane. The center exposes their join with the base on $`s_0=n-2-j`$ free bits after $j$ fixed bits. Assume $`s_0\ge c n`$ for a fixed $`c\gt0`$. Fix any neighborhood of that center. A reversing comparison has opposite strict signs somewhere on two prices in this neighborhood exposing exactly those two endpoints. Pairs may vary with the comparison.

Fix any $`0\lt\delta\lt 1`$. For all but an $`\exp(-\Omega(n/\log n))`$ fraction of the $`2^{s_0}`$ base words there is a probe in $W$ with that unique base winner, with the following property on an open neighborhood of the probe including both sides of $W$. Use any one incident open full-dimensional comparison cell there and any one compatible mask on it. There are
```math
 \Omega(n/\log^2 n)
```
distinct terminals with $`\lambda_i\lt0`$ simultaneously. For **each** of those terminals there are $`\Omega(n^{2-\delta})`$ distinct reversing proper ancestors with **linearly independent slot-difference gradients on this same cell**. Each such ancestor is preceded by $`H=\Omega(n/\log n)`$ other reversing comparisons and has at least $`d=\Omega(n/\log n)`$ reversing comparisons from itself inclusive up to but excluding the terminal, along a single path. All named comparisons and the terminal tie at the center. Intermediate uncharged gates in the original wiring need not tie. Constants can depend on $`a,c,\delta`$.

The terminal conclusion also holds at the probe itself under every compatible mask there. For the rank at a point use the formal input gradients under that mask, with the slot differences taken before their own maxima. An ambient open cell with true ordinary gradients suffices for the theorem. The paths are structural. This result prices the union of **all** those long paths. It gives no right to add the ancestor counts at different terminals, to require internally disjoint paths, or to assert a nonzero total path weight from a middle label to its terminal. See [the controls](controls.md).

## The pyramid and the monitored slots

For completeness, complement and permute bits to put the endpoint words in the form $(1,0,a'),(0,1,b')$. If they differ initially at only one position, first XOR the other bits with that one. These changes act affinely on the singles and pairs, since the product of the transformed other bits is $`x_i x_j+x_k-x_i x_k-x_j x_k`$ for distinguished $k$. Write the new bits as $(s,t,x)$. Penalize $`st+s\,d_H(x,a')+t\,d_H(x,b')`$, using Hamming distance. Its zero words are the two endpoints and the entire base $s=t=0$. The linear map
```math
 (s+t,p(x)-s p(a')-t p(b'))
```
identifies the endpoints to the apex of $`Y_{n-2}`$ in [the group lemma](groups.md). On the base it retains all coordinates. Fix bits by a small further penalty for mismatches on them in the base and give the apex the base optimum. Read just the apex and remaining coordinates. This is the [exposed join](../merged-fan/edge.md#an-exposed-join-at-any-two-words) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` followed by the stated restriction.

Differentiate the graph at the center on transposed readout directions. A strict slot wins and tied slots compare their derivatives. Include the free linear correction for any translation. This gives a homogeneous graph for $`Y_{s_0}`$ retaining the tied physical labels. On every fixed ray an original gate value equals its central value plus the positive step times its derivative for sufficiently small steps. Strict directional signs are then physical signs. The same assertion holds for any finite list by choosing the minimum allowed step. Every compatible original mask at the resulting price induces a compatible mask at the directional test, preserving post-maximum coefficients on retained labels. Elimination of a strict gate simply propagates its fixed linear slot. Affine collection means writing one physical maximum as its second slot plus $`r_i=(z_i)_+`$. A nonzero edge after collection always lifts to a path through the original labels in the same order.

For the rest of the geometric argument keep the directional graph **unchanged** for measuring influences and output slack. Use a separate copy of its formulas for tracking **all** its slot differences, without any additional price tests on the real graph. On the closed cone
```math
 U_s=\{(r,v): r\ge h_{C_s}(v)\}
```
of apex winners at current order $s$, replace every comparison that does not take both strict signs on the interior by a valid fixed slot. Keep its slot difference as a monitored linear readout in raw prices and earlier surviving hinges. This substitution holds on the boundary by continuity. Every retained nonlinear label therefore reverses on the original wall, since strict apex winners lift to exactly the two endpoints. All later cone restrictions keep the original labels as monitors even when eliminating their nonlinear gates.

## A reduction with a counted set of marks

Mark any set of original base words. Track the fraction $`\mu`$ of current words whose unique original extensions were marked. Each operation exposes the apex together with one extension per word of a smaller base. It uses an affine readout sending the exposed face onto the new pyramid. A perturbation is the transpose of its linear part applied to a new price. On the face there can be an additive constant, common to apex and base. In particular new cone prices give old cone prices after adding a sufficiently small positive multiple of the perturbation to the exposing price. Ties to specified base words are preserved. These statements follow by comparing finitely many vertices. They hold for each finite tree of later prices by choosing small steps backwards.

Keep a strict sign when a monitor becomes strict. It holds at every later lifted price. For a monitor still tied at an exposing price, take its derivative as new monitor. At every subsequent lifted price its old value is the new value times the common positive step. Perform the same differentiation on the auxiliary hinges, substituting strict choices and eliminating zero linear forms. Use identities on the closed cone only. We never transport masks through these auxiliary eliminations.

Here is a square reduction that removes one layer at cost
```math
 K=64n(G+1),\qquad \ell=\lceil\log_2(2nK)\rceil,\qquad M=2^\ell
```
with $`\ell`$ bits consumed. Suppose the current order is $s$ with $`s-\ell=\Omega(n)`$. Split bits as $(x,y)$ with $`\ell`$ bits in $y$. Take independent uniform integers $`a_i`$ from zero through $K$, an integer $b$ from zero through $M/2-1$ and a uniform flip mask $f$ of the register. Let $`\rho_f`$ read its binary value after the flips. Use as base price the nonconstant coefficients of
```math
 -(b+a\cdot x-\rho_f(y))^2
```
after reducing bit squares. Give the apex price $`(b-\rho_f(0))^2`$. The sum $`b+a\cdot x`$ fits the register. Each $x$ has one extension, and the readout keeps the apex and just the singles and pairs of $x$. Every old word survives with probability $1/M$.

Test all auxiliary comparisons with no nonlinear predecessors and all currently linear monitors, at most $2G$ rows. For a row with **nonzero** projection to the retained coordinates write that projection as $`(c,u_i,v_{ij})`$ in apex, single and pair order. We want its value at the exposing price to be nonzero. Condition on survival of a fixed word $`(x^*,y^*)`$. Each choice of $a,b$ then determines one $f$. For each fixed $f$ instead substitute $`b=\rho_f(y^*)-a\cdot x^*`$ into the value. The coefficients of $`a_i^2`$ and $`a_i a_j`$ are respectively
```math
 c x_i^*+(2x_i^*-1)u_i,\qquad
 2(c x_i^*x_j^*+x_j^*u_i+x_i^*u_j-v_{ij}).
```
Terms involving register coordinates contribute at most linearly. Vanishing of all these coefficients would force the row projection to be $`c(1,-p(x^*))`$, with $`c\ne 0`$. This accounts for at most **one** exceptional retained word per visible row. This exception comes from the apex and must be allowed even though every observation on the cone is honest.

For every other word, a nonzero polynomial of degree at most two has at most $`2(K+1)^{s-\ell-1}`$ grid zeros. This follows by induction, charging exceptional fibers to the leading coefficient and the remaining roots to the degree in the last variable. Sum over $M$ masks and divide by $`(M/2)(K+1)^{s-\ell}`$ to get failure at most $4/(K+1)$ per row. Counting marked survivals on successful trials, some common successful reduction leaves fraction at least
```math
 (1-1/(4n))(\mu-2G/2^{s-\ell}).
```
Existence even when this lower bound is negative follows by counting all survivals. This adapts the [conditioned square](../uniform-cost/cones.md#conditioning-the-square-on-a-surviving-word) at `4448b49025b64b90868e8493df51e546f64e0346` to the pyramid.

Every tested row is strict or projects to the zero row after a tie. Thus all source comparisons disappear. Every remaining nonlinear label had at least one preceding nonlinear label before this step. After $`H=\lfloor s_0/(4\ell)\rfloor`$ steps, each remaining label has $H$ distinct preceding reversing comparisons on a path of the original graph. This follows inductively by prepending the path to such a predecessor. All these labels survive from the initial tied set. Edges in the residual formulas only use original structural paths, including through bypassed gates. During these first $H$ steps delete tied gates only for zero projected source rows, so the comparison equations retain the interpretation below.

## Separate shallow monitors with one more face

Write $`s=s_0-H\ell`$. Use the deterministic group count $`m=\Theta(s)`$ from [the group lemma](groups.md) at this order with list exponent $a+2$ (increase $a$ to at least one). Set $`d=\lfloor m/(4\ell)\rfloor`$. In the auxiliary graph **now**, before the grouping, write
```math
 z'_j(w)=v_j\cdot w+\sum_{k\lt j} A_{jk}(z'_k(w))_+ .
```
For a monitor $i$ still tracked, let $`I_i`$ consist of labels $j$ admitting a path through at least $d$ nonlinear labels to its readout. Count $j$ and exclude the monitor, which reads the difference **before** its own maximum. Use nonzero collected edges. Then $`I_i`$ contains every residual nonlinear predecessor of every one of its members. Define
```math
 V_i=\mathrm{span}\{v_j:j\in I_i\}.
```
Call the monitor small if $`\dim V_i\le s^{2-\delta}`$. These are subspaces of the same current point space, one per small monitor. Choose **one** grouped face $F$ avoiding the entire list, with the stated marked density guarantee.

For $`j\in I_i`$ with $i$ small, all linear pieces of $`z'_j`$ belong to $`V_i`$ by predecessor closure. Take a price exposing exactly $F$ in the relative interior of its normal cone, avoiding zeros of every **nonzero** one of these finitely many forms. This is possible because the cone spans $`T_F^\perp`$ and none of the forms belong to $`T_F`$. Thus each such comparison is strict or identically zero locally on $`U_s`$. Indeed near a zero value no nonzero piece can occur by continuity and finiteness. Differentiate using the readout of $F$ and substitute all those fixed choices in the auxiliary graph. This deletes each of these sets together. A surviving path to a small monitor has fewer than $d$ nonlinear labels, since a longer path would have started in the deleted set. Collection can shortcut paths but cannot lengthen them.

Apply $d+1$ more square reductions. All small monitors are now strict with recorded signs or vanish on all further lifted cone tests. Indeed a square removes the current sources and a further square tests linear readouts as well. We have $`N=m-(d+1)\ell=\Omega(n)`$ bits. Call the previously strict and all small monitors ignored. One can ignore any additional monitors that became strict or identically zero in this process. A still eligible terminal $i$ satisfies
```math
 \dim V_i\gt s^{2-\delta}.
```
Its set $`I_i`$ and rows are the ones recorded **before** grouping. The original marked fraction $`\mu_0`$ has left a fraction at least $`c_0\mu_0-\exp(-\Omega(n))`$ for some $`c_0\gt0`$. Indeed there are at most $n$ square losses, all at linear orders, and one grouping.

## One adjacent pair of cells for every set at once

The [column test](columns.md) uses a finite tree of prices in $`U_N`$, ending at prices tying precisely the apex and one base word. Lift it through all the restrictions. At a leaf we are on a relatively open facet of $`U_{s_0}`$, tying the apex and the unique extension $x$. Preserve the strict signs of the preceding prices on its branch, including every strict substitution in the first $H$ squares. Choose a nearby generic point on that facet and adjacent full-dimensional comparison cells on the apex and base sides. Such cells share a relatively open patch of the facet. To see this, take all nonzero linear slot pieces of the **initial** pyramid graph and all vertex differences. Avoid their hyperplanes on the facet except those containing it, then step to either side in a sufficiently small ball. Persistent ties on either side are allowed.

For each residual label $j$ from order $s$, take the gradients of its **initial** pyramid slot difference on the apex and base cells. Project to the apex and the retained coordinates after the first $H$ squares only. Call the results $`g_j^+,g_j^-`$. On the apex side we have
```math
 g_j^+=v_j+\sum_{k\lt j} A_{jk}\sigma_k g_k^+ ,
```
where $`\sigma_k`$ is the chosen hinge fraction on that cell. Here is why one may use the residual coefficients even though this cell need not lie in the final section.

* The initial substitutions of nonreversing labels are identities on the open apex side. On an open cell every tied difference has identical slot gradients, so arbitrary tie fractions give the same input gradient, by forward induction.
* Work successively through the square substitutions, each time projecting the input gradient equation onto the remaining axes. The strict choices have the recorded signs. A removed tied source has zero projected difference gradient, since its row was linear and projected to zero. Whatever its actual sign on the cell, the projected gradient of its hinge is zero too. These substitutions and ordinary affine collection give exactly the next equations. This uses unscaled projections of gradients. The positive step sizes for lifting prices do not enter those equations.
* No substitution made at grouping or later is used in this calculation.

Consequently the span of $`g_j^+`$ over $`I_i`$ contains $`V_i`$. Across the common facet each original continuous slot difference can change gradient only along the **same** normal $(1,-p(x))$. Its projection is nonzero by its apex coordinate. Thus
```math
 \dim\mathrm{span}\{g_j^-:j\in I_i\}\ge\dim V_i-1
```
for every eligible terminal simultaneously. [Rank.lean](Rank.lean) verifies this linear inference and the lost-line argument in the group lemma.

Choose the single base cell at each leaf before testing masks. At a price inside it, all compatible masks give those same gradients, including at persistent ties. Lift this one price by a sufficiently small positive step at the original center. This gives a probe in $W$ with the unique original base winner. All masks compatible anywhere in a sufficiently small ambient neighborhood remain compatible at the probe since strict signs persist. Their formal input gradients, restricted to the initial pyramid directions, give precisely the directional gradients by the strict and tied differentiation rules. In particular the projected base ranks are lower bounds on the ranks of actual slot gradients in any open ambient comparison cell there. The influence coefficients on the initial tied labels are also unchanged by the initial strict substitutions. This argument uses one pair of cells for **all** terminals at a leaf. It does not charge alternative activations as extra gates.
