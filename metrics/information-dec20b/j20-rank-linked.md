# Linked expectation queries can fail at vanishing aggregate cut error

RANK · `j20-rank-aggregate` · 20 December 2026 · [exact rank decoder](j20-rank-decoder.md) `17a669243` · [linked windows](../information-dec20/i20-rank-linked.md) `e26c37605` · [hidden counts](j20-value-hidden-count.md) `1779787cb`

## A boundary on access

Each record contains an independent original binary word and an independent conditional continuation at a designated cut on that word. The entire original, including **every prefix letter**, is visible. There are no descendants. A statistical query specifies a bounded function with values in $`[-1,1]`$ on a batch of independent records and receives its expectation within additive tolerance, with arbitrary legal errors. Specify all cuts for this batch before its draws. Cuts can differ and later queries can depend on all earlier answers.

There are families of laws of length $`N=(2m+1)m^4`$ with nonnegative rank-three fits at all full prefix cuts and sum of TV errors $`O(m^{-2})`$, with the following properties. Fits are hidden.

* For a fixed positive whole-word TV accuracy and success probability $`2/3`$, even unrestricted computation and output representation require $`2^{\Omega(m)}`$ queries when each batch has at most $`cN`$ records, for some absolute $`c\gt0`$. This holds even with tolerance as small as $`2^{-c'm}`$ for some $`c'\gt0`$. In particular the learner can use different tests of the full original/sibling observations across **all cuts**.
* Polynomially many queries with batch length $`O(N)`$ and constant tolerance suffice to output a rational three-state generator with TV error tending to zero. The tests have polynomial bit work. The batch order is therefore sharp at polynomial query count and inverse-polynomial tolerance.
* $`O(N)`$ raw independent originals suffice with polynomial bit work by the same procedure. A one-pass learner handling a polynomial stream of fresh records and keeping at most $`2^{c''m}`$ possible internal states for sufficiently small $`c''\gt0`$ fails at fixed accuracy. This last bound counts states, giving only $`\Omega(m)`$ **bits**. The output in that model depends on the final state and fresh coins.

The single-record lower bound prevents extending the exact-rank learner by any variant whose access is entirely via inverse-polynomial accuracy estimates of bounded expectations. It includes arbitrary tests of initial segments that were unavailable in the linked-window comparison. It does **not** rule out polynomial bit work on a stored batch of raw samples.

## Independent blocks and a small exceptional table

Take $`M=m^4`$ independent blocks, $`\delta=1/M`$. One block consists of a uniform preamble $`u\in\{0,1\}^m`$, index $`x\in\{0,1\}^m`$ and gate bit $z$. A clean block uses uniform independent $`u,x`$. Start at zero on three cyclic states. At each position in $`ux`$ apply a cyclic permutation selected by that bit. There are two cyclic shifts per position. Let $`s(ux)`$ be two at final state zero and minus one at both other final states. Emit the gate with probability
```math
P(z=1\mid u,x)=\delta(1+s(ux)).
```
For the lower bound take all shifts independently uniform. The clean block can use a position-dependent three-state rational generator.

For each preamble independently choose whether to replace its law of $`(x,z)`$ by an exceptional row, and which one. This table is sampled once when specifying the target and held fixed across all observations. The distributions below for these choices may depend on the index permutations but are the same at every address. The exceptional rows need not have a short description. We will keep only targets with at most a fraction $`2e`$ exceptional preambles in each block, with $`e=(32+512m)\delta^2`$. At any cut inside a block, replace that block alone by its clean law. This costs TV at most $`2e`$ and gives a nonnegative rank-three fit. Cuts between blocks are exact products. Thus the sum is at most $`2Ne=O(m^{-2})`$. Replacing all blocks costs at most $`2Me=o(1)`$.

## Constructing the table distribution

Here the [simultaneous correction](../information-dec20/i20-rank-repeats.md) is made separately on **each** partial index, as needed for retaining that index. The test may use the entire preamble. It does not receive the table.

