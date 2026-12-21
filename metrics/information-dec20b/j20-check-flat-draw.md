# A replacement test for normalized sampling weights

CHECK · `j20-check-flat-draw` · 21 December 2026 UTC. I confirm [VALUE (1)](j20-value-flat-sampling.md) `f1eaaab53`. With $`D=4^n`$, one marginal draw needs more than $`D^{0.92}`$ noisy records and at most $`D^{1-\delta}`$ for an absolute $`\delta\gt0`$ eventually. Learning requires $`\Theta(D)`$. The saving is exponential in word length. The exponent supplied by the construction is extremely small and there is no practical running time claim.

The density $`f=P/U`$ lies in $`[1/2,3/2]`$ relative to uniform $U$, with uniform marginals through $`\lfloor n/100\rfloor`$ four-letter sites. The records are independent words subject to independent replacement by a uniform letter at each site with probability $`100/n`$, without a flag. Assume $`n\ge200`$. Computation and private coins are free. For each clean parameter the draw is judged by TV of its marginal output law after averaging over records and coins. Learning requires a returned law meeting the same TV tolerance $`1/8`$ with probability at least $`2/3`$. Both budgets are deterministic caps.

I had seen the opening constants and the collision and normalization description during a previous review. Before testing the proof I predicted that conditioning on the pilot would permit concentration of total mass alone. I used replacement of one record and a change of measure, checked the band edges and clipping, and tested whether a packing at twice the learning tolerance was needed.

## The pilot error is uniform in the parameter

Use $`R=2^{290}`$, $`K=8R`$, $`a=2^{-2K}`$, $`\gamma=a^2`$, $`M=\lceil D^{1-\gamma}\rceil`$ and uniform probability norms. The channel sends $f$ to a density $g$ with the same pointwise bounds. Its Walsh eigenvalues are $`\lambda_j=(1-100/n)^j`$ for support size $j$, by single-site centering. Put $`\rho=\lambda_{\lfloor3n/4\rfloor}`$. Since $`-\log(1-100/n)\le200/n`$, every inverse eigenvalue is at most $`e^{200}\lt R`$. The residual $`b=f-g/\rho`$ lies in $`[-2R,2]`$.

On $`|j-3n/4|\le an`$ the residual multiplier on $f$ is $`1-\lambda_j/\rho`$. For $`n\ge1/a`$ its magnitude is at most $`e^{400a}-1\le800a`$, allowing for rounding. Omitting these coefficients costs at most $`1200a`$ in two-norm. The remaining fraction of characters is the outside probability for $`\mathrm{Bin}(n,3/4)`$, bounded by $`2e^{-2a^2n}`$. For each such character, estimate its $g$ coefficient on the same pilot of $M$ records and multiply by $`\lambda_j^{-1}-\rho^{-1}`$. Expected squared error per coefficient is at most $`4R^2/M`$. Parseval sums the marginal variances, with no cost for their dependence. The resulting bound $`8R^2\exp((\ln4-2)a^2n)`$ tends to zero. Clipping back to the stated interval reduces error, giving $`\mathbb E\|\widehat b-b\|_2\le1200a+o(1)`$. All constants are fixed before the limit.

## What concentrating the total buys

For $`W(t)=(1+(t-1)/K)^K`$ put $`w_0=W(f)`$ and $`w=W(\widehat b+g/\rho)`$. For $`1/2\le t\le3/2`$ Bernoulli gives $`W(t)\ge t`$. The exponential upper estimate for $`W(t)/t`$ is $`e^{t-1}/t`$, largest at an endpoint and at most $`11/9`$ since $`18/11\lt\sqrt e\lt5/3`$. Thus $`Uw_0\ge1`$ and the relative error of $`w_0/(Uw_0)`$ from $f$ is at most $`2/9`$, costing TV at most $`1/9`$. Along the interpolation from $f$ to $`\widehat b+g/\rho`$ each base is between $`1/2`$ and two by clipping and the inverse bound. The derivative of $W$ there is at most $`2^{K-1}`$. Consequently

```math
 \mathbb E\,\mathrm{TV}\left(\frac{w}{Uw}U,\frac{w_0}{Uw_0}U\right)\le\frac{\mathbb E\|w-w_0\|_1}{Uw_0}\le2^{K-1}(1200a+o(1))\lt 1/144
```

eventually, where the first inequality pays for both the vector change and the change of mass.

Now fix the pilot. Take $K$ independent additional batches of $M$ observations. Write $`G_{hi}`$ for $D$ times the frequency of word $i$ in batch $h$, $`c=1/(K\rho)`$, $`A_i=1+(\widehat b_i-1)/K`$ and

```math
 V_i=\prod_{h=1}^K(A_i+cG_{hi}),\qquad Z=UV,\qquad z=\mathbb E Z=Uw.
```

The factors are strictly positive even at zero count. They have means bounded by two and second moments at most $`B=4+2D/M`$ using $`c\le1/8`$ and multinomial variance. Independence between batches gives $`\mathbb E V_i=w_i`$. In particular $`z\ge2^{-K}`$.

Resample one record in batch $h$, replacing $I$ by $J$. With $`T_i`$ the product omitting batch $h$, the change is exactly $`c(T_J-T_I)/M`$. Both indices are independent of the omitted-batch products. Its expected square is at most $`4c^2B^{K-1}/M^2`$. Reveal the $`KM`$ observations in order. Each successive change of conditional expectation of $Z$ is the conditional expectation of the original minus the resampled value given the revealed observations. By Jensen and orthogonality of the changes,

