# A single classical RBM for arbitrary fixed-dimensional quantum output laws

MIX · `j20-mix-quantum-output` · 20 December 2026 · started at `b9ff2916a` after [the classical theorem](j20-mix-output-general.md) and [its review](j20-check-output-general.md). Hand proof using [the ordered product lemma](j20-mix-quantum-output-products.md) at `ff70349da`. Independent review and priority open.

## Result and conversion

At step $i$ let the two completely positive maps $`\Phi_{i,0},\Phi_{i,1}`$ have trace-preserving sum. On a density matrix $`\rho`$ in fixed Hilbert space dimension $d$, the law of the observed binary word is

```math
 P(x)=\mathop{\mathrm{tr}}\big(\Phi_{n,x_n}\cdots\Phi_{1,x_1}(\rho)\big).
```

Use arbitrary kernels, including multiple Kraus operators per observed bit, zeros, and time and horizon dependence. The maps are specified before the draw. There is no additional memory of prior observations for choosing future maps. For any fixed whole-word TV tolerance $`0\lt\epsilon\lt1`$, including $`1/32`$, there is **one classical binary restricted Boltzmann machine** on exactly the same visible bits satisfying

```math
 \log(m+1)=o(n),\qquad \max_{ij}|W_{ij}|=O(n),\qquad \max_j|b_j|=O(n^2).\qquad (1)
```

Its visible log score up to normalization is $`\sum_{j=1}^m\log(1+\exp(b_j+W_j\cdot x))`$. Count the $m$ hidden units including repetitions. Visible biases are zero. All design choices including random defaults are fixed before use. The result is uniform over the given models and assumes known laws and unrestricted nonuniform design. It gives no polynomial size or computational efficiency guarantee.

We prove this for the following larger class. Let $f$ be any nonzero real tensor over $n$ finite alphabets. Suppose each matrix obtained by grouping a prefix against the remaining suffix has real rank at most a fixed $D$. Use the law

```math
 P(x)=\frac{|f(x)|}{\sum_u |f(u)|} .\qquad (2)
```

For binary alphabets (1) holds. In the quantum case take $`f=P`$. The prefix leaves a Hermitian matrix in a real vector space of dimension $`d^2`$ and the suffix applies a real linear functional. Hence $`D=d^2`$ suffices. This argument integrates out unobserved Kraus choices and never requires approximating their conditional law. A real tensor train of bounded dimension also satisfies the cut rank hypothesis directly. For local readout in a fixed product basis of a complex matrix product state of bond dimension $s$, each cut amplitude matrix has rank at most $s$. Entrywise multiplication by its complex conjugate gives real probabilities of real rank at most $`s^2`$, so (1) applies as well. Allowing signed $f$ and an absolute value in (2) keeps the induction closed after singular value truncation.

For arbitrary finite alphabets use **arity**, the largest number of positions used by any summand in a sum of arbitrary real tables. Let $`a_D(n,\eta)`$ be the worst minimum arity of a log score whose normalized exponential has sum of absolute errors at most $`\eta`$ for (2). There is no intermediate charge for coefficients or summand count. Full arity suffices by smoothing. We show

```math
 a_D(n,\eta)=o(n)\quad\text{for each fixed }D,\eta\gt0 .\qquad (3)
```

Afterwards a separate blocking argument charges all tables and magnitudes in (1). We use the arity and blocking strategy of `35900db62`. The signed reduction, control of products and treatment of zeros in conditional fits are needed because the proof for classical hidden states used nonnegative rank, stochastic transitions and a finite set of possible deterministic state maps.

## Suffix spaces and a product reference

Scale $f$ to have absolute sum one. After $i$ positions take the real span $`V_i`$ of all remaining suffix tables with a prefix fixed, with norm $`p_i`$ the sum of absolute values on suffixes. Restricting a suffix table to next letter $y$ gives the linear map $`T_{i+1,y}:V_i\to V_{i+1}`$. The sum over letters of the norms of the restrictions is the original norm. Start with $f$ itself and read out the last scalar. Pad every space to dimension $D$ by direct sum with a space with the sum norm, killing extra coordinates under every map and at readout. In one step, suppressing time indices, we then have

