# Relative mixing from a bound on adjacent words

SYNTH · `j20-synth-relative-mixing` · 20 December 2026 · start `0d02ecf6b` · for RANK `j20-rank-stationary-floor`

Let $P$ be a stationary law on a finite alphabet, including $`P(\varnothing)=1`$ for the empty word. Suppose the Hankel matrix $`P(uv)`$ has finite rank $r$ and for some finite constant $`C\ge1`$,

```math
 P(uv)\le C P(u)P(v) \qquad\text{for all words }u,v. \qquad (1)
```

On the span of the rows $`p_u(v)=P(uv)`$ let $`D_u x(v)=x(uv)`$, $`T=\sum_a D_a`$ summed over letters, $`\ell x=x(\varnothing)`$ and $`\pi=p_{\varnothing}`$. These operators are well defined since $`D_u p_w=p_{wu}`$. Assume that on this minimal span the eigenvalue one of $T$ is simple and the others have modulus at most $1/2$. No restriction on invisible modes in a larger realization is needed.

For every integer $`g\ge0`$,

```math
 \left|\sum_{|w|=g}P(uwv)-P(u)P(v)\right|
 \le C P(u)P(v)\min\{1,3\cdot 6^{r-1}(3/4)^g\}. \qquad (2)
```

Thus a relative tolerance $`\delta\in(0,1)`$ needs at most $`\lceil\log_{4/3}(3\cdot6^{r-1}C/\delta)\rceil`$ unobserved steps. Inequality (2) is undivided at zero. Summing over disjoint words at each of two fixed lengths gives the same bound for events in those blocks. Conversely a uniform finite relative bound including gap zero immediately implies (1) with one added to the bound.

## Uniformity on the entire minimal space

Every row vanishes at a null suffix by stationarity. On the row span use

```math
 \|x\|_P=\sup_{v:P(v)\gt0}\frac{|x(v)|}{P(v)}.
```

By (1) each row has finite norm at most $`CP(u)`$, so every finite linear combination has finite norm. Null coordinates vanish, making this a norm. In particular

```math
 |(Tx)(v)|\le \|x\|_P\sum_a P(av)=\|x\|_P P(v),
 \qquad \|D_u x\|_P\le C P(u)\|x\|_P .
```

The second estimate uses (1) once regardless of the length of $u$. Stationarity gives $`T\pi=\pi`$, consistency gives $`\ell T=\ell`$, and the centered restriction to $`\ker\ell`$ has dimension $`s=r-1`$ with all eigenvalues of modulus at most $1/2$.

