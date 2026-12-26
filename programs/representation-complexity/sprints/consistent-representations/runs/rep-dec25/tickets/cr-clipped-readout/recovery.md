# Most local summaries must recover the rotations

RANK · `cr-clipped-readout` · 26 December 2026 UTC · candidate hand proof

## A necessary condition before the final readout

Use [the prescribed endpoints and labels](cuts.md#the-prescribed-table). An internal slot is one of $`1,\ldots,T-1`$. Give each slot a deterministic local summary of **its own finite gate label**. The summary may depend on the slot, horizon, the two specified endpoints and the proposed design. Let a decoder see all summaries. It can combine them with no complexity restriction. The summary might for example be the entire local matrix of a proposed train. There is no bound on the number of distinct matrices in the hypothesis.

Suppose the two laws of this information differ by at least $`0.10`$ in TV. In particular this holds for any common readout in $`[0,1]`$ with gap at least $`0.10`$. Put

```math
           r=h^{0.99},\qquad K=\lceil h^{-0.01}\rceil .
```

For each slot let $`p_i`$ be the infimum miss probability of the following experiment. Draw **one independent Haar rotation**, give only its summary to a decoder and let it list at most $K$ rotations. A hit means one is within $r$ in Frobenius norm of the original rotation. Different lists are allowed for different messages and slots. The claim is

```math
              \sum_{i=1}^{T-1}p_i\lt 25\,000
              \qquad (1)
```

for all sufficiently large $N$. Thus the mean hit probability over internal slots exceeds $`0.9987`$. More precisely, on **any nonempty set of nonadjacent internal slots** the sum is below 12,500 even if all rotations outside this set are given exactly to the original distinguishing decoder. In this stronger statement the TV hypothesis is on the enhanced observations.

The radius concerns the actual endpoint separation $h$, not the much finer $b$-digit rounding mesh. No list, side information or randomness is added to the candidate scalar. The one-slot list test is a necessary consequence for observers outside the construction.

## Consequences for product representations

A radius-$`r`$ ball has Haar mass at most $`C r^{10}`$. To see this, sample the first four columns successively on the unit spheres of the remaining subspaces of dimensions $`5,4,3,2`$. At each step hitting a specified Euclidean ball costs at most $`C r^{d-1}`$ in dimension $d$, by the area of a spherical cap, using any point of the intersection as center and doubling the radius. Multiply the four bounds. Hence a slot with $M$ messages has hit probability at most $`C M K r^{10}`$ by a union bound. By (1), at all but at most 50,000 internal slots there must be

```math
                       M\ge c h^{-9.89}
                       \qquad (2)
```

distinct local summaries. Here are three applications.

1. **The product control fails at its own size even with new maps.** Suppose that the summary at each slot is a binary matrix on $k$ bits, allowing noninvertible matrices and arbitrary local assignment. Then $`k^2\ge 9.89\log_2(1/h)-O(1)=0.4945 b-O(1)`$. The [matrix walk](walk.md#distribution-of-the-final-graph) uses $`k=2\lfloor\sqrt{b/16}\rfloor`$, hence $`k^2\le b/4`$. At that size even unrestricted processing of **all the matrices** fails on the original endpoints. In fact the TV distance then tends to zero. Use the proof below with diffuse probability tending to one at each slot and at least 12,000 separated slots. For binary maps of arbitrary dimension the conclusion also rules out summaries depending on just the first rotation entry. Under right multiplication by a uniform rotation of the second and third coordinates that entry is fixed. A radius-$`r`$ ball intersects this orbit in arc fraction $`O(r)`$, so the entire list succeeds with probability $`O(Kr)=o(1)`$. More generally the same argument applies if all but one plane angle are given and that last angle takes at most $M'$ different summary values on each orbit. List success is then at most $`C M' K r`$. This costs $`M'\ge c h^{-0.98}`$ at a slot with success at least one half.

2. **Approximate one-slot profiles count.** For a particular scalar take all slices of $`H(A)`$ in a slot, each slice a function of every other label, and group them into classes of sup diameter at most $`1/(20(T+1))`$. The class index is a local summary. Replacing each label by a fixed representative in its class changes the clip by at most $`1/20`$ on the full table by successive replacement. Hence a separator with gap above $`0.30`$ still distinguishes via these indices. Equation (2) charges even the number of classes. The same applies to a class approximation of $A$ with half the diameter by the 2-Lipschitz property. This test is independent of the choice of basis for the cores. More generally approximating the clip by any common $`[0,1]`$ readout of summaries with total mean absolute error at most $`0.20`$ under the two laws also suffices for (1).

3. **This does not bound arbitrary real train width exponentially.** A low-dimensional real core can take many well-separated values. The needed $`\Omega(b)`$ bits in a local summary do not imply $`\Omega(b)`$ bits in a bond index. The binary construction with $`k=O(\ell)`$ still allows $`k^2\gg b`$. Even a full list decoder at every slot would give no prescription for the subsequent train.

## Two harmonic estimates

Write $`Y_j`$ for the column of real orthonormal degree-$`j`$ harmonics on $`S^4`$ with probability surface measure, $`D_j(g)`$ for the rotation action, $`d_j`$ for its dimension and $`\chi_j`$ for its trace. We use harmonic decomposition, irreducibility and the dimension formula as in [Dai and Xu, Sections 1 and 7, Theorem 7.2](https://arxiv.org/pdf/1304.2585v1#page=18). As in [the three-block bound](cuts.md#conditioning-and-harmonic-estimate), $`\|Y_j(v)\|^2=d_j`$. We need a uniform character estimate

```math
      \frac{|\chi_j(g)|}{d_j}\le
           \min\left(1,\frac{12}{(2j+3)\|g-I\|_{\rm F}}\right)
              \quad (g\ne I).
      \qquad (3)
```

Indeed the eigenvalues are $`1,z,\bar z,w,\bar w`$ with $`|1-z|\ge |1-w|`$. Harmonic polynomials are the degree-$`j`$ symmetric power after removing the degree-$`j-2`$ multiple of the radius squared. Thus the character generating series, by summing monomials and canceling the factor $`1-t`$, is

```math
         \sum_{j\ge0}\chi_j(g)t^j
         =\frac{1+t}{(1-zt)(1-\bar zt)(1-wt)(1-\bar wt)} .
```

The coefficient of degree $m$ in the first two denominator factors with the numerator is the Dirichlet sum $`\sum_{a=-m}^m z^a`$, of modulus at most $`2/|1-z|`$. The other pair has degree-$`k`$ coefficient at most $`k+1`$ in absolute value. This bounds the degree-$`j`$ coefficient by $`(j+1)(j+2)/|1-z|`$, including repeated eigenvalues. Now use $`\|g-I\|_{\rm F}\le2|1-z|`$ and $`d_j=(2j+3)(j+1)(j+2)/6`$. Unitarity gives the other bound.

For any probability law $`\pi`$ on rotations assign the matrix $`B_j=\int D_j(g)\,d\pi(g)`$ and normalized squared size $`t_j=\|B_j\|_{\rm HS}^2/d_j`$. If every radius-$`r`$ ball has mass at most $a$ under $`\pi`$, then

```math
          t_j=\iint \chi_j(g^{-1}g')/d_j\,d\pi(g)d\pi(g')
                   \le \min(1,a+12/((2j+3)r)).
          \qquad (4)
```

This is the posterior estimate. It uses the concentration of the rotation left unknown by one message, in all ten dimensions.

Now select nonadjacent internal slots. Under the unconditioned product law, suppose a posterior law has been fixed independently for each selected rotation by its own observation. Reveal every exterior rotation. The prefix, suffix and each intermediate product between selected slots, called spacers here, are independent Haar rotations before revelation. For a given observation write $`c_j`$ for the posterior column expectation of $`Y_j(g_T\cdots g_0 e)`$. It is a product of spacer matrices and the selected $`B_{ij}`$ applied to $`Y_j(e)`$. With only the selected observations fixed, averaging the **revealed** spacers gives

```math
   \mathbb E_{\rm sp}\left|Y_j(v)^\top c_j\right|^2
                =d_j\prod_i t_{ij}.
   \qquad (5)
```

Indeed for a vector $u$, its Haar orbit under $`D_j`$ has second moment matrix $`\|u\|^2 I/d_j`$ by irreducibility. Thus each selected matrix multiplies the mean squared norm by $`t_{ij}`$, and the final spacer gives the scalar formula. The mixed products across distinct degrees vanish by orthogonality in that last spacer. This is related to interleaved group mixing, compare [Derksen and Viola, pp. 1–2](https://arxiv.org/pdf/2206.10603v2#page=2). Here the selected observers speak separately, the interleaved Haar rotations are public, and the result will charge recovery of individual continuous inputs from their respective summaries.

## Comparing point conditioning by a polynomial kernel

Fix a nonempty set of the selected slots. Use the normalized density on the sphere at angle $`\theta`$ from the target point $v$ proportional to

```math
              \left(\frac{\sin((n+1)\theta/2)}
                               {\sin(\theta/2)}\right)^6,
              \qquad n=\lceil h^{-21}\rceil .
```

It is the cube of a squared geometric sum, hence a nonnegative polynomial of degree at most $`3n`$ in $`\cos\theta`$. Its mean angle is $`O(1/n)`$. Indeed in the radial integral the weight is proportional to $`\sin^3\theta`$. The normalizing integral is at least $`c n^2`$ by the interval up to $`1/(n+1)`$. For the numerator use the upper bound $`C\min(n^6,\theta^{-6})`$ on the unnormalized kernel and split at $`1/n`$, giving $`O(n)`$.

Mix the point-conditioned experiments with this kernel. Going from point conditioning to this mixture changes the joint law of the **original** summaries and all revealed exterior rotations in TV by at most $`C 2^b/n=o(1)`$. To couple a change of angle $`\theta`$ multiply the product on the left by a plane rotation of that angle, implemented at one selected slot by conjugating with the suffix product. Given all other rotations the one missing slot is uniform in its endpoint fiber, so the transport is exact. The changed slot has original Haar marginal and every entry moves by at most $`C\theta`$. A union over the 25 entries and $`O(2^b)`$ rounding boundaries per entry gives label-change probability at most $`C 2^b\theta`$ by the bounded coordinate density on $`S^4`$. This comparison is made **before** any extra observations in the next paragraph. The equality $`2^b=h^{-20}\exp(O(1))`$ uses the actual floor.

Under the product prior we are free to refine each selected summary locally to bound the distance between the two **mixtures**. With respect to the law of these refined observations and revealed exterior, the mixture at $v$ has density

```math
                 P(v)=\sum_{j=0}^{3n}\lambda_j Y_j(v)^\top c_j ,
             \qquad \lambda_0=1,\qquad |\lambda_j|\le1 .
             \qquad (6)
```

In fact the density is the posterior expectation of the normalized kernel at the random endpoint, since the prior endpoint is uniform. The kernel integral operator acts by scalars on each harmonic degree by rotation invariance, orthogonality between degrees and irreducibility (it is self-adjoint). The eigenvalues have modulus at most one by Jensen and stationarity. Its polynomial degree gives the finite expansion, which holds everywhere by continuity. Thus (6) is nonnegative. For every fixed set of selected observations, $`\mathbb E_{\rm sp}P(v)=1`$ at all $v$ by the free suffix. In particular the marginal of any pattern of selected observations is identical between the mixtures and the product prior.

Call a selected slot diffuse on an observation if its posterior gives each radius-$`r`$ ball mass at most $`a=h^{0.008}`$. Suppose at least 12,000 slots are diffuse. Set $`L=\lfloor h^{-0.999}\rfloor`$ and split (6) as $`P_{\rm low}+P_{\rm high}`$ at degree $L$. By (4), at each higher degree a diffuse slot contributes $`t_{ij}\le C h^{0.008}`$, since $`1/(jr)\le h^{0.009}`$. Equations (5) and (6) give uniformly in the selected observations of this kind and in $v$

```math
       \mathbb E_{\rm sp}|P_{\rm high}(v)|^2
         \le \sum_{L\lt j\le 3n} d_j (C h^{0.008})^{12000}
         = O(h^{-84}h^{96})=o(1).
```

Here all other slots cost at most one, and $`C h^{0.008}\lt1`$ eventually. Consequently $`\mathbb E_{\rm sp}|P_{\rm low}(v)|\le1+o(1)`$ by positivity of (6). On the great circle joining $x,y$ the low part is a trigonometric polynomial of degree at most $L$. Its derivative is its circular convolution with the derivative of the Dirichlet kernel. That derivative has normalized integral in absolute value $`O(L\log(2L))`$. For $`|\theta|\le1/L`$ bound the sum by $`O(L^2)`$ directly, and up to $`\pi`$ elsewhere differentiate the sine quotient to get $`O(L/|\theta|+1/\theta^2)`$. Taking mean absolute values over spacers before integration thus yields

```math
    \mathbb E_{\rm sp}|P_{\rm low}(x)-P_{\rm low}(y)|
                 \le C h L\log(2L)(1+o(1))=o(1).
```

This avoids summing low-degree dimensions in the first derivative estimate. On selected observations with fewer than 12,000 diffuse slots use the trivial TV bound one. Integrating, then forgetting the extra information, proves that TV on the original summaries and revealed exterior is at most

```math
       \mathbb P_{\rm prior}\{\text{fewer than 12,000 diffuse slots}\}+o(1).
       \qquad (7)
```

The uniformity here includes arbitrary choices of local refinements. It does not allow an observer to base its message on the actual values of the intervening rotations.

## From posterior concentration to lists

At each selected slot and each original message of positive probability, consider the posterior under the product prior. While a radius-$`r`$ ball contains more than $a$ of the **remaining conditional probability**, list its center, remove that ball, and renormalize. Stop after $K$ choices, on empty remainder or when there is no such ball. With finite original messages one can fix the choices separately in advance. For analysis refine that message by whether the true rotation belongs to the remainder. If the procedure stopped for lack of a heavy ball with positive remainder, the remainder observation is diffuse. After $K$ removals any unlisted mass is at most $`(1-a)^K\le\exp(-h^{-0.002})`$. Thus the prior probability of a diffuse flag is at least $`p_i-\exp(-h^{-0.002})`$. Extra diffuse observations may be ignored. This procedure depends only on the individual rotation and its summary.

Under the product prior the flags are independent. If $`\sum_i p_i\ge 12500`$ over the selected slots, the count has mean $`m\ge12499`$ for large $N$ and variance at most $m$. The probability in (7) is bounded by $`m/(m-12000)^2\lt0.051`$ by Chebyshev. This contradicts the assumed $`0.10`$ distance. If at least 12,000 selected slots each have $`p_i=1-o(1)`$, then (7) tends to zero by a union bound on any 12,000 of them, proving the stronger assertion used for the control. Apply the sum bound to the odd and even internal slots separately, enhancing the observations in each case. This proves (1).

## Checks

[recovery.py](recovery.py) with `python3.13 -B` and NumPy imports the Haar sampler from [incidence.py](incidence.py). It checks 8,446 characters against the two series and (3), including repeated eigenvalues. On 20,000 random spacer trials with three partially observed slots, the degree-one and degree-two diagonal means in (5) were about 0.2055 and 0.6587 against predictions 0.2035 and 0.6591. The mixed mean was about 0.000125. The program also checks five smoothing kernels and the count slack.

[ListRecovery.lean](ListRecovery.lean) checks the geometric cancellation, character ratio arithmetic, exponent budget, count bound and list union charge. Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with `--trust=0 -DwarningAsError=true` give only `propext`, `Classical.choice` and `Quot.sound` or subsets. Representation theory, posterior laws, smoothing, concentration and asymptotic conclusions remain hand proofs.
