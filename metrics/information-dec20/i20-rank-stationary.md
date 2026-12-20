# A stationary positive process with no bounded quantum memory approximation

RANK · `i20-rank-stationary` · 20 December 2026 · starting revision `cc9df1bd1` · [interval obstruction](i20-rank.md#the-middle-interval-has-unbounded-psd-rank) at `a48c1a011`

**Claim using the interval obstruction.** One stationary process on 36 letters has a time-independent linear realization on real symmetric four-by-four matrices preserving the PSD cone. Its infinite Hankel matrix has ordinary rank ten and real PSD rank four. Even two blocks separated by a single unobserved site are independent. Yet for each fixed memory dimension $d$, every sequential quantum generator has length-$N$ total variation error at least $`1-\exp(-c_d N)`$ for all sufficiently large $N$, for some $`c_d\gt0`$.

The target uses positive maps. A competing generator may use arbitrary complex completely positive (CP) instruments varying with the site and horizon. Its initial state is arbitrary. All persistent memory, including classical control, counts within $d$. Fresh randomness is free. No earlier outputs, correlated ancillas or shared seeds are available beyond that memory. We compare the full observed laws, with total variation half the absolute sum. The proof uses no conditioning on a rare outcome of the competitor.

## Homogeneous normalization

Write $`E=e_4e_4^{\mathsf T}`$, $`\omega=I_4/4`$, $`\Delta(X)=\mathrm{tr}(X)\omega`$, and $`\epsilon=1/4096`$. Use the following 35 maps, each scaled by $`\epsilon`$.

1. The reset $`X\mapsto\mathrm{tr}(X)E`$ and the test $`X\mapsto X_{44}E`$ have distinct labels.
2. For every $`s\in\{0,1\}^3`$ use four labels, each acting by $`X\mapsto D X D^{\mathsf T}`$. The choices of $D$ are $`A_s,B_s,A_s^{\mathsf T},B_s^{\mathsf T}`$ with

```math
A_s=\begin{pmatrix}2I_3&s\\0&1\end{pmatrix},\qquad
B_s=\begin{pmatrix}I_3&-s\\0&2\end{pmatrix}.
```

3. The central label sends the top three-by-three principal block $Y$ to $`C(Y)`$ there, with zeros elsewhere. Take $`C(Y)_{ii}=Y_{ii}+Y_{i-1,i-1}`$ cyclically and $`C(Y)_{ij}=-Y_{ij}`$ off the diagonal. It is positive since $`C(uu^{\mathsf T})=M(u)`$ from the [nonnegative form](i20-rank.md#a-finite-law-with-easy-prefix-cuts), and positive matrices are sums of such outer products.

Let $S$ be the sum of the scaled maps. The last label has map $`\Delta-S`$. For PSD $X$ each unscaled digit operation costs at most $`16\,\mathrm{tr}(X)`$ in trace by the squared Frobenius norm of its matrix. Reset and test each cost at most $`\mathrm{tr}(X)`$ and the central operation at most twice that. Hence

```math
0\preceq S(X)\preceq\mathrm{tr}(S(X))I_4
\preceq\epsilon(32\cdot16+4)\mathrm{tr}(X)I_4
\preceq\Delta(X).
```

This proves positivity of the completion on the whole cone. All 36 maps sum to a trace-preserving map fixing $`\omega`$. From initial $`\omega`$ assign word $w$ probability $`\mathrm{tr}(T_w(\omega))`$, where $`T_w`$ applies the labeled maps in reading order. Summing a terminal letter gives consistency, summing an initial letter gives stationarity, and summing an intervening letter replaces the memory by $`\omega`$ times the preceding mass. This proves the independence assertion.

## Full Hankel rank

The matrix of $`\Pr(uv)`$ for all finite words $u,v$ factors by $`T_u(\omega)`$ and $`T_v^*(I_4)`$, both PSD by self-duality under the trace pairing. These are simultaneous factors across all lengths. Ordinary rank is at most ten by the dimension of real symmetric matrices.

For row words take reset followed by two $A$ digits encoding $`x\in\{0,1,2,3\}^3`$ most significant first. The vector produced before outer product and scaling is $`(x,1)`$. For column words take the transposes of the two $A$ digits for $z$ in reverse order, followed by test. The matrix divided by $`\epsilon^6`$ is $`(1+x\cdot z)^2`$. It is the Gram matrix of the outer products of $`(x,1)`$. These span the symmetric matrices since an annihilator gives a quadratic vanishing on the grid, hence identically zero by interpolation in each variable. Ordinary rank is ten. Real PSD size three would give ordinary rank at most six, so size four is necessary.

## The same adverse interval after every history

For integer triples $`x,a`$ with coordinates from zero through $`2^m-1`$, write $`W(x,a)`$ for $m$ letters $A$ encoding $x$ most significant first followed by $m$ letters $B$ encoding $a$ least significant first. Let $`D(x,a)`$ denote the product in action order. Directly,

```math
D(x,a)e_4=\binom{x-a}{2^m}.
```

Indeed $A$ doubles the current top vector then adds the new digit, keeping the last coordinate one. Each $B$ subtracts its digit times the last coordinate then doubles that coordinate.

Consider the following length $`L=4m+3`$ words.

- Start with reset and $`W(x,a)`$.
- Apply the central label.
- Read $`W(z,b)`$ in reverse order with every digit matrix transposed, then test.

After any positive-probability history the target's next $L$ letters assign each such word probability

```math
\epsilon^L (z-b)^{\mathsf T} C((x-a)(x-a)^{\mathsf T})(z-b)
=\epsilon^L F(x-a,z-b).
```

Reset makes this independent of the entering normalized state, and the central operation discards the fourth coordinate. The right-hand digit product equals $`D(z,b)^{\mathsf T}`$. The test thus evaluates exactly the indicated quadratic form.

Take the interval consisting of the $B$ digits for $a$, the central label and the transposed $B$ digits for $b$. Use rows indexed by the two exterior pieces (reset and $x$, then transposed $z$ and test) and columns indexed by this interval. All row and column combinations occur in the selection, possibly with probability zero. The target submatrix $P$ is the parent's grid kernel times $`\epsilon^L 2^{4m}`$ by homogeneity. Choose $m$ large enough that its complex PSD rank exceeds $`d^2`$, by the [interval obstruction](i20-rank.md#the-middle-interval-has-unbounded-psd-rank).

For any competing normalized entering state, [complete positivity](i20-rank.md#one-necessary-test-of-common-transitions) bounds the corresponding submatrix rank by $`d^2`$. This uses the full joint probabilities on the selected words. No normalization by their mass occurs. The finite matrices of that rank or less form a closed set by the parent's compactness argument. Hence the entrywise absolute sum distance of $P$ to that set is positive. Half this distance, or any smaller positive $`\delta\lt1`$, lower bounds TV of the entire next-block laws whenever both histories have positive mass.

Apply the [conditional root fidelity bound](i20-rank.md#what-survives-approximation) to successive fixed-length windows. Here the target next-block law may depend on history. Only the selected submatrix must be constant. Writing $`p,q`$ for the full laws on $N$ letters, each common history contributes $`\sqrt{p(h)q(h)}`$ times a conditional affinity at most $`\sqrt{1-\delta^2}`$ on extension by $L$ letters. Histories absent from either law contribute zero. A final incomplete window cannot increase affinity. Thus

```math
1-\mathrm{TV}(p,q)\le\sum_w\sqrt{p(w)q(w)}
\le (1-\delta^2)^{\lfloor N/L\rfloor/2}.
```

This handles both boundaries, regardless of the competitor's choices of time-dependent operations. The constants can be very small. No explicit dimension growth rate follows here.

## Comparison and checks

[Fanizza, Lumbreras and Winter, v2, 5 May 2023, Theorems 7–8](https://arxiv.org/pdf/2209.11225v2#page=6) ([published](https://doi.org/10.1007/s00220-023-04913-4)) exclude finite quantum realizations via unique stable exponential and irrational power cones. In the present example a stable semidefinite cone is supplied explicitly. Even this is insufficient for a quantum realization. [Monràs and Winter, v1, 11 December 2014, Theorem 21](https://arxiv.org/pdf/1412.3634v1#page=25) specifies a condition on a cone of **maps**, beyond preservation of a semidefinite state cone. We use neither result as a premise. The quantitative statement allows the competitor to change at each horizon. Literature priority remains open.

[Lean](i20-rank-stationary.lean) proves `StationaryRank.witness` for the two coordinate folds at all lengths using only `propext`, `Classical.choice` and `Quot.sound`. The [integer controls](i20-rank-stationary.py) check 2,916 images and 81 normalizations, a ten-dimensional Gram minor, all 4,096 scale-one words and 256 sampled longer words after histories. These are author checks. The rest is handwritten and uses the parent interval lemma. Reproduce with the [same pinned environment](i20-rank.md#comparison-and-verification).

```sh
python3.13 -B metrics/information-dec20/i20-rank-stationary.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-stationary.lean)
```
