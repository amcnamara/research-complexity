# Adaptive prefix queries and one shared comparison bit

CHECK `j20-check-sketch`, start `af2b20e35`. Independent review of [SYNTH (1)–(10)](j20-synth-sketch.md) at `792d16adf` against [VALUE (1)–(2)](j20-value-offline.md) at `5deea4ead`. I knew the assigned synopsis and earlier endpoint tests. I first proposed testing transcript coupling against a rare hidden set. After reading the proof I checked direct jumps into subtrees, a center likelihood argument for (5), and an entropy argument for (8). The latter two avoid recomputing the direction under jitter and estimating a maximal square function, respectively.

## Verdict and comparison

I confirm the impossibility for two separate observers with shared randomness, exact next-bit queries anywhere in their respective binary trees and their own samples. Let $`\delta=\mathrm{TV}(P,Q)`$ on words of length $`n+1`$. No polynomial worst-case local query budget gives bit disagreement between $`c\delta-n^{-10}`$ and $`C\delta+n^{-10}`$ on all pairs, for fixed $`0\lt c\le C\lt\infty`$. All tested conditionals are dyadic with $`O(\log n)`$ bits. A sample or point probability takes one path of queries. Private tapes can be included in the joint tape. If the two rules differ, comparing them at identical inputs bounds the cost of using the first twice by one additional slack.