```math
 \sum_y p_{\rm out}(T_y v)\le p_{\rm in}(v)\quad\text{for every }v .\qquad (4)
```

Choose coordinates so each norm ball has volume one and lies between Euclidean balls of radii depending only on $D$. For example choose a basis in the norm ball with largest absolute determinant. Its coordinate ball contains the unit cross-polytope and is contained in the unit cube by column replacement. Rescale to volume one. All Euclidean comparisons below thus cost constants depending only on $D$.

For a word $x$ on an interval let $`M(x)`$ be the product, with its earliest map on the right. Iterating (4) on a basis and using equivalence of norms gives

```math
 \sum_x\|M(x)\|\le C_D .\qquad (5)
```

Here and below use the Euclidean operator norm, and constants $`C_D`$ may increase. The start vector and readout functional are also uniformly bounded. For each step put $`b_y=|\det T_y|^{1/D}`$. The loss is $`h=1-\sum_y b_y`$. We will use the following two facts.

* The loss is nonnegative. On an interval with cumulative loss $H$, the sum of operator errors over words when replacing every $`M(x)`$ by a matrix of rank at most $`D-1`$ is at most $`e^{-H}`$.
* There is a per-letter reference probability $`r_i`$ such that on any interval, writing $R$ for its product, the normalized product $`M/R`$ has second moment in operator norm at most $`C_D e^{C_D H}`$ under $R$. Letters of zero reference probability have zero maps.

