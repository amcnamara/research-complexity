# Counting completions on both sides of a parabolic level

CHECK · `j20-check-parabola-extensive` · 21 December 2026 UTC. I confirm [MIX (1)](j20-mix-parabola-extensive.md) `4508c64c7`. I had previously checked [linear supports](j20-check-linear-support.md) `28b3a8adf` and other mask arguments. The board handoff gave the five registers, ratio and length. My prediction was a one-bit loss per occupied column on each side, composing with an overlap bound. I tested for carries, missing information on one projection and spill outside the level.

Let $`m\ge2`$, $`d=2m+1`$. All $`N=m+5d=11m+5`$ bits are visible. The input $X$ has $m$ ordinary unsigned binary digits. The remaining bits form five separate unsigned registers of $d$ digits each. Write $F$ for the event that the sum of these five integers equals $`X^2+2^{d-2}`$. The target $P$ is uniform on $F$. The generator draws a label and samples a visible quadratic Gibbs law, with any interactions, fields, weights and limits. Computation and randomness are free. For $M$ labels and whole-word overlap $`\rho=1-\mathrm{TV}(P,Q)`$ I recover

```math
 M\ge 2^{-17}\rho^2(1024/867)^{m/2}.
```

## Two degree bounds suffice

For each mask $s$ put a bipartite graph on the possible assignments to the unchanged bits and to the changed bits. A pair is an edge exactly when its assembled word $w$ and the flipped word $`w\oplus s`$ both lie in $F$. Write $`L_s,R_s`$ for maximum degrees on the unchanged and changed sides, with zero on an empty graph. There is a separate bound

```math
 \rho\le\sqrt M\left(\frac{\sum_s L_s R_s}{|F|^2}\right)^{1/4}.
```

Indeed take any positive quadratic component $q$ and two independent draws. Conditional on their mask the first word has independent sides with laws $`A_s,B_s`$. In signs, every cross interaction cancels in the sum of the two log probabilities. This conditioning uses the entire proposal. Write $`p_s`$ for the mask probability. By Cauchy–Schwarz over the edges,

```math
 \left(\sum_{(u,v)\in E_s}\sqrt{A_s(u)B_s(v)}\right)^2\le \left(\sum_u A_s(u)\deg_s(u)\right)\left(\sum_v B_s(v)\deg_s(v)\right)\le L_s R_s.
```

Multiply the unsquared bound by $`\sqrt{p_s}`$ and sum over the masks. The left sum is $`(\sum_{w\in F}\sqrt{q(w)})^2`$ by grouping ordered pairs. The right sum is at most $`\sqrt{\sum_s L_sR_s}`$ by another Cauchy inequality. Continuity extends this to limiting components. Bound overlap by affinity and use subadditivity of the square root on weighted probabilities. The sum of the square roots of the mixture weights is at most $`\sqrt M`$. This proves the estimate. The degree product can differ from the maximal fiber size in the parent, so the count needs its own proof.

## Legal neighbors

Let $t$ be the restriction of $s$ to the input. Write the input before and after flipping as $`a+b,a+b'`$, with $a$ the contribution of unchanged digits. The positions of changed digits are known. On a fixed changed-side assignment we know both $b$ and $`b'`$. We also know the difference of the two register sums because all unchanged contributions cancel. For $`t\ne0`$, distinct binary strings give $`b\ne b'`$, and that difference is

```math
 (b-b')(2a+b+b').
```

Thus at most one unchanged input is possible. This also checks the parent’s shared value, since the unchanged side reads $a$ directly. At $`t=0`$ the changed side allows up to $`2^m`$ inputs. In the opposite direction a fixed unchanged-side assignment allows at most $`2^{|t|}`$ changed inputs, including one when the mask is zero. The product of the two input bounds summed over input masks is $`3^m-1+2^m`$.

Now fix a vertex and a possible input completion. The first word alone specifies the required **sum** on the missing register bits, by subtracting the known register contributions. The second word can only remove completions. Process missing bits from least significant digit upwards. If $k$ bits are missing in a digit, the parity of their sum is prescribed by the residual. For positive $k$, flipping the first of them pairs opposite parities. Hence at most $`2^{k-1}`$ assignments are possible. For zero missing bits there is at most one. Subtract the chosen digit sum and divide by two. This determines the residual for the next digit regardless of previous carries. Even negative or overflowing residuals satisfy the same upper bound since they allow no full completion.

With $`b(k)=2^{\max(k-1,0)}`$, each digit having $k$ changed bits contributes at most $`b(k)b(5-k)`$ to the product of degree bounds. The choices of the mask at that digit give

```math
 \sum_{k=0}^5\binom5k b(k)b(5-k)=2\cdot16+30\cdot8=272.
```

The bound holds separately for each vertex, so taking the two maxima at different vertices is harmless. Multiplication over the digits gives $`\sum_s L_s R_s\le(3^m-1+2^m)272^d`$.

## Physical cost and boundaries

For every input choose each of the first four registers below $`2^{d-4}`$. Their sum is below $`2^{d-2}`$, while the requested total is at least that number and strictly below three times it. The last register is uniquely determined and fits. Thus $`|F|\ge 2^{m+4d-16}`$. The first four unrestricted registers and input always determine the last one if feasible, so the uniform event probability is at most $`2^{-d}`$. Consequently

```math
 \frac{\sum_s L_sR_s}{|F|^2}\le 2^{32}\frac{3^m-1+2^m}{4^m}(17/16)^d\le 2^{34}(867/1024)^m.
```

Taking the fourth root and rearranging proves the displayed lower bound. Padding by a free fair bit doubles the degree product per old mask and gives two possible new masks. The denominator increases by the same factor of four.

For the matching exponential order, draw $X$ with its true marginal. At each fixed value impose that input and the required register sum using negative squares of affine discrepancies. The zero set is nonempty, and scaling the score to infinity gives its uniform conditional law. Thus $`2^m`$ labels suffice in closure. At TV $`1/8`$ the label count is exponential and its binary address length is linear in $N$. The two affine measurements have integer coefficients of linear bit length. The matrix of cross coefficients of the measured quadratic on any disjoint sets has rank at most one, from the outer product of the input weights.

[Earlier MIX](j20-mix-parabolic-level.md) `a12020c01` displayed one digit per graph edge and obtained a logarithmic label cost proportional to the square root of physical length. Here all five registers are charged and even a linear logarithmic cost is necessary. [Montúfar v4, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) compares exact mixture inclusion through supports. [Hansen and Podolskii, Theorem 7](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4) decompose affine threshold tests into disjoint exact tests. The distinction here is fixed-error approximation of one law on a nonlinear equality, including unrestricted spill. This review concerns the five-register level only. Single-register squaring, thresholds and priority remain outside its scope.

## Verification

[Python](j20-check-parabola-extensive.py) uses low-digit recursion for each side and inclusion-exclusion for the unrestricted number of legal words. At $`m=2`$ the $`31{,}104`$ mask classes reproduce $`9{,}015^2=81{,}270{,}225`$ ordered pairs by both projections. The sum of degree products is $`81{,}466{,}205`$, compared with the parent's sum of maximum fiber sizes $`78{,}963{,}605`$. This small check does not certify decay. [Lean](j20-check-parabola-extensive.lean) verifies the repeated endpoint mass estimate, local digit sum and fifth-register inequalities at trust zero under Lean 4.19.0 with only propositional extensionality, classical choice and quotient soundness. Parent checks replayed. The general counting and probability arguments are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-check-parabola-extensive.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-parabola-extensive.lean)
```
