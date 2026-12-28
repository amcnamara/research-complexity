# Separating several Boolean profiles on one common schedule

28 December 2026 · Supervisor deduction · [Decision](../../../../../OBLIGATIONS.md) · [Literal application](three-profiles.md)

## Finite statement

Fix an even number $h\ge2$ and let
```math
 \rho_h=\frac{1}{h2^h}\sum_{a=0}^h \binom ha\min(a,h-a).
```
This is the expected fraction in the minority among $h$ independent fair bits. It is at most $`(1-1/h)/2`$. Indeed the sum of their signs has second moment $h$ and absolute value at most $h$, hence first absolute moment at least one. Cauchy–Schwarz also gives $`\rho_h\ge(1-1/\sqrt h)/2`$.

Take $`N=2^n`$ and binary words on all addresses of length $`m_0=n+O(n)`$, $`m_0\ge n`$. Fix an integer $`1\le B=O(n)`$. There is an explicit finite list of positive threshold trees evaluated at a uniform address consisting of the original bits and an additional suffix. For any $h$ words pairwise separated by relative Hamming distance at least $2^{-B}$, some **one** schedule has the following property. Against any single reply vector on the expanded addresses, at least one of the images disagrees on a fraction
```math
 \rho_h-o(1).
 \qquad (1)
```
Here and below this is a lower bound as $n$ grows, uniform in the input words. The same holds if each address has eight separate replies, averaged over addresses and copies. A schedule specifies how to read input bits and combine their values. It uses no information about the reply vector. The suffix is left random in (1). When all bits except the first $n$ are fixed, each leaf position translates those first $n$ bits by a fixed XOR, with the other input address bits fixed.

The complete schedule and the suffix **added** to $m_0$ together use at most $`11B+O_h(\log^2(n+2))`$ bits. The number of leaf occurrences per row is $`2^{2B+O_h(\log(n+2))}`$. These estimates exclude the $`m_0-n`$ original suffix bits. Fixing every possible suffix gives a family of maps on $N$ rows. For a schedule, the score used here averages over *all* its suffixes, with the same replies when comparing different candidate words.

The [two-word construction](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/transfer.md) chooses a gate to fit a particular pair. Separate successful schedules for each pair need not supply (1). The point here is to raise **all** pair distances together, or exhibit two outputs farther apart than twice the allowed error.

## A count with four independent positions at a time

