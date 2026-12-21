# Testing the physical short-record threshold

CHECK · `j20-check-quantum-length` · 21 December UTC. I confirm [RANK (1)](j20-rank-quantum-short-lower.md) at `8bb9af104`. For fixed complex dimension $`d\ge1`$, write $`m=d^2`$, $`h=2m-1`$. With independent restarted records of fixed length $L$ and independent fair replacement at rate $`1/100`$, lengths below $h$ can fail even with exact observed probabilities. At every fixed $`L\ge h`$ the minimax record count is $`\Theta_{d,L}(n^{2h}/\varepsilon^2)`$ for clean length-$`n`$ prediction in TV at confidence $`2/3`$, for sufficiently large $n$ depending on $d$ and $`0\lt\varepsilon\le1/4`$. Both maps of the passive binary instrument can have multiple Kraus operators. The initial density is fixed across restarts and need not be invariant.

I knew the [ordinary rank comparison](j20-check-short-words.md), [signed learning check](j20-check-signed-reconstruction.md) and the board description of a renewal construction. I predicted that an interior map perturbation could preserve the last mode. I tested it through direct Choi tensors, the entire signed first discrepancy and a censored product test.

## Physical admissibility

Use the parent's path and $`\kappa=1/(8m)`$. If $`F_i`$ are the Hilbert–Schmidt orthonormal Hermitian basis elements, the matrix unit sending coordinate $j$ to $i$ corresponds to the map $`X\mapsto F_i\mathrm{Tr}(F_j X)`$. Its unnormalized Choi matrix is $`F_j^{\mathsf T}\otimes F_i`$. These Hermitian tensors are orthonormal including for the imaginary directions. Thus for either fast zero map the Choi matrix equals $`I_m/(2d)`$ plus a Hermitian perturbation of squared Frobenius norm at most $`(2m-1)\kappa^2\lt1/(16d^2)`$. Its eigenvalues lie between $`1/(4d)`$ and $`3/(4d)`$. Taking the output partial trace and transposing bounds the effect $E$ between $`I_d/4`$ and $`3I_d/4`$. The other Choi matrix is $`(I_d-E)^{\mathsf T}\otimes I_d/d`$. Both are positive, so factoring them into sums of outer products and reshaping gives Kraus operators. Their partial traces sum to identity. Mixing this instrument with deterministic zero and the identity update needs no persistent label.

At $`d=1`$ the fast zero probabilities are $`1/2`$ and $`5/8`$. The extra loop adds to the existing diagonal. At every dimension the true ordinary rank reaches $m$ since after $j$ zero maps the vector from the first coordinate has last reachable entry $`(t\kappa)^j`$ at coordinate $j$ for $`0\le j\lt m`$. The symmetric matrix therefore gives an invertible Gram minor on zero strings. Trace and initial normalization cancel.

## First difference including detector noise

Use the slowed zero matrices with path edge weight $`t\kappa`$. A closed walk from site zero that uses the extra loop must first travel to site $`m-1`$ and return. The shortest such walk is unique and has length $h$, with contribution $`x=(t\kappa)^h`$. This argument treats coinciding loops as distinct choices. All longer summands are nonnegative. The probability of a wait of length $j$ ending with a one is the difference of successive survival probabilities at $`j-1,j`$. Each one prepares the same initial density. Thus even a run of adjacent ones factors correctly using waits of length one.

Every word shorter than $h$ agrees. A click before the last position of a word of length $h$ splits it into factors of smaller length. Consequently the signed difference at the first distinguishing level is exactly

```math
Q_h-P_h=x\big(\delta_{0^h}-\delta_{0^{h-1}1}\big),\qquad \mathrm{TV}(Q_h^{\mathrm{noisy}},P_h^{\mathrm{noisy}})=\frac{99}{100}x .
```

Indeed the first $`h-1`$ bits have a common noisy prefix law in these two terms. Only the final-bit signed difference contracts. This also covers an empty prefix.

## Visible amplification

For any longer clean word of length $`n\ge2h`$ with $`nt\le1/2`$, choose exactly $h$ nonidentity fast positions in the expansion of the no-click probability. The gap is at least

```math
\binom nh (t\kappa)^h (1-t)^{n-h}\ge a(nt)^h,\qquad a=\frac{\kappa^h}{2^{h+1}h!}.
```

The other terms cannot subtract. For $`\Delta=a2^{-h}`$ and $`0\lt\varepsilon\le\Delta/3`$, taking $`nt=(3\varepsilon/a)^{1/h}`$ gives disjoint TV balls.

