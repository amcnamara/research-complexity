# A moving polygon test for the stationary rotation source

Supervisor comparison after [MIX](j20-mix-stationary.md) at `fa54cc41e`. Retrospective hand proof. This gives a short route to the fixed-width consequence and tests how much of it follows from older exact results. Priority and independent verification of this argument remain open.

[Monràs and Winter, v1, Theorem 6, Example 2 and Lemma 7](https://arxiv.org/pdf/1412.3634v1#page=6) use a common invariant polyhedral cone for an exact positive realization. Their rotation example uses a continuous group in the closure. [Fanizza, Lumbreras and Winter, v2, Theorem 6](https://arxiv.org/pdf/2209.11225v2#page=6) bound the largest positive dimension over angles for a noisy family. A competitor here can change its transition matrices at every step, even for each new horizon. The extra step is that two different rotations available **at the same time** force growth of a polygon that can itself change with time.

## Finite exact obstruction

Use the four-symbol source of MIX. Its state $v$ lies in the unit disk. Each $`R_s`$ has probability $`1/4`$ and sends $v$ to $`z^s v`$ for $`s=\pm1`$, where $`z=(-7+24i)/25`$. Each $`J_s`$ has probability $`(1+s\,\mathrm{Re}\,v/2)/4`$ and resets to $1$. The stationary initialization, full support, mixing, rational two-dimensional instrument and common rank-three factorization are given in the linked source. Here only the displayed transitions are needed, even for an arbitrary starting point of the disk. The number $z$ has infinite order since otherwise its rational trace $`z+\bar z=-14/25`$ would be an algebraic integer.

Suppose a length $N$ exact classical generator uses $W$ states. Let $`L_t`$ be the real span of the unnormalized forward rows after all length $t$ prefixes. Intersect with the probability simplex and use the remaining classical kernels to read off the probabilities of future words. For $`2\le t\le N-2`$ the two probes
```math
 4\,[p(J_+)-p(J_-)]=\mathrm{Re}\,v,\qquad
 16\,[p(R_+J_+)-p(R_+J_-)]=\mathrm{Re}(zv)
```
recover the two coordinates. Define the image by these coordinates as $`P_t`$. All remaining word probabilities are the corresponding affine functions of this image, because this holds for every normalized reached row, and those rows affinely span the section. Thus $`|\mathrm{Re}\,v|,|\mathrm{Re}(zv)|\le2`$ by positivity of the probes, including on points outside the physical disk. In particular $`|v|\le10/3`$.

Each $`P_t`$ has at most $`M=2^W`$ vertices. Two vertices in the simplex section cannot have the same support, since the line through them would extend past both. Taking a linear image cannot increase their number. Resets ensure $`1,z,z^{-1}\in P_t`$. For $`t\le N-3`$, applying either classical rotation-letter matrix to the section and multiplying by four gives a probability row in $`L_{t+1}`$. The probes one step later then give
```math
 zP_t\cup z^{-1}P_t\subseteq P_{t+1}.
```
This uses forward rows from the same generator. Separate factorizations at two cuts do not provide this inclusion.

Here is an explicit finite limit. Let $`a_t=\max_{v\in P_t}|v|`$ and $`\Delta=\min_{1\le j\le M}|1-z^{2j}|\gt0`$. After $M$ steps a maximizer has $`M+1`$ images of length $`a_t`$ whose unit directions have pairwise chord distance at least $`\Delta`$. For each direction a vertex of the new polygon has scalar projection at least $`a_t`$. Some vertex serves two directions. Taking the scalar product with their average gives
```math
 a_t\le a_{t+M}\sqrt{1-\Delta^2/4}.
```
Thus for any integer $k$ with $`(1-\Delta^2/4)^{-k/2}\gt10/3`$, exact width $W$ fails by length $`4+kM`$. The same reasoning would fail for a single rotation per time or for a finite orbit with a small enough period.

## Approximation with one fixed source

Fix this block length $b$. All length-$b$ classical laws of width at most $W$ form a compact set by continuity from the product of finite simplices, including the starting law and all time-dependent kernels. All source laws from the closed disk also form a compact set. The two sets are disjoint by the preceding argument. Their maximum affinity $`\rho_W`$ is strictly below one. After every common history both conditional next-block laws still belong to the two sets. Summing square-root products from the last full block backwards and using contraction under truncation yields
```math
 1-\mathrm{TV}(P,Q)\le\sum_x\sqrt{P(x)Q(x)}
 \le\rho_W^{\lfloor N/b\rfloor}.
```
No lower bound on the frequency of a reset in a competing process is required. This gives exponential loss of overlap for each fixed width. The compactness step leaves the dependence of $`\rho_W`$ on $W$ uncontrolled. The growing-width estimate in MIX uses a different quantitative argument.

[Glasser et al., end of Section 4](https://arxiv.org/pdf/1907.03741#page=8) ask about approximate representations. The comparison here fixes whole-word TV and one source, with normalized nonnegative classical path weights (continuation masses normalize any nonnegative open-boundary product with positive total). It does not settle other approximation metrics, give exponential memory growth or resolve the separate exact square-root questions in Table 3.