At current address width $m$, take an even integer $j\ge2$, $`D=2^j`$ and
```math
 s=j/2+\lceil\log_2(m+1)\rceil+8 .
```
Use the [two fields and shift](https://github.com/amcnamara/research-complexity/blob/4ea199e1827f5d9bd329669353a4c3a87e9b09ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/affine-panels.md#compressing-a-single-stage) of sizes $2^{2s}$ and $2^s$. Split an element of the larger field into two elements $a,c$ of the smaller one using binary polynomial bases. Its shift $\psi$ has bit $i$ equal to the binary dot product of $a^i$ and $c$ in those coordinates, with $a^0=1$. A nonzero parity mask gives a nonzero polynomial of degree below $m$. Conditional on a nonroot $a$, the dot product against uniform $c$ is fair. Thus the largest nonconstant absolute bias is bounded by $`\lambda=m/2^s\le 1/(256\sqrt D)`$.

Add four independent uniform coefficients of a polynomial of degree at most three in the larger field, costing $8s$ bits. Evaluate it at $D$ distinct fixed points, for example the first $D$ binary indices. At up to four distinct points the values are independent and uniform by interpolation. Apply their shifts by XOR to the same uniform base address $z$. Conditional on $z$, any four distinct occurrences are independent draws from the same translated distribution, even if actual values repeat. Use the very same draws for every profile.

For a predicate of density $p$, the one-draw probability $p_z$ satisfies
```math
 \mathbb E p_z=p,\qquad
 \mathrm{Var}(p_z)\le\lambda^2 p(1-p).
 \qquad (2)
```
Convolution acts on nonconstant Walsh coefficients by the corresponding biases. Parseval gives (2). A count over the $D$ draws has expectation $Dp$ and variance at most $`D/4+D^2\lambda^2/4\le D/2`$ by conditional pairwise independence.

Suppose two words differ on fraction $`p\ge1/D`$. Applying (2) to their disagreement gives $`\Pr(p_z\lt p/2)\le4\lambda^2/p\le1/16384`$. At a remaining base let $X$ be their signed bit difference in a draw, $`t=\mathbb E(X^2\mid z)=p_z`$, $`u=\mathbb E(X\mid z)`$, and $S$ the sum of the $D$ differences. Write $`A=Dt\ge1/2`$, $`B'=D(D-1)u^2`$ and $`V=A+B'`$. Then conditionally
```math
 \begin{aligned}
 \mathbb E S^2 &= V,\\[0pt]
 \mathbb E S^4 &= A+4B'+3D(D-1)t^2
       +6(D-2)tB'+(D-2)(D-3)B'u^2\\[0pt]
 &\le 4V+3V^2\le11V^2 .
 \end{aligned}
```
The expansion uses $`X^4=X^2`$, $`X^3=X`$ and only the stated independence. Cauchy–Schwarz applied to $S^2$ on its support gives $`\Pr(S\ne0\mid z)\ge1/11`$. No sign of the mean difference was assumed.

## One threshold rule for all the words

Let $`c=4+\lceil\log_2 h\rceil`$, $`C=2^c`$. Include all deterministic thresholds of the count. If two densities differ by more than $`C/\sqrt D`$, take a threshold at their midpoint in count units, rounded up. Two applications of the variance bound show that the output distance is at least $`1-4/C^2\gt2\rho_h`$. Any common replies then have maximum loss greater than $\rho_h$. This stops the construction on that schedule.

Otherwise take $w$ equal to the floor of the first density times $D$. Include every $`0\le w\le D`$ in the catalogue. Use an extra $`j/2+c+3`$ suffix bits to draw a common integer threshold uniformly in
```math
 w-4C\sqrt D+1,\ldots,w+4C\sqrt D .
```
A threshold outside the count range gives the corresponding constant. Each count lies within $`2C\sqrt D`$ of $w$ except with probability at most $`1/(2\cdot15^2)`$. Indeed the mean is within $`C\sqrt D+1`$ and $C\ge16$. For any given pair, the probability of unequal counts both in range exceeds
```math
 (1-1/16384)/11-4/(2\cdot15^2)\gt1/16 .
```
At least one threshold distinguishes unequal counts there. Hence on the expanded space **every** pair now has distance at least $`1/(128C\sqrt D)`$. This is a bound on each pair's distance under the very same choice of $w$. The successful addresses for individual pairs can be disjoint.

Start with $`j=2\lceil B/2\rceil`$. While $`j\gt4(c+8)`$ allow either a deterministic threshold and stop, or this random-threshold step and continue with the least even integer at least $`j/2+c+7`$. The new $j$ is at most $`j/2+c+8`$. The number of levels is $`O_h(\log(n+2))`$, and their exponents sum to at most $`2B+O_h(\log(n+2))`$ by summing the recurrence. Unless already separated by the deterministic test, the words now have all distances at least the positive constant $`p_0=2^{-4(c+8)}`$.

## A final simultaneous comparison

Use all final deterministic count thresholds as above with even $j$ and $`D\le n+2`$. Also include all ORs of $l$ disjoint ANDs of $k$ draws with $`kl\le\lceil\log_2(n+2)\rceil`$. The groups are disjoint as lists of occurrence indices. Draw addresses can coincide. This last stage extends [SYNTH's calibrated gate](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/gate.md) to the entire joint output law.

In the proof choose an arbitrarily large fixed $k$ and put
```math
 e=(1-p_0/4)^k,\qquad \xi=p_0 e/(4k).
```
If densities differ by more than $\xi$, a sufficiently large **fixed** even $j$ in the final deterministic menu gives the previous separation. Otherwise their maximum $y$ is in $`[p_0/4,1-p_0/4]`$. Indeed two densities must sum to at least $p_0$ and their complements also sum to at least $p_0$. Any joint one-density is at most $`y-p_0/2`$. Set $`v=y^k\le e`$ and take $l$ largest with $`(1-v)^l\ge1/2`$. For large fixed $k$, $`v\lt1/2`$ and $`1\le l\le1/v\le(4/p_0)^k`$. This follows from $`(1+lv)(1-v)^l\le1`$. Also $`(1-v)^l\lt1/2+v`$. The whole finite range of $l$ fits eventually.

First use independent draws from the expanded address space. For a single group and any profile with density $x$, its hit probability is $x^k$, with
```math
 l(v-x^k)\le k\xi/y\le e .
```
For any pair, $l$ times the joint hit probability is at most $`lv(1-p_0/2)^k\le e`$. Compare the chance of no hits on a subset of $a$ profiles with $`(1-v)^a`$. The sum of the individual probability changes is at most $`ae/l`$. On both sides a union probability differs from the sum of the marginal probabilities by at most the sum of pair intersections, each at most $`e/l`$, since $`lv^2\le e`$ as well. Thus the difference on one group is at most $`a^2e/l`$. Taking $l$ independent groups and then comparing to $2^{-a}$ gives error at most $`(a^2+a)e`$ for **every** joint zero event. Inclusion and exclusion recovers all atoms. The sum of their absolute errors from the uniform law on $h$ bits is at most $`3^h(h^2+h)e`$ because the total number of terms over all atoms is $3^h$.

Use $kl$ fresh independent pairs of fields of degree $`\lceil\log_2(m+1)\rceil+3\lceil\log_2(n+2)\rceil`$ for the final shifts from a common base. Given that base the draws are independent. Applying (2) to all $2^h$ joint letter types bounds the average variation distance of one draw from the population by $`O_h((n+2)^{-3})`$. Changing the draws one at a time costs at most $kl$ times this bound, which vanishes. Taking $k$ arbitrarily large in the proof makes the resulting joint law uniformly as close to fair independent bits as desired. The catalogue needs no convergence parameter.

For each row and each copy of a reply, the number of disagreements against all $h$ outputs is at least the smaller of the counts of the two bits. Thus the average of the $h$ distances is at least $`\rho_h-o(1)`$ in the joint-law case. In the deterministic cut case the maximum follows from the triangle inequality on the separated pair. This proves (1).

## Address and evaluation costs

At a recursive step the four coefficients cost $`8s=4j+O(\log(m+1))`$ bits. The extra threshold field costs at most $`j/2+c+3`$. The centre or deterministic threshold takes $`j+O(1)`$ bits including the gate type. The iteration lengths follow from $h,B$ and stopping flags. The cumulative cost is at most $`(11/2)\sum j+O_h(\log^2(n+2))`$. In particular the address width stays $O_h(n)$, since each addition is linear in $j$ plus logarithmic in current width over logarithmically many stages. For example up to the first crossing of a sufficiently large constant times $n$, all logarithmic terms sum to $`O_h(\log^2(n+2))`$, precluding such a crossing. The final step adds at most $`O_h(\log^2(n+2))`$ bits. This proves the claimed $11B$ leading charge. A further stand-alone deterministic cut at a specified even $j$ costs at most $`5j+O_h(\log(n+2))`$ bits.

At every occurrence of a child the outer fields are already fixed along the path once the suffix is fixed. XOR therefore shifts the preceding address by a constant at that occurrence. Each leaf translates the first $n$ bits and fixes the others, inductively. This also applies to the conceptual leaves of a constant threshold. Their number is at most the product of the arities, giving the asserted bound. With the [same finite field construction](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md#fitting-the-entire-family), enumeration of monic polynomials and divisor checks cost at most the square of a field's size times a polynomial in $n+1$. Here the largest field in a recursive node has size $`D\,\mathrm{poly}(n+1)`$. Even rebuilding the fields per node takes $`2^{4B+O_h(\log(n+2))}`$ time for one row. Scheduled arities need not be stored separately. Small inputs can use syntax and cost guards.

## How many answers can have a common transcript?

The matching comparison here is finite and uses only reports. Take any fixed odd $`m=2t+1\ge3`$ and let $`\rho_m`$ have the same definition as for even indices. Then $`\rho_m=\rho_{m-1}`$. Deleting a uniform one of the $m$ bits preserves optimality of the original majority choice, possibly with a tie, and preserves its expected error fraction. Conversely deleting from an even number can improve the optimum strictly in expectation because a balanced tie occurs with positive probability.

Take $J$ fixed maps on $N$ binary inputs with $N$ output rows each. Each row is monotone on at most $L$ positions and each position occurs in at most $L$ rows of a map. Assume $`L\ge1`$, $`JL^4=o(N)`$ and $N$ a sufficiently large power of two. There are $m$ exactly balanced inputs pairwise at distance $3/8$ admitting common reports with at most the fraction $\rho_m$ wrong for **each** input and map. Eight identical copies of the chosen replies work too. This concerns candidate lists in the finite experiment even if the maps are chosen adaptively from the catalogue.

For each input coordinate independently, with probability $1/4$ give all $m$ profiles the same fair bit, otherwise give them independent fair bits. Expose the choice of shared coordinates and their bits. At a given output row the $m$ answers are now conditionally independent with some common one-probability $p$. Thus the conditional expected error of their majority against any one of them is
```math
 g_m(p)=\mathbb E\min(X,m-X)/m,\qquad X\sim{\rm Bin}(m,p).
```
For a constant $`c_m\gt0`$,
```math
 \rho_m-g_m(p)\ge c_m(p-1/2)^2.
 \qquad (3)
```
Indeed twice differentiating the binomial sum gives
```math
 -g_m''(p)=(m-1)\binom{m-2}{t-1}\,[p(1-p)]^{t-1}.
```
The two nonzero second differences of the unnormalized minority function are $-1$ at indices $t-1,t$. By symmetry the first derivative at half vanishes. Integrate over the first half of the distance from half, where $`p(1-p)\ge3/16`$, using at least half that distance as the integration weight. This permits $`c_m=(m-1)\binom{m-2}{t-1}(3/16)^{t-1}/4`$. For three and five one may use $`c_m=1`$ directly, since with $`z=p(1-p)`$ the losses are $z$ and $`z+z^2`$.

For two distinct profiles the row sign correlation equals $`\mathbb E(2p-1)^2`$ by this conditional independence. Their input sign correlation is $1/4$. With $a$ the squared mean sign of the row, the [monotone first-level estimate](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/limit.md#independent-pairs-first) gives
```math
 \mathbb E(2p-1)^2\ge a+(1-a)^2/(4L)\ge1/(4L).
```
This follows by expanding into Walsh characters. For a monotone sign function each first coefficient equals the influence of its bit. The sum of influences is the sum of squared coefficients weighted by degree, hence at least $1-a$. Cauchy–Schwarz on at most $L$ variables gives the first-level mass. Thus expected majority loss is at most $`\rho_m-c_m/(16L)`$.

Now permute a fixed population with the exact expected counts of all $m$-bit letters. These are integers for $`2^{m+2}\mid N`$. The margins are exactly fair and pair distances are $3/8$. The [two-row estimate](https://github.com/amcnamara/research-complexity/blob/016593173edefc5d03a9577955d28d4bc08283d5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/limit.md#exact-balance-and-simultaneous-distances) works unchanged for each map and each profile's majority loss. Centre each row by its own independent-model mean. At most $NL^2$ ordered row pairs overlap. At disjoint pairs the centred product has mean zero before conditioning and changes by at most $`4L^2/N`$ by coupling the at most $2L$ sampled population indices. The mean squared deviation of the map loss is at most $`5L^2/N`$. The sum over $mJ$ choices is eventually below $`(c_m/(16L))^2`$. Some permutation therefore works for every map and profile. A list with error strictly below $3/16$ per candidate needs at least $m$ elements on this transcript, by the triangle inequality.

In particular three candidates are necessary at exactly a quarter, and five at $5/16$. These are abstract binary profiles in a fixed family of comparisons. No literal source pair or uniform implementation of these errors is asserted. The [application](three-profiles.md) gives the corresponding list upper estimates and distinguishes the further cost of selecting a member.
