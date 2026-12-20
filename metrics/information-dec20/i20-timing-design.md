# Which coordinate questions force the full report rate?

TIMING · `i20-timing-design` · 20 December 2026 · starting revision `7f2cbb385`

There is a finite linear program on the allowed sets of positions that tests whether every finite experiment needs the entire common-report wire rate. **One experiment suffices** to test universality. Give Alice bits and ask Bob for their values with independent fair erasures. With noiseless bits the test is strictly weaker. With receiver information as the price, even less is necessary.

## Timing and criteria

Use the [growing-depth model](i20-timing-depth.md). For a word $`x^n`$ the observations at Bob have independent laws $`A_{x_i}`$. Alice sees only the word. They have unlimited independent shared randomness $C$ and private coins. One classical message $M$ with fixed wire budget $`b=\log_2|\mathcal M|`$ precedes a request for **all** report symbols on a set $`s\in\mathcal S_n\subseteq 2^{[n]}`$. The family is nonempty. Bob sees the whole request and sends nothing. Take maximum TV error over words and sets against $`\prod_{i\in s}B_{x_i}`$ after averaging all coins and observations. Answers for different requests need no joint realization. Repeating a coordinate within a request can be handled by copying its answer.

Write $`J=\sup I(X^n;M\mid Y^n,C)`$, over all priors, for receiver information. Alphabets and experiments are fixed and finite. By the [common-report formula](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed) at `e42652db9` write

```math
R=\max_\pi \min_F I_\pi(X;F\mid Y),
```

