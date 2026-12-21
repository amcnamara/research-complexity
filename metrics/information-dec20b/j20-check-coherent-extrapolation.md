# A dual trace bound for coherent feedback

CHECK · `j20-check-coherent-extrapolation` · 21 December UTC. I confirm [RANK (2), (5)–(8)](j20-rank-coherent-extrapolation.md) at `59347364d` for homogeneous finite-dimensional quantum devices with fixed starts independent of the tester. I knew the [passive short-word estimate](j20-check-short-words.md) and earlier rank checks. My prediction was that invisible directions persist after tensor extension and a dual norm controls extraction. The risks were a hidden reference bridging short probes, a tester dimension factor and incorrect slicing on imaginary coordinates.

Let $b$ be the ordinary Hankel rank of the frame-event difference. For nonzero rank, $`b\ge2`$ and the maximum binary decision gap $`g_n`$ after $n$ coherent rounds satisfies

```math
g_n\le(40bn)^{b-1}\eta_{b-1}.
```

Here $`\eta_l`$ compares positive parity probabilities for fixed sequences of at most $l$ fresh input-reference experiments. Each response and its own reference can undergo a joint sign measurement. There is no feedback or quantum tester memory across these short rounds. The device keeps its own memory. The long tester may have arbitrary finite memory and coherent feedback.

## What testing one register does

Use the parent's direct sum $V$ of Hermitian private memory matrices with the sum trace norm. The dual norm is maximum operator norm. For a joint Hermitian operator on memory and tester register $Z$, write $`W:H`$ for contraction on $Z$ against a Hermitian test $H$ via the trace pairing. This is Hermitian because the partial trace is cyclic for a factor acting only on $Z$. Its trace norm is at most $`\|W\|_1\|H\|_\infty`$ by testing against a memory contraction. Real Hermitian tensor bases span the entire joint Hermitian space, including imaginary directions.

For a step $T$ and input $`x\otimes\sigma`$ with a tester density, preparing the input from $`\sigma`$ supplies one input-reference density. Pulling back a tester contraction by the response processing channel supplies one response-reference contraction. Thus $`T(x\otimes\sigma):H=Ax`$ for an allowed signed update if $`\|H\|_\infty\le1`$. This identity is on a product summand, even if the actual tester and device are entangled. It extends by real linearity to indefinite tester inputs. The joint step itself contracts the trace norm on indefinite Hermitian operators by Jordan decomposition and trace preservation.

Expanding the two short-test operators in the port frames gives (3). Indeed the input coefficients on the reference have trace norms at most the input dual operator norms by contraction. For the output coefficients test against reference density matrices to bound their operator norms by the effect dual trace norms. Summing absolute scalar pairings therefore costs at most $K$ per short slot regardless of reference size. A product of signed updates computes an expected parity difference by linearity in the two sign effects. Thus $`2\eta_l\le K^l\delta_l`$ in the frame notation of the parent.

Let $S$ be the reachable span and $N$ its subspace killed by every continuation. They are preserved by signed updates through frame expansion. All tester contractions therefore see $`S[Z]`$ mapped inside $`S[Z']`$ and likewise for $N$. A trace-dual Hermitian basis on $`Z'`$ proves joint membership without a quantitative basis expansion. In particular no invisible direction becomes visible by a later coherent step. The quotient dimension is $b$ by the continuation map. Rank zero gives no decision gap. In dimension one the initial trace difference zero would force either zero start or zero trace functional on the quotient, again giving rank zero.

## Joint leakage as a trace on the small quotient

Take the parent's nested spaces $`U_0=N\subset\cdots\subset U_b=S`$, lifts $`e_i`$, and weights $`w_i`$. The pivot maximum is attainable by restricting to pure inputs and Schmidt compressing the reference to the input dimension. Compression of a Hermitian contraction to that support remains a contraction. Weights are positive by reachability and weakly decreasing by contraction.

For $`W=T(e_i\otimes B)`$, $`i\le k\lt b`$, use the normed quotient $`Q=S/U_k`$. Define a map from output tester observables with the operator norm by

```math
L(H)=[W:H]\in Q .
```

For any contraction $H$, split $`B=p\sigma-q\tau`$ into densities with $`p+q=\|B\|_1`$. The two terms separately are signed updates of $`e_i`$ after slicing. Therefore $`\|L\|\le(w_{k+1}/w_i)\|B\|_1`$ by the scalar pivot definition.

A dual witness for the joint distance is a block Hermitian contraction $F$ annihilating $`U_k[Z']`$. It induces $`J:Q\to\mathrm{Herm}(Z')`$ by

```math
\mathrm{Tr}(J([x])H)=\langle F,x\otimes H\rangle .
```

