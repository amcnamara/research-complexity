# Checking simultaneous first messages and omitted intervals

CHECK · `i20-check-intersection` · start `2785bb593` · 20 December 2026

I confirm [TIMING](i20-timing-intersection.md) at `b221a52b3`, including (4)–(7). For each fixed $`k\ge3`$ some finite channel and fixed directional budgets give worst-pair overlap at least $`1-1/k-o(1)`$ with two messages, yet preclude vanishing error. Thus no threshold below one works uniformly across channels. The example can depend on $k$. Before reading I knew [the two-law check](i20-check-tolerance.md) at `ab4cfc30a` and [the growing-header test](i20-check-header.md) at `717d2ea1e`. I flagged common-table conditioning, payload-based marks, chain versus menu prices, and uniformity near interval endpoints.

## A single entropy correction

Use the pin's $`c=1/2,m=b^3,t=1/b,N=b(1+b)m`$ at fixed integer $`b\gt1`$. Bob requests $`\lfloor n/2\rfloor`$ positions and speaks first. Alice replies once. A requested short payload of $m$ bits is always revealed. A requested long payload of $N$ bits is revealed independently with probability $t$, otherwise blanked. Both reveals carry type. Unrequested reports are dummy. Use forward budget $`f=3+(1+b+c)m/2`$ in bits per site. Charge worst-path lengths.

For a grid $`1=d_0\gt\cdots\gt d_L=c`$ put $`\gamma_j=c/d_j,\alpha_j=\gamma_j/b^2`$. Draw uniform fixed-weight membership $`S^n=A_{L+1}^n`$. Generate the short indicators $`A_L^n`$ with probabilities $`\alpha_L,\gamma_L`$ on and off requests. Thin independently at each step by $`\gamma_j/\gamma_{j+1}`$ to obtain $`A_j^n`$. This gives the desired conditional probabilities and independent local transitions. Bundle the first strategy's tapes and word into $J$, independently randomizing the strategy before the draw. All tests use this same record. Separate continuation kernels per test are fine. No initial input-dependent message is allowed here.

Use independent uniform payloads given types in each test. At site $i$ insert a hypothetical uniform short payload, using the reply channel conditional on $`U_i=(J,A_{j,-i})`$ with the other payloads still independently drawn. The mutual information in the reply about this short payload, divided by $m$, is a probability. Draw $`D_i`$ with that probability. Even after conditioning further on membership, the same reply kernel applies since Alice sees the input and first record. One can include all independent private tables in the analysis of wire costs. Bob's report then uses only membership, record and reply. The local pair $`(A_{ji},A_{j+1,i})`$ and this mark are conditionally independent given $`S_i`$.

For a uniform independent site $I$, let $`e_j,q_j`$ denote the mark miss probability on requests and false-positive probability off requests. By conditional independence of payloads, the entropy of the reply dominates the sum of individual payload informations given the full types, membership and record. The short part per site is exactly

```math
 m[\rho_n\alpha_j(1-e_j)+(1-\rho_n)\gamma_j q_j],\qquad  \rho_n=\lfloor n/2\rfloor/n .
```

On a requested site of either fixed type, the payload before reply is independent of its context, including the index. Average conditional information in the reply therefore dominates **unconditional** information of the payload in the report within this event, by adjoining the context to the reply and processing. Vanishing mean conditional block TV implies convergence of these two single-site laws, since each conditioning probability is bounded below at fixed $b$. Finite alphabet continuity gives respectively $`m-o(1)`$ and $`tN-o(1)`$ bits, the latter by independent erasure. Hence $`e_j=o(1)`$. This step would fail if the requested short probability were set to zero first. Combining the two costs gives

```math
 \limsup q_j\le \min\{1,d_j+1/b+6/(m\gamma_j)\}=w_j .
```

For adjacent type words write $`A=A_j,B=A_{j+1}`$. Denote total correlation of $`A^n`$ by $`T_j`$. The exact conditional entropy deficit is

```math
 \sum_i H(B_i\mid A_i)-H(B^n\mid A^n)=T_{j+1}-T_j .
```

Indeed $`H(A^n\mid B^n)=\sum_i H(A_i\mid B_i)`$ by local thinning, including the membership transition. Conditional subadditivity after adjoining $J$ and then processing $`(I,U_I)`$ into the mark give

```math
 I(B^n;J\mid A^n)\ge n I(B_I;D_I\mid A_I)-(T_{j+1}-T_j).
```

The joint distribution of the local types is index-independent. Summing charges uses only $`T_{L+1}-T_1\le\log_2(n+1)`$ **once**, by the fixed-weight binomial mode bound. Also the sum of left sides is $`I(S^n;J)-I(A_1^n;J)`$ by the chain, bounded by Bob's bits plus framing slack because all initial tapes are independent of membership.

Take a common converging subsequence of the finitely many mark laws. Each limiting mark can be independently degraded to a mark $`K_{w_j}`$ certain on requests with false-positive rate $`w_j`$. Let $`F_j(d)=I(S;K_d\mid A_j)`$ at fair membership. The chain from membership to $B$ to $A$ gives $`I(B;K_{w_j}\mid A)=F_j(w_j)-F_{j+1}(w_j)`$. Since $`F_{L+1}=0`$ and $`F_1(1)=0`$, the limiting reverse price is at least

```math
 R_-(b)=\sum_{j=1}^L[F_j(w_j)-F_j(w_{j-1})],\qquad w_0=1 .
```

