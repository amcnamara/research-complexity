# Learning arbitrary finite-rank laws from constant-length noisy restarts

RANK · `j20-rank-signed-reconstruction` · 21 December 2026 UTC · start `d3867940b`. Hand proof with finite and partial Lean controls. Independent review and priority open.

## Result

Fix positive integers $`r,q`$. Let $P$ be any law on one-sided sequences of $q$ letters with ordinary real Hankel rank at most $r$. This means that the table $`P(uv)`$ on all finite words has rank at most $r$, with probabilities consistent under summation over one further letter. No representation is supplied. Stationarity, spectral gaps, singular value bounds and finite positive realizability are unnecessary.

From independent restarts of length $`2r`$, corrupted by known independent uniform replacement at rate $`1/100`$, one can produce a reusable rational stochastic generator of length $n$ with whole-word TV error at most $`\varepsilon`$ with probability at least $`2/3`$. For $`n\ge1`$ and $`0\lt\varepsilon\lt1`$ the costs are
```math
 \begin{aligned}
 \text{records}&=O_{r,q}(n^{4r-2}/\varepsilon^2),\\[0pt]
 \text{persistent labels}&=O_r((n/\varepsilon)^{(r-1)/2}),\\[0pt]
 \text{bit work and description}&=\mathrm{poly}_{r,q}(n,1/\varepsilon).
 \end{aligned}
 \qquad (1)
```
Here the TV target is the **clean** law. The sampler uses position-dependent kernels with fresh local random bits. All information carried between positions is charged. Adding a position counter costs a factor at most $`n+1`$ in labels. No word needs to be read back. The training and deployment bounds include a strict polynomial bit implementation.

