# Identical count laws can require different numbers of pairwise components

DEPEND · `cr-reuse` · 26 December 2026 UTC · representation complexity, obligation `reuse` · Family 442. Hand proof, independent review and priority open.

Fix $`0\lt\rho\lt1`$. There are **strictly positive** laws on the same $n$ visible bits, each with a quadratic log weight plus a function of the total count $T$. Every example has exactly

```math
P(T=t)=2^{-n}\binom nt(1+\rho(-1)^t),\qquad 0\le t\le n. \qquad (1)
```

Every level needs just one restricted quadratic. With unrestricted strengths it also costs one component to impose that level in closure, by adding $`-L(T-t)^2`$ and sending $L$ to infinity. Nevertheless, for every $`1\le m\le n`$ the family below has the following costs. Write $`d=(\rho-2\epsilon)_+`$.

```math
\begin{aligned}
K_\epsilon&=\Theta(1+d\sqrt m),\\[0pt]
\lceil\log_2 K_\epsilon\rceil&=\log_2(1+d\sqrt m)+O(1),\\[0pt]
\inf H_2(J)&=d\log_2\sqrt m+O(1).
\end{aligned}\qquad (2)
```

Here $`H_2`$ denotes Shannon entropy in bits. The orders and additive constants hold for all sufficiently large $n$, uniformly for $`\epsilon\ge\epsilon_0`$ with any fixed $`0\lt\epsilon_0\lt\rho/2`$ and $`\epsilon\lt1`$. **One label suffices at and above $`\rho/2`$** and also for $`m=1`$ throughout this error range. For $`m=n`$ the source is uniform within counts. At fixed smaller positive error it needs order $`\sqrt n`$ labels. This attains the order of the central count construction. For $`m=o(n)`$ there is genuine reuse across those same levels.

The source is known. Choose one list and its probabilities, draw one label $J$, then sample a normalized Gibbs law with arbitrary real fields and pair interactions on all visible sites. Allow different complete graphs per label, arbitrary precision, free computation, normalization and private randomness. No auxiliary sites or free shared seed. Minimize label count $`K_\epsilon`$ or label entropy separately under total variation at most $`\epsilon`$ on the **entire word**. The same orders hold with or without limits of components. A single construction achieves both upper bounds. No learning cost or computational lower bound is inferred.

## A converse that allows a label to span every level

Use a positive reference law $A$ on the visible cube. Let $`\chi`$ be a signed test of absolute value at most one. Suppose $`P\le BA`$ pointwise and

```math
\left|\mathbb E_A\chi\,{\bf1}_{\{q>sA\}}\right|\le D
\quad\text{for all positive quadratic laws }q\text{ and all }s\gt0.
```

For a mixture $`Q=\sum_j\pi_jq_j`$,

```math
|\mathbb E_P\chi|\le 2\,\mathrm{TV}(P,Q)+\sum_j\min\{\pi_j,BD\}. \qquad (3)
```

Indeed clip **each weighted term** to $`c_j=\min(\pi_j q_j,BA)`$. At a word where any term changes, the new sum lies between $`BA\ge P`$ and $Q$. Else it is unchanged. Thus its distance to $P$ in sum of absolute differences can only decrease. The signed sum of each clipped term is bounded in magnitude by its original mass and, for $`\pi_j\gt0`$, by integrating the test over thresholds $`s=u/\pi_j`$ for $`0\lt u\lt B`$. This proves (3), including limits by continuity. The clipped sum need not be a probability law. Testing the original unbounded terms separately would fail even for a point mass of even parity.

In particular if $`a=BD\lt1`$ is positive and $`|\mathbb E_P\chi|-2\epsilon=d\ge0`$, then

```math
 K_\epsilon\ge d/a,\qquad H_2(J)\ge\frac{d-a}{1-a}\log_2(1/a). \qquad (4)
```

For each mass $p$ use concavity of $`-p\log_2 p`$ on both sides of $a$, interpolating at $`0,a,1`$. The resulting lower polygon is $`(\min(p,a)-ap)\log_2(1/a)/(1-a)`$. Sum it and use (3).

## How to compute a threshold bound

Take $`\chi=(-1)^T`$. Suppose $A$ is quadratic and can be written as an average of uniform laws on subcubes obtained by fixing some coordinates. If $F$ coordinates remain fair and independent in such a draw, take

```math
 D=\mathbb E\, b_F,\qquad b_f=2^{-f}\binom f{\lfloor f/2\rfloor}. \qquad (5)
```

