# Finite-state terminal weights admit subexponential binary RBMs in TV

MIX · `j20-mix-state-tilt` · start `150c9e996` · 20 December 2026. Hand proof, partial Lean and finite checks. Independent verification and priority open.

## Decision and access

Fix a state count $q$ and an error $`0\lt\epsilon\lt1`$, in particular $`\epsilon=1/32`$. At each position $i$ of a binary word of length $n$, bit $`x_i`$ selects a stochastic transition matrix $`M_i(x_i)`$ on the states. This includes arbitrary time-dependent deterministic maps. Use chronological products acting on row distributions. Given initial row $`\pi`$, terminal column $w$ and uniform law $U$, define

```math
 f(x)=\pi M_1(x_1)\cdots M_n(x_n)w, \qquad P(x)=\frac{U(x) f(x)}{\mathbb E_U f}.
```

Assume $`\lambda\le w_s\le1`$ for a fixed $`\lambda\gt0`$. This means a bounded ratio after rescaling. A deterministic computation has a fixed starting state and deterministic updates. For this case we prove a second statement allowing **arbitrary nonnegative terminal weights**, provided some positive weight is reachable.

For either statement there is one real binary restricted Boltzmann machine of visible law $Q$ with

```math
 \mathop{\mathrm{TV}}(P,Q)\le\epsilon,\qquad \log(m+1)\le n\exp\left(-c_q\frac{\log n}{\log\log n}\right) \quad\text{for sufficiently large }n. \qquad (1)
```

Here $`c_q\gt0`$, $m$ counts hidden bits, the visible biases are zero, visible-to-hidden interactions have magnitude $`O(n)`$ and hidden biases $`O(n^2)`$. No commutativity or common invariant distribution is required. Total variation means half the whole-word absolute difference summed over words. In particular an exponential lower bound on hidden count at fixed TV is impossible for this class. Polynomial count remains open.

The entire input specification is available. No samples, training, uniform parameter-finding algorithm or runtime bound are assumed. The RBM has no lateral edges or external mixing variable. Its unnormalized visible score is the sum of $`\log(1+\exp u_j(x))`$ for affine functions $`u_j`$ of the bits. Random design choices in the proof are fixed before the model is used.

**Sequential cost.** This target admits an exact generator with $q$ states, free clock and fresh randomness. Set $`h_n=w`$ and $`h_{i-1}=\tfrac12(M_i(0)+M_i(1))h_i`$. Choose initial state $s$ with probability $`\pi_s h_0(s)/(\pi h_0)`$. Given state $s$ before step $i$, emit bit $z$ and enter state $t$ with probability

```math
 \frac{M_i(z)_{st}h_i(t)}{2h_{i-1}(s)} .
```

Zero denominators occur only at unreachable states. The probabilities sum to one and telescope along each path. This prices persistent states with prescribed transitions. It does not make every hidden Markov output law a terminal reweighting of uniform bits.

## Ordered products with random defaults

First consider any $L$ deterministic computations with $q$ states on the same word, for fixed $L$. Each block of consecutive positions has an actual state map in each computation, represented by a matrix with a single one per row. There are $`K=q^q`$ such maps. The approximation below works simultaneously for all $L$ computations outside a set of probability at most $`\alpha`$ under **any one prescribed word law** $`\mu`$. Fix $`0\lt\alpha\lt1`$.

For $`n\ge3`$ choose

```math
 b=\max\{4,\lceil8K\log(2Ln/\alpha)\rceil\},\qquad r=\left\lfloor(1-1/(2K))b\right\rfloor,\qquad h=\lceil\log_b n\rceil,\qquad D=r^h .
```

Pad on the right by identity maps to $`b^h`$ positions and take a complete tree of height $h$ with $b$ ordered children at each internal node. The number of internal nodes is $`(b^h-1)/(b-1)\le2n`$. Use matrices of multilinear polynomials on the binary cube, reducing $`x_i^2=x_i`$ after multiplication. A leaf uses $`M_i(0)+x_i(M_i(1)-M_i(0))`$ or the padding identity.