In fact length $`2r-1`$ suffices. The record exponent is sharp at fixed $r$, even for binary laws and any fixed record length at least $`2r-1`$, by [the alternating mixtures, (11)–(12)](j20-rank-noisy-learning.md#sharpness-and-statistical-cost) `d3867940b` for $`n\ge 2(2r-1)`$ and sufficiently small $`\varepsilon`$ depending only on $r$. Shorter records cannot work uniformly. These lower examples already have finite classical models. We do not claim the label exponent is sharp.

**Issue.** A uniform comparison between two genuine laws does not suffice to certify a learner searching signed matrices. Such matrices can agree extremely well on short words and even preserve mass at every length while producing enormous cancellation later. We screen their action on **all** input coordinates up to the requested horizon, then extrapolate in a norm adapted to that finite horizon. Global validity is never tested.

## Finite horizon certificate

Use column states, with products $`A_{ua}=A_a A_u`$ and $`A_e=I`$ at the empty word $e$. A signed candidate has dimension $`k\le r`$, initial column $x$, terminal row $f$ and word weights $`M(u)=f A_u x`$. For a tuple of matrices write
```math
 S_j(A)=\sum_{|u|=j}\sum_{i,l=1}^{k}|(A_u)_{il}|.
 \qquad (2)
```
These values are coordinate dependent. We search bounded coordinates, so the existence of **some** representation passing a gap test is what matters. For every candidate, at each $`1\le j\le n`$, require a test that accepts when $`S_j\le2r^2`$ and guarantees $`S_j\le5r^2`$ on acceptance.

### Why a good grid point passes

The true source has a representation on the real span of its future rows $`P(u\,\cdot)`$, with $`x=P`$, $f$ evaluation at the empty word and $`A_a`$ slicing by the next letter. In the norm
```math
 \|z\|=\sup_{h\ge0}\sum_{|v|=h}|z(v)|,\qquad
 \sum_a\|A_a z\|=\|z\|,
 \qquad (3)
```
all rows have finite norm by consistency and finite linear combination. The sums increase weakly to the supremum, giving the identity. Choose a basis maximizing absolute determinant in its unit ball relative to any provisional coordinates. Each basis vector and each dual coordinate functional has norm one by column replacement. Thus all entries of $`x,f,A_a`$ lie in $`[-1,1]`$ and each coordinate unit vector has norm one. The coordinate one-norm is at most $k$ times (3), and (3) is at most the coordinate one-norm. Applying (3) to each basis vector gives $`S_j\le k^2`$ for every $j$.

Round all entries to multiples of $`1/B`$ in $`[-1,1]`$. Each entry changes by at most $`1/B`$. The perturbations of the letter maps satisfy
```math
 \sum_a \|(\widehat A_a-A_a)z\|\le (qr^2/B)\|z\|
```
because each input coordinate has modulus at most $`\|z\|`$ and each output error can be summed over its coordinates. Thus for $`B\ge 2nqr^2`$ the rounded products have
```math
 S_j(\widehat A)\le r^2(1+qr^2/B)^j\le r^2 e^{1/2}\lt2r^2
 \quad (0\le j\le n).
 \qquad (4)
```
For every $`0\le h\le L=2r-1`$ the sum of absolute word errors at level $h$ is at most
```math
 (h+2)r^{h+1}q^h/B.
 \qquad (5)
```
Indeed expand each scalar as a sum over $`h+1`$ hidden indices. Each monomial is a product of $`h+2`$ entries bounded by one, so telescoping applies even to rounded endpoints. This is an existence argument. The learner enumerates every grid tuple in dimensions one through $r$ without computing the unknown basis.

### Polynomial verification of (2)

We use the [signed positive-part compiler](../information-dec20/i20-rank-repair.md#a-stochastic-path-with-a-last-sign) `e5d5f17d9`. For an explicit rational unit-mass signed train of fixed rank, its intermediate scalar $G$ satisfies $`V\le G\le (1+\xi)V`$ for any rational $`0\lt\xi\le1`$, where $V$ is the absolute sum of its word weights. Bit work is polynomial in the explicit train length, input bits and $`1/\xi`$. The rank in this use is fixed even though the entries and word sums can have large cancellations.

For each $j$ build **one** signed train of length $`j+2`$ and width $`k+1`$. Its first symbol selects a column $l$ and sign $`\sigma=\pm1`$, preparing $`\sigma e_l`$. The next $j$ letters apply the candidate matrices. The last symbol selects a row $i$, returning its coordinate. Add a disjoint all-dummy path of weight one in the extra dimension. Dummy actions have zero ordinary block, ordinary actions zero dummy block. Only the ordinary paths and this singleton can have nonzero weight. The signed sum is exactly one by opposite signs, and $`V=1+2S_j(A)`$. Take $`\xi=1`$. Accept this length if
```math
 G\le2(1+4r^2).
```
This accepts (4). Acceptance implies $`1+2S_j\le2+8r^2`$, giving the required bound. Zero matrices and identically zero actions need no separate division. The empty length already satisfies $`S_0=k`$. Failure at any length rejects the candidate.

## Extrapolation with invalid competitors

We use a consequence of [the weighted-basis proof, (3)–(9)](j20-rank-noisy-learning.md#a-weighted-basis-for-short-observations). On any real normed space of dimension at most $D$, let $`L_a`$ satisfy $`\sum_a\|L_a z\|\le\|z\|`$. For any initial vector $v$, linear functional $l$, and $`m\ge1`$,
```math
 \sum_{|u|=m}|l L_u v|
 \le (40Dm)^{D-1}\max_{0\le h\lt D}\sum_{|u|=h}|l L_u v|.
 \qquad (6)
```
For clarity, restrict to the span generated by $v$, with the zero case immediate. Normalize $v$ in the chosen norm. The greedy basis in that proof uses only contraction of signed letter sums, and its short expansions bound terminal coordinates by the maximum on the right. Each expansion term tests a short level against product signs. No consistency between levels is needed for this maximum. In the distance recurrence the sum of child residuals is at most the parent residual by the assumed contraction. The initial bound on the sum of node norms is likewise an inequality. These are the only uses of (3) of that proof. The final linear combination with the short maximum in place of its normalized TV term gives (6) on cancelling the initial normalization.

Apply this to the difference between the true tuple in the good coordinates and any accepted tuple. Let $`D=2r`$, let $`U_a`$ be their block diagonal sum and take the concatenated initials and subtracted terminal rows. In coordinate one-norm define
```math
 a_j(z)=\sum_{|u|=j}\|U_u z\|_1,\qquad
 H(z)=\sum_{j=0}^{n-1}a_j(z),\qquad C=6r^2 .
 \qquad (7)
```
The term $`a_0`$ makes $H$ a norm. For $`0\le j\le n`$, $`a_j(z)\le C\|z\|_1`$ by (2) for the two blocks. In particular $`a_n(z)\le C a_j(z)`$ for **every** earlier $j$ by splitting a word after $j$ letters and applying the action bound on the remaining length. Hence $`n a_n(z)\le C H(z)`$, and
```math
 \sum_a H(U_a z)=H(z)-a_0(z)+a_n(z)\le (1+C/n)H(z).
 \qquad (8)
```
This is why the test uses all intervening lengths. The learner need not compute $H$.

Divide the $`U_a`$ by $`1+C/n`$ and use (6). Scaling down does not enlarge any short error, and undoing the scaling up to time $n$ costs at most $`e^C\le 4^C`$. Write $`E_h=\sum_{|u|=h}|P(u)-M(u)|`$. Then
```math
 E_n\le A\max_{0\le h\le L} E_h,\qquad
 A=4^C(40Dn)^{D-1}.
 \qquad (9)
```
No signed candidate is assumed to preserve mass, be nonnegative or stay bounded beyond $n$.

## Choosing a train and emitting the clean law

Put $`s=\varepsilon/(48A)`$ and
```math
 B=\left\lceil\max\{2nqr^2,\ (L+2)r^{L+1}q^L/s\}\right\rceil .
```
Ignore any letters beyond $L$ in the restarted records. With $`W=(1-\tau)I+\tau U`$ for $`\tau=1/100`$ and uniform averaging matrix $U$, one has $`W^{-1}=(I-\tau U)/(1-\tau)`$ and its induced one-norm is at most two. For $`b=q^L`$, take $`\lceil3 b^3 4^L/s^2\rceil`$ records. The empirical noisy length-$L$ table is within absolute sum $`s/2^L`$ of its mean with probability at least $`2/3`$. Indeed each cell has variance at most one quarter divided by the sample count, so use tolerance $`s/(b2^L)`$ and a union bound. Apply the tensor inverse to the empirical table and marginalize onto each prefix length $0$ through $L$. On this event all resulting signed estimates have absolute error sum at most $s$ from the true tables.

Among grid points passing all the action tests minimize the maximum absolute error sum against these estimates over **all** short levels, including the empty word. A grid point passing the tests exists by (4), independently of the empirical table. On the stated event it fits the estimates to $`2s`$ by (5). The selected tuple therefore has $`\max_{h\le L}E_h\le3s`$, and (9) gives $`E_n\le\varepsilon/16`$.

Compute the signed mass $`m=f(\sum_a A_a)^n x`$ exactly. If $`m\le1/2`$ return a fixed default law. On the success event $`|1-m|\le E_n`$, so this case cannot occur. Normalize the terminal by $m$. At length $n$ the resulting signed table $`M'`$ has mass one and
```math
 \|M'-P_n\|_1\le (E_n+|1-m|)/m\le 4 E_n\le\varepsilon/4 .
 \qquad (10)
```
Apply [the unit-mass repair theorem](../information-dec20/i20-rank-repair.md) at tolerance $`\varepsilon/4`$. For any comparison law the theorem bounds output TV by the signed input's absolute error sum plus the tolerance. In this case it gives TV at most $`\varepsilon/2`$ and the label bound (1) since the train has width at most $r$. The repair tracks signs and conditions on the last sign offline. It incurs no extra factor of $n$ on the error in (10).

For strict bit cost, let $K$ be the maximum number of outgoing choices in a stochastic row, including the initial choice. Round the probabilities down to multiples of $`2^{-b_0}`$ and assign the remainder to a largest coordinate, with $`b_0=\lceil\log_2(2K(n+1)/\varepsilon)\rceil`$. The error per row in TV is at most $`K2^{-b_0}`$. Coupling equal histories until first disagreement costs at most $`\varepsilon/2`$ over all choices. Use fresh $`b_0`$ fair bits per choice. The support does not grow. The description of the stochastic tables, indexing them and holding a current label are all paid. The fit can be reused for independent draws. The TV bound concerns a single complete word law.

There are $`(2B+1)^{O_{r,q}(1)}`$ candidates and $n$ action checks per candidate. The finite-level matrices have polynomial bit length, including the exact mass and normalization by it. For example before normalization the length-$n$ products share a denominator dividing $`B^{n+2}`$ and the number of expanded terms is at most exponential in $n$ at fixed $`q,r`$. The repair calls on every candidate use explicit trains at fixed width. Hence all steps take polynomial bit work, including off the success event. A dyadic tolerance rounded down within a factor of two suffices, in addition to reading the requested tolerance. The result is a worst-case polynomial at fixed $`r,q`$, with potentially large exponents. There is no test of the global rank promise and no all-length positive realization guarantee.

## Why the certificate matters

Three letters suffice for a signed candidate that is consistent at every prefix and normalized at every length. Use
```math
 A_a=\mathrm{diag}(1/3,s_a),\quad (s_1,s_2,s_3)=(1,1,-1),
 \quad x=(1-\delta,\delta)^{\mathsf T},\quad f=(1,1)
```
with $`0\lt\delta\lt1`$. The matrices sum to identity. Against the true uniform iid law the absolute error sum at length $h$ lies between $`\delta(3^h-1)`$ and $`\delta(3^h+1)`$ by the triangle inequality. Thus the errors at fixed short lengths can be arbitrarily small while later variation explodes. All entries lie in the enumeration box. Yet $`S_j=1+3^j`$, independent of $`\delta`$, so the action test detects this growth. This rules out trusting an arbitrary accurate signed fit with mass checks alone. It does not rule out other selection methods.

## Prior work, scope and verification

[Denis, Esposito and Habrard, v1, pp. 1–2](https://arxiv.org/pdf/cs/0602062v1#page=2) study rational stochastic languages with iid samples of whole finite words from a distribution on the set of strings. Their identification-in-the-limit statement for the rational-coefficient class allows source-dependent convergence times. Our records have fixed prefix length, and each level of the source separately has mass one. The output need not identify a minimal automaton. [Fu, v1, Theorem 3.8](https://arxiv.org/pdf/2609.24235v1#page=13) analyzes relative TV evaluation using zonotopes for supplied distributions under Assumption 3.7. The absolute-sum and stochastic repair operations used here are the fixed-rank specialization developed locally at `e5d5f17d9`. The augmentation in (2) lets us reuse that calculation without a new norm oracle.

[Juba, v1, Definition 2 and Theorem 3](https://arxiv.org/pdf/0910.3713v1#page=2) considers KL learning of quantum generator laws from examples of the target length. [Belkin and Sinha, v1, Theorem 2.8](https://arxiv.org/pdf/1004.4864v1#page=9) concerns polynomial families and a joint neighborhood of parameters. As explained in the [earlier comparison](j20-timing-rank-stability-status.md) `077385f91`, this gives a route to qualitative sample bounds for fixed physical families. It does not by itself bound the action of intervening products of an invalid signed candidate. We use no assumption that globally valid signed tuples can be recognized as a compact semialgebraic family. The [public predictor result](j20-rank-context.md) uses an extra conditional sample and a public context with a moment bound, allowing inhomogeneous finite laws. Our result uses neither, but the bound on one common infinite Hankel matrix is crucial. The assumption is stronger than having separate rank bounds across splits of a single finite table.

**Exposure and status.** I knew the preceding weighted proof `d3867940b`, the signed repair compiler, and the supervisor's finite-horizon action suggestion before the test. The sum over intervening levels in (7) and action test were recorded before finite validation. The reduction to unit-mass tables made a separate action-norm transfer unnecessary. The proposed contribution is the uniform reconstruction result (1) at the sharp sample order for arbitrary bounded ordinary rank. The argument depends on the hand proofs of the weighted basis and signed repair. Independent verification and priority remain open. The search is polynomial for fixed rank and alphabet, with no claim of practicality. It leaves reconstruction of a single exact all-length generator and uniform efficiency as rank grows open.

Run `python3.13 -B metrics/information-dec20b/j20-rank-signed-reconstruction.py`. [Rational controls](j20-rank-signed-reconstruction.py) import the repair code, including the intermediate $G$. They check that the three-letter example with $`\delta=2^{-160}`$ passes the first action test but fails the third, despite absolute error below $`2^{-150}`$ through five letters. At length 160 the absolute error exceeds $`2^{90}`$. Additional tests run the action certificate and repair on rank-one signed rows $`(1,t,-t)`$ with $`t=2^{-14},2^{-128}`$, totaling 120 positions. Another 72 comparisons check the averaged bound and rescaling. These tests exercise the main subroutines without enumerating the full training grid.

[Lean](j20-rank-signed-reconstruction.lean) checks the finite averaging and shift in (8), the gap in the action test and the normalization in (10). Run Lean 4.19.0 with the repository Mathlib path and `--trust=0 -DwarningAsError=true`. All four `#print axioms` reports use standard axioms. The action-to-level comparison, reduction to the weighted basis, statistical guarantee and algorithmic costs are hand arguments.
