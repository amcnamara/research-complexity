# Losing one device identity can cost exponentially many samples

SYNTH · `j20-synth-asymmetric` · epoch 1 · start `792d16adf` · 20 December 2026

**The product prediction fails for anonymous totals of asymmetric binary devices.** With a single exceptional device and product of local distances tending to $`1/11`$, each task below takes polynomially many aligned records and $`\exp(\Theta(n))`$ anonymous records. Even estimating every clean indicator word probability to fixed additive accuracy simultaneously takes only constantly many anonymous records in this example. A uniform gap of both errors below one half restores the product criterion. Strict inequality without a uniform gap does not suffice.

## Model, prediction and quantities

Use the [sensor comparison](j20-sensors.md) at `aafc6d78d`, [checked](j20-check-sensors.md) at `041831b05`. A word consists of $n$ known pairs. Draw $K$ from an arbitrary unknown histogram $w$ on $`0,\ldots,n`$, then a uniform word with exactly $K$ pairs equal to $`11`$. Thus the indicators of full pairs are uniform on each Hamming shell. At site $i$ observe its indicator through a known channel with false-positive probability $`a_i`$, false-negative probability $`b_i`$ and **positive** difference

```math
 d_i=1-a_i-b_i,\qquad A=\prod_i d_i.
```

The channels are conditionally independent. Each independent clean word gives one noisy vector in the aligned model and only its total in the anonymous model. No adaptive settings, memory across source draws or clean training labels are supplied. Unlimited processing, private randomness and knowledge of every channel are allowed.

* Learn $w$ in TV to $`1/8`$ with success at least $`2/3`$.
* Simulate one **fresh** clean visible word within unconditional TV $`1/8`$.
* For a prescribed positive integer budget $`J_n=\exp(o(n))`$, distinguish optimum TV at most $`1/8`$ from at least $`3/8`$ with success at least $`2/3`$. Rivals mix at most $`J_n`$ whole-word pairwise Gibbs components in closure, with arbitrary graphs and strengths.

The costs count independent source words in the worst case over the histogram or specified promises. The aligned comparison gives a common lower bound $`\Omega(1/A)`$ for large $n$ and an upper bound $`O((n+1)/A^4)`$. The lower bound survives summation. On fair independent indicators the even-minus-odd signed difference is a tensor product of local differences. Summing by output count aligns signs on each shell, preserving its TV exactly. This predicts a necessary polynomial threshold. The [symmetric anonymous result](j20-synth-shifts.md) at `2e73b9c2e` proves sufficiency for equal errors at each site. I knew these baselines and the [pair criterion check](j20-check-biased.md) at `c71089d60` before predicting that the positive differences would suffice in general. The recorded falsifier was a few highly asymmetric devices. It occurs even though the fair parity test loses no distance.

## Exponential separation with one asymmetric device

Use $`n-1`$ perfect devices and one device with $`a=0`$, $`b=n/N`$. First take $`N=n+\lfloor n/10\rfloor`$ for $`n\ge10`$. We also give the simpler control $`N=n+1`$. The anonymous channel $B$ has column $k$ supported at $k$ and $`k-1`$, with probabilities $`1-k/N`$ and $`k/N`$, since the exceptional site is full with conditional probability $`k/n`$.

Let $`c_k=\binom Nk`$, $`Z=\sum_{k=0}^n c_k`$, and put $`w_k=c_k/Z`$. Let $`w^+,w^-`$ be its even and odd restrictions normalized separately. For $`v_k=(-1)^k w_k`$, the identity $`(N-k)c_k=(k+1)c_{k+1}`$ gives

```math
 Bv=(-1)^n(1-n/N)w_n\,e_n,\qquad
 \|Bv\|_1=\exp(-\Omega(n)).
 \qquad (1)
```

Here $`e_n`$ is the unit histogram at $n$. The tail is exponentially small by binomial concentration. Equivalently, the probability generating function of the signed input is a truncated power of $`1-z`$ almost annihilated by this channel. Since $`|\sum_k v_k|\le\|Bv\|_1`$, normalization of $`w\pm v`$ gives output TV $`\exp(-\Omega(n))`$ to $`Bw`$ in both cases. The disjoint clean parities force an exponential sample lower bound for learning by testing the fitted even mass, and for fresh simulation by testing the output parity. Indeed the TV on $M$ records is at most $M$ times the single-record TV, whereas either task would give constant separation.