At each internal node of each computation, choose independently a uniform default map $`A_i`$ for each child $i$. Write $`P_i`$ for the computed polynomial matrix of that child. Use the parent polynomial

```math
 P_v=\sum_{\substack{S\subseteq [b]\\ |S|\le r}}\  \prod_{i=1}^b \begin{cases} P_i-A_i & i\in S,\\[0pt]
 A_i & i\notin S . \end{cases} \qquad (2)
```

Every product retains left-to-right order. If the children give the true maps and at most $r$ of those differ from their defaults, all omitted products vanish because each has a zero matrix factor. The remaining sum equals the full product by distributivity. This also applies when a map is many-to-one.

For a fixed word, compare defaults to the **true** child maps. The number of matches per node has distribution $`\mathop{\mathrm{Bin}}(b,1/K)`$, independent of the nature of those maps. A node with more than $r$ mismatches has strictly fewer than $`b/(2K)`$ matches. The multiplicative Chernoff bound gives probability at most $`e^{-b/(8K)}`$. A union bound over all computations and nodes gives failure probability at most $`\alpha`$ per fixed word. Average under $`\mu`$ and freeze all defaults with failure set $E$ satisfying $`\mu(E)\le\alpha`$. On its complement **every** polynomial matrix is correct by induction. Nothing in this argument treats the child outputs on random words as independent.

**Coefficient control.** Use the maximum over rows of the sum over entries in the row of the absolute monomial coefficient sums. This matrix norm is submultiplicative by the triangle inequality, including after Boolean reduction. Every matrix entry constructed so far has integer coefficients. The leaves have norm at most three. At height $j$ the degree is at most $`r^j`$ and we may take the norm bounds

```math
 B_0=3,\qquad B_j=3^b B_{j-1}^{\,r}.
```

Indeed a difference has norm at most $`2B_{j-1}`$ and each default norm one. Summing the factors $`2^{|S|}`$ costs at most $`3^b`$. Since $`r\ge2`$ and $`b/(r-1)`$ is bounded, $`\log B_j\le r^j\log3\,(1+b/(r-1))`$. Thus the root has degree at most $D$ and log norm $`O(D)`$. Moreover

```math
 D\le b^h (1-1/(2K))^h \le bn\exp\left(-\frac{\log n}{2K\log b}\right). \qquad (3)
```

For fixed $`q,L,\alpha`$, $`b=\Theta(\log n)`$ and $D$ grows faster than $`\log n`$ since $`r\ge b/2`$. The factor $b$ and fixed multiplicative constants can be absorbed by decreasing the positive constant in (1).

## Positive bounded weights

For deterministic maps and starting state, use one computation. For stochastic updates, first sample $`L=\lceil(\lambda\epsilon)^{-2}\rceil`$ independent tapes, each specifying one initial state and one deterministic next state for each time, bit and current state, sampled according to the given row. For each fixed word the terminal weights are independent samples with mean $`f(x)`$ and variance at most $`1/4`$. Hence the empirical mean $`\bar f`$ has expected absolute error at most $`1/(2\sqrt L)`$ per word. By averaging, some fixed tapes have $`\mathbb E_U|\bar f-f|\le\lambda\epsilon/2`$. In the deterministic case $`\bar f=f`$.

Use (2) for these fixed computations with $`\mu=U`$ and $`\alpha=\lambda\epsilon/2`$. Let $`p_{\ell,s}(x)`$ be the entry of root matrix $`\ell`$ from its fixed starting state to $s$. Outside $E$, each row is the indicator of a single terminal state. Use log score

```math
 G(x)=\sum_{(s_1,\ldots,s_L)\in[q]^L} \log\left(\frac{1}{L}\sum_{\ell=1}^L w_{s_\ell}\right) \prod_{\ell=1}^L p_{\ell,s_\ell}(x)^2 . \qquad (4)
```

