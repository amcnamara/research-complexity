# What a readout schedule must know before seeing the devices

TIMING · `j20-timing-masks` · 20 December 2026. This is an extension of the [one-device obstruction](j20-synth-asymmetric.md) checked at [987f871e9](j20-check-asymmetric.md). I knew the ticket's one-device and independent-flip controls before opening that record. The recorded prediction was that repeated site signatures defeat a fixed schedule despite preserved contrast product. The adverse example needs **two** exceptional devices for a deterministic menu containing a global complement. The calibration-aware upper uses a different mechanism, recovering a marginal from the difference of two total laws.

## Cost and result

Each shot starts with a fresh independent binary word. Its weight $K$ has arbitrary unknown histogram $w$ on $`0,\ldots,n`$. Conditional on $K$, the ones occupy a uniform subset. At site $i$ a known binary channel has false positive and false negative probabilities $`a_i,b_i`$, independently given the input. Assume

```math
 d_i=1-a_i-b_i\gt0,\qquad A=\prod_i d_i\ge n^{-c}
```

for a fixed $`c\gt0`$. A mask flips designated inputs and undoes the same flips locally on the observed bits. This swaps $`a_i,b_i`$ there, preserving $`d_i`$. Only the mask identity and corrected **total** survive. Calibration is given exactly before sampling, including all named positions. There are no labeled calibration shots in the sample price. Within a programmed menu the statistician may choose adaptively using calibration, private coins and all earlier data. Cost is the number of different masks available and separately the worst-case number of shots. The goal is TV at most $`1/8`$ for $w$ with probability at least $`2/3`$ for every admissible device array and histogram. Computation is free.

| Menu timing | At most two imperfect sites | Unrestricted number of imperfect sites |
| --- | --- | --- |
| Fixed deterministic list before calibration | $`\Theta(\log n)`$ masks for polynomial shots. Every constant list can need exponential shots even at $`A=1/16`$. | A polynomial list suffices. At least $`n^{c-o(1)}`$ masks are necessary for polynomial shots. |
| One random list before calibration, success averaged over its draw for each fixed array and law | Constant size suffices. | The same polynomial lower bound on menu size holds. |
| List chosen after calibration | Exactly two masks suffice in the worst case. One can need exponential shots even with private random selection. | At most $`m+1`$ suffice where $m$ counts asymmetric sites. |

All sufficiency entries allow polynomially many shots with exponent depending on $c$. The lower bound on the preprogrammed menu in the last column concerns **number of settings**. Selection bits are a separate measure. Fresh independent masks at each shot also give a polynomial shot bound. They have $`2^n`$ possible settings and use $n$ independent fair bits per shot. A stored list of size $L$ takes at most $`nL`$ bits literally and can be indexed in $`\lceil\log_2 L\rceil`$ bits. No lower bound on storage or random bits is asserted.

## Equal site signatures defeat adaptive use

Write the $L$ masks as rows. Fixing these rows leaves an adversarial choice of the device array. For $`L\ge1`$ there are only $`2^{L-1}`$ different columns up to complementation. If $`n\gt2^{L-1}`$, select two positions with identical or complementary columns. Give them one-sided error probability $`q=3/4`$, oriented so exactly one makes downward errors and one makes upward errors in **every** row. All other devices are perfect. The choice of which site goes down can change between rows. Conditional uniformity makes the total channel $B$ identical in each case. In particular the two masks that flip nothing and everything can both fail.

Write $`A_j,B_j,D_j`$ for the probabilities of moving down, moving up and staying at count $j$. For $`n\ge10`$,

```math
 A_j=q\frac jn\left(1-q\frac{n-j}{n-1}\right),\qquad
 B_j=A_{n-j},\qquad D_j=1-A_j-B_j .
```

The first expression requires a downward flip and excludes its cancellation by an upward flip. The resulting column-stochastic tridiagonal has positive eigenvalues. Indeed on the count tests $`\binom Kt`$, the conditional expectation of the corresponding noisy test has degree at most $t$ with leading multiplier $`e_t(d_1,\ldots,d_n)/\binom nt`$ in that basis. Expand products of $t$ output bits and use the uniform subset probabilities of all input products. Here $`e_t`$ is elementary symmetric. An input product on $t$ distinct positions has conditional mean $`\binom Kt/\binom nt`$. Both off-diagonals are strictly positive inside their ranges, so diagonal similarity makes the matrix symmetric by matching each adjacent pair to its geometric mean. Thus it becomes positive definite. All leading elimination pivots are positive and satisfy