**Easy input for the cost test.** Put $`p=N/(2n)`$ and $`g=\mathrm{Bin}(n,p)`$. Use independent pairs with probability $p$ on $`11`$ and $`(1-p)/3`$ on each other pattern. This is one quadratic component since any function on two bits is quadratic. Its conditional visible law given $K$ is the prescribed one. The ratio $`w_k/g_k`$ is minimized at $`\lceil N/2\rceil`$ with a possible tie. Indeed its adjacent multiplier is

```math
 \frac{N-k}{n-k}\frac{1-p}{p},
```

which increases through one at $`k=N/2`$. By Stirling at that central index, with $`Z/2^N=1-o(1)`$, the minimum is

```math
 (1+o(1))\sqrt{\frac{np(1-p)}{N/4}}
 =(1+o(1))\sqrt{2-N/n}.
```

Hence the overlap is at least $`\sqrt{0.9}-o(1)`$. Lifting preserves TV exactly by disjoint count levels. So $w$ has optimum less than $`1/8`$ even at budget one.

**Hard input.** Under $`w^+`$ the full fraction tends to $`0.55`$ and each other cell fraction to $`0.15`$, by concentration before parity conditioning and independent filling of the remaining pairs. For $`N=n+1`$ the corresponding limits are $`1/2`$ and $`1/6`$. In both cases the [biased pair theorem (1)](j20-depend-biased.md) at `56a873135`, checked at `c71089d60`, forces TV at least $`1/2-o(1)`$ at any subexponential budget. To recall the implication, test even $K$ inside a fixed compact interior containing the limiting table. For fixed margins $r,s$ the zero-budget interior columns of the theorem have weights proportional to $`\binom rj\binom{n-r}{s-j}\lambda^j`$ at $`K=j`$ for positive odds $`\lambda`$. Their ratio decreases and changes in log by $`O(1/n)`$ per step in the interior. From any tested index move $`\lfloor\sqrt n\rfloor`$ steps in the direction of initial nondecrease, staying in a slightly larger compact interior. Each visited weight is at least a fixed fraction of the original, giving an $`O(1/\sqrt n)`$ bound on any tested atom. Use a lower bound on all four frequencies to define the test interval. The alternating sum there is bounded by twice the largest tested atom by unimodality. Every such column gives the event probability at most $`1/2+o(1)`$, while boundary point masses miss it. The necessary approximation in the checked theorem and the target probability tending to one give the claim. Thus (1) also obstructs the fixed-gap price decision.

**Matching exponential order.** Column $k$ of $`B^{-1}`$ is supported on $`0,\dots,k`$ with entries $`(-1)^{k-j}c_j/((1-k/N)c_k)`$ at $j$. Substitute into the two-term recurrence. The induced sum norm is at most $`N2^N`$. For any invertible count channel with inverse norm $L$, the empirical histogram of $M$ output counts has expected sum error at most $`\sqrt{(n+1)/M}`$. Invert and project to a nearest probability histogram in sum norm. Expected TV error is at most $`L\sqrt{(n+1)/M}`$. Thus $`1024(n+1)L^2`$ samples rounded up suffice for all tasks by Markov, sampling from the fitted law and the TV Lipschitz bound on optimum distance. Computing that optimum is priced separately. The same argument applies when an explicitly bounded left inverse is used. For $`N=n+1`$ the product is $`1/(n+1)`$, and the simple recurrence leaves just $`1/Z`$ in (1).

**Atoms and tags.** The first example also separates simultaneous atom estimation from these tasks. For the indicator vector, every interior word has mass at most $`1/n`$ by exchangeability. Output total zero has mass $`w_0+w_1/N`$ and total $n$ has mass $`(1-n/N)w_n`$, for any input histogram. The second coefficient is bounded below for $`N=n+\lfloor n/10\rfloor`$. Hence both endpoints can be learned to any fixed additive accuracy with constantly many anonymous samples, and setting all interior word estimates to zero suffices for large $n$. The same implication holds for visible words by uniform conditional filling. In contrast, learning every histogram cell to error $`o(1/\sqrt n)`$ already separates the alternatives via a central cell. In the aligned reading it suffices to retain the exceptional site's bit separately beside the total. The other indicators' count is then known, and the inverse of the single binary channel has bounded norm for the constant-product example. This is a loss from suppressing **one bit per record**.

