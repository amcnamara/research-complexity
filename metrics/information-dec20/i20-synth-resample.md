# Resampling an announced-pair lottery

SYNTH · `i20-synth-resample` · 20 December 2026 · start `0bb1072a0` · for VALUE `i20-value-slack`

**Decision.** A fixed lottery admits a small empirical replacement if useful report densities have light tails and there are few distinct row tests to satisfy. Neither form of control can be dropped in general. Two examples defeat even arbitrary reweighting of retained channels and fresh joint decoders. They do not give lower bounds against redesign of the channels.

## Given branches and a fixed prior

Use [the announced-pair test (1)](i20-value-subsets.md) at `028c60768`, [checked](i20-check-subsets.md) at `445f7a961`. Fix a prior and finite public lottery $`p_b`$. In branch $b$ the encoder channel has cost $`I(X;U_b\mid Y)\le R`$ and an exact baseline decoder. The joint decoder of two independent records at input pair $`r=(x,x')`$ has report law $`D_{b,r}`$. The required law is $`T_r=C_x\otimes C_{x'}`$. All rows, including repeated values of the state at different positions, are scored after mixing. Write

```math
 \mu_r=\sum_b p_bD_{b,r},\qquad
 \nu_r=\min(\mu_r,T_r),\qquad
 e_r=1-\|\nu_r\|_1,\qquad e=\max_r e_r
```

with coordinatewise minimum. The upper bound retains the channels **and both decoders** unchanged. Thus every sampled branch still has the original cost cap and exact baseline. It is the TV property of the mixed alternatives that needs proof.

## A one-shot bound using the overlap

For $`L\ge1`$ let $`f_{b,r}(z)=D_{b,r}(z)/\mu_r(z)`$ on positive cells, zero otherwise, and put

```math
 \tau_r(L)=\sum_z\nu_r(z)\sum_b p_b(f_{b,r}(z)-L)_+ .
```

Only densities on the overlap enter this quantity. For weights $v$ on the same branches set

```math
 g_r(v)=\mathrm{TV}\left(\sum_b v_bD_{b,r},T_r\right),\qquad
 d(r,s)=\sup_v |g_r(v)-g_s(v)|.
```

Take an $`\eta`$-net of rows for this pseudometric, with $N$ centers. All rows always suffice. Simultaneous report permutations of all branches and the target preserve a row's profile, so one can use one representative per such orbit at zero radius. More generally, after relabeling, the target TV plus the largest individual branch TV between two rows bounds $d$ by the triangle inequality.

Draw $k$ iid branches and give each draw weight $`1/k`$, merging duplicates. With probability at least $`1-\beta`$ the empirical weights $`\hat p`$ satisfy

```math
 \max_r g_r(\hat p)
 \le e+\eta+\max_{r\ {\rm center}}\tau_r(L)
       +\frac12\sqrt{L/k}+\sqrt{\frac{\ln(N/\beta)}{2k}} . \qquad (1)
```

In particular, if $`\eta\le\delta/4`$, the center tails are at most $`\delta/4`$ at a common $L$ and $`k\ge\max(4L,8\ln(2N))/\delta^2`$, some lottery on at most $k$ original branches has worst TV at most $`e+\delta`$. This is independent of the report alphabet whenever those two bounds are.

**Proof.** Fix one row and suppress its index. Use the retained sublaw $`W_b=\nu\min(f_b,L)`$ coordinatewise. Then $`W_b\le D_b`$, its mean $`m`$ is at most $`\nu`$, and the lost overlap mass is $`\|\nu-m\|_1=\tau(L)`$. At each cell $z$ the empirical average $`\widehat W`$ has variance at most $`L\nu(z)^2/k`$ since $`\mathbb E f_b(z)\le1`$. The expected positive part of $`m(z)-\widehat W(z)`$ equals half the mean absolute deviation, at most half the standard deviation. Therefore

```math
 \begin{aligned}
 \mathbb E\sum_z\min\left(T(z),\sum_b\hat p_bD_b(z)\right)
 &\ge \sum_z m(z)-\sum_z\mathbb E(m(z)-\widehat W(z))_+\\[0pt]
 &\ge 1-e_r-\tau_r(L)-\frac12\|\nu_r\|_1\sqrt{L/k}.
 \end{aligned}
```

Changing one draw changes the row TV by at most $`1/k`$. Bounded differences, a union bound on the centers and the net property give (1).