Indeed the log likelihood test restricts to a quadratic threshold, with global parity equal up to sign to parity on the free coordinates. The parity discrepancy of a quadratic threshold event on the fair cube is at most $`b_f`$. This is the classical [Aspnes, Beigel, Furst and Rudich parity theorem, author text, Theorem 3.1](https://www.cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf), [Combinatorica 1994](https://doi.org/10.1007/BF01215346), used only for this threshold step.

For clarity, on $`f=2k+1`$ bits move the threshold slightly so its representing polynomial $p$ has no ties and the event is unchanged. If fewer than $`\sum_{i=0}^{k-1}\binom fi`$ signs disagree with parity, a nonzero multilinear polynomial $h$ of degree at most $`k-1`$ vanishes on all disagreements by dimension. Then $`\chi p h^2`$ has positive expectation. But $`p h^2`$ has degree at most $`2k\lt f`$, a contradiction by orthogonality. Apply both signs and use binomial symmetry. The correlation with the sign is at most $`2b_f`$ in magnitude and the event gets half. The case $`f=1`$ is immediate. For even $`f\ge2`$, condition on one bit and use $`b_{f-1}=b_f`$. The trivial bound handles zero free bits. This argument also covers real coefficients.

The subcubes here are a proof device for the reference. Giving their indices to a decoder for free would change the cost. In particular, for $A$ uniform on the first $m$ bits independently of **any quadratic background on the rest**, one can take $`D=b_m=O(m^{-1/2})`$. Interactions of a competing component across that split become fields after conditioning, and its marginal on the rest can be arbitrary. No conditioning of a small whole-law error on a rare level is used.

## Construction at every intermediate cost

Split the visible word into $m$ head bits $x$ and $`l=n-m`$ tail bits $y$. Write $`j=|x|`$, $`k=|y|`$ so $`T=j+k`$. Put $`u_k=1^k0^{l-k}`$. A field can prescribe arbitrary log weights $`g(k)`$ on these tail words. Use

```math
 L_g(y)=g(0)+\sum_{i=1}^l (g(i)-g(i-1))y_i,\qquad
 R(y)=\sum_{i=1}^{l-1}(1-y_i)y_{i+1}.
```

Here $`R=0`$ precisely on the listed words. Take $`g(k)=\log\binom lk`$ with natural log, and $A$ uniform on the head independently of the tail weight

```math
 \exp(L_g(y))\,2^{-3nR(y)}.
```

The increments of $g$ decrease, so $`L_g(y)\le g(k)`$ at weight $k$. Thus at each tail count all other words have combined mass at most $`\eta=2^{-2n}`$ times that of $`u_k`$. Let $`A_0`$ be $A$ conditioned on $`R=0`$. The two counts under $`A_0`$ are independent fair binomials of lengths $m,l$, so $T$ has law $`b(t)=2^{-n}\binom nt`$. Consequently the ratio $`A(T=t)/b(t)`$ lies in $`[(1+\eta)^{-1},1+\eta]`$ for every $t$.

Write $`a(t)=A(T=t)`$ and define the positive source $P$ by

```math
 P(x,y)=A(x,y)\frac{b(T)(1+\rho\chi)}{a(T)}. \qquad (6)
```

This is one count potential on top of a quadratic. The table can be computed by summing the tail chain by last bit and count, then convolving with the head binomial, in $`O(n^2)`$ arithmetic operations. The hidden label in a competing representation has no access to any sampled sites. The split specifies the source, with all its bits present in the target.

Equation (1) holds exactly. Apply (3) with $`B=(1+\rho)(1+\eta)`$ and (5) with $`F=m`$. As $`\mathbb E_P\chi=\rho`$, (4) gives both lower bounds of (2) using $`b_m=\Theta(m^{-1/2})`$ from Stirling, with the trivial bounds for bounded $m$. The reference $A$ itself has even probability one half. For sufficiently large $n$, $`P-A`$ has the sign of $`\chi`$ pointwise by the count ratio bound. Hence $`\mathrm{TV}(P,A)=\rho/2`$ exactly, including when the tail is empty.

### The list and its error

Let $`P_0=A_0(1+\rho\chi)`$. It is $P$ conditioned **separately on each count** to have $`R=0`$, keeping the count probabilities. Thus $`\mathrm{TV}(P,P_0)\le\eta`$. This also bounds the cost of discarding the exceptional tail configurations in a construction. For $`m=1`$, $`\log(1+\rho\chi)`$ on legal tails is affine in the head bit with coefficients that are functions of $k$. Replace those functions by their fields $`L_g`$ as above. Adding the tail log weight and an arbitrarily large negative multiple of $R$ realizes $`P_0`$ in the limit by a single quadratic, enough at every stated positive tolerance.

For $`\epsilon_0\le\epsilon\lt\rho/2`$, let $E$ be even parity and set

```math
 \lambda=\rho-2\epsilon+4\eta,\qquad
 w=A_0(j\in S\mid E),\qquad
 Q_0=(1-\lambda)A_0+\lambda A_0(\cdot\mid E,\ j\in S).
```

Take $n$ large enough that $`0\lt\lambda\le\rho-\epsilon_0`$. Choose a set of head counts $S$ with

```math
 w\ge\frac{2\lambda}{\rho+\lambda},\qquad
 |S|=O_{\rho,\epsilon_0}(1+\lambda\sqrt m).
```

Indeed the required fraction is bounded away from one. Under $`A_0`$ conditioning on $E$ at most doubles any probability, so by Chebyshev a window of $`O_{\rho,\epsilon_0}(\sqrt m)`$ central head counts captures a fixed fraction strictly exceeding the requirement. Sort those counts by their masses given $E$. Taking the ceiling of the window size times the required fraction divided by its captured mass suffices by averaging. Omit zero masses.

On $E$ the density of $`Q_0`$ relative to $`A_0`$ is at most $`1-\lambda+2\lambda/w\le1+\rho`$. Off $E$ it is $`1-\lambda`$. Thus the full TV is exactly $`(\rho-\lambda)/2=\epsilon-2\eta`$ relative to $`P_0`$. This sign check permits the short list even close to threshold.

Use the first component and one more for each selected head count, with the conditional weights from $`Q_0`$. Each additional component fixes $j$ by a squared count penalty and retains **all** legal tail counts of matching parity with weights $`\binom lk`$. On legal tails a field sets an extra penalty of $`-M`$ on wrong parity. Use $`-M(|x|-j)^2`$ on the head and $`-M^2 R(y)`$ on the tail so arbitrary extensions of that field off the legal words cannot compete as $`M\to\infty`$ at fixed $n$. All these scores are quadratic. For large $l$ each selected label therefore covers order $`\sqrt l`$ typical total counts. Approximate the limit components with finite strengths to less than $`\eta`$ further TV in total. The triangle inequality gives the required tolerance. The label entropy is at most

```math
 1+\lambda\log_2|S|\le d\log_2\sqrt m+O_{\rho,\epsilon_0}(1).
```

This proves (2). In contrast a list constrained to one total count per component must cover at least $`1-\epsilon`$ of (1), hence needs $`\Omega_\epsilon(\sqrt n)`$ labels at fixed error by the maximum binomial atom. The local cost sum misses the entire range in (2).

## An exact one-component control on disjoint pairs

For even $n$, even the approximation in the easy example can be removed. Factor the probability generating polynomial in (1) using $`z_s=\rho^{1/n}\exp((2s+1)\pi i/n)`$, $`0\le s\lt n`$.

```math
 2^{-n}\left[(1+t)^n+\rho(1-t)^n\right]
 =\prod_s\frac{(1+t)-z_s(1-t)}2 .
```

Each conjugate pair contributes a quadratic with coefficients $`|1-z_s|^2/4`$, $`(1-|z_s|^2)/2`$, $`|1+z_s|^2/4`$, positive and summing to one. Split the middle mass equally over the two one-hot words. Each resulting positive two-bit law has a quadratic log weight. Their independent product realizes (1) with **one** finite pairwise component. Its permutation average is the $`m=n`$ source, so making the full law exchangeable at exactly the same counts costs order $`\sqrt n`$ labels below threshold. The individual fields and pair correlations need not agree between examples. No uniform bound on the strengths of the easy source is asserted.

## Scope of the step

The source form is [Tkačik et al., PLOS Computational Biology 2014, equation (20)](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003408). The conclusion is a representation barrier within that model class. It says nothing about which potentials occur in retinal data. [Montúfar v4, Problem 1 and Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) uses support covers for exact inclusion of families. Here every target word has positive probability and the turnover in cost occurs at positive whole-law error. The new comparison uses the classical parity theorem after clipping. Priority is open.

* [Conditional comparison](../../../../../../../../metrics/information-dec20b/j20-representation.md) at `d839dcee28a954817995b72434a71fe44b0969b9` permits difficult levels and changes their masses in its entropy example. Here all the affine levels are cheap and the entire histogram agrees.
* [Checked linear supports](../../../../../../../../metrics/information-dec20b/j20-check-linear-support.md) at `28b3a8adf7a9504e9a39b7d5f705bad47a60dab1` gives a rate on repeated fixed spaces and a separate torus limit. Its dyadic limit does not give the fixed TV transition for one growing, positive parity tilt. The uniform law already succeeds at $`\rho/2`$ on the hard example.
* [Checked spectral comparison](../../../../../../../../metrics/information-dec20b/j20-check-spectral-profile-limit.md) at `69181518ee3a56a2441a90eb67bf151dd43ce08f` has a bilinear observable, a smooth shrinkage tilt and strict thresholds in address **bits**. Here the observable is affine, the modulation alternates at individual integers, and the nonconstant regime in (2) has polynomially many **labels**. The spectral theorem is a comparator, with no inference from its equality cases.

For this family $m$ is supplied by the source description. Concatenating independent fair heads adds their lengths in (5) even when the target components couple all sites. The upper in (2) uses a **single** parity of the total and the specific tail construction. It does not tensorize independent parity demands. A converse for arbitrary count potentials and backgrounds remains open. In particular small parity bias alone gives no upper bound from (3).