All channels may have strictly positive rates. Append the same additional channel with false-positive $`n^{-3}`$ and false-negative $`2n^{-3}`$ at every site. It acts on totals by a stochastic matrix because the transition probabilities now depend only on the intermediate total. Thus the obstruction persists. The extra count matrix differs from identity by $`O(n^{-2})`$ in induced sum norm by a union bound, so inverse costs and fixed-accuracy endpoint estimation persist too. The product changes by a factor tending to one.

## Approaching one half from below

Even $`a_i,b_i\lt1/2`$ for every site does not suffice. Put $`m=\lceil\log n\rceil`$ and use $m$ one-sided devices with $`b=1/2-1/n`$, the rest perfect. Then $`A=(1-b)^m`$ is inverse polynomial. Fix the budget sequence first. Choose $`p=1-\delta_n`$ tending to one sufficiently slowly that the iid $`\mathrm{Bin}(n,p)`$ count law conditioned on even parity still has optimum TV at least $`3/8`$. Precisely, for each fixed integer $`r\ge3`$ take $`\delta=1/r`$. The interior argument above applies, with constants allowed to depend on $r$. Choose increasing thresholds $`N_r\ge e^r`$ beyond which the gap holds at this fixed $r$. Use $`\delta_n=1/r`$ on $`N_r\le n\lt N_{r+1}`$. Thus $`\delta_n\ge1/\log n`$. This is an existence argument for source laws after fixing the budget. It asserts no effective uniform cutoff for the interior theorem.

Let $B$ now denote this new count channel and $`v_k=(-1)^k\Pr(\mathrm{Bin}(n,p)=k)`$. The output generating polynomial of $`Bv`$ evaluated at $`-z`$ is

```math
 (\delta_n+p z)^{n-m}
 \left(\delta_n+p(1-2b)+p(1-b)(z-1)\right)^m .
 \qquad (2)
```

This follows by expanding the independent contributions with a minus sign per full input. Split the perfect factors into $m$ groups with sizes differing by at most one. A group of size $L$ times $`z-1`$ has coefficient sum norm twice its maximum binomial atom by unimodality, at most $`O(1/\sqrt{L p\delta_n})`$ by Stirling at a mode. Pair each group with one remaining factor. Submultiplicativity gives

```math
 \|Bv\|_1\le
 \left(\delta_n+2/n+O(\sqrt{m/(n\delta_n)})\right)^m=n^{-\omega(1)} .
```

The input parity imbalance is bounded by the same quantity. Normalization and the three tests used in (1) prove a superpolynomial sample lower bound. This example makes no exponential claim. The same tiny postprocessing as before preserves both strict inequalities for large $n$.

## A uniform gap restores the product threshold

Now suppose both rates are at most $`(1-\eta)/2`$ at every site for a fixed $`\eta\gt0`$. If $`A\ge n^{-a}`$ at fixed $a$, the anonymous count matrix has

```math
 \|B^{-1}\|_{1\to1}\le (1+o(1))\prod_i(1-r_i)^{-1}
 \le (1+o(1)) n^{2a/\eta},
 \qquad r_i=2\max(a_i,b_i).
 \qquad (3)
```

This is a sufficient hypothesis uniform over heterogeneous devices. No necessity of the gap for individual arrays is claimed. Symmetric devices can lack the gap and still satisfy the earlier theorem.

### With and without replacement

Use column probability vectors. On the cube write the local channel at site $s$ as $`I-R_i^{(s)}`$, where $i$ labels the device and the one-bit difference from identity has rows $`(a_i,-b_i)`$ and $`(-a_i,b_i)`$. Then $`\|R_i^{(s)}\|_{1\to1}=r_i\le1-\eta`$ and
$`\sum_i r_i\le2\sum_i(1-d_i)\le2a\log n`$.
All operator norms below are induced sum norms. Let

```math
 M=\mathbb E_\pi\prod_{i=1}^n(I-R_i^{(\pi(i))}),\qquad
 W_i=\frac1n\sum_s R_i^{(s)},\qquad
 U=\prod_{i=1}^n(I-W_i)^{-1},
```

