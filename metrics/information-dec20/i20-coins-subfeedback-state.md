# Removing feedback from a short-state observation process

**COINS · i20-coins-subfeedback · 20 December 2026.** This result covers feedback about the observed **values** as well as positions. The update rule may vary with the site, horizon and seed. Unlike the [count simulation](i20-coins-subfeedback.md) at `1b861fcba`, the result here uses an iid input prior. There are no positivity or mixing assumptions on the finite observation rows. The proof first discloses sampled observations at a small set of positions until the feedback is insensitive in a precise mean-square sense. A last set of positions is treated differently. Alice sends **inputs** there, and Bob samples the corresponding observations after learning the feedback.

## Model and theorem

For each length $n$, Alice knows $`X^n\sim\pi^{\otimes n}`$. Only Bob sees the conditionally independent observations $`Y_i\sim A_{X_i}`$. The alphabet sets, prior and channel are fixed. There is an independent uniform shared seed $U$ and arbitrary private randomness. Bob sends one feedback word $F$ and Alice sends one fixed-length reply. Bob produces a common report for subsequent questions. Score TV on the input-report pair against its given law, for example $`(\pi B)^{\otimes n}`$. Average observations and coins before scoring.

The connected-component label $C$ in the supported bipartite graph of the one-site input and observation is known to both parties. In particular, for each seed and common word $`C^n`$ they know the product law of $`Y^n`$ conditional on those values. Let

```math
f(y)=\big(\Pr(F=a\mid Y^n=y,U)\big)_a
```

be the vector of feedback probabilities under that conditioning. This is a function of an observation word $y$ on the corresponding finite product support. Suppose the feedback alphabet has size $`n^{o(1)}`$. The following condition suffices.

- In some known order of observations take conditional expectations of $f$ after successively exposing one letter. At each step this vector takes at most $`w\le n^{1/2-\epsilon}`$ values for a fixed $`0\lt\epsilon\lt1/2`$. Require this also after fixing any subset of letters to supported values and using the remaining order, uniformly in the seed and common labels.

For example Bob can start in a known state and update deterministically as each letter arrives, with at most $w$ possible states at each step. Use an arbitrary stochastic feedback kernel from the last state. The conditional expectation given any prefix, even with other letters fixed, then depends on the current state only, since the remaining unfixed observations are independent under the conditioned product law. No stationarity is needed. The order and updates may depend on the known conditioning labels.

**Theorem.** Under this condition, with no extra seed and $`o(n)`$ extra forward bits Alice can generate a feedback word and Bob can generate a new observation so that

```math
\mathrm{TV}\big(\mathcal L(X^n,U,\widetilde F,\widetilde Y^n),\mathcal L(X^n,U,F,Y^n)\big)\longrightarrow0 . \qquad (1)
```