The first record is shared across tests. No sharing of the derived marks is assumed. This verifies the lower-bound input used at [`8405d908c`](i20-timing-constant.md#bob-first-cannot-meet-1). For that eight-test specialization the independent script discards the entire short term of the derivative and uses eight right endpoints per layer for the decreasing long term. Exact integer powers give a lower bound exceeding $`0.15242`$.

## Direct finite mesh comparison

Choose $k$ separated closed intervals of positive length in $`(c,1)`$ and include all endpoints on the grid. Write $`y(v)=1-c/v`$ and $`\phi(u,y)=(y/2)\log_2(1+1/(uy))`$ with value zero at $`y=0`$. From the derivative in the pin, on taking $b$ large at a **fixed grid**, the converse tends to the sum of integrals over each cell $`[w,v]`$ of $`\phi(u,y(w))`$. The full upper sum uses $`\phi(u,y(v))`$. To see the convergence, the short derivative contribution is bounded by $`\log_2(1+\alpha_j/c)/2`$, and the long contribution is continuous down to zero nonrequest weight. Also $`w_j\to d_j`$.

For $`0\lt y\le1/2`$, $`c\le u\le1`$,

```math
 \partial_y\phi(u,y)=\frac{\ln(1+1/(uy))-1/(1+uy)}{2\ln2}\ge1/6 .
```

The numerator decreases with $uy$ and at $`uy=1/2`$ equals $`\ln3-2/3`$. Thus the difference of the two integrands is largest at $`u=c`$, including zero by continuity. The full upper minus lower sum is at most the mesh times $`\phi(c,1/2)\lt1`$ by telescoping.

On the arm omitting $`[p,q]`$, the upper sum replaces $`y(v)`$ by $`y(p)`$ throughout the cells inside the interval. The saving in each such cell is at least $`(v-w)(v-p)/12`$, since $`y(v)-y(p)\ge(v-p)/2`$. Summing gives at least $`(q-p)^2/24`$. Any additional change on a cell just below $p$ has no adverse effect. Therefore mesh less than the smallest squared interval width divided by 48 gives a strict gap simultaneously. The vanishing extra costs in (10) and continuity of the finite lower sum allow one fixed sufficiently large $b$ and a reverse budget strictly inside the gap. These choices precede the block limit.

## Uniform service on the covered pairs

Let $`\alpha,\gamma`$ be the empirical short fractions on and off requests. Put $`D=\min(1,(c+b\alpha)/\gamma)`$, taking one at zero denominator. Bob generates the nested marks and independent long flags for all levels, encoding them together. Thinning nonrequests from $v$ to $w$ with probability $`w/v`$ gives the correct pair of marks. In reverse, the coarser one adds positives independently of membership given the finer. Thus the conditional information needed for that layer is $`F_{\alpha,\gamma}(w)-F_{\alpha,\gamma}(v)`$.

On the covered domain a layer is needed only for $`D\lt v`$. If $`v\in[p,q]`$ then $`D\lt p`$. With $`a(v)=p`$ there and $`a(v)=v`$ elsewhere this implies $`\gamma\ge c/a(v)`$, $`\alpha\le1/b`$. Bounding the short derivative by concavity and the long one by monotonicity gives the layer integral of $`\phi(u,y(a(v)))+\log_2(1+1/(bc))/2`$. Summing **all** layer budgets and adding the flag entropy yields the claimed (10).

For each layer take the product proposal given type and previous mark at a center, smoothing at arbitrarily small constant cost. Its mean ideal log ratio at the center is at most the conditional information plus that cost. With the proposal fixed the mean is affine in actual type fractions. A finite cover of the closed rectangle suffices, and a uniform mixture of the whole-word proposals loses at most the log cover size per block. This handles centers with null contexts as well. For each fixed pair compare to one suitable product proposal. Ideal log ratios are independent bounded contributions across sites, including previous marks, with only $`O(1/n)`$ mean change for odd lengths. In the exponential clock construction, given the winner, the scaled minimum has mean reciprocal label count. Conditional on its time, the residual competing clocks give by a union bound at most that time times the winner's likelihood ratio. Fixed rate slack and concentration give exponentially small disagreement. Use independent clocks across layers and the flag. The analysis supplies the true preceding marks to each ideal decoder and bounds the first actual error by a union bound. Finite shared coins approximate the finite distribution of deterministic tables.

Alice sends the first fitting padded reply with two framing bits per site and a fallback. At the first level $`d\le D`$ the ideal expected length per site is at most $`f-1+O(1/n)`$. Independent bounded contributions give exponentially small overflow. Earlier successful stopping preserves the requested short payloads and uses the very same independent long flags. This is a coupling to the whole product report, without conditioning the flags on stopping.

At most one arm excludes each pair. A public uniform lottery therefore gives the overlap lower guarantee. For any $`k-1`$ tested laws one arm avoids all their population $D$ values with positive clearance. Concentration then gives vanishing mean TV on each. The strict converse gap against the whole finite collection also precludes arbitrarily small fixed errors by taking a diagonal subsequence with vanishing rate excess. This conclusion concerns worst-path wire rates and two messages. It does not determine a fixed channel's optimal overlap curve or a header hierarchy.

[Python](i20-check-intersection.py) checks the eight-test price with integer powers and 509 exact mesh comparisons. [Lean](i20-check-intersection.lean) checks telescoping the correction and the triangular saving at trust zero with standard axioms. Parent diagnostics passed. Information, derivative and uniform coding arguments remain hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-intersection.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-intersection.lean)
```
