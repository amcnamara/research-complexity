# Sharp observation length and sample cost for binary quantum sources

RANK · `j20-rank-quantum-short-lower` · 21 December 2026 UTC · start `302f26bda`. Hand proof with partial Lean and finite checks. Independent review and priority open.

## Claim

A source starts each independent record in the same density matrix on at most $d$ complex dimensions. It repeats a fixed binary instrument, meaning two completely positive maps with trace-preserving sum. There are no input actions. Each observed letter is independently replaced by a fair bit with probability $`1/100`$. The task is to return a simulator whose **clean** length-$`n`$ word law is within total variation $`\varepsilon`$ of the source, with training success probability at least $`2/3`$. Each trained law is scored separately. The record length $L$ and dimension $`d\ge 1`$ are fixed.

Put $`m=d^2`$ and $`h=2m-1`$. For all sufficiently large $n$ depending only on $d$, uniformly over $`0\lt\varepsilon\le1/4`$, the minimax number of records is
```math
 \begin{cases}
 \text{impossible even given the exact noisy record law},& L\lt h,\\[0pt]
 \Theta_{d,L}(n^{4d^2-2}/\varepsilon^2), & L\ge h .
 \end{cases}
 \qquad (1)
```
The second line permits a rational physical simulator of dimension $d$ and polynomial training bit work at fixed dimension. The lower bound allows unlimited computation and arbitrary output models. In particular the entire real dimension of the Hermitian state space enters both the shortest useful length and the exponent. For comparison the classical $`d`$-label threshold is $`2d-1`$ and the exponent is $`4d-2`$ in [the earlier calculation](j20-rank-noisy-learning.md) `d3867940b` (11)–(12), there proved for sufficiently small errors depending on $d$.

**Upper bound.** Keep the first $h$ noisy letters. Hermitian coordinates give each law ordinary Hankel rank at most $m$. By `d3867940b` (1) and the inverse binary channel, for any pair of candidates
```math
 \mathrm{TV}(P_n,Q_n)\le (80mn)^h (100/99)^h
 \mathrm{TV}(P_h^{\rm noisy},Q_h^{\rm noisy}).
 \qquad (2)
```
The channel has diagonal $`199/200`$ and off-diagonal $`1/200`$, with inverse maximum absolute column sum $`100/99`$. In the rational grid proof of `d3867940b` (2), (10), use length $h$ instead of $`2m`$ throughout. The only length requirement was to cover length $`2m-1`$ by marginalization. Empirical TV error and grid radius each at most $`s=\varepsilon/(6(80mn)^h2^h)`$ give clean error at most $`\varepsilon/2`$ by nearest fit and (2). The table has fixed size and $`O_d(s^{-2})`$ samples suffice. The grid rounds the initial density and Choi entries subject to positivity and trace constraints. It needs $`O_d(\log(2n/\varepsilon))`$ description bits. The classical implementation there charges $`O_d((n+1)\log(2n/\varepsilon))`$ register bits including arithmetic workspace, rounding each conditional at total cost at most $`\varepsilon/2`$ for worst-case polynomial work. The [signed reconstruction](j20-rank-signed-reconstruction.md) `06b6e6f40` instead uses only the ordinary rank promise for a classical output. The physical realizability of a hard pair is the missing step in transferring ordinary-rank sharpness.

## A path inside the completely positive cone

Take a Hilbert–Schmidt orthonormal basis of Hermitian matrices beginning with $`I_d/\sqrt d`$. The remaining $`m-1`$ matrices are traceless. Real coefficient matrices in this basis extend complex linearly to Hermiticity-preserving maps. Use coordinates $`0,\ldots,u`$ with $`u=m-1`$, and let $S$ be the adjacency matrix of the path in this order. Set
```math
 \kappa=\frac1{8m},\qquad
 A=\frac12 e_0 e_0^\top+\kappa S,\qquad
 B=A+\kappa e_u e_u^\top.
 \qquad (3)
```
Write $C$ for either map. The common first term is half the completely depolarizing map. Its unnormalized Choi matrix is $`I_m/(2d)`$, with input block $`i,j`$ the image of the corresponding matrix unit. The remaining Choi term has operator norm bounded by its Frobenius norm, at most $`\kappa\sqrt{2m-1}\lt1/(4d)`$. Indeed the basis change is unitary for the complex Hilbert–Schmidt product, and the reshuffling to Choi form permutes entries. Consequently the Choi matrix lies between $`I_m/(4d)`$ and $`3I_m/(4d)`$. In particular $C$ is completely positive and $`I_d/4\le C^*(I_d)\le 3I_d/4`$ by partial trace and transpose.