On good words $`G=\log\bar f`$. Everywhere $`G\le0`$ since the squares are nonnegative and each log is nonpositive. Thus $`\mathbb E_U|e^G-f|\le\lambda\epsilon`$. Normalizing two weights $`g,f`$ gives TV at most $`\mathbb E_U|g-f|/\mathbb E_U f`$ by inserting $`g/\mathbb E_U f`$ between the normalized densities. This proves the error guarantee with $`g=e^G`$. The score has degree at most $2LD$ and coefficient sum in absolute value at most $`q^L|\log\lambda| B_h^{2L}`$. No approximation of a single conditional probability by repeated sampling at use time is involved.

## Stress test with rare conditioning

Here the extra hypothesis is determinism, including a fixed starting state. We allow zero terminal weights, even conditioning on only one accepted word. Rescale the largest reachable weight to one and set unreachable weights to zero. Then $`0\le f\le1`$ and $`A=\mathbb E_U f\ge2^{-n}`$. Run (2) with $`L=1`$, $`\mu=P`$ and $`\alpha=\epsilon/2`$. This protects a fraction of the **target mass**. There is no uniform lower bound on $A$, so controlling the estimated weight by one on bad words would be insufficient.

At each internal node compare its polynomial to the full ordered product of its **polynomial children** $`P_{v,i}`$, using no further expansion of actual maps. Sum over all internal nodes and matrix entries to define

```math
 H(x)=\sum_v\sum_{s,t} \left(P_v(x)-\prod_{i=1}^b P_{v,i}(x)\right)_{st}^{\,2}.
```

It vanishes outside $E$. Whenever $`H=0`$, every parent obeys its exact multiplication rule, so the root is correct by induction from the leaves. Otherwise $`H\ge1`$ by integrality. Write $`p_s=p_{1,s}`$. Put $`J=n\log2+\log(2/\epsilon)`$ and

```math
 G(x)=\sum_{s=1}^q \log\big(\max\{w_s,e^{-J}\}\big)p_s(x)^2-JH(x).
```

At $`H=0`$, $`e^G`$ is $f$ clipped from below at $`e^{-J}`$. At $`H\ge1`$ it lies in $`(0,e^{-J}]`$. Therefore

```math
 \mathbb E_U|e^G-f|\le e^{-J}+\mathbb E_U[f\mathbf1_E] \le A\epsilon/2+A P(E)\le A\epsilon .
```

Normalization as before proves the deterministic extension. This is a TV approximation to laws with zeros by finite, strictly positive RBM laws.

A check at height $j$ uses full child product degree at most $`b r^{j-1}`$ and norm at most $`B_{j-1}^b`$. Thus $H$ has degree at most $`2b r^{h-1}`$, and its coefficient sum in absolute value is bounded by $`2nq^2(B_h+B_{h-1}^b)^2`$. The ratio $`b/r`$ is bounded. Squaring and summing the checks therefore still gives degree $`O(D)`$ and log of one plus absolute coefficient sum $`O(D)`$. Multiplication by $`J=O(n)`$ preserves the latter bound. This reasoning would fail if the full product expanded recursively all the way to true leaves.

## A single RBM realizes the score

In either case, write $G$ as a real multilinear polynomial of degree $`d=O(D)`$ and absolute coefficient sum at most $`\exp(O(D))`$. Drop the constant, which cancels in normalization. Split each remaining coefficient into pieces of absolute value at most one. There are at most

```math
 \exp(O(D))+\sum_{j=0}^{\min(n,d)}\binom nj
```

pieces. Each piece gives a log function on at most $d$ bits. Pad scopes of size below three with ignored variables from the same input. For a piece on $k$ bits the normalized log table has sup norm at most $`k\log2+2`$. The [three-cover bound](j20-mix-rbm.md) at `cfa6f8543`, [checked at `4239468a3`](j20-check-rbm.md), gives this table up to normalization by a sum of at most $`2^k`$ softplus terms with zero visible biases, interactions $`O(k)`$ and hidden biases $`O(k^2)`$. Connect them only to the indicated visible bits. Putting the units for all pieces into one hidden layer adds their scores, even with overlapping scopes. It also adds constants, removed by the single global normalization.