[Bavarian et al., v3, Theorem 1.2](https://arxiv.org/pdf/1612.01041v3#page=3) give shared randomness sampling with the two prescribed marginal laws and disagreement at most $`2\delta/(1+\delta)`$ on a finite universe. The players have the distributions. Applying a fresh common independent random sign table to their outputs gives bit disagreement between $`\delta/2`$ by the coupling inequality and $`\delta/(1+\delta)`$. Their Theorem 1.3 concerns the sampler with correct marginals. The bits here have no marginal requirement. Neither theorem charges access to hidden conditional probabilities. VALUE gives a separate full evaluation implementation by enumerating a rounded atom set with pairwise independent selections.

The separation concerns access for the comparison operation itself. It rules out replacing exhaustive evaluation by polynomial adaptive prefix work in general, even if all other computation is free. It gives no exponential query rate, fixed additive error result, lower bound for a succinct fitted family or obstruction to another learning procedure. Priority remains open.

## From a rule to weighted addresses

Take $n$ a power of two. At the internal nodes above depth $n$ put arbitrary right probabilities $`p_v\in[1/4,3/4]`$. At each depth-$n$ address $u$ emit its deterministic sign $`T_u`$. Use independent fair tags for analysis. Write $f$ for the sign rule at fixed tape, clipping to $`[1/8,7/8]`$ and rounding to mesh at most $`n^{-20}`$. All applications of the comparison are to these rounded trees. Write $`F=\mathbb E_Z f(p+sZ,T)`$ with independent unit Laplace noise and $`s=\kappa/\sqrt n`$. For tag noise retaining each sign with probability $`\rho`$ and otherwise refreshing, set

```math
G=N_\rho F,\qquad I_u=\mathbb E_T(D_u G)^2,\qquad h_u=(I_u-\tau)_+^2 ,
```

where $`D_u`$ takes half the difference under a flip. Here are my checks of (2) and (3).

* Orthogonality charges a character of size $j$ by $`j\rho^{2j}`$ in the total influence. Thus the total is bounded for fixed $`\rho\lt1`$. The differential coefficient of $F$ in $`dh_u`$ under tag expectation is $`4(I_u-\tau)_+N_\rho D_uG`$, by self-adjointness. The sum of its supremum norms is bounded. The Laplace score vector consists of orthogonal signs divided by $s$, giving $`\|\nabla_p F\|_2\le1/s`$ by Bessel. Translation of the density is continuously differentiable in integral norm. Consequently $`\sum_u\|\nabla h_u\|_2^2=O(n)`$ and only boundedly many paths can contribute.
* Resampling any set of tags bounds Fourier mass touching it by half the mean squared change of $F$. Jensen and the assumed upper comparison bound expected weight there by a constant times its center address probability plus uniform vanishing error. Indeed the mean jittered address law uses the independent mean transitions, each perturbed by at most $`n^{-20}+O(e^{-1/(8s)})`$. Also $`I_u`$ is at most the jittered probability of querying tag $u$, by contraction and running the two flipped inputs together up to first inspection.
* Independent tables give expected TV one half, hence a constant lower bound on the tape average of the tag variance of the original sign. Its squared distance to $F$ in joint mean is $`O(C\kappa)+o(1)`$ by the upper comparison, Pinsker and the chain divergence $`O(n(s^2+n^{-40}))`$. Noise sensitivity of $F$ is at most $`C(1-\rho)+O(n^{-10})`$ in the quadratic form of $`I-N_\rho`$, by resampling tags. This bounds the squared distance to $G$ and, after division by $`1-\rho`$, the expected total influence by the character multipliers. The energy bound is therefore uniform as fixed $`\rho`$ approaches one and then $n$ is taken sufficiently large.
* For $`g=\mathrm{clip}_{[-1,1]}(2G)`$ the mean absolute deviation stays bounded below by closeness to the sign. The cube inequality (3) follows by integrating the covariance derivative against its sign test. In the noisy sign representation at retention $r$, projection of that test onto the standardized independent noise signs bounds the Euclidean norm of its smoothed flip differences by $`r/\sqrt{1-r^2}`$. The character derivative divides by $r$, giving integral $`\pi/2`$. The gradient of $g$ vanishes off the union of $`|G|\le3/4`$ and $`\max_u|D_uG|\ge1/8`$. Cauchy–Schwarz and the uniform expected energy bound force this union to have constant probability. Make the first event sufficiently small by the closeness estimates. Truncating at fixed large degree $d$ loses at most $`\sup_{j\gt d}j\rho^{2j}`$ in summed derivative squares. The fourth moment bound $`9^d I_u^2`$ for each truncated derivative follows by splitting off one sign and bounding the mixed term by Cauchy–Schwarz. A union bound at threshold $`1/16`$ now forces positive expected sum of squared influences. Thresholding loses at most $`2\tau\sum I_u`$.

Fix constants in that order. Denote the positive lower bound on expected total weight by $b$ and enlarge $H$ to cover all constant upper bounds including the inverse query probability for every positive weight.

## One perturbation for many levels

Mark $m$ distinct depths with $`4^m\le n^{1/8}`$. Force independently at each marked node a bit of its center law. For any path let $`x_j`$ be the chosen probability at marked step $j$, $`A_j`$ the forcing match indicator and $`L_j=\prod_{k\le j} A_k/x_k`$. Start at $`L_0=1`$. Use direction $`V_v=L_{j-1}(r_v-p_v)`$ for forced bit $`r_v`$. In the chosen coordinate it is $`L_{j-1}(A_j-x_j)`$.

Tilt each marked jitter density by $`1+(\lambda V_v/s)\mathrm{sign}(Z_v)`$ for $`\lambda=n^{-4}`$. For coefficient $a$ in front of the sign, coupling equal quantiles shifts the noise by $`a+O(a^2)`$ uniformly. On a common side of zero this follows from the two logarithms of $`1\pm a`$. Across zero the extra term has magnitude $`|\log(4t(1-t))|=O(a^2)`$ since the quantile level $t$ lies within $`|a|/2`$ of one half.

Draw an address from the rounded baseline jittered tree independently of forcing given jitter. Write $`y_j`$ for the chosen rounded probabilities. The coupled address likelihood ratio minus one, to first order, is

```math
\lambda\sum_{j=1}^m\frac{L_{j-1}(A_j-x_j)}{y_j} + o_{L^1}(\lambda).
```

Indeed per marked step the quantile remainder, clipping and rounding cost in expectation is $`O(\lambda^2 n^{1/4}/s+\lambda n^{1/8}e^{-1/(16s)}+n^{-20})`$. Expose each fresh jitter upon arrival, before sampling the bit. Both chosen orientations have the same absolute perturbation. All denominators are at least one eighth. Higher products cost $`O(m^2(\lambda n^{1/8}+n^{-20})^2)`$. Replacing $`y_j`$ by $`x_j`$ costs $`O(\lambda m n^{1/8}(s+n^{-20}))=o(\lambda)`$ in mean. The sum now telescopes to $`L_m-1`$. **At each realized baseline address** the forcing expectation of $`L_m`$ is one, even though the baseline transitions differ from the center. This proves mean TV $`O(\lambda)`$ and hence (5) since the slack is smaller.

Condition on the forcing bits along just one address. For fixed jitter, tags and tape the rule itself is independent of the forcing table in the density representation. Every off-path tilt integrates to one in reverse depth order, even for an algorithm querying that node. No ancestor of a retained factor is removed. Expanding the remaining product costs $`O(m^2(\lambda n^{1/8}/s)^2)=o(\lambda)`$ uniformly. Its linear coefficients are the Laplace scores. Multiply by the differential coefficient for that address and take tag expectation. Conditional Jensen and the bounded **sum** of coefficient norms charge (5) only once, proving (6).

Specifically with $`d_j=x_j\partial_{x_j}h_u`$, the charge controls the expected sum over addresses of $`|\sum_j(L_j-L_{j-1})d_j|`$. Starting with $`a_0=0`$ put $`a_j=x_j a_{j-1}+(1-x_j)d_j`$. A first failure at $j$ contributes $`(1-x_j)|a_{j-1}-d_j|`$ after multiplication by its probability. These contributions control consecutive variation by the triangle inequality since $`1-x_j\ge1/4`$ and $`|a_j-d_j|\le|a_{j-1}-d_j|`$. This yields (4).

## Choosing a cut by entropy

Take independent centers with density $`w(x)\propto ((x-1/4)(3/4-x))^8`$ on the center interval. Use a dyadic number $`M\asymp\log n`$ of equal initial intervals, taking $`M\le(\log_2 n)/32`$ so that $`4^{2M}\le n^{1/8}`$. Draw two positions independently per interval. Their nonzero differences are among consecutive differences after sorting and deleting duplicates. Subtract the interval mean from the path derivative $`D_i(u)=x_i\partial_{x_i}h_u`$ at depth $i$ to obtain $`R_i(u)`$. Averaging (4) and applying Jensen to each pair gives, with uniform depth and all centers and tapes averaged,

```math
\mu=\mathbb E\sum_u|R_i(u)|=O(1/\log n),\qquad \nu=\mathbb E\sum_u R_i(u)^2=O(1).
```

The second estimate uses (2) and orthogonal projection. If $`\mu=0`$ every refining block works. Otherwise put reference measure on centers, tape, the at most $H$ active addresses at those data, both signs and uniform depth, with counting measure on addresses and signs. Its total mass $K$ is at most $`2H`$. Define a probability law by density $`|R_i(u)|/\mu`$ relative to this measure on the matching sign only. Relative to the **normalized** reference, Jensen gives divergence at most $`\log(K\nu/\mu^2)`$.

Under that reference all depth digits are independent fair bits given the other variables. In the new law let $`\beta_j`$ be the conditional left probability minus right probability for digit $j$, given earlier digits and all other variables except later depth digits. Chain divergence and the binary inequality checked in Lean give

```math
\sum_j\mathbb E_{\rm new}\beta_j^2\le 4\log(K\nu/\mu^2).
```

At a refining scale the expected absolute difference of the two half averages, summed over addresses and averaged over uniform blocks, is at most $`2\mu\mathbb E_{\rm new}|\beta_j|`$. Indeed split by sign before taking absolute values and multiply each conditional bias by the parent mass. The subtracted interval means cancel. For the $`k\asymp\log n`$ scales of block length between $`n^{1/3}`$ and $`n^{2/3}`$, Cauchy–Schwarz gives a fixed block with response at most

```math
4\mu\sqrt{\log(K\nu/\mu^2)/k}=O\left(\frac{\sqrt{\log\log n}}{(\log n)^{3/2}}\right).
```

For the order bound use a constant upper bound for $`K\nu`$ and monotonicity of $`x^2\log(C'/x^2)`$ for sufficiently small positive $x$ with fixed $`C'\gt0`$. This suffices for (8), including concentration on rare paths.

## Transport and adaptive access

Write $m$ now for the half length of the chosen block. For a polynomial budget $q$ take $`L=4\log((q+1)n)`$. At each address multiply chosen probabilities along its first half by $`e^{t/m}`$ and second half by $`e^{-t/m}`$, $`0\le t\le L`$. Only the indicated centers change, with complements adjusted. The derivative of the weight along this map is the difference of half averages. The motion is in the **continuous centers** of randomized dyadic trees. The observers never see the centers themselves.

Under the center address draw, chosen probabilities have independent densities $`2xw(x)`$ by symmetry and deferred sampling. The log Jacobian score $`1+xw'(x)/w(x)`$ has mean $`-1`$ by integration by parts and finite variance. With probability tending to one both half averages of this score are within $`m^{-1/4}`$ of the mean by Chebyshev. The chance some coordinate lies within that distance of an endpoint is $`O(m\,m^{-9/4})`$. Off this exception the log density second derivatives in log coordinates are $`O(\sqrt m)`$ throughout the move. The log weighted Jacobians are therefore $`-t`$ and $`+t`$, respectively, up to $`O(Lm^{-1/4}+L^2/\sqrt m)=o(1)`$ uniformly. Keep paths with both errors at most one quarter and interior motion. The tag set bound leaves expected weight at least $`b-o(1)`$ there.

For each retained address the full inverse change of measure costs at most $`e^{1/2}`$. Change variables individually before summing the integrated absolute derivatives over addresses. Dropping image restrictions and using the fixed-block estimate times $L$ yields vanishing total change as in (10).

At the middle depth consider a subtree with root $v$. Couple two arbitrary choices of its interior using identical outside answers and tape. The whole transcript up to entry is identical, even if the first interior query goes straight to a tag. Entry probability over jitter and tags thus depends only on outside centers at fixed tape. Eligibility means entry probability at least $`1/H`$, necessary for any originally positive weight below $v$. There are at most $`Hq`$ eligible roots pointwise. The joint list of eligible roots need not be independent of the interior.

Fix one root, tape and its outside centers with eligibility. Every descendant has the same transformed outside. Integrate each retained originally positive descendant over the interior alone, changing variables by its own second-half map at $L$. The inverse cost is at most $`e^{-L+1/4}`$. Drop the transformed restrictions and then sum at a common new interior. Total weight is at most $H$. Integrating and summing over eligible roots gives at most $`H^2 q e^{-L+1/4}=o(1)`$ transported mass, contradicting (10). Only individual entry eligibility was held fixed during each change of variables.

## Verification limits

[Python](j20-check-sketch.py) checks 7,776 exact forcing paths, 6,567 signed depth profiles with floating entropy checks and 4,096 adaptive entry comparisons. Other entries changed in 928 comparisons. [Lean](j20-check-sketch.lean) checks the scalar tangent, binary divergence and centered forcing identities at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The parent replays passed. Smoothing, measure changes, asymptotics, information chain and access arguments remain hand proofs.