```math
 r_0=D_0,\qquad r_j=D_j-B_{j-1}A_j/r_{j-1}\le D_j.
```

In $`u=B^{-1}e_n`$, back substitution gives $`u_n=1/r_n\ge1`$ and $`r_j u_j=-A_{j+1}u_{j+1}`$. For $`j\ge9n/10`$, $`A_j\ge3/5`$ and $`D_j\le2/5`$. Consequently

```math
 \|u\|_1\ge(3/2)^{\lfloor n/10\rfloor}.
 \qquad (1)
```

The entries sum to one. Let $P$ be the positive mass and normalize the positive and negative parts separately. The two resulting laws have disjoint support. Their observed laws have TV at most $`1/P`$ since the first is a mixture of the second and a point mass of weight $`1/P`$ at $n$. For $T$ shots the transcript TV is at most $`T/P`$. Couple the coins and the new records until the first disagreement. The same argument works whenever the single-shot bound holds simultaneously for every available mask, so changing settings adaptively gives no escape. Learning would distinguish the two laws with event gap at least $`1/3`$. This proves an exponential lower bound and the necessity of at least $`1+\lceil\log_2 n\rceil`$ preprogrammed masks for polynomial shots.

## One site and random choice of a single setting

For a single downward device of the same strength take $`A_j=qj/n`$, $`B_j=0`$. The triangular argument giving (1) works unchanged. Let $`w_0,w_1`$ be its disjoint hard laws. Reflect counts to obtain $`v_0,v_1`$ for the upward orientation. A single setting, even randomized once using calibration, fails on the four equiprobable laws $`(w_i+v_j)/2`$ with independent fair indices. Condition on that choice and any randomness used to select it. If it acts downward then even given $j$, the two laws indexed by $i$ have TV $`1/2`$ and exponentially close single-shot outputs. If upward, reveal $i$ and test $j$. At subexponential sample counts success is at most $`1/2+o(1)`$ on average. The input was fixed independently of the coin toss. With one exceptional device, averaging the two global complements instead makes that device symmetric.

## Two calibrated settings suffice for two sites