where $`F:\mathcal Y\to\mathcal Z`$ is a random map drawn given $X$, conditionally independent of $Y$, and $`F(Y)`$ has law $`B_x`$ at every input $x$. The two benchmarks are optimal $`b/n\to R`$ and optimal $`J/n\to(1-\varepsilon)R`$, separately at **every** fixed $`0\lt\varepsilon\lt1`$. Upper bounds in both benchmarks hold simultaneously by sending a common report code with vanishing error and using the shared abandonment switch of [the depth proof](i20-timing-depth.md#model-and-result). Failure of a benchmark means a strict saving along a subsequence at some such error.

Fix $`0\lt\delta\le1`$ and $`0\le q\lt\delta`$. Let $`\Gamma_n(\delta,q)`$ be the largest $a$ for which there is a probability law $\lambda$ on omissions $`D\subseteq[n]`$ of size at least $`\delta n`$ with the following property. For **each** $`s\in\mathcal S_n`$ there is a submeasure $`0\le\nu_s\le\lambda`$ with

```math
\|\nu_s\|\ge a,\qquad
\nu_s\{D:I\subseteq D\}\le q^{|I|}
\quad(\varnothing\ne I\subseteq s).
\qquad (1)
```

These are linear constraints in the masses. They are imposed before normalizing each submeasure.

| Benchmark forced | Necessary and sufficient condition for each fixed $`0\lt\delta\le1`$ |
|---|---|
| Receiver information for all experiments | $`\min_{\lvert D\rvert\ge\delta n}\max_{s\in\mathcal S_n}\lvert D\cap s\rvert\to\infty`$ |
| Wire for noiseless bits without side information | $`\Gamma_n(\delta,0)\to0`$ |
| Wire for all experiments | $`\Gamma_n(\delta,q)\to0`$ for every fixed $`0\lt q\lt\delta`$ |

The last condition implies the middle one by monotonicity. The middle condition implies the first. Both implications are strict as shown below. In the first and last lines it suffices to test the bit with fair erasure and constant observation. For that experiment $`R=1/2`$ by taking the mutual information of the bit with its erased version.

If the encoder can **wait** for the set, put $`h_n=\max_s|s|`$. The two optimal costs become $`h_n R+o(n)`$ and $`(1-\varepsilon)h_n R+o(n)`$. Send only the requested common report using a code on $`h_n`$ positions padded with fixed inputs as needed. Conversely fix a largest request, fill other inputs by constants and simulate their independent observations at Bob. This gives a full report code on that request with the same wire and no larger receiver information since the added observations are independent of the input, seed and message. Apply [the depth bounds](i20-timing-depth.md#model-and-result) on all requested positions. Bounded sizes contribute only $`o(n)`$. For instance all sets of a diverging size $`h_n=o(n)`$ force both prior benchmarks by `7f2cbb385` while both delayed costs are sublinear.

## Prices on fixed positions

Here are the inputs needed from [the depth argument](i20-timing-depth.md#charging-the-sampled-information). Use the product $`\pi^n`$ of a maximizing prior, write $`T=(C,M)`$ and let $`P_0`$ denote the original law. On the base record $`V=(X^n,Y^n,T)`$ before the request define

```math
d_i=D\left(P_0(X_i\mid T,X_{\lt i},Y^n)\Vert P_0(X_i\mid Y_i)\right).
```

The prices are nonnegative, bounded by a constant depending only on the experiment and prior, and $`\sum_i\mathbb E_0 d_i\le J`$. For each $s$ let $`L_s`$ be the lifted overlap submeasure of the actual law with the target on $`(X_s,Z_s)`$. Its mass is at least $`\beta=1-\varepsilon`$, and its base marginal is at most $`P_0`$. For any fixed nonempty $`I\subseteq s`$ and **any** submeasure $`H\le L_s`$ of mass $`u\gt0`$, write $`Q=H/u`$. With an experiment-dependent constant $K$,

```math
R\le \mathbb E_Q\frac1{|I|}\sum_{i\in I}d_i+
K\sqrt{\frac{\log_2(1/u)}{|I|}} .
\qquad (2)
```

Indeed both the actual full-record law and the product target on $`(X_I,Z_I)`$ dominate the corresponding submarginals. Use (2)–(6) of `7f2cbb385` with the selected set deterministic and equal to $I$, dropping other answers. The mixed-index identity keeps the decoder-only side information restriction. Both relative entropies there are bounded by $`\log_2(1/u)`$. Increase $K$ to at least $R$ for the case of log loss exceeding $`|I|`$. For **any** normalized restriction of the base law to an event of mass $u$, (7) there gives

```math
\mathbb E_Q\frac1n\sum_i d_i\le b/n+\frac{\log_2(1/u)}n+
K\sqrt{\frac{\log_2(1/u)}n}.
\qquad (3)
```

These inequalities never select a random index using its realized price. Such selection could bias the supposed one-site target.

## From a wire saving to spread submeasures

Suppose $`b/n\le R-3g`$ for some fixed $`g\gt0`$ along a subsequence. By (3), the event $E$ of full price mean at most $`R-2g`$ has probability tending to one. Otherwise its complement of mass bounded away from zero contradicts (3). For every $s$, restricting $`L_s`$ to $E$ leaves mass at least $`\beta/2`$ for large $n$.

Take $m$ independent copies of the base record **conditioned on** $E$ and form

```math
D=\left\{i:\frac1m\sum_{j=1}^m d_i^{(j)}\le R-g\right\}.
```

Its density is at least $`\delta=g/R`$ since all prices are nonnegative and the grand mean is at most $`R-2g`$. Use its law as $\lambda$. For $`\nu_s`$ use the pushforward of $`(L_s|_E)^{\otimes m}`$ with the restrictions **unnormalized**. This is dominated by $\lambda$ and has mass at least $`(\beta/2)^m`$.

Fix nonempty $`I\subseteq s`$ and restrict the last product submeasure further to $`I\subseteq D`$. If its mass $u$ is positive, view the copies as a concatenated protocol on $`mn`$ sites under the original independent product law. The original prices on that word agree blockwise with the copy prices by independence. The submeasure is dominated by the actual law and on the $`m|I|`$ fixed selected positions by their product target. This domination suffices for (2) because its proof uses only the two divergence bounds, regardless of the conditional lift. On the restriction the average price over those positions is at most $`R-g`$. Hence

```math
u\le 2^{-m|I|g^2/K^2}.
\qquad (4)
```

Choose $m$ fixed so $`q=2^{-mg^2/K^2}\lt\delta`$. This proves (1) at fixed positive mass, contradicting the universal wire condition. Copying makes the spread parameter small while preserving density. The whole argument only uses product domination on each single announced request.

## From spread submeasures to a wire saving

Suppose (1) holds along a subsequence with $`a\gt0`$ and $`0\lt q\lt\delta`$. Independently retain each element of $D$ with probability $t$, obtaining $`D'`$. Choose $t$ so small that

```math
p=\frac{tq}{1-t+tq}\lt t\delta\lt\frac12.
```

Under the sublaw for request $s$, project $D$ to $s$ and add any missing mass at the empty set. This probability law is $q$-spread by (1). [Fang and Wang, arXiv:2609.18458v2, Theorem 1.2](https://arxiv.org/pdf/2609.18458v2#page=2) gives a coupling containing the retained set in an independent-coordinate erasure set of density $p$ on $s$. Discard the padding part by conditioning the coupling on its original or padding label at the parent. This yields a joint **submeasure** of mass at least $a$ with the desired retained-set sublaw and target marginal dominated by the product. The thinning must be independent of the parent. The coupling may depend on $s$.

For clarity, the ingredient from their proof uses the one-bit kernel

```math
1+\frac{(x-t)(w-p)}{p(1-t)}
```

between a retention bit $x$ and a product erasure bit $w$. Multiply the kernels on a fixed parent $j$ and average against the product erasure law times an increasing-event indicator $f$. This transform is one whenever the retained set lies in the event, since the kernel has mean one and vanishes at $`(1,0)`$. Its square therefore majorizes the indicator of that occurrence. In the orthonormal centered product bases the squared norm of the transform is

```math
\sum_{I\subseteq j}
\left(\frac{t(1-p)}{p(1-t)}\right)^{|I|}\widehat f_p(I)^2.
```

Averaging over parents cancels the multiplier by (1). Parseval bounds the result by the product event probability. Finite transport on the inclusion relation gives the containing coupling. The kernel itself may be signed.

To make the report experiment fixed, add an independent mask $W$ on all sites of density $`r=(1/2-p)/(1-p)`$. Omit $`D'\cup W`$ at the encoder and add the same $W$ on the queried positions to the coupled erasures. The latter are now dominated in submeasure by the fair product erasures. Under the original lottery the omitted fraction is at least

```math
r+(1-r)t\delta-o(1)\gt\frac12
```

with probability tending to one, by conditional concentration given $D$. All omission randomness is shared. Send the remaining bits in order, padding to a fixed budget strictly below $`n/2`$ by a linear amount. When they do not fit, send a dummy string and fail. This truncation costs $`o(1)`$ mass from every submeasure.

Here is the decoder in detail. After seeing $s$, accept the shared parent with probability $`\nu_s(D)/\lambda(D)`$ on its support. On acceptance sample the coupled erasures conditional on the retained parent intersection, then add $W$ on $s$. Equivalently lift the joint submeasure by the original conditional distribution of the shared data given that intersection within the accepted law. Output the bits wherever the coupled result does not erase. Containment ensures those bits were sent whenever the budget fits. Answer arbitrarily on rejection or overflow. On each word the successful part is dominated by the target and has mass at least $`a-o(1)`$. Thus TV is at most $`1-a/2`$ eventually. The only physical message precedes $s$. For finite fair seed bits any finite shared lottery can be approximated to vanishing TV at no wire cost.

## Receiver information

Suppose $`J/n\le\beta R-2g`$ for some fixed $`g\gt0`$. The deterministic set $`D=\{i:\mathbb E_0 d_i\le\beta R-g\}`$ has density at least $`g/(\beta R)`$ by nonnegativity. For any request with nonempty $`I=s\cap D`$, use (2) with $`H=L_s`$. Its first term is at most $`(\beta R-g)/\beta`$ by domination and the mass lower bound. Consequently

```math
|s\cap D|\le K^2\beta^2\log_2(1/\beta)/g^2.
```

This contradicts the receiver condition.

Conversely suppose a dense deterministic $D$ meets each request in at most $k$ positions on a subsequence, with $k$ fixed. Use fair erasure reports. On a shared active branch of probability $`\beta=2^{-k-1}`$, send precisely the unerased bits outside $D$ in a shared fair mask. Pad to the maximum length and send a constant while inactive. Within $D$ always answer blank. The active sublaw on each request is bounded by the target since the chance of all blanks on $`s\cap D`$ is at least $`2^{-k}`$. Thus TV is at most $`1-\beta`$, and for every prior the receiver information is at most $`\beta(n-|D|)/2`$ by conditioning on the mask and switch. This beats the benchmark, with no claim of a wire saving from this switch.

## Noiseless bits and the proposed hitting test

At $`q=0`$ the optimum submass for $s$ is exactly the lottery probability of missing $s$. By finite minimax, $`\Gamma_n(\delta,0)`$ is the minimum over query laws of the largest miss probability for a set of density at least $\delta$. Vanishing for each $\delta$ gives a **single sequence** of query laws working for every fixed density by diagonalizing over $`\delta=1/j`$. These laws even hit every dense set in divergently many positions with high probability, uniformly at each fixed density. Indeed if $`|D\cap s|\le k`$, half-thinning $D$ loses all those hits with probability at least $`2^{-k}`$, whereas a thinned dense set stays above a quarter of its original size with probability tending to one. The converse is immediate. This implies the receiver condition.

If this hitting test fails, use the omission lottery from (1) at $`q=0`$ and send every bit outside $D$. Each request is answered perfectly on its miss event of probability at least $a$. Conversely, suppose a noiseless bit code of success at least $\beta$ has $`b/n\le1-g`$ along a subsequence for $`g\gt0`$. Take uniform input and draw two independent replicas from its posterior given seed and message. For each $s$ the chance the replicas agree on $s$ is at least $`\beta^2`$, since the conditional collision probability dominates the square of the largest conditional point mass on the answer, followed by Jensen. Their disagreement set $D$ is dense with probability tending to one. Indeed the second replica is a randomized estimate from the message and seed. For $`0\lt\delta\lt1/2`$ with binary entropy $`h_2(\delta)\lt g`$, the chance of distance at most $`\delta n`$ is at most $`2^{b-n+n h_2(\delta)}`$ by counting a Hamming ball per message for each fixed seed and averaging over estimate randomness. Condition on density to obtain a lottery with miss probability at least $`\beta^2-o(1)`$ for every request. This proves the middle line.

## Strict separations

**Two parts.** Allow the two halves of the positions as requests. Some request hits at least half of any dense set. A lottery omitting a uniformly chosen half nevertheless misses each request with probability $`1/2`$. Thus the receiver test holds while even noiseless wire admits savings.

**Noisy cube.** At $`n=2^d`$ label the positions by all binary columns of height $d$. Omit the columns with a zero in a shared uniform row. This lottery has density $`1/2`$. Set $`l=\lfloor(\log_2 d)/4\rfloor`$ for sufficiently large $d$. Allow all $l$-sets of columns for which there exists a set $G$ of at least $`d/3`$ rows with

```math
\frac1d\left|\{j\in G:\text{all columns of } I\text{ are zero at }j\}\right|
\le 4^{-|I|}\qquad(\varnothing\ne I\subseteq s).
\qquad (5)
```

At other lengths, or for finitely many small cubes, allow only the full set. By retaining the row sublaw on $G$, (5) gives (1) with $`\delta=1/2,q=1/4,a=1/3`$. The universal wire test fails.

To prove the hitting test, draw a uniform hidden column $H$ and then $l$ independent noisy copies of $H$ with independent bit flips of probability $`1/4`$. Use as $G$ the ones of $H$. Its size exceeds $`d/3`$ with high probability. For each choice of $k$ copies the count in (5) is binomial with mean $`d4^{-k}/2`$. Chebyshev and a union bound give probability at most $`2\cdot5^l/d=o(1)`$ of failure of (5). The chance of a duplicate pair is at most $`\binom l2(5/8)^d`$. Condition on distinctness and success to get a law on the allowed requests.

For a fixed dense set $D$ of columns write $`v(H)=\Pr(X\in D\mid H)`$ for one noisy copy $X$. For any set $E$ of hidden columns,

```math
\Pr(H\in E,X\in D)\ge \Pr(H\in E)^2\Pr(X\in D)^2.
```

This is the half-correlation case of [Kauers, O'Donnell, Tan and Zhou, Theorem 1.3](https://www.cs.cmu.edu/~odonnell/papers/sos-hypercon.pdf#page=2). Directly, on one bit write the square roots of nonnegative functions as $`a\pm b,c\pm d'`$. The mean of their original product exceeds the product of the squared root means by $`(ad'+bc)^2+(bd')^2`$. Tensorize by conditioning on the first pair of bits, applying the smaller-dimensional inequality and then the one-bit inequality to the squared conditional root means. Use indicators.

Taking $`E=\{v\le u\}`$ gives $`\Pr(E)\le u/\Pr(X\in D)^2`$. The miss probability is at most this plus $`(1-u)^l`$ before conditioning. Take $`u=1/\sqrt l`$. This vanishes uniformly at any fixed positive density, and the high-probability conditioning preserves that property. Thus identity wire is forced although fair-erasure wire is cheaper. A hit alone fails to test the ability to supply a noisy joint report.

## Verification and limits

The [Lean checks](i20-timing-design.lean) cover the weighted square summation in thinning given the individual square and spread estimates, the density implication and the one-bit reverse inequality. All three report propext, Classical.choice and Quot.sound at trust zero. The [exact Python checks](i20-timing-design.py) test 18,144 increasing-event inequalities for spread submeasures under independent thinning, all 65,536 pairs of events on the three-cube, a fractional row variant on pairs of eight-bit columns and 45 dilution choices for fair erasure. They also check a failure of domination without thinning. The information and coupling arguments, asymptotic limits and applications of prior results are hand proofs.

```sh
p="$PWD/metrics/information-dec20/i20-timing-design"
python3.13 -B "$p.py"
(cd ~/Workspace/math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The test concerns a universal guarantee over experiments and positive fixed errors. It leaves the specific optimum for a given noisy experiment at a prescribed error open when the guarantee fails. No efficient implementation of the linear program, bounded seed rate, or common realization across requests is asserted. Independent verification and priority remain open.