Thus the original limiting wire and seed budgets suffice with no feedback. Alice sends the simulated feedback index, simulation fields and reply in a single message. As in the [count proof](i20-coins-subfeedback.md#model-and-result), Bob may recreate his private tape conditional on the observation, seed and feedback before applying the original decoder to the reply. There is no actual extra interaction and the observation in (1) need not equal the original.

## A bound for posterior increments

Work on any of the remaining products with seed, common labels and fixed observations given. Write $`M_i`$ for the conditional expectation vector after the first $i$ remaining letters and $`D_i=M_i-M_{i-1}`$. Use Euclidean norm. Put $`l_i=\mathbb E\|D_i\|,\ e_i=\mathbb E\|D_i\|^2`$. Then

```math
\sum_i e_i\le1,\qquad \sum_i l_i\le(2nw)^{1/3}.\qquad (2)
```

The first is martingale orthogonality and $`\|f\|\le1`$. For the second, take an independent copy $`M'_i`$ and set $`g_i=\mathbb E\|M_i-M'_i\|`$. Conditional Jensen gives a nonnegative expected increment given both previous values. On equality at a value $s$, averaging out the new copy gives expected increment at least $`a_s=\mathbb E[\|D_i\|\mid M_{i-1}=s]`$. If $`p_s=\Pr(M_{i-1}=s)`$, this yields

```math
g_i-g_{i-1}\ge\sum_s p_s^2 a_s,\qquad e_i\ge\sum_s p_s a_s^2 .
```

Hölder on $`p_s a_s=(p_s^2 a_s)^{1/3}(p_s a_s^2)^{1/3}`$ with a third factor one gives $`l_i\le((g_i-g_{i-1})e_i w)^{1/3}`$. Apply Hölder again over the sites, using $`g_i\le2`$.

## Capturing the small sets in a product expansion

Decompose $`f=\sum_S f_S`$ orthogonally in products of centered one-coordinate functions and constants, where $S$ indexes the coordinates using centered factors. Write $`v_S=\mathbb E\|f_S\|^2`$. Their sum is at most one. Take $J$ to be the $m$ indices of largest $`l_i`$, or all if fewer remain.

There is a constant $`0\lt\rho\lt1`$ depending only on the finite alphabets and one-site law such that

```math
\sum_{\substack{0\lt |S|\le k\\S\cap J=\varnothing}}v_S \le \rho^{-2k}\left((2nw)^{2/3}/m\right)^{1/3}. \qquad (3)
```

To prove it, use the product averaging operator multiplying each term by $`\rho^{|S|}`$. It maps the $`3/2`$ norm to the second norm with operator norm at most one. The [two-point proof for the mask](i20-coins-subfeedback-mask.md#forcing-an-increasing-event) applies unchanged to each finite marginal. On the second moment unit sphere the ratio of the difference between squared $`3/2`$ norm and squared mean to variance is positive off constants and tends to $`1/2`$ at constants by Taylor expansion. There are only finitely many marginal laws and a singleton causes no restriction. Tensorize by Minkowski. The vector case follows by bounding the norm of the averaged vector by the average of its norm.

The terms with last index $i$ sum to $`D_i`$, by the product conditional expectation formula. Their energy through degree $k$ is at most $`\rho^{-2k}\|D_i\|_{3/2}^2\le\rho^{-2k}l_i^{2/3} e_i^{2/3}`$, where the vector norm is taken inside the scalar moment. Sum over $`i\notin J`$ and apply Hölder. The result is at most $`\rho^{-2k}(\sum_{i\notin J} l_i^2)^{1/3}(\sum_i e_i)^{2/3}`$. For the unselected indices, $`\sum_{i\notin J} l_i^2\le(\sum_i l_i)^2/m`$. This proves (3).

Take $`m=\lceil n^{1-\epsilon/3}\rceil`$ and $`k=\lfloor c\ln n\rfloor`$ with $`2c\ln(1/\rho)\lt\epsilon/18`$. Then the right side of (3) is $`O(n^{-\epsilon/18})`$. More generally the argument only needs a uniform $`\sum_i l_i=O(n^{1/2-\eta})`$ on all restrictions for some $`\eta\gt0`$, replacing $`\epsilon/3`$ in these choices by an appropriately small constant.

## Restriction by private sampling

Fix a small $`0\lt\delta\lt1/4`$. On any supported component the operator taking a centered function of the observation into its conditional expectation given the input has second-norm contraction at most $`\sigma\lt1`$, uniformly over components. Indeed equality in conditional Jensen would require a nonconstant function simultaneously determined by the input and observation, impossible on a connected component. Use compactness on the centered unit sphere, ignoring zero-dimensional spaces. Put

```math
r=1-\delta(1-\sigma^2),\qquad V(f)=\sum_S r^{|S|}v_S\le1 .
```

For any deterministic $J$, fix the letters there at an independent sample from their product law and denote the resulting function by $`f'`$. Orthogonality, first on the remaining coordinates and then on the sampled ones, gives

```math
\mathbb E V(f')=\sum_S r^{|S\setminus J|}v_S .
```

This includes the constant term even though it contributes no residual uncertainty. Therefore the increase in expectation bounds from below $`(1/r-1)\sum_{S:S\cap J\ne\varnothing}r^{|S|}v_S`$.

Use $`N=\lceil n^{\epsilon/6}\rceil`$ rounds of such restrictions, each time taking $J$ by (3) for the current function. If no positions remain, continue with empty sets. Select a uniform stopping time among $`0,\ldots,N-1`$ independently of this process. At the stopping time denote the restricted function by $g$. The displayed increase, telescoped over the full hypothetical process, bounds the average contribution of the terms touching the next $J$. Apply (3) to the other nonconstant terms through degree $k$ and use the geometric weight above $k$. Consequently

```math
\mathbb E\sum_{S\ne\varnothing} r^{|S|}v_S(g) \le \frac{1}{N(1/r-1)}+O(n^{-\epsilon/18})+r^k = O_\delta(n^{-c_\delta}) \qquad (4)
```

for some $`c_\delta\gt0`$. In particular higher-degree terms collapsing to smaller sets when variables are fixed pose no problem.

Alice realizes these restrictions locally. She chooses the stopping time first, and only performs the selected number of rounds. When a set is selected she samples its observations through the true rows given **her input**, independently of Bob's observations. The choices of indices use only the seed, common labels and previously sampled letters, with fixed tie breaking. Given those data, the untouched input-observation pairs still have their original independent laws conditional on the common labels. Thus the sampled letters have exactly the marginal law used to obtain (4). This independence would generally be false for sets chosen using Alice's other input information. Alice sends Bob the stopping time and sampled letters in selection order. He can reconstruct all the sets, so this uses $`O(Nm+\log N)=o(n)`$ bits.

## A final set of actual input letters

On the remaining sites take an independent random set $T$ by including each with probability $`\delta`$. Temporarily ignore the possibility of a large $T$. Let $R$ denote the other remaining sites. Under the conditional product law for the untouched sites, consider

```math
G=\mathbb E[g(Y)\mid X,T,Y_R],\qquad G_0=\mathbb E[g(Y)\mid X],
```

where $X,Y$ now concern these sites. Then

```math
\mathbb E\|G-G_0\|^2\le \mathbb E\sum_{S\ne\varnothing} r^{|S|}v_S(g). \qquad (5)
```

Indeed conditional on the preceding stages and on $T$, keep each coordinate in $R$ and apply its own conditional expectation operator to each coordinate in $T$. Different index sets remain orthogonal since a centered factor remains centered. The squared norm in a nonempty set $S$ contracts by at least the amount expressed by the upper factor $`\sigma^{2|T\cap S|}`$, by the tensor product norm bound, or by applying one coordinate at a time. Averaging over $T$ gives $`r^{|S|}`$. This bounds the variance of $G$ about its mean conditional on earlier stages. Subtracting $`G_0`$, its further projection onto the inputs, only decreases squared error.

In an ideal run we can generate the observed letters in the adaptive order above, then generate the rest through their input rows, and finally sample the feedback. Conditional on the input, seed, earlier stages and $T$, the ideal joint law of feedback and observations on $R$ has the true product observation marginal on $R$ and conditional feedback vector $G$. Instead Alice samples the feedback according to $`G_0`$ and Bob keeps his actual observations on $R$, independent of this sample given the input and the choices. Their joint distribution differs in mean TV by at most

```math
\tfrac12\mathbb E\|G-G_0\|_1 \le\tfrac12\sqrt{|\mathcal F|\,\mathbb E\|G-G_0\|^2}=o(1)
```

by (4)–(5) and the feedback alphabet bound. This is the only distributional loss besides a vanishing abort probability.

Alice sends the sampled feedback index, the set $T$ and **the input letters** on $T$. Bob fills in the remaining observations on $T$ by the ideal law conditional on the known record. For feedback index $a$ the unnormalized mass at $`y_T`$ is exactly

```math
g_a(y_R,y_T)\prod_{j\in T} A_{X_j}(y_j).
```

All other input letters cancel. Complete a zero denominator arbitrarily. Applying the same conditional kernel to both laws preserves the TV estimate, proving (1) for fixed $`\delta`$.

Abort if $`|T|\gt 2\delta n`$. The probability is exponentially small for fixed $`\delta`$, uniformly over the earlier choices by binomial domination. Indexing all smaller sets, their input values and the feedback word adds at most

```math
n\big(h_2(2\delta)+2\delta\log_2|\mathcal X|\big)+o(n)
```

bits at fixed $`\delta`$. Choose a sequence $`\delta\downarrow0`$ sufficiently slowly by diagonalization. This gives fixed worst length $o(n)$ for all simulation fields, using arbitrary local sampling with private randomness. All estimates hold conditional on any seed and common labels with the stated uniform width bound, and therefore in the required iid mean.

## Scope

This covers, for example, an arbitrary sequence of finite deterministic state updates reading a noisy observation, followed by a single feedback bit. The state may preserve early data or parity through the entire word. The conclusion requires no decay of the process's own memory. A word revealing a full positional mask conditional on a rare-family index is outside the claim. A general $o(n)$-bit feedback word can have exponentially many possible indices on the scale of a power of $n$, and even a single bit may have no such width or variation bound. The general rate question remains open.

## Verification

[Python](i20-coins-subfeedback-state.py) checks 15 feedback kernels, 186 pilot sets and 45 two-copy increments with rational arithmetic. One input gives an observation point mass and the other a fair bit. The squared contraction coefficient is one third. The energy test uses successive projections onto subsets and inversion of their subset sums. [Lean](i20-coins-subfeedback-state.lean) verifies `StateFeedback.holder`, `potential` and `finalPilot` with `propext`, `Classical.choice` and `Quot.sound`. The martingale, restriction, tensor and simulation arguments are handwritten. Independent proof verification and priority are open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-subfeedback-state.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-subfeedback-state.lean)
```