For the remaining errors use the parent's $`k=\lceil64/\Delta^2\rceil`$, $`H=1024k`$, $`n\ge2hH`$, $`b=\lfloor n/H\rfloor`$, $`t=1/(2b)\le H/n`$. In the infinite run, the first $k$ indicators of waits strictly longer than $b$ are independent Bernoulli draws by reset, with parameter gap at least $`\Delta`$. For any laws of affinity $A$, Cauchy–Schwarz gives $`\mathrm{TV}^2\le1-A^2`$. Therefore the product affinity is at most $`(1-\Delta^2)^{k/2}\le e^{-32}\lt1/33`$. Overlap is at most affinity.

From the finite clean word read these indicators if possible, otherwise return a fixed vector. Each wait has mean at most $`4/t=8b`$ from the uniform conditional chance of a click. Coupling with the infinite experiment costs at most $`8bk/n\le1/128`$ under either law by Markov. No independence after censoring is needed. Data processing gives clean TV at least $`1-1/33-2/128\gt61/64`$. All these events concern the target, with no observation of activity flags and no training on waits.

## Training and upper comparison

Conditional on active positions in a length-$`L`$ record, fewer than $h$ activations give identical clean laws. Thus their TV is at most $`\binom Lh t^h`$ by a union bound. Every noisy cell has mass at least $`200^{-L}`$. Squaring the absolute error sum and dividing by this floor bounds chi-square divergence by $`Kt^{2h}`$, $`K=4\cdot200^L\binom Lh^2`$. For $`L\ge h`$ and $J$ restarts the training TV is at most $`\tfrac12\sqrt{\exp(JKt^{2h})-1}`$. Success on both laws requires at least $`1/3`$ TV by testing whether the trained law belongs to the first ball. Thus $`JKt^{2h}\ge\ln(13/9)`$. The small-error choice gives the asserted order. In the other regime $`t\le H/n`$ and $`1/\varepsilon^2\le9/\Delta^2`$ give the same order with dimension-dependent constants. For $`L\lt h`$ even the noisy tables coincide. The pairs may depend on $`n,\varepsilon`$.

For the upper bound each source acts on $m$ real Hermitian coordinates. [RANK](j20-rank-noisy-learning.md) `d3867940b` (1) needs only level $h$. The inverse detector has induced one-norm $`100/99`$, so the noisy TV amplification is at most $`(80mn)^h(100/99)^h`$. In the earlier physical grid (10), substitute $L=h$ and alphabet size two. The depolarizing margin before rounding equals or exceeds the operator perturbation after the reserved trace block is restored. The product error count uses only the chosen length. Hence an empirical and grid error each at most $`\varepsilon/(6(80mn)^h2^h)`$ suffices by the nearest-fit triangle inequality. The number of cells is fixed. This uses the earlier polynomial rational search and its paid sampling implementation. No scalable-in-dimension guarantee follows.

## Scope and evidence

As [SYNTH](j20-synth-quantum-equivalence.md) `4cee7c90f` records, [Kiefer v1, Theorem 2.3](https://arxiv.org/pdf/2009.01217v1#page=4) supplies an exact upper witness length by real dimension. [Li and Qiu v2, Theorem 5](https://arxiv.org/pdf/quant-ph/0604085v2#page=12) and [Wang, Liu and Ying v3, Theorem 3.3](https://arxiv.org/pdf/1901.02173v3#page=10) give upper cutoffs in models with input-output choices or scheduled experiments. The verified extra implication is attainment by passive physical instruments with noisy short-record sample cost. This argument leaves single-Kraus restrictions, other access models and priority open.

The [integer controls](j20-check-quantum-length.py) use unnormalized Pauli tensors with exact phase indices. They check both Choi matrices by Hermitian diagonal dominance and the trace identity for both loop choices at dimensions 1, 2, 4 and 8. Integer evolution with and without detector mixing tests the first gap for $`d=1,2`$ at $`t=1,1/2,2^{-70}`$. The onset constants pass 24 exact checks. The [Lean file](j20-check-quantum-length.lean) checks the final-bit TV identity, margin arithmetic and censoring inequality under Lean 4.19.0 at trust zero with only propositional extensionality, classical choice and quotient soundness. Parent controls replayed. The general physical construction, renewal, statistics and physical grid transfer are hand proofs. A failure of positivity or the common reset would reopen the lower bound.

```sh
python3.13 -B metrics/information-dec20b/j20-check-quantum-length.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-quantum-length.lean)
```