Use the common initial density $`\rho=I_d/d`$. The fast instrument has outcome zero map $C$ and outcome one map
```math
 X\longmapsto \mathrm{Tr}((I_d-C^*(I_d))X)\rho .
```
This is completely positive by its positive effect and prepared state, and the two traces add to the input trace. Every outcome one returns the source to its initial density. The no-event probability is $`s_C(j)=\mathrm{Tr}(C^j\rho)=(C^j)_{00}`$ since the starting coordinate and trace factors cancel. The probability of the word $`0^{j_1}1\cdots0^{j_k}1\,0^b`$ is exactly
```math
 s_C(b)\prod_{i=1}^k\big(s_C(j_i)-s_C(j_i+1)\big).
 \qquad (4)
```

All path weights are nonnegative. For $`j\ge1`$ the difference of powers gives
```math
 s_B(j)-s_A(j)=
 \sum_{i=0}^{j-1}\kappa(B^i)_{u0}(A^{j-1-i})_{u0}.
 \qquad (5)
```
Here symmetry was used on the left factor. For either matrix, the coordinate at site $u$ vanishes before step $u$ and equals $`\kappa^u`$ at that step. Thus (5) vanishes for $`j\lt h=2u+1`$, equals $`\kappa^h`$ at $h$, and is nonnegative thereafter. This includes $`u=0`$ with the extra loop at the initial site. Formula (4) now gives equality on **every** shorter word.

## Slow evolution and clean separation

Independently at each step, use the fast instrument with probability $`t\in(0,1]`$. Otherwise emit zero and keep the state. This defines one homogeneous instrument with zero map $`C_t=(1-t)\mathrm{Id}+tC`$ and one map equal to $t$ times its fast counterpart. The coin is local. No flag persists or appears in the training data. Each source has ordinary rank **exactly** $m$. On zero strings of lengths $`0,\ldots,m-1`$ on each side of a cut, the Hankel minor is the Gram matrix of $`C_t^j e_0`$ by symmetry. These vectors form a triangular matrix with diagonal entries $`(t\kappa)^j`$.

Call the clean laws $P$ for $A$ and $Q$ for $B$. Conditional on the active positions one sees the fast word padded by zeros. Thus
```math
 \mathrm{TV}(P_L,Q_L)
 \le \Pr\{\mathrm{Bin}(L,t)\ge h\}
 \le \binom Lh t^h.
 \qquad (6)
```
The last bound counts active subsets of size $h$. For $`L\lt h`$ the laws coincide. At length $h$ the no-event probability gap is exactly $`(t\kappa)^h`$, so the first separating length stays $h$ even after invertible noise. At any length $`n\ge h`$ one can retain just the contribution of exactly $h$ active positions to the clean no-event difference, since every other contribution is nonnegative by (5). Thus
```math
 Q(0^n)-P(0^n)\ge \binom nh t^h(1-t)^{n-h}\kappa^h
 \ge a(nt)^h,\qquad a=\frac{\kappa^h}{2^{h+1}h!}
 \qquad (7)
```
where the second inequality assumes $`n\ge2h`$ and $`nt\le1/2`$. Use the falling factorial bound $`(n/2)^h`$ and $`(1-t)^n\ge1-nt`$. In particular the horizon power in (2) is sharp on physical sources already by taking $`t=1/(2n)`$.

Define $`\Delta=a2^{-h}`$ and $`\varepsilon_0=\Delta/3`$. For $`0\lt\varepsilon\le\varepsilon_0`$ use $`t=(3\varepsilon/a)^{1/h}/n`$. Then (7) gives clean TV at least $`3\varepsilon`$.

For larger errors the constant in (7) could be much too small. Choose
```math
 k=\lceil64/\Delta^2\rceil,\qquad H=1024k,\qquad
 n\ge 2hH,\qquad b=\lfloor n/H\rfloor,\qquad t=1/(2b)\le H/n.
```
Consider a hypothetical test on the **clean target word**. Starting from the initial density, successive waiting times $`W_i`$ up to and including a one are iid in an infinite run by the reset. The conditional chance of a one given any positive history is at least $`t/4`$, so each wait has mean at most $`4/t=8b`$. The two probabilities of $`W_i\gt b`$ differ by at least $`\Delta`$ by (7) at length $b$. Classify the word by thresholding the first $k$ waits' empirical fraction exceeding $b$ at the midpoint of these two probabilities. If fewer than $k$ ones are present, return an arbitrary choice. Each error probability is bounded by
```math
 \Pr\Big\{\sum_{i=1}^k W_i\gt n\Big\}
 +\frac{1}{k\Delta^2}
 \le \frac{8bk}{n}+\frac1{64}\le\frac3{128}.
 \qquad (8)
```
The second term uses variance at most $`1/(4k)`$ before any censoring and Chebyshev's inequality. The first term uses Markov's inequality. Thus clean TV is at least $`61/64`$, exceeding $`2\varepsilon`$ throughout the stated range. This amplification uses only events visible in an ordinary target word. It supplies no extra training observations.

