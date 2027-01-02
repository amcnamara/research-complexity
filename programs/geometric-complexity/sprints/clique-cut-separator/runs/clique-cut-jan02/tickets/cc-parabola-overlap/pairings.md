# Mixtures of different tight families

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author candidate. Apply the [section comparison](section.md) at `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c` to the [proper center](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc`. The pairing itself may be hidden. This application does not assume that control labels, orientations, a lower bound on mixture weights or a decomposition of the input are given.

Use the notation of the section. Allow any relabeling of the pools of $`t=m+1`$ markers, $`2m`$ endpoints and $`f=3m-1`$ fillers at $`R=2m`$. **Within a mixture keep the pools fixed**, and mix the proper centers over arbitrary perfect matchings of the endpoints. Take every encoding of every positive-mass input within $`\delta=2^{-w}`$ in maximum normalized entry distance of such a mixture. No constraint on the perturbation beyond this distance is needed. In particular this includes all the signed proper images, and convex mixtures of such normalized images with common pools. Use the full larger grid elsewhere for the redesign.

From any full size $s$ witness, one can redesign at size
```math
                         s+O(N\log^2(2R))
```
so that on this entire region the inherited slacks or left factors at required words depend only on **one observed transversal polynomial** per word (or a single safe bypass). This holds for the cube, reflected polygon and exact products after optimization of the common positive shift. All old coordinates for words using the bypass or zero polynomial can even be set to zero by adding one point for each target as in the section. One common preimage suffices for every simultaneous use. There is no charge per hidden pairing.

On this region alone at mass $`M\le D_0 2^{3w}`$ with $`D_0=4t(t-1)(2m)(2m-2)f(f-1)`$ as in the proper construction, the restricted cost is at most
```math
                         p_{m+2}+O(N\log^2(2R)).
```
As before this is an upper comparison against an unknown price. It remains valid if one also promises the existence of shorter laws. We do not charge their description or read them.

## Recovering a family at a corner

The normalized center is a mixture of the four uniform types with equal weights. The first three choose a marker, two markers, or a marker and an endpoint, respectively. The last chooses a pair of endpoints $e$ with probability $`p_e`$ and a uniform endpoint outside it. All types complete uniformly with fillers. In the model of mixed matchings, $p$ is the expected uniform law on matching edges. Each endpoint has incident mass $`1/m`$. Thus the center entry at two endpoints is
```math
 \frac14\left(p_{ij}+\frac{2/m-2p_{ij}}{2m-2}\right)
 =\frac{1/m+(m-2)p_{ij}}{4(m-1)} .                              \qquad (1)
```
This formula uses only the incident totals.

Use these gates on any word. If a guard fails, leave it untouched for the full redesign. In the restricted branch require the guards. Comparisons below can all be made after clearing denominators.

1. Require positive mass and nonnegative entries. Put $`z=Y/M`$. From the normalized incident sums divided by $`R-1`$, require a unique pool assignment per label within $`4\delta`$ of the respective singleton targets $`1/t,1/(2m),(R-2)/f`$. Check the pool counts. On the stated region these tests succeed for large $r$, since the singleton errors are at most $`(3R-1)\delta/(R-1)`$ and the targets are polynomially separated.
2. On endpoints form
```math
              u_{ij}=\max\left(0,\frac{4(m-1)z_{ij}-1/m}{m-2}\right).
```
Require all incident totals to be between $`1/(2m)`$ and $`2/m`$. Use the four-type law above with $u$ replacing $p$, **without renormalizing**. This is a nonnegative measure, possibly of mass different from one. Require its pair array $`\widetilde Z`$ to differ from $z$ by at most $`16m^2\delta`$ in maximum norm. On our region (1) gives $`|u_e-p_e|\le 8\delta`$. The incident guard follows, and the entry discrepancy is at most $`\delta+\tfrac14\sum_e|u_e-p_e|`$, as needed.
3. Keep the edges with $`u_e\ge\theta=2^{-\lfloor3w/4\rfloor}`$. Every endpoint is incident to a kept edge, since $`(2m-1)\theta\lt 1/(2m)`$. Every kept edge has a disjoint kept edge. Indeed the total edge weight is at least $`1/2`$, all edges meeting its ends have total at most $`4/m`$, and all discarded edges have total below $`2m^2\theta`$.
4. Use all markers and no fillers, requiring opposite choices on each kept edge. If inconsistent, take the safe bypass. Otherwise use one bit per connected component, ordered by least label, fixing its first label's selection to that bit. All other selections are literals. There are at most $m$ components since each has at least two endpoints.

## Why these gates are sound even off the region

Every loss on the two normalized pair arrays differs by $`O(m^4\delta)`$, computing the mass and singletons for each array by the linear formulas of the section. This also bounds the error when the fitted measure has a different mass.

A cut failing step 4 has loss on the fitted measure at least $`\theta/\mathrm{poly}(m)`$. To see this, if it chooses three fillers, the first type can hit them. With fewer than three it can avoid them and forces every marker, then the second type excludes every filler. These witnesses only prescribe the status of at most three fillers, so have inverse-polynomial conditional probability by uniform completion. Now consider a kept edge with both ends missed. For zero loss its every outside endpoint would have to be selected. But then a disjoint kept edge has both ends selected and can obtain a third hit outside it. Likewise a doubled kept edge forces every outside endpoint absent, leaving a disjoint edge with the previous failure. Each specified fourth-type pattern has weight at least $`\theta/(4(2m-2))`$. These arguments supply a strictly positive loss above the error bound for all sufficiently large $r$. In particular if there is no consistent assignment the word is safe.

On cuts passing step 4, only discarded edges can contribute to the fitted loss, at most $`2m^2\theta`$ in total. Hence every surviving absolute normalized loss on the input is $`O(m^2\theta)`$. Each multilinear coefficient of the quadratic on the component bits is a signed sum of at most four evaluations by taking differences at zero. Multiplying by $`M R(R-1)`$ gives the integer polynomial of the section. Since $`M\le O(2^{W_R})`$, its coefficients fit the full bound $`b=W_R-\lfloor w/2\rfloor`$. For $`M\le D_0 2^{3w}`$ they fit $`b=3w`$. The section used $`2w`$ for the smaller comparison. The same proof with $`3w`$ works here because $`3w+\lfloor w/4\rfloor+O(\log R)\lt W_{m+2}`$, and each margin comparison cancels $`2^b`$. A negative loss on a surviving assignment retains its exact sign. No threshold is applied to that loss.

## Price and scope

The fit has a short explicit evaluation. Write $`u_i=\sum_{j\ne i}u_{ij}`$, $`u_*=\sum_e u_e`$. Before the factor $`1/4`$, type four has endpoint singletons $`u_i+(u_*-u_i)/(2m-2)`$ and pairs $`u_{ij}+(u_i+u_j-2u_{ij})/(2m-2)`$. The endpoint to filler entries are its singletons times $`(R-3)/f`$, filler pairs are $`u_*(R-3)(R-4)/(f(f-1))`$, and markers have zero weight. The first three types have fixed entries by pool. Thus all comparisons are homogeneous after clearing $M$. For each pair or singleton they need constantly many additions, shifts, comparisons and multiplications by integers of $`O(\log R)`$ bits on $`O(W_R)`$-bit values. Use zero elsewhere for masked pairs before summing. The powers of two only shift wires. Total $`O(N\log(2R))`$ gates.

To form the components, record reachability with parity on two copies of each label. A kept edge joins opposite copies. Allow intermediate vertices successively, updating each Boolean entry by its old value OR the AND of the two entries through the new vertex. Induction on allowed intermediates proves reachability. A label reaching its own opposite copy makes the family empty. Otherwise least reachable label and parity specify the literal, using counts of earlier component roots for the index. This costs $`O(R^3+R^2\log^2(2R))`$ gates, absorbed above. All tests are forced at corners. Apply the section including its sorter, uniform added bit costs and reflection comparison. In particular the fallback uses the same copy, preserving every signed encoding including zero and all other genuine words in the full redesign.

This treats overlap among all mixtures of matchings in one choice of pools and the union over those choices. It gives no cost for a genuine decomposition as input, no charge on the residual section itself and no assertion about the intersection of arbitrary different marker pools within a mixture. The [proper center](../../reports/2027-01-02-proper.md) and [section sources](section.md#checks-and-provenance) are the comparisons used here. The recovery and threshold arguments are hand deductions. [pairings.py](pairings.py) checks 165,888 small cuts modulo filler symmetry at reduced precision, including two odd cycles, vanishing and light weights and signed alternating perturbations. No independent verdict or priority claim.

```sh
python3 -B programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-overlap/pairings.py
```