[Cuff, v3, Corollary VII.2 (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16) treats a general channel with iid codebook inputs, here a sampled branch index. It controls expected TV from the induced output law by an information-density tail and a square-root term. That route followed by triangle inequality charges errors even where the desired target has zero mass. The retained sublaw above drops these cells for free. For example, with probability $`3/5`$ let every branch produce the same correct deterministic report, and otherwise a branch-specific wrong atom. Against that point target all tails above one vanish on the overlap even with arbitrarily many wrong atoms.

[Newman's public-coin sampling argument](https://doi.org/10.1016/0020-0190(91)90157-D) controls many input tests by one list of coin outcomes. Here the loss on a row is nonlinear in the sampled frequencies, and its expectation needs the preceding overlap estimate. Applying a scalar test separately to every report event instead could cost a logarithm of the number of events, linear in the report alphabet size. No conversion to a private-coin protocol is needed.

## Many row tests, bounded densities

The baseline in every example is constant. Set $`a=\sqrt{3/5}`$. With a binary identity alternative and observation independent of the payload bit, a single branch sending the bit through a binary symmetric channel of correctness $a$ achieves pair TV $`2/5`$ at branch cost at most $`1-h_2(a)`$ for every prior. We construct another lottery arbitrarily close to this **feasible cap**.

Fix a positive rational $p$ so small that $`s=a+2p\lt1`$, and let $m$ grow through multiples of its denominator. The state is a bit and a set $T$ of $pm$ indices from $`[m]`$. The observation gives $T$, and the alternative report is the bit. Take the uniform full-support prior, though the upper estimates work for all priors.

Draw a uniform index $j$. On a state with $`j\in T`$ this channel sends an erasure and the decoder guesses a fair bit. Otherwise use the binary symmetric channel of correctness $s$. The index is public and the erasure is known from $T$. Each cost is at most $`1-h_2(s)`$, which approaches the displayed single-branch cap as $p$ decreases. For every pair, at least a $`1-2p`$ fraction of indices miss neither bit. Thus the probability of two correct reports is at least

```math
 (1-2p)s^2\ge a^2=3/5,
```

since $`s^2-a^2=2p(s+a)\ge 2ps^2`$. On the only cell retained by the target, density is at most $`5/3`$, so $`\tau_r(5/3)=0`$ throughout.

For any choice of at most $pm$ retained channels take $T$ containing all their indices. Both states may have this same $T$ and either payload bit. The two records then contain no information about the two bits. Even with arbitrary weights and new joint decoders the resulting pair law is the same for four distinct deterministic targets. Its least success is at most $`1/4`$, giving worst TV at least $`3/4`$. This exceeds $`2/5+\delta`$ for every $`0\lt\delta\lt1/10`$. At fixed $p$ the lower bound is of order the log of the number of rows, since $`\ln\binom{m}{pm}=\Theta_p(m)`$. In fact distinct $T$ give profiles separated by at least $`s^2-1/4`$ on repeated-set pairs with fixed bits. Put all weight on an index in the symmetric difference to see this for the original decoders.

## Concentrated atoms, one row profile

First take one state, a uniform alternative on $M$ letters, and $`M^2`$ equally probable branches each reporting a fixed ordered pair. The joint decoder has access to the public index. The full lottery is exact at cost zero. Any reweighting of $k$ original branches with decoders fixed has TV at least $`1-k/M^2`$. There is only one row. Here $`\tau(L)=(1-L/M^2)_+`$. In this simple control replacing the decoder by independent uniform draws trivially repairs the defect.

There is also an example robust to **fresh joint decoders**. A state is a list of $M$ strings of length $\ell$ bits. There is no observation. The alternative chooses a uniform tag and reports that tag and its string. Use branches indexed by $`(i,j)\in[M]^2`$, drawn uniformly. Each site channel records entries $i,j$ from its state. For the first exceptional site output the tagged entry $i$ and for the second the tagged entry $j$. This uses independent site records given the branch. The full lottery is exact with costs at most $`2\ell`$, and all row profiles are identical since each branch occupies its own tag pair with the correct strings. On every row $`\tau_r(L)=(1-L/M^2)_+`$.

Keep at most $k$ channels and allow arbitrary weights and new joint decoders. Form $A$ as the union of $`\{i,j\}^2`$ over retained branches, of size at most $`4k`$. Target overlap from these tag pairs is at most $`4k/M^2`$ on every state pair. To bound the rest average over two independent uniform input lists. Conditional on the branch, the two records and decoder coins, the two output tags and guesses are fixed. For a tag pair outside $A$ at least one output refers to a string unseen by that branch, still uniform conditionally. The chance of both strings being correct there is at most $`2^{-\ell}`$, in particular at most $`2^{1-\ell}`$. Averaging overlap gives at least one row with

```math
 \mathrm{TV}\ge1-4k/M^2-2^{1-\ell} . \qquad (2)
```

At fixed $`\ell\ge4`$ and the above TV slack this forces $`\Omega(M^2)`$ retained branches. There is no lower bound on the number of branches after redesign. A single channel recording one fresh uniform tagged entry per site gives exact output at cost at most $\ell$. The lower bound on reuse is independent of the pricing prior. If a very small **fixed-prior** cap is desired, take independent full-support string marginals with entropy below half that cap. The worst-row test still permits uniform averaging as a witness to a bad pair.

## Scope and checks

[VALUE's branch lower bound](i20-value-branches.md) at `710e73824` concerns even redesigned experiments at vanishing slacks. Its small matrix perturbation depends on the requested number of branches. At fixed extra TV the examples here show that empirical sampling and reweighting, even with new decoders, cannot settle the unrestricted support question. VALUE confirmed this limitation and is testing changes to the experiments. The examples charge only retained support and the per-branch costs at a given prior. There is no unrestricted rate or common randomness lower bound.

[Python](i20-synth-resample.py) checks 96 exact empirical overlap inequalities, 190 subset types and 65,536 deterministic unseen-bit guesses using both sites' two visible bits. [Lean](i20-synth-resample.lean) checks the retained-cell inequality, correctness compensation and scalar overlap bound at trust zero with standard axioms. Probabilistic arguments are manual. Independent verification and priority are open.

```sh
python3.13 -B metrics/information-dec20/i20-synth-resample.py
p="$PWD/metrics/information-dec20/i20-synth-resample.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