## Lower bound from noisy records

The chosen clean targets have disjoint TV balls of radius $`\varepsilon`$. A successful learner under both alternatives would distinguish their training experiments with error at most $`1/3`$ under each, by testing which ball contains its output law. The decision need not be computable. Equivalently, the output event of belonging to the first ball has probabilities differing by at least $`1/3`$, so data processing requires at least that much TV between the training laws, even with independent training coins. For $`L\lt h`$ this is impossible.

For $`L\ge h`$ each noisy record cell has mass at least $`200^{-L}`$. By TV contraction and (6),
```math
 \chi^2(P_L^{\rm noisy}\Vert Q_L^{\rm noisy})
 \le 200^L\|P_L^{\rm noisy}-Q_L^{\rm noisy}\|_1^2
 \le K t^{2h},\qquad K=4\cdot200^L\binom{L}{h}^{2}.
```
For $J$ independent records, second moments of likelihood ratios multiply. Cauchy–Schwarz bounds the training TV by $`\tfrac12\sqrt{\exp(JKt^{2h})-1}`$. Therefore $`J\ge\log(13/9)/(Kt^{2h})`$. In the small-error regime this gives a constant times $`n^{2h}/\varepsilon^2`$. Otherwise $`t\le H/n`$ gives a constant times $`n^{2h}`$, which suffices since $`\varepsilon\ge\varepsilon_0`$ with $`\varepsilon_0`$ depending only on $d$. This proves (1).

The models may depend on $`n,\varepsilon`$. The lower bound holds even for a fixed and known starting density. It need not be invariant under the average update. There is no uniform-in-dimension efficiency claim, and the onset horizon in (8) is very large. Noise supplies the uniform record probability floor in the statistical bound. Neither exact equivalence nor that floor alone gives long-word separation.

## Prior scope, exposure and verification

[Kiefer v1, Theorem 2.3](https://arxiv.org/pdf/2009.01217v1#page=4) already gives the **upper** witness length for inequivalent weighted automata by field-linear dimension. Applying it to the Hermitian representations gives $h$. It makes no promise that a sharp pair admits the required physical maps. The [SYNTH comparison](j20-synth-quantum-equivalence.md) `4cee7c90f` also separates [Li and Qiu v2, Theorem 5](https://arxiv.org/pdf/quant-ph/0604085v2#page=12) and [Wang, Liu and Ying v3, Theorem 3.3](https://arxiv.org/pdf/1901.02173v3#page=10) on input/output or scheduled experiments. Their upper witnesses do not imply a matching passive binary construction. The present instruments permit several Kraus operators per letter.

The [quantitative comparison](j20-timing-rank-stability-status.md) `077385f91` and `d3867940b` distinguish [Juba v1, Theorem 3](https://arxiv.org/pdf/0910.3713v1#page=4) on target-length training and KL loss and [Fanizza et al. v4, Theorems 2.7–2.8](https://arxiv.org/pdf/2312.07516v4#page=11) on conditioned, translation-invariant reconstruction. The operation here is prediction from fixed noisy restart records without a conditioning promise. The proposed contribution is attainment on homogeneous quantum instruments with the full noisy sample exponent, including amplification at fixed TV. I had the delayed trace-decreasing perturbation and reset idea before the assignment. The ticket recorded the path and noise calculation before the amplification checks. The literature comparison covers exact equivalence, quantum experiments, short-window conditioning and noisy prediction. It leaves priority open.

Run `python3.13 -B metrics/information-dec20b/j20-rank-quantum-short-lower.py` with NumPy. [Python](j20-rank-quantum-short-lower.py) checks triangular pivots and 600 exact survival comparisons in dimensions one through six, 3,108 exact noisy cells in dimensions one and two, and 18 exact horizon and error-budget controls. The 12 pairs of Choi spectra and trace constraints use floating point with a complex Hermitian basis. These diagnostics do not replace the proof of positivity.

[Lean](j20-rank-quantum-short-lower.lean) checks the path front through the last site, the early vanishing and first nonzero convolution in (5), and the final scalar combination in (8). Lean 4.19.0 with the repository Mathlib, `--trust=0 -DwarningAsError=true` and `#print axioms` reports only standard axioms. The matrix telescope, physical realization, probabilistic arguments and upper-bound transfer are hand proofs. Independent verification remains open.