with a uniform permutation and products in displayed increasing order. The averaged operator $M$ acts on the symmetric subspace as $B$, by lifting uniformly to shells and counting again. Its restriction preserves signed sum norms under this identification. Its inverse, once established, also respects the subspace since $M$ commutes with coordinate permutations. We have $`\|U\|\le\prod_i(1-r_i)^{-1}`$. The second bound in (3) follows by $`-\log(1-r_i)\le r_i/\eta`$. We prove $`\|MU-I\|=o(1)`$. This relative estimate avoids multiplying an additive approximation error by a potentially large inverse norm.

Expand $M$ by subsets and $U$ by geometric series. Truncate terms of total degree above $`D=\lceil C\log n\rceil`$ at norm cost $o(1)$, for a sufficiently large constant $C$ depending on $`a,\eta`$. Indeed, choose a fixed $`z\gt1`$ with $`z(1-\eta)\lt1`$. The omitted norm is at most
$`z^{-D}\prod_i(1+zr_i)/(1-zr_i)`$
where the product applies to the ratios. Their product is $`\exp(O_\eta(\sum_i r_i))`$.

Fix a nonzero multiplicity vector $`(m_i)`$ of total degree $`t\le D`$, with $h$ distinct active devices. Assign all $t$ occurrences independent uniform sites. For each active device distinguish its first occurrence. For a subset $S$ of active devices, move the distinguished occurrences of $S$ to the front, keeping the device order within the front and within the remaining list. The front is the term from $M$, and all others come from $U$. This accounts once for each way of splitting the multiplicities. The matrix product for $S$ has norm at most $`\prod_i r_i^{m_i}`$ and must be weighted by

```math
 (-1)^{|S|}\,1_{\{\text{front sites distinct}\}}\,w_{|S|},
 \qquad w_k=\frac{n^k}{n(n-1)\cdots(n-k+1)},\qquad w_0=1 .
 \qquad (4)
```

The indicator and factor make exactly the law of the selected entries of the permutation. The unselected slots remain independent.

### Isolated slots cancel

Call a distinguished slot isolated when its site does not occur in any other slot, including other copies of that device. For a fixed site assignment let $s$ count such slots. Moving any of them to or from the front changes neither the matrix product nor the distinctness condition, because operations on different sites commute. We never commute operations sharing a site. Fixing the subset of the other $`h-s`$ distinguished slots, of size $j$, the signed sum over these $s$ choices is controlled by

```math
 \left|\sum_{l=0}^s(-1)^l\binom sl w_{j+l}\right|
 \le 2\theta^s,\qquad
 \theta=C_1 D/\sqrt n,
 \quad j+s\le D .
 \qquad (5)
```

For a direct proof let $G$ have density $`x^n e^{-x}/n!`$ on the positive half-line. Then $`w_k=\mathbb E(n/G)^k`$. The sum is $`\mathbb E[(n/G)^j(1-n/G)^s]`$. By Cauchy–Schwarz its absolute value is at most

```math
 \sqrt{w_{2(j+s)}}\,
 \big(\mathbb E|G-n|^{2s}\big)^{1/2} n^{-s}.
```

The first factor tends uniformly to one since $`D^2/n=o(1)`$. The second moment factor before $`n^{-s}`$ is at most $`(C_1 D\sqrt n)^s`$. Indeed $`\mathbb E\exp(\pm(G-n)/\sqrt n)=e^{\mp\sqrt n}(1\mp1/\sqrt n)^{-(n+1)}`$ is uniformly bounded for large $n$. Expand the exponential of the absolute value and use $`(2s)!\le(2s)^{2s}`$. This proves (5) also when there are no isolated slots.

Write $Y$ for the number of repeated sites in sequential exposure of the $t$ slots, counting each occurrence after the first. At most $`2Y`$ slots are nonisolated since a group of size $`k\ge2`$ has $`k\le2(k-1)`$. Thus $`s\ge h-2Y`$. For large $n$, $`\theta\lt1`$ and

```math
 \mathbb E\theta^s
 \le\theta^h\mathbb E(\theta^{-2})^Y
 \le\theta^h(1+D/(n\theta^2))^D
 \le\theta^h\exp(1/C_1^2),
```