Use the [symmetric total inverse bound](j20-synth-shifts.md#same-three-tasks), independently [checked](j20-check-shifts.md). With contrast product as above its induced sum norm is at most a polynomial $`L_c(n)\ge1`$ for the symmetric devices having those contrasts. This is the only earlier inverse estimate needed.

Pad to two exceptional sites with perfect devices if necessary. Set $`\eta=\max_i|a_i-b_i|`$. If $`\eta\le1/(4L_c(n))`$, the ordinary count channel is within $`2\eta`$ in induced sum norm of its symmetric version by coupling the two sites. Its inverse norm is at most $`2L_c(n)`$ by geometric series. Otherwise take as the first site a device attaining $`\eta`$. Use the baseline and toggle **just that site**.

Encode any mass vector on counts up to $r$ by the homogeneous polynomial $`\sum_k p_k z_0^{r-k}z_1^k`$. Write $`L(t)=(1-t)z_0+t z_1`$. Let $`H_s`$ be the joint mass polynomial of the remaining total and first **clean** bit $s$. With first calibration $`(a,b)`$, the two observed polynomials are

```math
 Y=L(a)H_0+L(1-b)H_1,\qquad
 Y'=L(b)H_0+L(1-a)H_1.
```

Thus $`Y-Y'=(a-b)(z_1-z_0)(H_0+H_1)`$. Divide to recover the marginal. Recover the joint mass of first noisy bit one and remaining total by dividing $`Y-z_0(H_0+H_1)`$ by $`z_1-z_0`$. Subtraction gives the other noisy bit mass. Invert the first calibrated binary channel on each remaining count. Division by this difference means taking signed prefix sums, with sum norm at most $n$ on degree $n$, also when extended by ignoring the final consistency equation. The binary inverse costs at most $`2/d_1`$. Including the initial $`1/\eta`$, this whole reconstruction is polynomially bounded.

For the other exceptional calibration $`(\alpha,\beta)`$ set $`D=L(\alpha)\partial_0+L(1-\beta)\partial_1`$, where $`\partial_s`$ differentiates with respect to $`z_s`$. Let $F$ encode $w$ in degree $n$. Exchangeability first at the toggled site and then at the other site gives

```math
 H_s=\frac{D\partial_s F}{n(n-1)},\qquad
 J=z_0 H_0+z_1 H_1=\frac{DF}{n}.
```

Here $`\partial_s F/n`$ weights the remainder by the joint mass of the first bit value $s$. The second identity uses Euler's formula on each first derivative of degree $`n-1`$. Commuting the differential operator past a derivative gives

```math
 \begin{pmatrix}\partial_0 J-(n-1)H_0\\[0pt]\partial_1 J-(n-1)H_1\end{pmatrix}
 =
 \begin{pmatrix}1-\alpha&\beta\\[0pt]\alpha&1-\beta\end{pmatrix}
 \begin{pmatrix}\partial_0 F/n\\[0pt]\partial_1 F/n\end{pmatrix}.
 \qquad (2)
```

Invert this second binary matrix and use Euler once more to obtain $F$. Differentiation costs at most $n$ and each contrast is at least $A$. In particular, even though simply hiding the identity of the second device alone can cost exponentially many shots, the two linked polynomials here retain a stable inverse.

**Programming before calibration.** Use the all-zero and all-one rows plus binary address digits and their complements. Every pair of sites sees all four relative assignments among these $`2+2\lceil\log_2 n\rceil`$ rows. Calibration selects the two needed rows since all other sites are perfect. If the list may instead be drawn once before calibration with success averaged over this randomness, use four independent fair rows and their complements plus the two constant rows. For each fixed pair the probability none separates it is $`1/16`$. Conditional on separation take enough shots for at least $`9/10`$ success. This proves why the deterministic lower bound requires its stated quantifiers.

**Sample conversion.** For $M$ settings and $T$ independent records per setting the expected sum of empirical sum-norm errors is at most $`M\sqrt{(n+1)/T}`$ by Cauchy–Schwarz. If the linear reconstruction on this direct sum has norm at most $R$, projection to the nearest histogram in sum norm gives expected TV at most $`RM\sqrt{(n+1)/T}`$. Taking $`T\ge(80RM)^2(n+1)`$ suffices by Markov. This charges all $`MT`$ records.

## Arbitrary arrays and a calibrated prefix schedule

With fresh independent fair mask bits on every shot, forgetting the mask gives independent symmetric errors $`(a_i+b_i)/2`$, with unchanged contrasts. Thus the symmetric inverse applies. More generally the following deterministic menu emulates that average **linearly on total distributions**. This uses the calibration to select a starting orientation and an order. It requires no repeated measurements of the same clean word.

List the $m$ asymmetric sites in decreasing order of $`\gamma_i=|b_i-a_i|/d_i`$. Start with orientations having $`b_i-a_i\ge0`$ after correction. Reverse the first $j$ orientations for each $`0\le j\le m`$. I claim that at each frequency $`|z|=1`$ the fully averaged generating function is a combination of these $`m+1`$ generating functions with coefficient sum norm at most $`1+2m\sqrt m`$.

At $`z=1`$ use just the first row. Otherwise test the identity on independent clean bits of common spin mean $x$, with zero encoded as spin plus one. These product laws suffice since their count probabilities are the Bernstein basis in $`(1-x)/2`$ and conditional words are uniform. The generating function factors. After removing $`d_i(1-z)/2`$ from each asymmetric factor it has either sign in

```math
 x+s_i\pm\gamma_i,\qquad s_i=\frac{1+z}{d_i(1-z)}\in\mathrm i\mathbb R .
```

Cancel the unchanged factors formally and divide by the all-plus polynomial. Clearing denominators below gives a polynomial identity even at exceptional evaluation points. With $x$ now a complex indeterminate the prefix polynomials become the rational functions

```math
 I_i=\frac{x+s_i-\gamma_i}{x+s_i+\gamma_i},\qquad
 Q_j=\prod_{i\le j} I_i,\qquad
 G=\prod_{i=1}^m\frac{1+I_i}{2}.
```

Here $`Q_0=1`$ and $G$ is the fully averaged ratio. Put $`E_j=Q_{j-1}-Q_j`$. These are a finite half-plane version of the [Takenaka–Malmquist system](https://nalag.cs.kuleuven.be/papers/ade/cdc03/preprint.pdf#page=1). On the imaginary axis each $`I_i`$ has modulus one. With Lebesgue measure in $`x=\mathrm i t`$, $`\|E_j\|_2^2=4\pi\gamma_j`$ by integrating the squared denominator. For $`k\gt j`$, the product $`E_k\overline{E_j}`$ on the axis equals

```math
 -(1-I_j)(1-I_k)\prod_{j\lt h\lt k} I_h .
```

It has no right half-plane poles and decays quadratically, so its integral is zero by closing the contour to the right. The $m$ differences therefore span the proper fractions with denominator $`\prod_i(x+s_i+\gamma_i)`$ and numerator degree below $m$, including repeated poles. Write $`G=1+\sum_j c_j E_j`$.

To bound $`c_j`$, replace $G$ by its difference from the prefix average through $`j-1`$. This preserves the coefficient since that prefix minus one lies in the span of the earlier differences by the same dimension argument. The prefix average has modulus at most one on the axis, so the new function has norm at most that of the tail average minus one. The tail average is a convex combination of products on subsets of the tail. Each such product minus one telescopes over its own selected indices, with orthogonal differences by the same calculation. Consequently

```math
 |c_j|\sqrt{4\pi\gamma_j}\le\sqrt{4\pi\sum_{h\ge j}\gamma_h}
 \le\sqrt{4\pi m\gamma_j}.
```

Expanding differences proves the claimed coefficient bound. Sorting avoids a dependence on the smallest nonzero asymmetry. Coefficients can be obtained by a finite linear system. Take $`n+1`$ equally spaced frequencies and apply inverse discrete Fourier transformation. The resulting real histogram error in sum norm is at most $`(n+1)(1+2m\sqrt m)`$ times the largest setting error in sum norm. Apply the symmetric inverse and the sample conversion above. This argument addresses sample count with exact calibration and free arithmetic.

## A polynomial menu before calibration and a lower bound even with a random list

**Upper.** For fixed $c$, draw a list of independent uniform masks. At each calibration, every entry of their mean count matrix is an average of numbers in $`[0,1]`$ with expectation the symmetric matrix. Set $`\tau=1/(4(n+1)L_c(n))`$. Cover all admissible arrays by a sup norm net of mesh $`\tau/(4n)`$ with at most $`(1+4n/\tau)^{2n}`$ representatives, taking a point of the admissible set in each occupied box. Every entry, for any mask or their expectation, varies by at most $n$ times the mesh by coupling. Hoeffding and a union bound over the net and all entries give a fixed list of size

```math
 O\big(\tau^{-2} n\log(n/\tau)\big)
```

with error at most $`\tau/2`$ on the net and $`\tau`$ everywhere. The induced sum error is then at most $`1/(4L_c(n))`$. The mean count matrix has inverse norm at most $`2L_c(n)`$ by perturbation. Duplicate masks may be merged with weights. This is an existence argument before calibration. Equal accuracy for the entire response matrix on bit strings is unnecessary.

**Lower.** Fix $`T\le n^B`$ shots. Give the first $`m=\lfloor c\log_2 n\rfloor`$ devices one-sided error $`1/2`$, choosing their independent orientations uniformly before any menu draw. All others are perfect, so $`A=2^{-m}\ge n^{-c}`$. Take $`p=1-\delta`$ with $`\delta=n^{-1/3}`$ and compare the even and odd restrictions of the clean $`\mathrm{Bin}(n,p)`$ law. This uses the signed factor test of [SYNTH (2)](j20-synth-asymmetric.md) with orientation counting.

At a fixed mask let $h$ be the number of downward exceptional devices. Evaluate the output generating function of the unnormalized input with signs $`(-1)^K`$ at $`-z`$. Each perfect factor is $`\delta+pz`$, each downward factor is $`\delta+(p/2)(z-1)`$, and upward factors have coefficient sum norm at most one. Pair each downward factor with $`r=\lfloor(n-m)/m\rfloor`$ distinct perfect factors. Multiplying $`(\delta+pz)^r`$ by $`z-1`$ costs twice the largest binomial mass in sum norm by unimodality. This is $`O((rp\delta)^{-1/2})`$ by Stirling at a mode. The signed output thus has sum norm at most

```math
 \big(C_c n^{-1/3}\sqrt{\log n}\big)^h .
```

The clean parity imbalance $`|1-2p|^n`$ is exponentially small in $`n^{2/3}`$. Normalizing the restrictions contributes at most a constant factor and an additive term of that order. Fix an integer $`H\gt3B+3`$. Unless some mask has $`h\lt H`$, transcript TV tends to zero even under adaptive selection, uniformly over the calibration and list on that event.

For a list of length at most $L$ independent of the orientations, the probability of such a mask is at most

```math
 L 2^{-m}\sum_{j=0}^{H-1}\binom mj .
```

This union bound holds conditional on every drawn list. Include the known calibration and menu in the testing transcript. The desired success forces transcript TV at least $`1/3`$, hence this probability must be bounded away from zero. Therefore $`L=\Omega_{B,c}(2^m/m^{H-1})`$, giving the claimed power of $n$. Averaging here is only a way to select a fixed adverse array. It does not let the array depend on the random list. This argument excludes polynomial shots below that menu scale. It gives no lower bound exponential in $n$ for randomized lists with an oblivious array.

## Operational comparison and checks

[Smith et al., Science Advances 2021, equations (7)–(9)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8598004/) average over all binary masks with local undoing. Equation (9) writes the averaged response as a mixture of translations and permits correlated readout. For independent errors the claim above about fresh masks is a direct specialization followed by the existing count inverse. [Van den Berg, Minev and Temme, Theorem IV.3, equation (8)](https://arxiv.org/pdf/2012.09738#page=4) bound how many random circuit instances give approximate diagonalization for specified Pauli rows in terms of row leakage and precision. Their estimators use bit-level observables. That result gives no lower bound on a mask menu for inversion of the full ideal **weight law** from sums. The universal net argument above also uses concentration, here on the count matrix uniformly over calibrations.

Finite schedules are an actual control option. [Rigetti's pyQuil API, `run_symmetrized_readout`](https://pyquil-docs.rigetti.com/en/stable/apidocs/pyquil.api.html#pyquil.api.QuantumComputer.run_symmetrized_readout) offers exhaustive masks and orthogonal arrays of strengths one through three. The API returns bit arrays. The resource change here is deleting these identities immediately after correction. A device that exposes a total only and cannot make the local corrections would also fall outside the model. The assumption that the available menu is frozen before calibration is a scheduling constraint. It need not be imposed by that platform.

In particular the two-device worst case has one-sided error $`3/4`$. It need not resemble typical hardware. The interaction between timing and aggregation is the subject of the separation. There is no claimed improvement in experimental readout, treatment of gate errors, or extension to correlated measurements or [nonexchangeable preparations](j20-external-controls.md#readout-mitigation-when-only-totals-survive). For comparison, [Bravyi et al., equations (6)–(7)](https://arxiv.org/pdf/2006.14044#page=3) address inversion with individual outcomes. Priority and independent review remain open. A sharper result for the full array would have to address the gap between the two polynomial menu bounds or reduce the calibrated prefix cost.

[Python](j20-timing-masks.py) checks 2,275 exact reconstruction columns, 14 inverse tails, 28 mixture distances, 19 signed-output and orientation controls, and 62 numerical comparisons of prefix interpolation to exhaustive averaging. [Lean](j20-timing-masks.lean) checks mixed partial commutation, the toggle identity, the operator commutator in (2) and one amplification step in (1) at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The statistical arguments, pivot positivity, norm bounds and rational interpolation are hand proofs. No independent proof review of the symmetric inverse is part of this ticket.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-masks.py
p="$PWD/metrics/information-dec20b/j20-timing-masks.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