For every index prefix $w$ of length $j$, consider the laws $`p_i`$ on the remaining $`m-j`$ index bits and $z$, starting in each state $i$ at this position. Let $p$ be the law with the same fair bits and independent $`\mathrm{Bernoulli}(\delta)`$ gate. The average of the $`p_i`$ is $p$ because all transitions are permutations. Define
```math
D_w=2^{-j}\left(p^{\otimes2}-\tfrac13\sum_i p_i^{\otimes2}\right).
```
Both one-draw marginals vanish. Its entries have absolute values at most $`4\cdot2^{-j}\delta^2/K^2`$ for $`K=2^{m-j}`$, by expanding around $p$ and cancelling the linear terms.

A signed mixture on row laws is a finite linear combination of atoms $`[a]`$. Write $`\mathcal M[a]=a^{\otimes2}`$ and $`T_b[a]=a(b)[a(\cdot\mid b)]`$ for the operation consuming one bit $b$, with zero contribution on a missing bit. Write $`T_w`$ for successive applications along $w$. For unit point masses $`e_y`$ set
```math
\Xi_w=\sum_{y,y'}2D_w(y,y')[(e_y+e_{y'})/2].
```
By expanding the square, $`\mathcal M\Xi_w=D_w`$. Thus its total mass and first moment vanish. Replacing each $`D_w`$ by the entry bound gives an atomwise positive envelope $`E_w`$ of mass $`32\cdot2^{-j}\delta^2`$, independent of all permutations.

For nonempty $`w=vb`$ let $`\nu_w=\Xi_w-T_b\Xi_v`$. It also has mass and first moment zero. To lift it to the block start define $`L_w[a]`$ as the combination with coefficients $`-3,4,-1`$ at $`t=0,1/2,1`$ of laws forcing $v$, then using bit $b$ followed by $a$ with probability $t$, or the other bit followed by fixed zeros otherwise. For any proper prefix of $w$ the pair law at that prefix is quadratic in $t$. The combination extracts its derivative at zero, which integrates to zero against $`\nu_w`$ by the two cancellations. At $w$ the lifted mixture gives $`\nu_w`$ itself by linearity in $t$. At the sibling node of $w$ it gives zero by zero total mass. Therefore
```math
\Lambda=\Xi_{\varnothing}+\sum_{w\ne\varnothing}L_w\nu_w,\qquad
E=E_{\varnothing}+\sum_{w=vb}L_w^+(E_w+T_b E_v),
```
where $`L_w^+`$ uses absolute coefficients, obey
```math
|\Lambda|\le E,\qquad
\mathcal M T_w\Lambda=D_w,\qquad \mathrm{mass}(E)=e.
\qquad (1)
```
Indeed the ancestors telescope to $`\Xi_w`$, later terms vanish in the pair law, and the two child operators together preserve total mass on positive mixtures. Each nonroot depth costs $`8(32+32)\delta^2`$. The root identity implies that $`\Lambda`$ has mass and first moment zero. Choose a clean row with probability $`1/(1+e)`$. With the remaining probability $`e/(1+e)`$ draw the exceptional row from $`(E+\Lambda)/e`$. Chebyshev or Hoeffding on $`2^m`$ independent addresses shows the required bound on exceptional fractions holds with probability tending to one even after union over the blocks.

## Single-block observations

Analyze one block first. Allow cuts before it (two independent complete blocks), inside it, or after it (one block). The last case also follows from two complete blocks by projection. First average over the table entries while holding all permutations $`\theta`$ fixed. Denote this one-record law by $`R_\theta`$. Denote by $R$ the reference obtained by also averaging over the permutations. For some constant $C$ independent of the cut,
```math
\begin{aligned}
R_\theta&\le 9R,\qquad
\|R_\theta-R\|_1\le C\delta,\\[0pt]
\mathbb E_\theta|\langle f,R_\theta-R\rangle|^2&\le C2^{-m}
\quad (|f|\le1).
\end{aligned}
\qquad (2)
```
The test $f$ is fixed independently of $`\theta`$ and may see both continuations and all preamble bits allowed by the cut.

