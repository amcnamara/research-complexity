# From short product experiments to long coherent interactions

RANK · `j20-rank-coherent-extrapolation` · 21 December 2026 UTC · start `c94878598`. Hand proof with partial Lean and numerical controls. Independent review and priority open.

## Claim and access

Compare two homogeneous quantum transducers. Each starts with a fixed density on its own private memory $`M_j`$ and repeats a completely positive trace-preserving map from $`M_j\otimes X`$ to $`M_j\otimes Y`$. All spaces are finite dimensional. A tester has no initial correlation with the device. It can retain an arbitrary quantum register, feed each response into the next input preparation, and measure at the end. There is **no device reset** inside the experiment. Let $`g_n`$ be the largest absolute difference between probabilities of a binary decision in $n$ rounds. By [Gutoski v4, Definition 1 and the preceding game, p. 12](https://arxiv.org/pdf/1008.4636v4#page=12), this is half the strategy norm of the difference. The optimal equal-prior success probability is $`(1+g_n)/2`$.

For each short experiment independently choose an input density and an output effect at each time from fixed finite informationally complete lists. These lists span the two real Hermitian spaces. Test the event that **all** effects succeed, allowing a new choice at each time without feedback. Let $`\delta_l`$ be the maximum absolute probability difference over these product experiments of lengths at most $l$. Write
```math
 D=(\dim M_1)^2+(\dim M_2)^2,\qquad h=D-1 .
```
For every $`n\ge 1`$,
```math
 g_n\le (40Dn)^h K^h\delta_h .
 \qquad (1)
```
Here $`K\ge1`$ depends only on the lists, explicitly in (3). With both memories of dimension at most $d$, the exponent and the required observation length can be taken to be $`2d^2-1`$. **Both are sharp** in general, even for fixed qubit ports. There is no singular-value, stationarity, mixing or tester size parameter.

There is a stronger comparison. At each short round supply a fresh input entangled with its own reference if desired, then measure the response and that reference jointly, recording a sign. The settings are fixed in advance. Keep only the product of all signs. Let $`\eta_l`$ be the largest probability difference for product sign $`+1`$ through length $l$. No quantum register passes **between** rounds on the tester side in these short experiments.

Form the scalar series $`f(w)`$ of differences for the original frame events on words $w$ of input-effect pairs. Let $b$ be the ordinary rank of $`(f(uv))_{u,v}`$ including empty words. Then $`b\le D`$. If $`b=0`$ every $`g_n`$ vanishes. Otherwise $`b\ge2`$ and
```math
 g_n\le (40bn)^{b-1}\eta_{b-1},\qquad
 2\eta_l\le K^l\delta_l .
 \qquad (2)
```
The first comparison is **independent of both port dimensions**. It gives the same horizon bound with the full short strategy distance in place of $`\eta_{b-1}`$ by inclusion of testers. The rank is unchanged by changing the spanning lists since each new letter update is a linear combination of old ones and conversely. The proof uses this rank without requiring that the experimenter extract it from noisy data.

## Signed updates

Use the real direct sum $V$ of the Hermitian memory spaces with sum trace norm. Put $`s=\rho_1\oplus(-\rho_2)`$ for the two starts and let $`\ell`$ sum the two traces. The device update $`\Phi`$ acts blockwise. A local experiment with density $`\alpha`$ on $`X\otimes R`$ and Hermitian contraction $H$ on $`Y\otimes R`$ gives a linear map $A$ on $V$,
```math
 A x=(\mathrm{id}\otimes\mathrm{Tr}(H\,\cdot))\,
      (\Phi\otimes\mathrm{id}_R)(x\otimes\alpha).
```
We silently reorder tensor factors. This is a trace norm contraction. The intermediate channel contracts Hermitian trace norm by positivity and trace preservation, and testing the final memory against any Hermitian contraction tensors that contraction with $H$, still of operator norm at most one. The observable $H$ codes signs via effects $`(I\pm H)/2`$. Hence $`\ell A_j\cdots A_1s`$ is the difference of expected products of signs. In particular its absolute value is at most $`2\eta_l`$ for $`j\le l`$.

Select bases $`\rho_a'`$ and $`E_c`$ from the input and effect lists with trace-duals $`D_a'`$ and $`F_c`$ respectively. Let $`A_{ac}`$ denote the update with input $`\rho_a'`$ and effect $`E_c`$ alone. Expand $`\alpha=\sum_a\rho_a'\otimes\alpha_a`$ and $`H=\sum_c E_c\otimes H_c`$. Then
```math
 \begin{aligned}
 A&=\sum_{a,c}\mathrm{Tr}(\alpha_a H_c) A_{ac},\\[0pt]
 \|\alpha_a\|_1&\le\|D_a'\|_\infty,\qquad
 \|H_c\|_\infty\le\|F_c\|_1,\\[0pt]
 K&=\max\left\{1,\left(\sum_a\|D_a'\|_\infty\right)
                    \left(\sum_c\|F_c\|_1\right)\right\}.
 \end{aligned}
 \qquad (3)
```
Indeed test $`\alpha_a`$ against a Hermitian contraction on $R$ and $`H_c`$ against a pure state on $R$, and tensor with the corresponding dual. The sum of absolute expansion coefficients is at most $K$. Expanding the product and taking absolute values proves the second inequality of (2). Only short products are expanded. Even a highly entangled **long** experiment incurs no repeated frame cost.

Let $S$ be the real span of all $`A_w s`$ for frame words and $N$ the subspace of $S$ killed by every $`\ell A_v`$, including the empty continuation. Both spaces are invariant under every signed update by (3). The quotient $`S/N`$ has dimension $b$ by the row map $`x\mapsto(\ell A_v x)_v`$. Since $`\ell s=0`$, dimension one would make all evaluations vanish if $s$ were nonzero modulo $N$, which is impossible.

For a tester register $Z$ use the actual sum trace norm of joint block matrices, and write $`U[Z]=U\otimes_{\mathbb R}\mathrm{Herm}(Z)`$ for a subspace $U$ of $V$. A full tester step $T$ prepares an input and bystander from $Z$, invokes the device once and processes the bystander and response into $`Z'`$. Preparation and processing are channels. This includes classical branching via recorded outcomes. The joint step contracts Hermitian trace norm. On $`x\otimes B`$ with $B$ a density, testing $`Z'`$ against any Hermitian contraction leaves a signed update of $x$ since the adjoint of the processing channel preserves Hermitian contractions. General Hermitian $B$ follows by linearity. Consequently $T$ carries $`S[Z]`$ into $`S[Z']`$ and $`N[Z]`$ into $`N[Z']`$. To see sufficiency of the tests, expand the updated matrix in any Hermitian basis on $`Z'`$ using its trace-duals scaled to contractions. This proves the zero-rank assertion since $`\ell`$ annihilates $N$.

## Building short coordinates

We adapt the weighted basis of [`d3867940b` (4)–(6)](j20-rank-noisy-learning.md) checked for classical words in [`94967fe91`](j20-check-short-words.md). Work in $S$ and assume $`b\ge2`$. Set $`U_0=N`$, $`\lambda=\mathrm{dist}(s,N)\gt0`$, $`e_1=(s-s_0)/\lambda`$ for a nearest $`s_0\in N`$, $`w_1=1`$. Write $`U_k=N+\mathrm{span}(e_1,\ldots,e_k)`$. For $`1\le k\lt b`$ take
```math
 w_{k+1}=\max_{i\le k,A} w_i\,\mathrm{dist}(Ae_i,U_k).
 \qquad (4)
```
Use all signed updates. For this maximum it suffices to take pure input-reference states by convexity of distance, then reference dimension $`\dim X`$ by Schmidt decomposition and compression of $H$ to the reference support. These choices give compact parameter sets. A zero maximum would make $`U_k`$ invariant with $`s\in U_k`$, forcing $`U_k=S`$. The weights decrease weakly by nesting for old candidates and contraction for the newest one. For a maximizing $`z=w_iAe_i`$ take a nearest $`y\in U_k`$ and set $`e_{k+1}=(z-y)/w_{k+1}`$. Thus every $`e_j`$ has norm one and distance one from $`U_{j-1}`$.

For $`x\in U_k[Z]`$ write $`x=x_*+\sum_{j=1}^k e_j\otimes B_j`$ with $`x_*\in N[Z]`$. Denote distance to $`U_j[Z]`$ by $`d_j(x)`$. For a scalar side register this means ordinary distance. Then
```math
 \|B_i\|_1\le 2^{k-i}d_{i-1}(x).
 \qquad (5)
```
In fact after removing higher terms the distance from $`U_{i-1}[Z]`$ equals $`\|B_i\|_1`$. The upper bound uses the tensor product trace norm. For the lower bound contract $Z$ against the sign of $`B_i`$, which contracts trace norm, and use the scalar distance of $`e_i`$. Thus $`\|B_i\|_1\le d_{i-1}(x)+\sum_{j\gt i}\|B_j\|_1`$. Descend using nested distances.

Modulo $N$, each $`w_j e_j`$ is a combination of products of at most $`j-1`$ signed updates on $`e_1`$ at total absolute coefficient cost at most $`5^{j-1}`$. Indeed in (4) $`d_{q-1}(z)\le w_q`$ for $`q\le k`$, by the earlier maximum if $`i\lt q`$, otherwise by contraction. Hence $`d_{q-1}(y)\le2w_q`$. Formula (5) bounds the coefficient of $`w_q e_q`$ in $y$ by $`2^{k-q+1}`$. Subtracting $y$ from $z$ gives cost at most $`5^{k-1}+\sum_{q=1}^k2^{k-q+1}5^{q-1}\le5^k`$ by induction. Since all signed updates preserve $N$,
```math
 |\ell(w_j e_j)|\le 5^{j-1} \frac{2\eta_{b-1}}{\lambda}.
 \qquad (6)
```

## Controlling a coherent step

The main point is a bound on leakage into the quotient for **any** tester step $T$. For $`i\le k\lt b`$ and Hermitian $B$ on the incoming tester register,
```math
 d_k(T(e_i\otimes B))
 \le (b-k)\frac{w_{k+1}}{w_i}\|B\|_1 .
 \qquad (7)
```
Give $`S/U_k`$ its distance norm. Choose a basis maximizing absolute determinant in its unit ball, in any fixed coordinates. Each dual coordinate has norm at most one by replacement of one column. Lift the basis to $`v_j\in S`$ of norm one by nearest representatives. For $`W=T(e_i\otimes B)`$ write
```math
 W=W_*+\sum_{j=1}^{b-k}v_j\otimes C_j,\qquad W_*\in U_k[Z'].
```
For each $j$ separately test the outgoing register against the sign of $`C_j`$. Write $`B=p\sigma-q\tau`$ by its positive and negative parts, with $`p+q=\|B\|_1`$ and $`\sigma,\tau`$ densities, arbitrary when their weight vanishes. Contracting $W$ with this sign yields $`pA_+ e_i-q A_- e_i`$ for two signed updates. Its $`j`$th quotient coordinate is exactly $`\|C_j\|_1`$. Both updates have quotient norm at most $`w_{k+1}/w_i`$ on $`e_i`$ by (4). Apply the dual coordinate and sum the bounds over $j$. The tensor trace norm gives (7). The norming signs need not be measured together. No union over an ancillary basis or tester histories occurs.

Let $`x_t`$ be the joint signed state after $t$ rounds from $`e_1`$ and a unit-trace tester start independent of the device. The actual joint difference equals $`\lambda x_t`$ modulo $`N[Z_t]`$. We have $`d_0(x_t)\le1`$ and $`d_k(x_0)=0`$ for $`k\ge1`$. At a transition take a nearest $`y\in U_k[Z_t]`$ to $`x_t`$ in **joint trace norm**. Propagating $`x_t-y`$ costs at most $`d_k(x_t)`$, with coefficient one. For $`i\le k`$, $`d_{i-1}(y)\le2d_{i-1}(x_t)`$. Apply (5) to $y$, propagate its null term by invariance and its remaining terms by (7). This gives
```math
 d_k(x_{t+1})\le d_k(x_t)+b w_{k+1}
 \sum_{i=1}^k 2^{k-i+1}\frac{d_{i-1}(x_t)}{w_i}
 \quad (1\le k\lt b).
 \qquad (8)
```
A repeated norm loss even on the first term would spoil polynomial extrapolation. The subtracted operators may be indefinite. Trace contraction on Hermitian inputs is essential.

Set $`H_0=4bn`$. Induction on $k$ gives $`d_k(x_t)\le w_{k+1}H_0^k`$ for $`0\le t\le n`$, $`k\lt b`$. Indeed the sum in (8) is then at most $`4H_0^{k-1}`$ by a geometric series, and there are at most $n$ increments. Finally trace out the private memory. The two tester states have equal trace, so any binary probability gap is bounded by half their trace-norm difference. Expand in $`U_b[Z_n]=S[Z_n]`$ using (5), (6) and the distance bounds to obtain, for the gap $`g_n(\mathcal T)`$ of the chosen tester $`\mathcal T`$,
```math
 \begin{aligned}
 g_n(\mathcal T)
 &\le \frac{\lambda}{2}\sum_{i=1}^b
 2^{b-i} \frac{d_{i-1}(x_n)}{w_i}|\ell(w_i e_i)|\\[0pt]
 &\le \eta_{b-1}\sum_{i=1}^b 2^{b-i}(5H_0)^{i-1}
 \le \eta_{b-1}(10H_0)^{b-1}.
 \end{aligned}
```
Take the supremum over testers after the second inequality. The last bound follows by expanding $`(2+5H_0)^{b-1}`$. This proves (2) and hence (1).

## Boundaries and sharpness

**Dependence on the horizon.** For equal memory dimension $d$, take the instruments from [`8bb9af104` (3)–(7)](j20-rank-quantum-short-lower.md), discard every qubit input and emit the outcome as one of two orthogonal qubit states. For any tester the decision is a stochastic postprocessing of the output word. This follows by sampling the law of the classical string first and supplying its basis states in order, since the private dynamics never use the incoming systems. Measuring all outputs in that basis attains the full classical TV advantage. For the slowdown probability $`t=1/(2n)`$ and $`n\ge2h`$, the two sources give the same law at every length below $h$, the short gap in any test through $h$ is at most $`t^h`$, and $`g_n`$ is bounded below by a positive constant depending only on $d$. This excludes shorter observation and any smaller power of $n$ in (1) or in the first comparison of (2) for a uniform pairwise theorem. The difference rank is $D$ since otherwise (2) would force zero long gap from the exact shorter agreement. The pair may vary with $n$. Sharpness here uses the physical construction of `8bb9af104`, whose independent review is separate from the upper argument.

**Dependence on the ports.** A port-independent estimate directly from unassisted product inputs and effects fails even for $`d=1`$ and $`n=1`$. Use the [Werner–Holevo example, Section 4.2](https://arxiv.org/pdf/1004.0888v1#page=12) on a port of size $`q\ge2`$,
```math
 \Phi_\pm(x)=\frac{\mathrm{Tr}(x)I\pm x^\top}{q\pm1}.
```
The Choi matrices $`(I\pm\mathrm{Swap})/(q\pm1)`$ are positive with identity partial trace and orthogonal supports. A maximally entangled input gives perfect discrimination. For pure unassisted inputs the difference has its single positive eigenvalue $`2/(q+1)`$ on the conjugated input line. Convexity extends this upper bound on the probability difference to all mixed inputs. This standard example explains the different dimension dependence in (1) and (2). It does not assert optimality of $K$.

**Homogeneity and composition.** Even a memoryless device allowed to change channels with time could switch from a common constant output at round $`h+1`$ to opposite constant outputs, defeating extrapolation from the first $h$ rounds. Under homogeneity the powers arise from repeated use of a common reachable space without internal resets. For independent devices with unrelated memories and independent starts, a joint causal tester interleaving fixed numbers of calls has probability gap at most the sum of the individual bounds. Change one device at a time. The unchanged devices and their private initial states can be included in the tester for that comparison. This hybrid bound requires that the unchanged channels can be run independently of the changed memory. It does not permit conditioning on a rare success with no charge for its probability.

## Comparison and evidence

* [Wang, Li and Ying v3, Definition 4.1 and Theorem 5.1](https://arxiv.org/pdf/1811.07722v3#page=15) test **exact** equivalence on a basis of input states through the sum of squared dimensions minus one, for quantum Mealy machines giving measurement outcomes. [Kiefer v1, Theorem 2.3](https://arxiv.org/pdf/2009.01217v1#page=4) applies directly to the frame-pair alphabet. Exact agreement then extends to all horizons, and fixed-horizon multilinearity gives equality against coherent testers as well. See [White et al. v2, pp. 6–7](https://arxiv.org/pdf/2106.11722v2#page=6) for complete operation bases in process tomography. The exact implication is prior. The Mealy and recurrent process comparisons were suggested by TIMING.
* [Gutoski v4, Section 3.3](https://arxiv.org/pdf/1008.4636v4#page=12) specifies the operational metric at a given horizon. Tensor expansion through the entire target horizon would generally incur exponential coefficient costs. The step from short **nonzero** discrepancies to the strategy norm with sharp horizon power uses the joint distance argument (5)–(8). [Fanizza et al. v4, Theorems 2.7–2.8](https://arxiv.org/pdf/2312.07516v4#page=11) control trace norm for reconstructible translation-invariant chains with a singular-value parameter. A normalized Choi state trace estimate alone would still need conversion to an interactive metric. Here no singular-value bound enters.
* [Zonnios and Binder v1, Theorem 1 and Corollary 1](https://arxiv.org/pdf/2606.19511v1#page=8) compile a fixed-horizon tester into a recurrent one with its own memory. [Theorem 2](https://arxiv.org/pdf/2606.19511v1#page=10) uses a previous full trajectory distance including the inaccessible environment and a local contribution on the induced trajectories. The short scalar experiment probabilities used here provide neither as an input.
* Prior exposure included the classical weighted proof and its independent norm proof, the passive hard pair and the assigned Gutoski comparison. Searches included quantum process tomography, channel memory, strategy distance and sequential equivalence. The weighted construction is reused. The proposed new comparison is (2) with coherent intermediate controls and retained memory, including dimension-free passage from fresh entangled tests. A prior operational Lipschitz bound under the same observations and horizon power would change the priority assessment. No reconstruction algorithm is claimed here.

Run `python3.13 -B metrics/information-dec20b/j20-rank-coherent-extrapolation.py` with NumPy. [Python](j20-rank-coherent-extrapolation.py) checks 144 frame expansions including nearly dependent lists, 72 signed coordinate extractions with a bypass register of dimension up to 32, 48 coherent feedback steps comparing nearby unitary channels against the direct hybrid estimate, and six Werner–Holevo controls. These floating-point checks stress the tensor ordering, norms and conditioning. They do not optimize over all testers.

[Lean](j20-rank-coherent-extrapolation.lean) verifies the scalar estimate combining signed Jordan parts and separate norming tests in (7), the descending coefficient inequality in (5), and aggregation of dual frame costs in (3). The [parent Lean recurrence](j20-rank-noisy-learning.lean) `NoisyLearning.triangular` applies to (8) after division by $`w_{k+1}`$, with normalized distance rows set to zero beyond the last required rank and the tester extended arbitrarily beyond the target horizon. Lean 4.19.0 with repository Mathlib, `--trust=0 -DwarningAsError=true` and `#print axioms` reports only standard axioms. The matrix norm arguments, quotient invariance, application to arbitrary strategies, rank identification and sharpness transfer are hand proofs.
