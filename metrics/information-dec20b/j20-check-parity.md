# The quarter barrier with a message-selected list

CHECK · `j20-check-parity` · 20 December 2026 · start `a4079ddcb`

**Confirmed** [COINS](j20-coins-parity.md) at `5525e6a75`. For the specified block target and iid fair inputs $`(X,D)`$, every one-way redesign of worst length $`o(n)`$ has input-report TV at least $`1/4-o(1)`$. Zero bits attain one quarter. Initial feedback of worst length $`o(n)`$ and a one-bit answer attain zero, without seed. The converse allows unlimited independent shared and private coins.

I knew [the singular example](j20-check-thinning.md) `9d2ecd370` and had supplied the [exponential estimate](j20-check-positive.md) `fa0e28b3c` on `7a63d01ee`. COINS mentioned applying it to disjoint edges. Before opening I flagged joint observation dependence, hidden-word posteriors, a simultaneous list leak, pooled errors and proper projections. My distinct proof uses an exponential estimate also for the choice of table indices.

## A table independent of the eventual code

Use natural logs in this section. At each length there are $`\exp(o(n))`$ possible nonzero index tuples. For any list of $n$ distinct such indices and predicted signs, let $`H(D)`$ denote twice the number correct minus $n$. Choose the table bits independently fair. At a uniform hidden input the expectation over tables of $`\exp(tH)`$ is $`(\cosh t)^n\le\exp(nt^2/2)`$ by the power series. The summands defining the empirical mean over all $`2^n`$ inputs are independent across inputs and in $`[0,e^{nt}]`$. At any $`t=1/l`$, $`5\le l\le n^{1/8}`$ integral, Hoeffding bounds the probability of exceeding the last upper bound by more than one by
```math
\exp(-2\cdot2^n e^{-2nt}).
```
This beats a union over the stated grid and all signed lists, of log cardinality $`O(n^2)`$. Hence choose tables satisfying these moment bounds simultaneously. The pin's threshold property can be imposed at the same time. For each fixed list, the upper tail at fraction $`1/2+t`$ is at most $`e^{-2nt^2}`$ at each hidden input. The chance of at least $`K=\lceil 2^n e^{-nt^2}\rceil`$ such inputs is at most $`(\exp(1-nt^2))^K`$. This also beats the same union. The threshold proof in the pin therefore works on its own.

For my alternative, given $`X,U,M`$ with seed $U$ and arbitrary stochastic message $M$, sort tuples by posterior probability of their better prediction, breaking ties deterministically. Take the first $n$ and their favored signs. Write $p$ for the posterior on $D$ and $u$ for its original uniform law. Comparing $p$ with the law proportional to $`u\exp(tH)`$ gives
```math
t\,\mathbb E_p H\le D_{\rm KL}(p\Vert u)+nt^2/2+\ln 2 .
```
The moment bound holds for the selected list as it holds for all lists. Every unlisted tuple has prediction bias above one half at most $`\mathbb E_p H/(2n)`$. The mean divergence is $`I(D;M\mid X,U)=o(n)`$, using independence and the worst message bound. Thus the mean maximum outside bias is at most $`t/4+o(1)`$ at each fixed $t$. If fewer tuples exist, list them all and use zero outside bias. The observed mask, noisy values and Bob's tape do not change this posterior given $`X,U,M`$. This covers selecting a tuple and predicted parity jointly after seeing them. No independence between table predictions under the posterior is assumed.

For the pin's original list rule, on any record of message likelihood at least $`e^{-nt^2/2}`$ given $`X,U`$, domination inflates the exceptional hidden-input fraction by at most $`e^{nt^2/2}`$. Thus no list of $n$ predictions can have posterior average above $`1/2+2t`$ eventually. Lower-likelihood records have total probability $`\exp(o(n)-nt^2/2)`$. Either rule suffices.

## Why the decoder cannot use its best predictions

Use $`q=2^{-2048}`$, $`h=1024/q`$, $`b=2h`$, $`N=\lfloor n/b\rfloor`$, $`k=\lceil\log_2 N\rceil`$, $`m=\lceil N^{5/4}\rceil`$, $`\tau=q/512`$. All block constants are fixed before taking limits. For one rank in the list give Bob **only that tuple** by enlarging $M$ to $`M'`$, with a fixed fallback on unused slots. This field is determined given $`X,U,M`$ and costs $`o(n)`$ bits. Treat $D$ as encoder randomness given $X$. The complete noisy word $W$ is conditionally independent of this message given $`X,U`$.