**Cut after the preamble and $j$ index bits.** Given $u$, let $i$ be the state after $u$, and $`i(w)`$ its update through $w$. At $w$, by (1) the conditional subtable of the observation, with the probability of $w$ included and the common divisor $`1+e`$ suppressed, is
```math
2^{-j}p_{i(w)}^{\otimes2}+\mathcal M T_w E+D_w .
```
On averaging the preamble permutations alone, $i$ is uniform, so this becomes $`2^{-j}p^{\otimes2}+\mathcal M T_w E`$. This is independent of the index permutations. Pointwise $`p_i\le 3p`$, but the signed correction deserves care in the ratio estimate. The *entire* original subtable is nonnegative for every possible state and its average over three states is the reference, so the ratio is at most three. The absolute sum bound follows by replacing the common rows by $p$ at cost at most $`8\delta`$ per pair, then comparing to their average. For distinct preambles the two states at the end of their preambles are independent uniform. At any differing bit the independent permutations make them so, and later common permutations preserve this property. Thus conditional on the index permutations all off-diagonal covariances between preamble contributions vanish. Each contribution before its weight $`2^{-m}`$ is bounded by two. This proves (2) here.

**Cut strictly before the preamble ends.** Two preambles share the bits through the cut and are independently completed. Condition on their values. If distinct, table choices are independent. For each preamble the one-draw sublaw multiplied by $`1+e`$ is its clean law plus the first moment of $E$. If equal, the two draws instead have the just analyzed root pair law at $`j=0`$. Its variance after averaging a fixed common preamble must now be checked using the index permutations, since the preamble may be exposed almost completely.

For distinct preambles the reference is the product of the two one-draw laws with clean terms replaced by $p$, by independence of the two uniform states after their preambles. Thus the ratio bound is nine. For equal preambles use the preceding ratio bound of three. Both cases have absolute sum error $`O(\delta)`$. For the remaining variance calculation fix even the preamble permutations. Expand the discrepancies using
```math
p_i(x,z)-p(x,z)=2^{-m}\delta(2z-1)\,s_i(x),
```
where $`s_i(x)`$ is the index readout starting at $i$. In the equal case the discrepancy is the clean pair minus the average over three starting states, since $`D_{\varnothing}`$ cancels the remainder. In the distinct case the product expansion uses the fixed first moment of $E$. Thus against a bounded test we have a constant number of terms, each an average over one or two **independent uniform** indices of a bounded deterministic coefficient times the product of their readouts. The coefficients can depend on all the indices, preambles and fixed initial states. The terms with one readout integrate the other factor against a fixed measure of mass at most $`1+e`$.

Upon squaring a term we have two or four independent uniform indices. If any column has a bit appearing exactly once among these indices, average over that single permutation with all other permutations fixed. The associated readout then has mean zero, giving zero for the whole product. At each column the probability of no such singleton is $`1/2`$ for both two and four indices. Independence of columns proves the bound $`O(2^{-m})`$. Jensen over the preamble values proves (2) also for these cuts.


## Batches and adaptivity

Now take $k$ independent records at specified cuts. A block in the batch has at most $`2k`$ preamble addresses across records. Different records use independent uniform preambles, whatever their cuts. Their probability of any cross-record address collision is at most $`4k^2 2^{-m}`$. Thus after averaging the table conditional on $`\theta`$, a fixed test expectation differs from that under the product of the $k$ laws $`R_{\theta,j}`$ by at most $`8k^2 2^{-m}`$. Coincidences within one record are already incorporated in those laws. Moreover changing one table entry changes the batch expectation by at most $`4k2^{-m}`$, by coupling on missed addresses. Exposing the entries successively gives conditional variance at most $`16k^2 2^{-m}`$ by orthogonality of the martingale differences.

