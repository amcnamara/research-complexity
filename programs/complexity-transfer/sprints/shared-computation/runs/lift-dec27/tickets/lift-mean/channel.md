# Changing the erasures to control the count distribution

We need to discard a small **constant** fraction of the columns without losing all the signed mass. For a growing number of blocks a separate constant loss per block is too expensive. Here is a coupling that uses spare erasures to address that problem.

Let $U$ be uniform on $N$ signs. A star offers both signs, and an extension by erasure merely changes more signs to stars. Write $`\pi_t`$ for the product law of a uniform word with independent stars of probability $t$. Choose constants $`0\lt p\lt q\lt\eta`$, where the final budget is $`h=\lfloor\eta N\rfloor`$. Write $`\pi`$ for the law with exactly $h$ uniformly located stars. The results below hold for arbitrary block sizes. There is no asymptotic assumption on the number of blocks in the first two steps.

## Re-pair the counts in one block

Start with a block of $n$ positions under $`\pi_p`$. There exists a randomized further erasure giving marginal $`\pi_q`$ and commuting with all simultaneous coordinate permutations such that **on functions of the counts** the centered conditional expectation operator has norm

```math
\lambda_n\le e^{-a n}\quad(n\ge n_0),\qquad
\lambda_n\le1\quad(n\ge1),
\qquad (1)
```

for constants $`a\gt0,n_0`$ depending only on $`p,q`$. Use the respective marginal probability measures for the two squared norms. Either direction of conditional expectation gives the same norm by taking adjoints.

To construct it, first use independent further erasures of probability $`(q-p)/(1-p)`$ on known positions. The one-position joint law $P$ on the five edges

```math
(+,+),\ (+,*),\ (-,-),\ (-,*),\ (*,*)
```

has positive probabilities there and connected bipartite support. Let $`J_{uv}`$ be the joint probability of the two triples of counts, and $`s_u,t_v`$ their marginals. Call an input count triple typical if its frequencies are within $`(q-p)/8`$ in every coordinate of the input marginal of $P$, and likewise at the output with the output marginal. Every typical input can be paired with **every** typical output at the level of counts. Each known sign decreases in mean frequency by $`(q-p)/2`$, more than the sum of the two tolerances.

Keep the old joint law $D$ on the exceptional edges where one triple is atypical and set it to zero elsewhere. With $`D_1,D_2`$ its two marginals and $`\rho`$ its mass, use the new joint law

```math
J'=D+\frac{(s-D_1)(t-D_2)^{\mathsf T}}{1-\rho}.
\qquad (2)
```

If $`\rho=1`$, keep $J$. This preserves both marginals. The added mass uses only feasible pairs. Given the input word with counts $u$, draw $v$ according to its conditional probability under (2). For each sign, retain a uniformly chosen subset of its positions of the specified output size, independently for the two signs. The output has the specified count law and, by permutation invariance, is uniform within every count class. This constructs a channel on actual words.

## Why the exceptional part is small in operator norm

Small probability alone would not suffice. We claim that for each exceptional pair of positive joint probability,

```math
\frac{D_{uv}}{\sqrt{s_u t_v}}\le (n+1)^b e^{-a_0 n}
\qquad (3)
```

for fixed $b$ and $`a_0\gt0`$. Write $H$ for an empirical distribution on the five edges and $`H_1,H_2`$ for its marginals. With natural logarithms and relative entropy $`\mathcal D`$, put

```math
G(H)=\mathcal D(H\Vert P)
-\tfrac12\left(\mathcal D(H_1\Vert P_1)+\mathcal D(H_2\Vert P_2)\right).
```

Each marginal divergence is at most the joint divergence. Group the terms of the joint divergence by one endpoint. The difference from its marginal divergence is the mean divergence of the conditional distributions, nonnegative by the log inequality. Equality holds precisely when $`H/P`$ is constant on edges at that endpoint, including the all-zero case at an endpoint of zero mass. Thus $`G=0`$ requires constancy at both ends. Connectedness forces $`H=P`$. By continuity and compactness $G$ has a positive minimum away from the typical region, including its boundary at the stated tolerance.

For clarity, the probability of an empirical distribution $H$ on an alphabet of size $k$ in $n$ independent draws from $P$ lies between $`(n+1)^{-k}e^{-n\mathcal D(H\Vert P)}`$ and $`e^{-n\mathcal D(H\Vert P)}`$. Change the sampling law to $H$. Its own count vector is a mode, as transferring one unit from an above-target count to a below-target count increases the multinomial probability. The mode has probability at least $`(n+1)^{-k}`$, and the likelihood ratio is constant on the type. Apply the upper bound to each joint type, sum over at most $`(n+1)^5`$ possibilities and use the lower bounds on the two marginal probabilities. This proves (3). This is the classical [method of types](https://iest2.ie.cuhk.edu.hk/~whyeung/post/manuscript/06_SAEP/method%20of%20types.pdf#page=1).

The matrix of (3) has polynomially many entries. Its Frobenius norm $`\epsilon_n`$ is exponentially small, so the exceptional bilinear form on two unit vectors for the marginal norms has absolute value at most $`\epsilon_n`$. Taking both vectors constant gives $`\rho\le\epsilon_n`$. For centered unit vectors the second term of (2) contributes at most $`\epsilon_n^2/(1-\rho)`$ in absolute value, by applying the same bound against a constant on either side. This proves (1) for large $n$. For all $n$ use the contraction of conditional expectation. The use of the centered norm and products below is standard maximal correlation algebra, as in [Anantharam, Gohari, Kamath and Nair, version 1, pp. 3–4, Theorem 2 and proof](https://arxiv.org/pdf/1304.6133v1#page=3). Here the count coupling itself has been changed.

## The full supported operator

Use the following random operations in order.

1. Erase independently at rate $p$ from a full word.
2. Apply (2) independently in each block.
3. If there are more than $h$ stars, drop this outcome. Otherwise erase a uniform subset of the remaining signs to reach exactly $h$ stars.

Write $W$ for conditional averaging of a function of the output given the input, counting dropped outcomes as zero. Under $U$ the output before step 3 has law $`\pi_q`$. The retained output measure is $`r\pi`$ with $`1-r=e^{-\Omega(N)}`$ by the fixed positive gap $`\eta-q`$ and a binomial tail bound. The operator is positive and $`0\le W1\le1`$. Every retained output is compatible with its input. The output law used in the game is still $`\pi`$. This auxiliary operator is only a proof device.

Let $`P_d`$ denote orthogonal projection under $U$ onto the sign characters of degree at most $d$. Then for every column function $f$,

```math
\|(1-P_d)Wf\|_{2,U}\le(1-p)^{(d+1)/2}\|f\|_{2,\pi}.
\qquad (4)
```

Indeed the last two steps give a function on the first partial word of norm at most $`\|f\|_{2,\pi}`$ by conditional Cauchy–Schwarz, using $`r\le1`$. The adjoint of the first step sends the sign character on $S$ to the product of its visible signs, zero if any are missing. Those products are orthogonal under $`\pi_p`$ with squared norms $`(1-p)^{|S|}`$. Bessel gives (4). This first erasure is why step 2 need not respect the degree of an individual sign monomial.

We also use the adjoint of the **first two steps** to send densities from $U$ to $`\pi_q`$. On each block, functions of the sign count go to functions of the visible counts by permutation invariance. Constants go to constants, and centered functions to centered functions. On centered count functions the first step is contractive and the second costs the factor (1). The two estimates have different roles. Step 1 pays for high degree on arbitrary inputs. Step 2 pays for whole blocks on permutation-invariant inputs.