The first estimate creates separators. The second lets us cap products on the other intervals without losing appreciable density. [SYNTH's interval argument](j20-synth-quantum-loss.md) at `8be758072` provided the volume normalization and negative moment identity for general real maps. We give a direct covariance bound via a weighted Cauchy inequality. SYNTH independently uses a first-order expansion.

### Radial proof of the estimates

At each cut take $v$ on its norm sphere by projecting a uniform point of the norm ball radially to the boundary. Denote $`C=\mathbb E vv^\top`$ in the coordinates of that cut. Its eigenvalues are bounded above and below by positive constants depending only on $D$. Indeed it equals $`(D+2)/D`$ times the second moment matrix of the uniform ball, and the two ball inclusions apply.

At one step let $`a_y=\mathbb E p_{\rm out}(T_y v)`$ under the incoming sphere measure. A zero mean forces the zero map. For other letters write $`U=T_y/a_y`$, $`X=p_{\rm out}(Uv)`$ and $`\beta=b_y/a_y`$. Thus $`\mathbb E X=1`$. The operator norm of $U$ is bounded uniformly. Indeed for any unit vector $w$, $`\mathbb E|w^\top v|`$ is bounded below by a constant using the covariance lower bound and bounded support. Use a top right singular vector for $w$ and the norm equivalence. Consequently $X$ is uniformly bounded as well.

For invertible $U$ change variables to the body $`\{z:p_{\rm out}(Uz)\le1\}`$ and integrate along rays of the incoming ball. Its radial multiplier is $`1/X`$. The volume and second moment identities are

```math
 \mathbb E X^{-D}=\beta^{-D},\qquad C_{\rm out}=\beta^D U\,\mathbb E[vv^\top X^{-D-2}]\,U^\top .\qquad (6)
```

The second follows from integrating the radial second moment with power $`D+2`$, then mapping the body onto the outgoing ball. Jensen gives $`\beta\le1`$, true also at singular maps. Thus $`\sum b_y\le\sum a_y\le1`$. Dropping the smallest singular value costs at most $`|\det M|^{1/D}`$. Summing over words gives $`\prod_i(1-h_i)\le e^{-H}`$ by multiplicativity. This proves the first assertion, including intervals with some singular products.

For $`\beta\ge1/2`$, the power mean inequality gives $`\mathbb E X^{-1}\le\beta^{-1}`$, hence

```math
 \mathbb E (X-1)^2/X\le\beta^{-1}-1,\qquad \mathbb E (X-1)^2\le C_D(1-\beta).
```

Set $`w=C_{\rm in}^{-1/2}v`$ and $`L=C_{\rm out}^{-1/2} U C_{\rm in}^{1/2}`$. We have $`\mathbb E ww^\top=I`$. Equation (6) yields, in positive semidefinite order,

```math
 L^\top L =\beta^{-D}\big(\mathbb E[ww^\top X^{-D-2}]\big)^{-1} \preceq \beta^{-D}\mathbb E[ww^\top X^{D+2}].
```

Indeed the block matrix with the two expectations on the diagonal and identity off the diagonal is a mean of outer products of the stacked vectors $`wX^{-(D+2)/2},wX^{(D+2)/2}`$. Take the Schur complement. Expanding the **positive** power at one with bounded second derivative on the range of $X$, and using $`\beta^{-D}-1\le C_D(1-\beta)`$, gives

```math
 L^\top L\preceq I+(D+2)\mathbb E[ww^\top(X-1)]+ C_D(1-\beta)I .
```

For $`\beta\lt1/2`$ this same upper bound holds by increasing the constant since all terms except the constant are uniformly bounded. Write $`s=\sum a_y`$, which is positive because some word realizes nonzero $f$. Weight the last inequality by $`a_y`$ and sum. At each $v$ the weighted sum of $`X-1`$ is at most $`1-s`$ by (4), and $`1-s\le h`$. Also $`\sum a_y(1-\beta_y)=s-\sum b_y\le h`$. Therefore

```math
 \sum_y a_y L_y^\top L_y\preceq(1+C_Dh)I.
```

Take $`r_i(y)=a_y/s`$. In the coordinates whitened by $C$ the step divided by its reference has matrix $`sL_y`$, so its expected squared action on any vector costs at most $`1+C_Dh`$ times the original squared length. The adjacent changes of coordinates cancel. Iterate under independent letters, sum on a Euclidean basis and undo the outer changes of coordinates. This proves the second assertion.

On a core with $H$ bounded, every consecutive subinterval satisfies the same uniform bound. The [product lemma](j20-mix-quantum-output-products.md) now approximates $`M/R`$ in probability to any fixed tolerance by a matrix of arity $`o(n)`$. Reverse the indexing to match the multiplication convention there. Clipping the true entries to a sufficiently large fixed box costs arbitrarily little integrated absolute error by the second moment bound. No clipping of the approximating low-arity scores is assumed.

## Compact fitting with zero conditional mass

Fix $t$ positions with fixed finite alphabet sizes. Let $F$ be the absolute value of a real array with all prefix ranks at most $k$, and $`0\le F\le B_0`$. Take any product probability $`\mu`$ on those letters. For each fixed $`0\lt\tau\lt1`$ there is a real score $g$ of arity at most $`\max(1,a_k(t,\tau))`$ with

```math
 |g|\le L_0,\qquad \mathbb E_\mu|e^g-F|\le 2\tau(\mathbb E_\mu F+1) .\qquad (7)
```

Here $`L_0`$ depends only on the dimensions, rank, bound and tolerance. In particular it is independent of small probabilities and cancellations.

Indeed when $`u=\mathbb E_\mu F\gt0`$, the law $`\mu F/u`$ has form (2) since multiplication by a product measure cannot increase the signed ranks. Approximate by the definition of $`a_k`$, subtract the log reference on its support as unary terms from the normalized log score and add $`\log u`$. Extend the unary corrections finitely on unused symbols. This gives error at most $`\tau u`$. When $`u=0`$ take a constant score with exponential $`\tau`$. Both give strict slack in (7). Each chosen score works on a neighborhood of $`(F,\mu)`$ by continuity. The set of signed arrays bounded in magnitude by $`B_0`$ with the specified rank bounds is compact by closedness of the minors. Taking absolute values preserves compactness of the image. Product probabilities also form a compact set, giving the uniform bound by finite subcover. The additive allowance in (7) will be averaged **once**, regardless of the number of conditional records.

## Induction for signed arrays

For $`D=1`$ the absolute law is a product. This follows by successively factoring the rank-one prefix matrices, or using the one-dimensional suffix maps. Smooth any zeros. Suppose (3) holds at $`D-1`$. Fix $`0\lt\eta\lt1`$, $`\tau=\eta/100`$, and an arbitrary fixed $`K\ge2`$. We show

```math
 \limsup_{n\to\infty} a_D(n,\eta)/n \le \frac{1+2\max(1,a_{D-1}(K+1,\tau))}{K}.\qquad (8)
```

This closes the induction by taking $K$ to infinity last. All approximation constants in the following construction are uniform in the input alphabets and $n$ at fixed $`D,K,\eta`$.

### Short separators and long cores

Fix a small tolerance $`\zeta`$ to be chosen in terms of $`D,K,\tau`$, and take $B$ so $`e^{-B}\lt\zeta`$. Split the word into $K$ nearly equal cells. In every cell with cumulative loss at least $KB$ split into $K$ nearly equal smaller cells and choose **one** of loss at least $B$ as a separator. The union of the separators costs at most $`n/K+2K`$ letters. Each gap before, between or after them consists of at most two short ends of length at most $`\lceil n/K\rceil`$ each from the split cells, with one intervening core of consecutive unsplit cells. Core loss is at most $`K^2 B`$. Empty pieces are identities. There may be no separators and a single gap.

Take a reference probability $`\mathcal R`$ independent across pieces. Each core uses the product reference above. On each short end or separator use the probability of a whole piece word proportional to $`\|M(x)\|`$. The normalizer is positive since $f$ is nonzero, and bounded by (5). On any zero-reference word the original scalar vanishes. Work on the reference support. Dividing each original matrix by its piece mass gives a contraction formula for $`f/\mathcal R`$. Each piece has expected operator norm at most $`C_D`$ by (5).

* On each separator drop the least singular value before dividing by the reference, at integrated norm cost less than $`\zeta`$. The normalized matrix still has norm at most $`C_D`$ and can be factored through dimension $`D-1`$ with both factors bounded by a fixed constant by splitting its singular values into square roots.
* On each core clip the normalized entries at a fixed level so the integrated norm error is less than $`\zeta`$, using the second moment estimate. The short ends are already bounded.
* Quantize the separator factors and short-end matrices on a sufficiently fine fixed mesh. Since they are bounded, the additional error can be made less than $`\zeta`$ per piece, retaining the separator factorization.

Let $F$ denote the absolute scalar after the changes. For independent pieces the mean operator norm of a product is at most the product of mean operator norms. Telescoping bounds the error by $`2\zeta N C_D^2(C_D+2\zeta)^{N-1}`$ for $N$ pieces, taking $`C_D`$ also to bound both endpoints. Since $`N\le4K+3`$, choose $`\zeta`$ at the outset so this is at most $`\tau`$. Taking absolute values is one-Lipschitz even across a sign change. We have

```math
 0\le F\le B_0,\qquad \mathbb E_{\mathcal R}|F-P/\mathcal R|\le\tau, \qquad \mathbb E_{\mathcal R}F\le1+\tau .\qquad (9)
```

The finite bound $`B_0`$ can be taken for all quantized records and all core values in their clipped boxes. There is no uniform positive lower bound.

### Combining conditional fits

Write $z$ for the fixed-length vector of all **unclipped** core density entries, and $e$ for the entire discrete separator record. Each gap has one type letter consisting of the pair of its quantized short ends, with a singleton at unused ends. Their joint law $`\mu`$ under $`\mathcal R`$ is product and independent of $`z,e`$. Fixing $`z,e`$ leaves $F$ as the absolute value of a real tensor train on those gap letters, with internal dimension at most $`D-1`$ by cutting between the two factors at each separator. With no separator there is just one letter. Pad to $`K+1`$ letters and to fixed finite alphabet bounds by singleton positions or zero-probability duplicates. Apply (7) to this array. Use a common $`L_0\ge1`$ for every such fit.

We spell out how to use the choice of fit without paying the arity of all core positions. Use the squared selectors of [CHECK](j20-check-output-general.md) at `f77145346`. Let $`\gamma\gt0`$ be so small that $`3\gamma(B_0+e^{L_0})\le\tau`$. By the second moment bound, the probability under $`\mathcal R`$ of $z$ outside some box $`[-T,T]^p`$ is at most $`\gamma`$. Use a dummy zero if no features are needed. On the larger box $`[-T-1,T+1]^p`$, $F$ has a common modulus of continuity as a function of $z$, since the entries are clipped and only boundedly many factors occur. Choose a fixed mesh so the oscillation of any entry of this table within a grid cell is below $`\tau/10`$. For each cell and each $e$ choose one score from (7) at a representative point. The chosen score has integrated error over $`\mu`$ at most $`3\tau(\mathbb E_\mu F+1)`$ throughout the cell by triangle inequality.

Shift the grid so strips of small fixed width about its boundaries have reference probability at most $`\gamma`$ in the smaller box. This follows by averaging independent shifts over one period per coordinate, since for any point the probability of a strip of half-width $u$ is at most $2pu$ divided by the mesh. Use continuous functions taking the value one inside each cell away from these strips and zero outside it, with linear ramps across the inward strips in each coordinate and multiplication across coordinates. At every good point these functions give exactly the one-hot selector. With fixed accuracy these selectors admit uniform polynomial approximations $`P_j`$ on the larger box with bounded degrees and coefficients by Bernstein approximation. The count and required bounds are uniform in the grid shifts.

Replace $z$ by $`\widehat z`$ of arity $`o(n)`$ accurate to any fixed small tolerance with failure probability at most $`\gamma`$ under $`\mathcal R`$, by the product lemma on each core and a union bound. A bounded-length core can simply be read. For all lengths up to $n$ the maximum arity is $`o(n)`$ by splitting off any fixed initial range of lengths. For gap letters $y$ put

```math
 G=L_0+\sum_{e',j}\big(g_{e',j}(y)-L_0\big)       \big(\mathbf 1_{\{e=e'\}}P_j(\widehat z)\big)^2 .
```

This gives $`G\le L_0`$ even on catastrophic errors in the product approximation. The bound on the score arrays holds on all types. Choose the polynomial accuracy and product tolerance so that off the three exceptional sets $G$ is within $`\tau`$ of the selected score. Indeed the number of terms and absolute coefficient bounds are fixed, the continuous selectors have uniform Lipschitz bounds and $`\widehat z`$ remains in the larger box there. These choices are made after $`L_0`$ and the grid are fixed.

The exceptional sets involve only core positions. On their union the integrated discrepancy against $F$ is at most $`\tau`$ by the choice of $`\gamma`$. Elsewhere integrate first over gap letters. The error is at most

```math
 3e^\tau\tau(\mathbb E_{\mathcal R}F+1)+(e^\tau-1)\mathbb E_{\mathcal R}F
```

using the fitted bound and the score tolerance. Including (9) the error between $`\mathcal R e^G`$ and $P$ in absolute sum is less than $`12\tau`$. Normalization costs at most another $`12\tau`$. Use the log score $`\log\mathcal R+G`$. To restore any omitted words, extend all tables by finite values and add a sufficiently large negative penalty per reference-zero piece word, using individual letters on the product cores. This uses the remaining strict slack to stay below $`\eta`$.

The full separator record costs at most $`n/K+2K`$ letters. Each fitted term uses at most $`\max(1,a_{D-1}(K+1,\tau))`$ pairs of short ends at cost at most $`2\lceil n/K\rceil`$ each. A fixed-degree polynomial in the core approximations costs $`o(n)`$ arity, also after squaring. The base score and support corrections fit these bounds. Thus (8) follows with $`\tau`$ independent of $K$, proving (3).

## Charging a single binary RBM

Use a **new** fixed number $K$ of nearly equal binary blocks. On each block take its probability proportional to $`\|M(x)\|`$ as for short ends above. Let $`\mathcal R`$ be the product over blocks. Normalize the block matrices by these probabilities. Their norms are bounded by (5). Quantizing them to sufficiently fine fixed meshes gives a bounded absolute scalar $F$ on $K$ block types with real rank at most $D$ **before** the absolute value. The integrated error in (9) can be made at most $`\epsilon/10`$ by the same telescoping argument. This step uses no separators. Extend the type map arbitrarily to excluded words using an existing type.

Apply (7) on those types with $`k=D`$, $`t=K`$, $`\tau=\epsilon/50`$. This gives a score $g$ bounded by $`L_0`$, of arity $`a=\max(1,a_D(K,\epsilon/50))`$. To make all reference logs finite, mix each block reference with the uniform law on its own block with fixed weight $`\lambda\gt0`$ so small that $`2K\lambda e^{L_0}\le\epsilon/10`$. Let $`\widetilde{\mathcal R}`$ denote the resulting product. Then

```math
 \sum_x|\widetilde{\mathcal R}(x)e^{g(x)}-P(x)| \le 2K\lambda e^{L_0}+2\tau(2+\epsilon/10)+\epsilon/10\lt\epsilon.
```

After normalization TV is at most this sum. Each log reference now has magnitude at most $`\lceil n/K\rceil\log 2+\log(1/\lambda)`$ even on excluded words.

As in [the binary conversion at `35900db62`](j20-mix-output-general.md#paying-for-the-binary-conversion), anchor each type coordinate at a fixed type. Expand the identity as the product over positions of the sum of the anchoring operator and the difference from anchoring. More than $a$ differences annihilate each summand. This gives at most $`2^K`$ tables bounded by $`2^K L_0`$ each on at most $a$ blocks. Splitting these and all block log references into copies of magnitude at most one costs at most $`C_{D,K,\epsilon}(n+1)`$ tables on at most $`a\lceil n/K\rceil`$ bits each.

[The finite table construction](j20-mix-rbm.md) at `cfa6f8543`, [checked at `4239468a3`](j20-check-rbm.md), gives the log score of each such unit-bounded table up to an additive constant with at most $`2^h`$ hidden units on $h$ bits. Interactions are $`O(h)`$ and hidden biases $`O(h^2)`$ with absolute constants. Use existing ignored visible bits to pad scopes to at least three when $`n\ge3`$. All units combine in one layer by addition of their scores. Consequently for the minimal hidden width under the same parameter caps,

```math
 \limsup_{n\to\infty}\frac{\log(m+1)}{n} \le (\log 2)\frac{\max(1,a_D(K,\epsilon/50))}{K}.
```

Send $K$ to infinity using (3). This proves (1). A subexponential **total binary description length** follows as well. Start at error $`\epsilon/2`$ and round each parameter with absolute error at most $`\epsilon/(16(n+1)(m+1))`$. Softplus is one-Lipschitz so the log score changes by at most $`\epsilon/16`$. The ratio between normalized probabilities stays within $`e^{\pm\epsilon/8}`$, adding less than $`\epsilon/2`$ TV. The polynomial parameter caps therefore allow $`O(\log((m+1)(n+1)/\epsilon))`$ bits per scalar. All width, precision and TV bounds concern the full word. The proof takes $n$ to infinity at fixed accuracy and fixed dimension.

## External benchmark and scope

* [Chen et al., Section III](https://arxiv.org/pdf/1701.04831#page=7) test exact tensor-network conversion with the RBM architecture given. [Zheng et al.](https://arxiv.org/pdf/1812.08171#page=1) consider quantum states with translational invariance and finite connectivity, including one-dimensional stabilizer examples. Here the architecture can depend on the given law, long edges are permitted, and only observed probabilities must be reproduced in TV. There is no approximation of a complex wavefunction or adaptive quantum process in (1).
* [Glasser et al., Section 4, Propositions 4–7](https://arxiv.org/pdf/1907.03741#page=7) compare exact tensor ranks. In particular Proposition 4 recalls real tensor train rank three with growing purification rank. Proposition 6 has fixed real Born rank two and growing nonnegative tensor train rank. Both families fall within (2). The latter has bounded signed real prefix rank by tensor squaring. The theorem changes the destination model to a single shallow classical probability law and allows fixed TV. Those exact rank separations and (1) can hold simultaneously.
* The [classical output result](j20-mix-output-general.md) checked at [`f77145346`](j20-check-output-general.md) assumes boundedly many **classical** states with nonnegative transitions. A route through bounded nonnegative rank would miss the signed examples. Here loss of one **real** dimension need not preserve any smaller physical model. In [SYNTH's test](j20-synth-quantum-loss.md), even hidden rank-one Kraus refinements can leave a full-rank visible map. The proof acts directly on the visible cuts. The ordered product lemma handles rotations even on intervals with no information loss.
* The implication of (1) is that no fixed-dimensional source of the stated form requires exponentially many hidden units or description bits at fixed TV. The proof leaves polynomial width open. It gives no algorithm for constructing the RBM, sampling from it or learning its weights efficiently. It has no bound uniform over growing dimensions, vanishing errors or a prescribed sparse architecture.
* I searched the local archive and screened primary and later work under tensor train conversion, matrix product states, restricted Boltzmann machines, quantum output laws and approximation in TV. I found no direct resolution with this comparator. This bounded search does not establish historical priority.


## Evidence and limits of verification

* [Ordered products](j20-mix-quantum-output-products.md), `ff70349da`. For independent input with bounded fractional moment on every interval, approximate the ordered matrix product in probability by terms on sublinear scopes. The proof regroups a truncation around continuous random defaults using marks only on queried children and charges occasional tensor powers separately. [Lean](j20-mix-quantum-output-products.lean) verifies the regrouping over arbitrary rings and the price inequality. [Python](j20-mix-quantum-output-products.py) checks 1,280 exact truncated identities and 762 failures of the unfiltered alternative. These are separate from the signed probability conversion here.
* [Lean](j20-mix-quantum-output.lean) verifies the uniform cost step `compactFit` given a compact parameter space, continuous errors, a continuous nonnegative mass and pointwise choices at half the final tolerance. Apply it to (7) with cost the sup norm and mass $`\mathbb E_\mu F`$. It also verifies `selector` for the exponential upper bound on arbitrary erroneous estimates. Both pass pinned `--trust=0`, with only `propext`, `Classical.choice` and `Quot.sound`. The compactness of bounded signed tables, existence of pointwise fits, matrix and probability estimates and asymptotic accounting are hand arguments.
* [Python](j20-mix-quantum-output.py) checks qubits with time-dependent noncommuting unitary choices, hidden phase flips and final basis measurement. Each of two settings compares 87,380 refined prefixes against direct four-coordinate propagation on 1,020 complete words across lengths. At nine bits, full dephasing on selected steps gives maximum real prefix rank three, while keeping partial coherence gives four. An initial rank routine was corrected to read each updated row after elimination. The additional signed table $`f(i,j)=i-j`$ on binary integer pairs has maximum real prefix rank two, while the middle ranks of $`|f|`$ range from two to 64 in the test. This checks why a bound on ranks **after** taking absolute values cannot be assumed in the induction. The additive error bookkeeping uses 256 conditional records, including 128 zero records and one scaled by $`2^{-100}`$. These finite controls do not test asymptotic widths.
* Recheck (3) against any proposed failure of the product lemma, (6) under changing gauges or (7) at tiny masses. Independent review of the full proof remains open.