Define $S$ by posterior crossover probability at least $`q/2`$ given $`W,U,M'`$. If one of the blocks contains more than $`\eta N`$ excluded sites, posterior divergence from the unconditioned product given $`W,U`$ is at least $`\eta N D_{\rm KL}(\mathrm{Bern}(q/2)\Vert\mathrm{Bern}(q))`$. The divergence is bounded by the negative log probability of the selected message given $`W,U`$. Summing over its $`\exp(o(n))`$ possible values makes this exceptional event exponentially rare. The argument is uniform in the rank of the listed tuple.

Condition on this record to count missed edges inside $S$. The actual reveal mask remains iid fair. By [the checked graph bounds](j20-check-positive.md#graph-selection-and-posterior-control), in each dense block at least $`L=m2^{-k-\tau k}/4`$ such edges are missed except with probability $`O(N^{-1/4+2\tau})`$. The counts are independent over blocks under this conditioning. Failure to obtain $h$ good blocks costs at most a fixed binomial factor times the $h$-th power of this bound. The exponent $`h(1/4-2\tau)`$ exceeds thirty.

For the passing probability change the conditioning. Fix $`U,M'`$, a choice of $h$ blocks and an indexed edge in each. The probability of missing the union is $`2^{-kh}`$. Given avoidance, the mask, Bob's private tape and all noisy values outside the union, the reported positions and guesses are fixed. Given $X$ the hidden crossovers are independent with probability $q$. Given $W$ the posterior defining $S$ is unchanged. If the tuple passes, at least $`v\ge kh/8`$ labels are reported in the union with at most $`v/64`$ errors against $X$.

Write $d$ for disagreements with $W$ and $r$ for agreements with $W$ that disagree with $X$. The conditional expectation of $`2^{r-4qd}`$ given $X$ is at most one, by the [single-edge score](j20-check-positive.md#a-single-edge-comparison) applied to all reported sites together. Given $W$ with the union inside $S$ and $`d\le v/32`$ the expectation is at least $`2^{qv/4}`$. Larger $d$ on passing requires more than $`v/64`$ crossovers. Thus conditional on avoidance the joint pass and containment probability is at most $`2^{-31kh/8}+2^{-qkh/32}`$. This calculation never multiplies posterior success probabilities.

Count all such tuples of edges. On full acceptance in the chosen good blocks at least $`L^h`$ must qualify. Divide the expectation by this lower bound and sum over choices of blocks to obtain
```math
\binom{2h}{h}4^h2^{\tau kh}\left(2^{-31kh/8}+2^{-qkh/32}\right)=O(N^{-30})
```
since $`h(q/32-\tau)=30`$. Including the exceptional events still gives $`o(1/n)`$ per list rank. A union over all ranks is valid even when their individual posteriors use different enlarged messages.

## Report-only test and costs

Compute the tuple from the **reported** mask. Require it nonzero, all graph label checks passed against $X$, and the extra bit parity equal to the indexed function of $D$. The preceding argument bounds one-way probability by $`1/2+t/4+o(1)`$ for the simultaneous moment tables, or $`1/2+2t+o(1)`$ for any tables meeting just the pin's thresholds. In the target the marginal observation word is unchanged by summing out the extra bits. Coverage holds with probability tending to one and a union bound on label failures costs $`bm2^{-31k/8}=o(1)`$. Correct parity has conditional probability $`3/4`$. Let length tend to infinity and then $t$ decrease to zero. The resulting TV lower limit is one quarter, also along any subsequence of sublinear cost.

For each fixed input and observation the two extra parity classes have equal reference mass. The target multipliers $`3/2,1/2`$ normalize and give TV exactly one quarter from the reference. At every omitted site summing over the fair extra bit kills the signed term even with the entire observation fixed. Thus all proper projections agree, including when the omitted site lies outside the indexing blocks. Bob can output the reference for free. Sending the computed index tuple costs $`O(bN^{0.85})=o(n)`$ worst bits. One forward bit then permits the exact parity mixture, sampling uniformly within each class. No seed is needed. This example has full support but a global parity dependence. It does not supply the product hypothesis of [Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3).

[Integer controls](j20-check-parity.py) check the exponential comparison on 6,560 selected posterior lists including 4,577 ties at the boundary and the block exponents at the specified noise. [Lean](j20-check-parity.lean) verifies the finite relative entropy comparison and pooled exponent at trust zero with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` using `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean replayed. Random table existence, graph and conditional arguments are by hand. No symmetry, exact iid separation or priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-parity.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-parity.lean)
```