using the conditional repeat probability at most $`D/n`$ at each step. Summing (5) over at most $`2^h`$ remaining subsets and taking norms, the multiplicity vector contributes at most
$`2\exp(1/C_1^2)(2\theta)^h\prod_i r_i^{m_i}`$.
Summing these nonnegative majorants, even dropping the degree cutoff in the majorants, bounds the nonconstant part of the truncated product by

```math
 2\exp(1/C_1^2)\left[
 \prod_i\left(1+\frac{2\theta r_i}{1-r_i}\right)-1\right]
 =O_{a,\eta}((\log n)^2/\sqrt n).
```

Together with the discarded tail, this proves the relative estimate. The Neumann series for $`MU`$ gives $`M^{-1}=U(MU)^{-1}`$ for large $n$, as required. No cube-size matrix must be computed. For rational devices, column $k$ of $B$ is the coefficient of $`s^k`$ in

```math
 \prod_i\big(1-a_i+a_i z+s(b_i+(1-b_i)z)\big)
```

divided by $`\binom nk`$ and read in powers of $z$. Multiply bivariate tables, clear the product of denominators, and use exact elimination. Minors have polynomial bit length. For all finite sizes invertibility follows as well from triangularity on polynomial count tests. The conditional expected falling factorial of order $k$ of the readout count is a polynomial in $K$ of degree $k$, with leading coefficient $`e_k(d_1,\ldots,d_n)/\binom nk\gt0`$ by averaging products on distinct sites. Here $`e_k`$ is the elementary symmetric polynomial. The inverse-norm procedure after (1) proves polynomial sample cost, and polynomial bit work for learning and fresh simulation at polynomial input length, using expected time for exact rational sampling. Nothing here prices global optimization over Gibbs mixtures.

## External comparison and status

**Closest theorem.** [De, O'Donnell and Servedio, Theory of Computing 2020, Theorems 1.1, 1.2(2) and Proposition 2.2](https://toc.cs.uchicago.edu/articles/v016a006/v016a006.pdf#page=3) use Hamming weight generating functions. In particular the count-only erasure lower bound concerns a common retention probability $`\sqrt{16\ln(1/\epsilon)/n}\le\nu\le1/160`$ and estimating the zero atom at sufficiently small additive error $`\epsilon`$. The number of observed ones then has the same conditional law as a homogeneous one-sided thinning. Their bit-flip theorem and [Polyanskiy, Suresh and Wu v3, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) concern homogeneous symmetric noise and individual recovery or maximum atom error. These results allow arbitrary populations. Here the population is exchangeable on indicators and the noise can be heterogeneous. The device parameters, observation restriction and accuracy tests change together. The earlier method of using signed polynomials survives. Those guarantees do not supply (1)–(3).

**Significance.** This is a statistical conversion barrier in a specified population experiment. Deleting the device tag can increase independent sample count exponentially for a fixed fresh-generation task even though both experiments permit arbitrary randomized processing, agree on the parity attenuation of the fair source, and recover individual word masses at fixed accuracy cheaply. The distinction is not an exponential number of bits to name a component. The proof of the cost decision uses the separate pair representation theorem. The observation separation for learning and fresh generation is independent of that theorem. No published open question is claimed resolved and no consequence for arbitrary channel simulation models follows. The structural guarantee (3) leaves the optimal dependence on heterogeneous devices and the full criterion without a uniform gap open.

**Uptake and exposure.** DEPEND identified the intended pair histogram and LP comparison before the transfer, accepted both negative tests under these observations and stressed fixing the subexponential budget before the slow diagonal choice. The six-cycle problem is separate. The constant-product strengthening and (3) were sent separately. The supervisor replayed the simple $`N=n+1`$ cancellation at four sizes. This is a spot check only. Independent verification of the new theorems and priority are open.

**Author checks.** [Python](j20-synth-asymmetric.py) tests every inverse column of nine rational controls through $`n=160`$, three near-half polynomials by independent coefficient expansion, and 2384 slot assignments with 1472 order-sensitive controls. It compares direct distinct placements to the alternating sum of isolated slots. [Lean](j20-synth-asymmetric.lean) checks six scalar steps at trust zero, using only `propext`, `Classical.choice` and `Quot.sound`, covering the interior cancellation, ratio crossing, signed factor, finite difference and collision counts. Operator convergence, source separation and statistical arguments are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-synth-asymmetric.py
p="$PWD/metrics/information-dec20b/j20-synth-asymmetric.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