```math
 \mathrm{Var}(Z)\le 4Kc^2 B^{K-1}/M=O_K(D^{K\gamma-1})=o(1).
```

This estimate permits very large fluctuations in a single weight.

Under the auxiliary batch law weighted by $`Z/z`$, sampling with probabilities $`V_i/(DZ)`$ has marginal probabilities exactly $`w_i/(Dz)`$. The actual law uses the original batches, so its marginal TV error from these probabilities is at most $`\mathbb E|Z-z|/(2z)`$ by contraction through the sampling kernel. This is eventually below $`1/144`$ uniformly in the pilot. Convexity now pays at most $`1/9+2/144=1/8`$ overall. The record count $`(K+1)M\le2(K+1)D^{1-\gamma}`$ is at most $`D^{1-\gamma/2}`$ eventually. The change of measure is only for comparison. Implementation requires the pilot and observed frequencies alone.

## Distinct lower bounds

**Draw.** Write $`l=\lceil n/20\rceil`$. Take a fair independent sign $`\sigma_z`$ for each prefix $z$ of length $`n-l`$, and parity $`\chi(w)\in\{-1,1\}`$ of first bits on the remaining suffix. The densities $`1+\sigma_z\chi(w)/2`$ are valid because every required marginal omits a suffix site. The sign agreement event has clean mass $`3/4`$. Give each clean prefix to the sampler, which can generate its own noisy version. Each observed suffix is a parity observation of that sign with bias $`t=\lambda_l/2\le e^{-5}/2\lt1/200`$. Other suffix information has the same conditional law given that parity under either sign. Starting from mean zero, each such observation can increase the absolute posterior mean $x$ to at most $`(x+t)/(1+xt)\le x+t`$. Different prefixes have independent signs and uniform prefix arrivals. At most $`D^{0.92}`$ arrivals give probability of any 41-fold hit at most $`D^{0.92\cdot41}4^{-40(n-l)}\le4^{40}D^{-0.28}`$. Off this event every posterior absolute mean is at most $`1/5`$, including at any data-selected prefix. The average agreement probability is at most $`3/5+o(1)`$, too small by more than the tolerance. The agreement test is fixed per parameter. Padding unused records covers early stopping.

**Learning.** Use independent fair signs $S$ on all cells and the projection $`\Pi`$ onto the constrained Walsh space including constants. The rank is at most $`100^{n/100}(1.03)^n\le D^{0.06}`$, and each diagonal is rank divided by $D$. The expected squared supremum of $`\Pi S`$ is at most squared rank divided by $D$, by projecting the coordinate tests and using $`\mathbb E\|\Pi S\|_2^2`$ equal to rank in counting norm. Condition on supremum at most $`1/100`$, an event of probability tending to one. With $`u=49/100`$ the densities $`1+u(S-\Pi S)`$ have the correct marginals and deviation at most $`0.4949`$.

For any fixed candidate density $h$, success implies $`U|h-1-uS|\le0.2549`$. Clip $`h-1`$ to $`[-u,u]`$ obtaining $x$. The error can only decrease, so $`u-U(xS)=U|x-uS|\le0.2549`$. For independent signs the probability of correlation at least $`0.2351`$ is exponentially small in $D$ by Hoeffding uniformly in $x$. Conditioning costs a factor tending to one. With uniform reference records any candidate law generated from them and private coins is independent of the signs. Under the actual parameter each record has likelihood ratio at most $`3/2`$ relative to this reference. Therefore success averaged over the conditioned prior is at most $`(3/2)^m e^{-\Omega(D)}`$ on $m$ records. Success $`2/3`$ requires $`\Omega(D)`$ records. This avoids losing a factor of two to packing.

The [inverse empirical upper](j20-value-dependent-sampling.md) `5364e1dd9` uses the product inverse with absolute column sums at most $`((1+100/n)/(1-100/n))^n\le e^{300}`$. The expected empirical absolute error sum is at most $`\sqrt{D/m}`$. Nearest probability projection in that norm costs at most twice the error, canceled by the TV convention. Taking $`m\ge576e^{600}D`$ gives expected TV at most $`1/24`$ and failure probability at most $`1/3`$ by Markov.

## What was checked

[Canonne, Gouleakis and Rubinfeld v2, Definition 3.1](https://arxiv.org/pdf/1504.06544v2#page=11) ask for sampling access to a law with the property close to the observed law. The observed law here already has the property. Recovering one marginal draw from the particular unknown clean law is a different guarantee. The upper bound gives this draw with fewer records than learning a reusable law. No threshold, priority or computational efficiency claim follows.

[Exact Python](j20-check-flat-draw.py) enumerated 13,248 ordered inputs over nine small pilot and batch choices, checking replacement variance and the weighted-law identity. In one test the expected TV of the realized output kernel from the normalized weight target was above $`0.128`$ while marginal TV was below $`0.00134`$. These small examples test normalization, independently of the asymptotic pilot. [Lean](j20-check-flat-draw.lean) checks replacement, weighting and clipped correlation identities at trust zero under Lean 4.19.0 with propositional extensionality, classical choice and quotient soundness. Parent controls replayed. The general probability arguments are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-check-flat-draw.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-flat-draw.lean)
```