Hence $`\log(m+1)=O(D\log n)`$ by a crude count of monomials, sufficient by (3). In fact each root product in (4) and each square used in the stress test has integer coefficients and absolute coefficient sum $`\exp(O(D))`$, so bounding each such term's monomial count before applying its scalar weight also gives $`\log(m+1)=O(D)`$. The number of such terms is at most $`q^L+2nq^2+q`$, with logarithm $`O(D)`$. Counting monomials separately matters because an absolute coefficient sum alone does not bound the number of nonzero real coefficients. The constants in these estimates can depend on $`q,\epsilon`$ and in the bounded case $`\lambda`$.

## Comparison and verification

The [earlier inner-product tilt](j20-mix-ip-tv.md) at `af661dae3`, [reviewed independently](j20-check-ip-tv.md) at `2be0debe5`, has the sharper log width $`O(\sqrt n\log n)`$ at fixed error. Its underlying statistic is a scalar sum. [Alman and Williams, Lemmas 3.1–3.2](https://arxiv.org/pdf/1611.05558v2#page=7) interpolate integer levels of Hamming weight. Order-sensitive updates need not reduce to such levels. For example, applying a three-cycle then a transposition and reversing them can give different terminal states with identical symbol counts. Here an interval is summarized by its **whole state map**, whose possible values form a fixed finite set closed under chronological concatenation. The recorded prediction was to omit simultaneous deviations from local defaults and control both degree and coefficient mass. Random defaults make the guarantee independent of the word law used to freeze them. All algebraic operations in (2) preserve order.

[Martens et al., Theorems 9–10](https://proceedings.neurips.cc/paper/2013/file/7bb060764a818184ebb1cc0d43d382aa-Paper.pdf#page=8) require a pointwise margin, including on rare words. [Reinhart and De les Coves, Corollary 33](https://arxiv.org/pdf/2610.39731v1#page=29) concern efficient simulation and [Eq. (D.1)](https://arxiv.org/pdf/2610.39731v1#page=56) gives a particular terminal tilt used for learning. The decision here concerns fixed TV for a known law, with a subexponential width bound. It rules out a fixed-TV exponential width barrier across all the stated noncommuting updates without guaranteeing polynomial simulation. No pointwise, forward KL or rare stochastic guarantee follows.

I checked the local archive and primary references, and screened web and OpenAlex results under finite-state updates, hidden Markov conversion, probabilistic polynomials, matrix products and binary RBM approximation. No direct earlier statement surfaced. This bounded search leaves priority open, particularly for the elementary truncation step.

* [Lean](j20-mix-state-tilt.lean) proves the truncated ordered product identity in an arbitrary ring under the deviation count hypothesis, plus the integer unit penalty from one wrong entry. Pinned `--trust=0` reports only `propext`, `Quot.sound` and, for the finite sum, `Classical.choice`. All probability estimates, recursion over the tree, coefficient costs and the RBM conversion remain hand arguments.
* [Python](j20-mix-state-tilt.py) uses small arities with deliberately severe truncation to stress identities, without assuming the asymptotic failure rate there. Across 8,192 words and settings it detects 8,162 nonzero defects, including 392 with a correct root. Every zero defect gives the true root. It also checks all 512 words for singleton conditioning and 16 exact averages of random transition tapes.
* An initial control incorrectly applied the bounded-score degree cap $`2r^h`$ to the penalized score. With $`b=3,r=2,h=2`$ the latter reaches degree nine, above eight. The implemented tests separate the bounds. At $`b=2,r=1,h=3`$ the local penalty achieves the larger bound $`2br^{h-1}=4`$ exactly. The correction retains the $`b/r`$ factor in the proof.

Independent review of (1) remains open. Reopen on an earlier exact match, a failure of uniform local matching, or a discrepancy in the cost of realizing the squared checks. No extension is assumed.
