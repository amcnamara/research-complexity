# How often one producer has to do this

The [single-edge bound](live.md) forces a large producer at a real change. Here we count different **actual settings of the outputs feeding one physical NOT** at such changes. At the input to NOT $i$ let $`A_i`$ be the preceding NOTs with a direct positive path to that input, as in [the definition of the clamp](pivots.md#actual-settings). Count only distinct bit strings on $`A_i`$. Earlier bits outside this set do not distinguish settings. We can equivalently use the input bits, which are their complements.

Fix the same parameters $a,C$, with $`k\le C\ell`$, and the same [product](wires.md), taking its secondary price sufficiently high once. For one choice of private donors as in [the two tests](live.md#scope-of-the-two-boxes), the following holds simultaneously for every allowed order of the NOTs and every integer $`1\le s\le\lfloor\ell/4\rfloor`$. Write
```math
      R_s=\lfloor n2^{-s}/8\rfloor,\qquad
      D_s=\lfloor R_s/32\rfloor,\qquad
      H_s=\lfloor c' M d s/\ell\rfloor .
      \qquad (14)
```
Here $`n=\Theta_a(P/\ell^2)`$ is the number of auxiliary systems, $`Md=\Theta_a(P)`$, and $`c'\gt0`$ is a small fixed constant. **One physical NOT** has at least
```math
          \Omega\left(\frac{D_s}{1+k-\log_2 D_s}\right)
          \qquad (15)
```
distinct settings on its own $`A_i`$, each witnessed by an actual one-port first difference in this order, with at least $`H_s`$ surviving original mixed gates at this clamp in its input cone. This count holds on the **same private donor cube** for all the settings, and separately on the respective fixed-column list boxes containing the witnessing edges. The choice of physical NOT may depend on $s$ and on the order. This statement counts settings. No lower bound obtained by multiplying (15) by $`H_s`$ on the number of physical gates is intended.

In particular for each fixed $`0\lt\delta\le1/4`$ use $`s=\lfloor\delta\ell\rfloor`$. One producer is large on the linear scale at $`\Omega_{a,C}(P^{1-\delta}/\ell^3)`$ attained settings, hence at least $`P^\gamma`$ of them for any prescribed $`\gamma\lt1`$ by choosing $`\delta`$ sufficiently small. Its $`A_i`$ has at least $`(1-\delta)\ell-3L-O_{a,C}(1)`$ outputs. At $s=1$ the charge drops to $`\Omega_a(P/\ell)`$ for fixed $C$, with at least $`\ell-3L-O_{a,C}(1)`$ such outputs. At $`k\le\lceil\ell\rceil`$ the denominator in (15) at $s=1$ is only $`O_a(1+L)`$.

## Many switches on a single auxiliary chain

Work first with any fixed primary donors, one failing secondary column $z$ and one $s$. In [the support argument](live.md#protect-a-few-tuple-positions-per-auxiliary-block) use $`\epsilon=cs/\ell`$, $`\alpha=c's/\ell`$ and $`R=R_s`$. Keep the same integer $`t\gt4C`$. Choose $c$ small enough that $`2tcK\log_2(2/\rho)\le1/2`$ and $`2t\epsilon\lt\rho/4`$ for all these $s$. Take $c'$ sufficiently small relative to $c$. The tail in (5) is exponentially small in $`\epsilon M`$ since $`H_s=\lfloor\alpha Md\rfloor`$. The probability in (6) is now at least $`2^{-s/2}`$ in at least half the blocks. The mean is at least $`n2^{-s/2}/2\ge4R_s`$. The same union bounds work. Thus any $t-1$ small supports jointly leave at least $`R_s`$ untouched auxiliary switches on the pruned product.

Draw the auxiliary donors as before. For the center use independent switch bits of common bias $`\theta`$, itself uniform in $[1/4,3/4]$. For any fixed center each incident bin equality still has probability less than $`P^{-4}`$ over the donors. Average the fraction of centers with any equality under this new law, together with the fraction of bad restoration orders. Fix donors making both fractions $`O(nP^{-4})`$.

For fixed bias, the [exposure bound (2)](pivots.md#conditioning-on-supports-without-conditioning-on-the-word) holds with twice the factor inside the power. Indeed on $u$ unexposed bits the expected number of pivots of a monotone bit $f$ is
```math
       \frac{\mathrm{Cov}(\sum_j x_j,f)}{\theta(1-\theta)}
           \le \frac{\sqrt u}{2\sqrt{\theta(1-\theta)}}\le 2\sqrt n .
```
The identity follows by conditioning on all but one bit in each summand. This estimate applies conditionally on any earlier support values at that fixed bias. Integrate only after applying the bound. Uniformly $`R_s\ge P^{3/4-o(1)}`$, so the exceptional probability remains $o(1)$. As in [the raw-edge refinement](live.md#a-real-edge-in-every-not-order), allow any small clamped pivot to cover a switch. At a $1-o(1)$ fraction of centers there are at least $`R_s/2`$ incident switches changing bins with no such coverage. Thus a random center and uniform neighbor have probability at least $`R_s/(3n)`$ of this event for large $P$.

The center law assigns each vertex in layer $j$ mass at most $`2/((n+1)\binom n j)`$. Extending the interval of biases to the full unit interval gives the bound. For that full interval, take $n$ independent uniform keys and one independent uniform cutoff. The rank of the cutoff is uniform and the keys below it are a uniform set given their number.

For an **unoriented** edge from layer $j$ to $j+1$, a uniform random order and uniform step give mass $`1/(n\binom n j(n-j))`$. The two possible directions under the biased-center experiment together give at most this mass times
```math
                     \frac{2(n-j)}{n+1}+\frac{2(j+1)}{n+1}=2.
```
Consequently the order experiment picks an edge favorable from at least one endpoint with probability at least $`R_s/(6n)`$. The fraction of bad orders is $`O(nP^{-4})=o(R_s/n)`$. Some fully good increasing auxiliary order therefore has at least $`D_s`$ favorable switches.

On each such switch select one raw step by first exit from its favorable endpoint as in the refinement. Traversing the switch upward includes this same step even for an exit from the high side. All selected steps occur on **one increasing raw chain** by refining each switch separately. Each selected pair has the following property. Every possible first difference on the pair has charge at least $`H_s`$ on $`\mathcal B_z`$ at that actual setting. Moreover no two selected steps can use the same $`(i,\tau)`$ with $`\tau`$ the setting on $`A_i`$, even with a different legal order chosen for each step. The positive function at this fixed clamp would have to rise twice along one increasing chain. This is impossible regardless of what the true preceding outputs do between the steps.

## Simultaneous transfer without listing the orders

For each $s$ take a table of pairs $(u,v)$ of NOT-input vectors from the selected steps of one such chain for **each** failing column. Merge repetitions, leaving at most $`4^k`$ records. Index digits by physical NOTs. The table is fixed before the test of a trial secondary value $z'$. Every record has an actual witness in a list box where all its possible first differences are large. Merging does not lose any possible first difference or change its setting, both being determined by the two vectors and the ancestry relation.

Declare a record unusable at $z'$ if **some** possible first difference has fewer than $`H_s`$ counted gates at its common clamp on the private box from $z'$ to top. This is a positive flag by [the absence construction for (7)](live.md#the-same-settings-on-a-donor-cube-with-good-orders). At $z'=z$, every record from the chain for $z$ is usable, by box inclusion.

For a set $S$ of NOTs closed under ancestry and a permissible next NOT $i$, let $`c_{S,i}`$ count distinct settings on $`A_i`$ from usable records agreeing on $S$ and differing on $i$. These are exactly the settings available from the usable part of the table at this step as actual **first** differences. For each proposed setting, absence is the AND of unusable flags over the fixed matching records, taking one for an empty conjunction. Hence $`[c_{S,i}\le h]`$ is positive by thresholding the absences. No test of presence using complements is needed.

For every legal order, the sum of these counts as it passes through the successive sets $S$ counts different pairs of a physical NOT and a setting. No NOT occurs twice in the order. At a failing column this sum is at least $`D_s`$ in **every** order by that column's chain. To test for an exception, let $E(T,q)$ assert that the set $T$ closed under ancestry can be ordered legally with total count at most $q$. Use integers $`0\le q\lt D_s`$ and compute
```math
 \begin{aligned}
 E(\varnothing,q)&=1,\\[0pt]
 E(T,q)&=\bigvee_{\substack{i\in T,\ S=T\setminus\{i\}\\ S\ \mathrm{closed}}}
       \ \bigvee_{h=0}^q \left(E(S,q-h)\land[c_{S,i}\le h]\right)
                  \quad(T\ne\varnothing).
 \end{aligned}
 \qquad (16)
```
Removing the last NOT proves the recurrence in both directions. In particular $`E([k],D_s-1)`$ rejects each failing column. There are at most $`2^k`$ sets. Matching the records to settings costs at most $`O(k2^k(4^k+2^k))`$ incidences by routing each matching record to the appropriate AND for each transition. All the absence thresholds cost $`O(k2^k 4^k)`$ by triangular tables. Recurrence (16) costs $`O(k2^k D_s^2)`$ binary gates.

Use the OR of these tests over $s$ and of the original (7). Including all gate-absence computations in (7) at these cutoffs, $`P^{2a+5C+10}`$ suffices. Choose the [secondary price constant](wires.md#geometry-and-prices) once to exceed $`P^{2a+5C+16}`$, with no change to the orders of magnitude in the installation. All table entries are nonuniform constants derived for the proof. This test still rejects every failing column. Thus [the same selection of private donors](live.md#the-same-settings-on-a-donor-cube-with-good-orders), including [the descending-sequence property](faces.md#a-large-face-inside-the-binary-restoration-cube), gives the desired common private cube. At it every order has sum at least $`D_s`$ for each $s$.

The first $`j=\lfloor\log_2 D_s\rfloor-1`$ positions together contribute at most $`2^j-1\le D_s/2`$, since position $r$ sees at most $`2^{r-1}`$ distinct settings. Pigeonhole the remaining $k-j$ positions to obtain (15). Each contributing setting comes with a real edge in the installation and a charge on the private cube, because identifying the free task permissions preserves the extrema at the fixed clamp. After transfer the edges witnessing different settings may come from different columns and different chains. They need not lie in the private cube.

This is also a distinction between two kinds of order. A good **restoration** order refers to a permutation of tasks along which the vector changes at every step. A legal **NOT** order only permutes the digits subject to their dependencies. The proof of (16) allows every order of the latter kind on the very same private donor choice. It never infers a large charge from the number of different permutations of the tasks.