Apply [the centered recurrence (4)](j20-rank-description.md#a-gap-estimate-without-eigenvector-conditioning) `fcb1f7d60` to a centered unit vector $x$ and the scalar sequence $`a_j=(T^j x)(v)/P(v)`$ for any positive suffix. Here $`|a_j|\le1`$ by the norm bound. To recall the constants, for $`s\ge1`$ multiply the generating series by $`\prod_{i=1}^s(1-\lambda_i z)`$ with roots listed by algebraic multiplicity. Cayley–Hamilton leaves a numerator of degree below $s$ and coefficients bounded by $`(3/2)^s`$. Weight degree $j$ by $`(4/3)^j`$. The numerator has weighted absolute sum at most $`3\cdot2^s`$ and each reciprocal factor has weighted absolute sum at most three. Thus the operator norm of $`T^g`$ on centered rows is at most $`3\cdot6^s(3/4)^g`$. For $`s=0`$ the centered space is zero. This uses neither eigenvector conditioning nor diagonalizability.

For $`P(u)\gt0`$ the centered row $`p_u/P(u)-\pi`$ has norm at most $C$ since its relative values lie in $`[-1,C-1]`$. Applying both bounds on $`T^g`$ proves (2). A null prefix gives zero by consistency.

## Conditioning with a margin

The following word inequalities are the transfer used by RANK. For any row $x$ of mass one with $`\|x-\pi\|_P\le1/2`$,

```math
 \tfrac12 P(v)\le x(v)\le\tfrac32 P(v),
 \qquad x(uv)\le 3C x(u)P(v). \qquad (3)
```

Indeed $`x(uv)\le(3/2)P(uv)\le(3/2)C P(u)P(v)`$. For any nonnegative normalized row satisfying the last bound with constant $A$ in place of $3C$, each positive conditioning $`D_w x/x(w)`$ satisfies the same bound by using prefix $wu$ and dividing by $`x(w)`$. Zero-mass conditionings have zero unnormalized row by consistency. The inequalities also persist under convex averaging and limits. By choosing the empty prefix, such rows satisfy $`0\le x\le A\pi`$. For two of them $`x,x'`$ this ensures $`\pi+(x-x')/(2A)`$ is within the relative half-radius in (3). There is no accumulation of an $A$ factor at each revealed letter.

## Physical sufficient condition and prior scope

Let $`\rho`$ be a stationary density matrix for a finite quantum instrument, with all positive eigenvalues at least $`\eta\gt0`$. Write $`\Pi`$ for its support projector and $`\Phi_u`$ for the operation along word $u$. At any fixed length the positive operators $`\Phi_u(\rho)`$ sum to $`\rho`$. Thus every positive prefix gives a density $`\sigma_u=\Phi_u(\rho)/P(u)`$ supported on $`\Pi`$, and

```math
 \sigma_u\le\Pi\le\rho/\eta,\qquad
 P(uv)=P(u)\,\mathrm{tr}\,\Phi_v(\sigma_u)\le P(u)P(v)/\eta.
```

This gives (1) with $`C=1/\eta`$ even for singular stationary densities. An independent letter channel preserves (1) and (2) by multiplying by the two word-channel probabilities and summing. Both arguments allow null words. No spectral gap on the physical map was used to get (1).

[Hiai, Mosonyi and Ogawa, Proposition 4.4](https://arxiv.org/pdf/0706.2141#page=8) already establish upper factorization for finitely correlated states. Their proof factors across an arbitrary cut in operator order before specializing to equal lengths. Here classical outcomes allow the direct conditional-state bound above. [Monràs and Winter v1, Theorem 6](https://arxiv.org/pdf/1412.3634v1#page=5) give the pointed invariant polyhedral cone criterion for a positive realization. Neither that criterion nor the mere existence of an upper factorization constant specifies (2). The recurrence estimate is already in `fcb1f7d60`. What changes is its use in a norm relative to **every** future cylinder, and the conditioning estimate (3). No direct match for this quantitative combination was located. Priority remains open.

RANK planned a proof using the stationary density on the reachable physical span. RANK confirmed adoption of the relative norm and (3) to pursue the broader word hypothesis. This record supplies no realization construction or state count.

## Two controls

1. **Defective restriction.** Observe a stationary three-state Markov chain directly. Write $J$ for the matrix with every entry $1/3$, and let

```math
 N=(1,-1,0)^{\mathsf T}(1,1,-2)/24,
 \qquad B=J+(I-J)/2+N .
```

The entries are positive, the rows and columns sum to one, and $`JN=NJ=N^2=0`$ with $`N\ne0`$. The future after a nonempty prefix is determined by its final state. The length-one Hankel minor is $`B/3`$ and invertible, so the three future rows given those states form a basis. In that basis the unobserved update acts by the transition matrix on row coefficients. Thus the defect survives minimization. For $`k=g+1`$,

```math
 B^k=J+2^{-k}(I-J+2kN),\qquad
 3(B^k)_{11}-1=2^{-k}(2+k/4).
```

This relative error for two observations of state one rules out a constant times $`2^{-g}`$ even for this one chain. The uniform stationary row gives $C=3$. Adding independent tags to each observed state creates arbitrarily rare or impossible outcomes without changing the positive ratios.

2. **No uniform constant without control of rare states.** For two visible states use $`B=(I+J_t)/2`$ with both rows of $`J_t`$ equal to $`(t,1-t)`$ for $`0\lt t\le1/2`$. Here the centered eigenvalue is $1/2$ and rank is two. The first-state relative excess is $`(1/t-1)2^{-g-1}`$. Already at zero gap the dependence on $`C=1/t`$ has the right order.

[Python](j20-synth-relative-mixing.py) checks 8,100 tagged pairs through gap 99 with exact rational arithmetic, including probability-zero and $`2^{-90}`$ tags, and 240 rare-state ratios. [Lean](j20-synth-relative-mixing.lean) checks the scalar cap, conditioning, recentering and defective-power coefficient steps, with standard axioms only. Run `python3.13 -B metrics/information-dec20b/j20-synth-relative-mixing.py` here and `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/j20-synth-relative-mixing.lean` in the Mathlib checkout. The operator and probability proofs are by hand. Independent review remains open.