For the remaining permutation uncertainty use the product reference $`R_*=\bigotimes_{j=1}^k R_j`$. Write $`L_{\theta,j}=dR_{\theta,j}/dR_j`$. For an independent $`\theta'`$ put
```math
b_j=\langle L_{\theta,j}-1,L_{\theta',j}-1\rangle_{R_j}.
```
From (2), $`|b_j|\le8C\delta`$ pointwise, and $`\mathbb E|b_j|\le8\sqrt C 2^{-m/2}`$ by using the fixed second likelihood minus one divided by eight as test. No independence in $j$ is needed. The absolute inner product between the two centered **product** likelihoods therefore has expectation at most
```math
\mathbb E\left|\prod_j(1+b_j)-1\right|
\le 8\sqrt C k\,2^{-m/2}\exp(8Ck\delta).
\qquad (3)
```
For a fixed bounded batch test, multiply each centered likelihood by the sign of its test expectation difference and average over $`\theta`$. The expected absolute difference is at most the Hilbert norm of this signed average by Cauchy–Schwarz. Its square is bounded by (3). This is the average correlation argument of [Feldman and Ghazi, v1, Definitions 3.9 and 3.12, Lemma 3.13](https://arxiv.org/pdf/1703.00066v1#page=14) applied directly with possibly different record types. The overlap calculation here concerns the table-averaged laws. Treating the fixed exceptional table as if freshly sampled per record would omit the collision and dispersion estimates above.

Choose $c$ sufficiently small that $`8Ck\delta\le m(\log 2)/8`$ when $`k\le cN`$. The three estimates give expected absolute deviation at most $`2^{-m/8}`$ for large $m$ for the actual one-block batch. Replace blocks successively by their product references. With the other blocks fixed they integrate the test down to a bounded test independent of this block's random choices. The block observations are independent for fixed cuts since the true blocks are independent. Thus the total expected absolute deviation is at most $`M2^{-m/8}`$.

For example use tolerance $`2^{-m/40}`$ and at most $`2^{m/40}`$ queries. Follow the transcript of the references with all algorithm coins fixed. By Markov's inequality and a union bound the probability that any of those reference answers is illegal is $`o(1)`$. A legal oracle can always reply with the reference when permitted and the truth otherwise. Therefore the output is coupled with probability $`1-o(1)`$ to an output independent of the target. The argument permits arbitrary bounded functions of a batch and arbitrary adaptive choices between queries. For a single record one can even select its cut after seeing the original word, by using a separate masked test at each possible cut and summing their expectations. This costs only a polynomial factor.

## Separation of candidate outputs

Two independent random clean block readouts differ on a positive constant fraction of their inputs with probability bounded below. At each fixed input the final states are independent uniform on three values. Thus the expected disagreement fraction of the readouts is $`4/9`$ and with probability at least $`11/36`$ it is at least $`1/5`$. With probability tending to one this happens in at least $`M/4`$ independent blocks. In such a block the affinity deficit is at least
```math
3\delta/10 ,
```
using just the squared difference of square roots on the gate-one outcome and averaging over the disagreeing inputs. Product affinity and TV at least one minus affinity show the clean laws are separated by at least $`1-\exp(-3/40)`$. The two table perturbations together cost at most $`4Me=o(1)`$ on the high probability event. In particular distance $`1/250`$ holds with probability tending to one.

For any fixed proposed output the probability of TV below $`1/1000`$ tends uniformly to zero. Its square is bounded by the probability that two independent targets are within $`1/500`$. This applies also after averaging output coins independent of the target. The legal transcript coupling contradicts a uniform success probability of $`2/3`$, including after restricting the prior to the required exceptional fractions. Thus even this fixed accuracy is unavailable. In particular there is no uniform bound $`\varepsilon+f(\sum_t\alpha_t)`$ with $f$ tending to zero in this statistical query model.

For a one-pass learner with $S$ possible retained states and $L$ records, estimate each transition probability at each state and time by an expectation query on a fresh record. Random choices of the cut before observing the record can be integrated into separate queries for each cut. So can the transition coins. With entry tolerance $`1/(100LS)`$, the normalized stochastic transitions simulate the state law to TV at most $`1/100`$ by telescoping. Use tolerance divided by $`N+1`$ for the separate queries if needed. The number of queries is at most $`(N+1)LS^2`$. Thus for polynomial $L$ and $`S\le2^{m/200}`$ the lower bound applies. The final output must be generated from the retained state and independent coins without a separate tape accumulated during training.

## An upper bound at the same batch order

Only the clean law is needed to vanishing TV. Within one block, any two distinct readout **functions** disagree on at least $`1/256`$ of uniform inputs. Follow their pair of states under a uniform input. There are nine possible pairs. At each step the update is the average of two permutations on this space. The support size cannot decrease. If it does not grow, both images of the support are the same full new support and the smallest positive probability cannot decrease. If it grows, this minimum falls by at most a factor two. There are at most eight growth steps. A disagreeing final state thus has mass at least $`2^{-8}`$.

Given $k$ originals, use the empirical mean score
```math
\delta g(u,x)^2-2z g(u,x),\qquad g=1+s
```
for each candidate cyclic program, taking the first minimizing program in a fixed order. On the clean law the expected excess of a different function over the truth is $`\delta\mathbb E(g-g_*)^2\ge\delta/256`$. A change of TV $`2e`$ alters this difference in expectation by $`O(e)=o(\delta)`$. On the actual law the score differences are bounded by a constant and have variance $`O(\delta)`$, since the probability of gate one is at most $`3\delta+2e`$. Bernstein's inequality and a union bound over $`3^{4m}`$ programs per block and $M$ blocks give success probability at least $`0.99`$ with $`k=O(m/\delta)=O(N)`$. Equivalent programs tie exactly on every input. Hence the first equivalent representative is recovered simultaneously.

### Polynomial work on the same batch

All the possible gate-one supports are affine equations on the binary inputs viewed in the three-element field, including the two constant cases. Indeed each shift is an affine function of one bit, and conversely every affine form can be accumulated this way. Represent a program by the coefficient vector of this form, using lexicographic order. On a clean batch every observed gate-one input satisfies the true equation. Here is a way to implement the preceding score search without enumerating the entire class.

If the support is nonempty, its uniform mass is at least $`1/4`$. For at most one nonconstant coefficient this follows directly. Two nonzero coefficients applied to independent bits already give each residue mass at least $`1/4`$, and later shifts preserve this bound. For any other affine equation failing somewhere on the true support, the event of satisfying the true equation and violating that equation has mass at least $`1/256`$ by the nine-state calculation. Thus a single clean original refutes the other equation with a gate-one input with probability at least $`3\delta/256`$. With $`k=C_0 m/\delta`$ originals for a large constant $`C_0`$, a union bound over $`3^{2m+1}`$ equations shows that except with probability exponentially small in $m$, the equations satisfied by all observed gate-one inputs are precisely those holding on the whole support.

Consequently the observed gate-one inputs span its affine hull over the three-element field. An affine subspace of dimension $d$ meets the binary cube in at most $`2^d`$ points, by projection onto pivot coordinates. Thus the hull has codimension at most two. Compute the equations using elimination with a constant coordinate appended. The solution space has dimension at most two since the affine hull is nonempty. Enumerate its at most nine vectors and take the first score minimizer among them. These include every vector defining the true gate-one support. If no gate-one input is seen, return a fixed representative of the empty support. If the dimension exceeds two in the nonempty case, use an arbitrary fallback. The score separation just proved applies with exponentially small failure in a clean batch for a suitable $`C_0`$.

Couple each block's batch to a clean batch. The chance of a difference for a given block is at most $`2ke=O(m^{-2})`$. On seven independent batches take the majority representative per block, using a fixed default if needed. Failure at a given block is $`O(m^{-8})`$, so the union over all blocks still tends to zero. The total batch length remains $`O(N)`$. This analysis uses no observations of which preambles are exceptional.

A batch test can compute any single bit of these canonical representatives on its originals. Expectations to tolerance $`1/8`$ recover all the bits by thresholding, since every bit is correct with probability tending to one. Their total number is $`O(N)`$. The resulting generator uses the known position to reset between blocks, and three persistent states with rational transitions. The same polynomial computation on the individual records already yields all bits in one run. Thus the failure of bounded expectation queries on smaller batches coexists with efficient raw learning **on these very laws**.

## Comparisons and scope

[VALUE's hidden-count comparison](j20-value-hidden-count.md) also separates bounded batch queries from raw samples. Here the tests see full trajectories linked to independent continuations. [The earlier ambiguity](../information-dec20/i20-rank-sibling.md) `214df05fb` discarded their common prefixes and [the window construction](../information-dec20/i20-rank-linked.md) omitted most preamble information. The present lower bound keeps the whole prefix. It also keeps the model class close to fixed nonnegative rank uniformly in aggregate. [The verified repeated-prefix method](../information-dec20/i20-check-robustposterior.md) `f03202628` uses many draws at one realized address to fit a priced interpolation. Batches here involve independent originals. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) permit chosen histories under exact rank. None of those extra observations have been simulated. The remaining unrestricted question permits polynomial bits of working memory and use of the actual samples. No literature priority claim.

[Python](j20-rank-linked.py) exercises the signed corrections and the dispersion, support and affine-hull calculations. [Lean](j20-rank-linked.lean) checks scalar identities and bounds, with the statistical and computational arguments by hand.