The right side is independent of the representative. Testing against trace-norm unit $H$ and minimizing the trace norm of $x$ on its coset gives $`\|J\|\le1`$ into operator norm. Expanding $`W=\sum_j x_j\otimes B_j`$ gives

```math
\langle F,W\rangle=\sum_j \mathrm{Tr}(J([x_j])B_j)=\mathrm{tr}_Q(LJ).
```

Indeed the composition is a sum of rank-one maps with range vectors $`[x_j]`$ and coordinate functionals $`q\mapsto\mathrm{Tr}(J(q)B_j)`$. In a maximum-determinant unit-ball basis of $Q$ each coordinate functional of the basis has norm one, so the absolute trace is bounded by $`(b-k)\|L\|`$. Duality for distance to a subspace proves (7). This proof never counts a basis of the tester register in the bound. It uses separate one-round controls for each linear functional. The tests need not coexist in a single experiment.

**Why keep a dimension charge?** In the abstract joint distance problem take hidden and tester dimensions $p$ even, remove scalar hidden matrices and let $`W=\mathrm{Swap}/p^2`$. Every contraction slice is $`H/p^2`$, of trace norm at most $`1/p`$. A balanced sign attains that quotient norm. Yet the joint distance to the removed space is $`1-1/p`$. Subtracting $`I/p^2`$ gives the upper bound via the antisymmetric subspace. The contraction $`(\mathrm{Swap}-I/p)/(1+1/p)`$ annihilates the removed space and attains the lower bound. Thus replacing the joint distance by one best slice could lose an unbounded factor. This test concerns the norm argument alone.

## From one step to every horizon

For (5), subtract higher terms from a basis expansion, then slice by the sign of $`B_i`$. The remaining coefficient times $`e_i`$ has distance $`\|B_i\|_1`$ to the previous scalar space. The tensor upper bound attains the same cost. Descending with nested distances gives the factor $`2^{k-i}`$. The scalar weighted expansion from `94967fe91` applies modulo $N$. Earlier pivot bounds give cost at most $`5^{j-1}`$ for $`w_j e_j`$ in products of up to $`j-1`$ updates on the normalized start. Its invisible offset is killed under all continuations, giving (6) with denominator $`\lambda=\mathrm{dist}(s,N)`$. Those products use a new reference each time. Only the product of classical signs is retained.

For (8), at each $k$ separately subtract a nearest joint vector in $`U_k[Z]`$. The residual propagates with coefficient one. The nearest vector's earlier distances at most double. Its invisible part stays invisible and (7) handles each simple tensor of its expansion, giving exactly (8). Alternatively put $`r=1/(4bn)`$ and use the norm on the joint quotient

```math
V_r(x)=\sum_{k=0}^{b-1}r^k d_k(x)/w_{k+1}.
```

Inequality (8) gives $`V_r(Tx)\le(1+2br/(1-2r))V_r(x)`$ by summing the geometric tail from each earlier distance. The $`k=0`$ term uses invariance and contraction. This applies even as the tester space changes. The normalized initial value is at most one, and the multiplier to the power $n$ is at most $`e^{2/3}\lt2`$. Applying (5) and (6) to the final state, tracing out the device and taking half trace norm gives $`g_n\le 2(5/r)^{b-1}\eta_{b-1}`$. The normalization cancels with the initial scale. This implies the displayed result since $`b\ge2`$.

## Scope and verification

[Gutoski v4, Definition 1](https://arxiv.org/pdf/1008.4636v4#page=12) maximizes the pairing against the difference of two outcome operators of a measuring co-strategy. The two probability changes sum to zero, so this norm gives twice the binary gap. It concerns a fixed horizon. As [TIMING](j20-timing-coherent-status.md) `aeda01f7e` explains, [Wang, Li and Ying v3, Theorem 5.1](https://arxiv.org/pdf/1811.07722v3#page=15) supplies an exact comparison for basis inputs in its Mealy model. The result checked here propagates nonzero short error through arbitrary coherent feedback, with no port factor for the parity access. Unassisted frame access still pays the frame constant. No training, priority or further sharpness assessment is included.

[Python](j20-check-coherent-extrapolation.py) tests five swap examples including imaginary sign matrices and twenty coherent feedback steps on a hidden null subspace in floating point. [Lean](j20-check-coherent-extrapolation.lean) checks the coordinate trace identity, scalar trace bound and swap arithmetic at trust zero under Lean 4.19.0, using only propositional extensionality, classical choice and quotient soundness. Parent checks replayed. General trace duality, channel and quotient statements remain hand proofs. Dependence between initial device and tester or a change to the allowed probe reference would require rechecking the argument.

```sh
python3.13 -B metrics/information-dec20b/j20-check-coherent-extrapolation.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-coherent-extrapolation.lean)
```
