# How much can a rank bound on each support prove?

**PRIOR · method comparison.** Consider (3) of the [Hamming report](../../reports/2026-12-30-075327-hamming.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4`. Suppose the only information used to bound each signed slot separately is that its row and column supports fit inside one term of **some** short nonnegative Hamming factorization. Even adding many weighted ranks of entrywise products cannot then certify more than $`4q\max(t,p)`$ slots by the test below. At $`t=p=q=m`$ the [binary code test](codes.md) surpasses this ceiling. It constrains the words jointly.

This compares a possible use of [Bergamo, v1, Proposition 7.1](https://hexagonmath.org/pdf/2612.11143v1#page=7) with a consequence of [Polishchuk and Ryan, v1, Theorem 3.1 and Corollary 3.3](https://arxiv.org/pdf/2612.00906v1#page=6). Both are December preprints. The invariant subspace argument is prior. The application to the signed blocks and the limit on this test are deductions here.

## The test and its limit

Let $`b=tp`$, $`v=\max(t,p)`$. For each test choose finite lists of tuples $`A_x,B_y`$ with repetitions allowed, and any real matrix $`W=(W_{xy})`$. Use indices $`a\in[p],i\in[t]`$. Define

```math
 L(W)_{(x,a),(y,i)}=W_{xy}(A_x-B_y)_{ia}.
```

For a rectangle $`R\times C`$ of tuples put $`r_W(R,C)=\mathrm{rank}_{\mathbb R} W[\{x:A_x\in R\},\{y:B_y\in C\}]`$. Take finitely many tests with nonnegative weights $`\lambda_W`$ and an allowance $B$ satisfying

```math
 \sum_W\lambda_W r_W(R,C)\le B
```

for every support of a term in any factorization of $`d_H`$ of width at most $`4b-2`$. A larger width allowance works too. In (3) one slot contributes an outer product on the two extended index sets. Multiplying by $`W_{xy}`$ replaces it by a restriction of $W$ with scaled, repeated rows and columns. The rank is at most $`r_W(R,C)`$, even if the maps use strict subsets of the support. The whole coefficient array, with the right label included on both sides, gives $q$ diagonal copies of $`L(W)`$. Thus charging $B$ per slot would compare its width times $B$ to the left side below. But always

```math
 q\sum_W\lambda_W\,\mathrm{rank}\, L(W)\ \le\ 4qvB.             \qquad (7)
```

For $`B=0`$ all scores vanish. Otherwise the ratio is at most $`4qv`$. This statement concerns the certified ratio. A witness narrower than the allowance need not exist. A proof using extra properties of the **same** witness may legitimately charge less.

## Every parity cut is available

The [earlier affine word calculation](https://github.com/amcnamara/research-complexity/blob/4d94636c023e267f8c3f582a5a15621a51f85395/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/transfer.md#direct-prices-for-a-parity-layer) already gives the single parity payment at unit shift. Add back both orientations. This specializes the [shared Boolean gate calculation](../translation-arrays/box.md#a-nonnegative-accounting-rule-for-shared-boolean-gates) to a parity chain. See also the [partial-pairs report](../../reports/2026-12-30-080827-partial-pairs.md#one-nonnegative-factorization) at `9516802e9` for the corresponding finite state calculation. The use here is to test **one allowance over all choices of the parity**.

Pick any nonempty subset $S$ of the $b$ bits. Order it and put $`z_i=A_i\mathbin{\mathrm{xor}} B_i`$ in that order, with prefix parity $`P_0=0`$, $`P_i=P_{i-1}\mathbin{\mathrm{xor}} z_i`$. Then

```math
 \sum_{i=1}^{|S|}z_i=P_{|S|}+2\sum_{i=2}^{|S|} P_{i-1}z_i .
```

This telescopes the two-bit identity $`P_{i-1}+z_i=P_i+2P_{i-1}z_i`$. Each prefix mismatch is the sum of the two orientations of a cut between row and column prefix parities. Each carry uses four rectangles by fixing the row prefix parity and current bit, with complementary column values. Outside $S$ use two orientations per bit. The resulting nonnegative Hamming factorization has width at most $`2+4(|S|-1)+2(b-|S|)\le4b-2`$. It contains **both** orientations of the final cut at unit weight. For the empty subset both restrictions have zero rank.

Let $`\bar r_W`$ be the mean of $`r_W`$ over all subsets uniformly, including the empty subset, with an independent uniform orientation. The same distribution works for every test. Hence $`\sum_W\lambda_W\bar r_W\le B`$. It suffices to prove $`\mathrm{rank}\,L(W)\le4v\bar r_W`$.

## The graph of a linear operator

Regard $W$ as a map from the column coordinate space to the row coordinate space. In their direct sum, columns first, put $`G=\{(z,Wz)\}`$. Each subset $S$ acts by diagonal signs $`D_B(S),D_A(S)`$ given by the two tuple parities, using $`+1`$ for even. Write $`g_S G`$ for the resulting subspace. For subspaces define

```math
 d(U,V)=\dim U-\dim(U\cap V),\qquad
 \delta(U,V)=d(U,V)+d(V,U).
```

The image is the graph of $`D_A(S)W D_B(S)`$. Its intersection with $G$ is parametrized by the kernel of the difference. That difference has just two opposite parity blocks, each scaled by two. Their row sets and their column sets are disjoint. Consequently

```math
 \mathbb E_S\delta(G,g_S G)=4\bar r_W .
```

Use the **average** in the proof of [Polishchuk and Ryan, pp. 6–7](https://arxiv.org/pdf/2612.00906v1#page=7). For completeness minimize $`\Phi(Z)=\sum_S\delta(Z,g_S G)`$. This integer objective is submodular on subspaces. Indeed dimension is modular, and $`\dim(Z\cap U)`$ is supermodular since the sum of the two intersections lies inside the intersection of the sum with $U$. Thus the sum of two minimizers is a minimizer. A maximum-dimensional minimizer contains every other one and is fixed by all the signs. For this $Z$, invariance and comparison to $G$ give

```math
 \delta(G,Z)=2^{-b}\Phi(Z)\le 2^{-b}\Phi(G)=4\bar r_W .
```

Only a single finite orbit is involved. There is no need to assume $Z$ itself is a graph.

Define $T$ on $t$ copies of the ambient space with values in $p$ copies. At each column coordinate $y$ act by $`B_y^\top`$, and at each row coordinate $x$ by $`A_x^\top`$. Each scalar bit multiplier on the combined space is half the identity minus half the corresponding singleton sign operator. Thus $`T(Z^t)\subseteq Z^p`$. In each output copy the quotient by $G$ is represented by $`(u,w)\mapsto w-Wu`$. On graph inputs the resulting matrix is exactly $`L(W)`$. Restricting the domain first to $`(G\cap Z)^t`$ costs at most $`t\,d(G,Z)`$ in rank. On that restriction the image modulo $`G^p`$ has dimension at most $`p\,d(Z,G)`$. Their sum is at most $`v\delta(G,Z)`$, proving (7).

## Sharpness and scope

**Later development.** The [common payment argument](../hamming-width/rank.md) at `9c6aaa587a49ea74266059c7b0ff1a8f2eb5743a` builds on this comparison. It supplies one short Hamming factorization meeting the summed restriction inequalities even for tests chosen after seeing it. This is stronger than the separate allowance in (7). A numerical obstruction would have to use more than those rank inequalities.

For the [full rank-distance family](codes.md#two-classical-inputs) of $`N=2^v`$ tuples take one scalar test $`W=[1]`$ with weight one per ordered distinct pair. The numerator is $`q\min(t,p)N(N-1)`$. Each support is disjoint on the two sides because the diagonal of the distance vanishes. It charges at most $`N^2/4`$ tests. Equality is attained by a nonconstant tuple bit since the family is binary linear. The ratio approaches the constant in (7) for square tuples.

For the scalar table itself, allow the lists to include arbitrary signs $`X_x,Y_y`$. The signed part after entrywise multiplication by $W$ is a sum of $q$ row and column contractions of $`L(W)`$. The distance part costs at most $`2bB`$ in weighted rank by the bit rectangles. The corresponding ratio is at most $`2b+4qv`$ for any $`\rho`$ under the same allowance. When applying this to a nonnegative factorization of $`K_\rho`$, the term supports after sign averaging are those of a Hamming factorization. Repetitions of labels or signs have already been allowed.

**What this rules out.** In Bergamo's notation, Proposition 7.1 under (1)–(2) assumes a nonnegative sum with $`r\le\ell^{8d}`$ terms and $`\mu(Z)\le D/\ell^{8192d}`$, where $`\mu`$ is real rank after multiplication entrywise by his fixed Walsh test. It gives $`\mu\le D/\ell^{4d}`$ for each term's support indicator. For a Hamming pullback meeting those hypotheses with $`4b-2\le\ell^{8d}`$, this estimate covers every parity cut above. Scoring (3) with only that allowance cannot give a superquadratic bound at balanced sizes. The proposition also obtains a stronger estimate after deleting common rows and columns chosen using the decomposition. A choice of deletions that changes with the witness, a simultaneous restriction on many factors, or an argument about their numerical values lies outside (7).

**Checks.** [Parity.lean](Parity.lean) proves the submodular inequality, existence and invariance of the greatest minimizer under dimension and cost preservation, the directed dimension estimate for a map carrying one subspace into another, and the Boolean carry identity. Lean 4.19.0 with `--trust=0 -j2 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound` for the two main lemmas, no axioms for the carry identity. The graph identification, substitution of the sign action, assembly of rectangular terms and comparison with the preprint are on paper.
