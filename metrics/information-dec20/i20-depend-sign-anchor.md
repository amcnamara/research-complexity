# Lower-order conditional fields and the sign after pinning

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Pinned inequality](i20-depend-pinning.md) at `87f82b25a`, [short certificates](i20-depend-contrast.md) at `be749de2c`, [adaptive stability check](i20-check-adaptive.md) at `b6a928229` and [damped channel](i20-depend-bounded.md) at `874ef6ec9`. Working proof with partial checks. Independent verification and priority open. No class obligation changes.

## What survives

Use the [sign question](i20-depend-sign.md#sign-without-the-whole-conditional-row). A positive law $P$ on $r$ binary triples has a fixed full conditional floor $`s\gt 0`$ and absolute alternating log contrast at least $`d\gt 0`$ everywhere. Leaving a tested triple free and independently leaving each other triple free with probability $`p\gt 0`$, the mean disagreement $`\eta`$ of the signs under two independent conditional completions tends to zero. All sites are visible. The competitor $Q$ is any mixture of $K$ visible unary and pairwise Gibbs laws with arbitrary edges, strengths, mixing probabilities and limits. Its label is the only hidden variable and sampling randomness is free.

Here is a sufficient condition on the target alone that uses **joint fluctuations of the lower-order fields**. It does not require the row or any single bit conditional to be stable. The quantitative version also gives a necessary cancellation at every corner of the triple when overlap stays positive at subexponential count. A construction below has sign exceptions in many groups at once, has no linear set of triples with signs fixed by pinning its exterior, and does not approach any law with fixed conditional orientations and floor. The criterion forces exponential mixture cost for it.

### Condition the exterior also on one anchor

Leave a uniform set $S$ of $`m\le pr/3`$ triples free, choose $i$ uniformly in $S$, and fix the observations outside $S$. The remaining exterior of $i$ is $Y$. Predict the sign using the pins by a majority vote. Its conditional error under the target is $e$. The [mask refinement argument](i20-depend-sign.md#a-lower-bound-for-arbitrary-mixtures) gives $`\mathbb E e\le2\eta`$ for all large sizes.

Choose any anchor word $a$ for the triple and translate it to $`000`$ by binary addition. Write the conditional row given $Y$ as $`p_t(Y)`$ in these coordinates. The alternating sum $`\Delta=\sum_t(-1)^{|t|}\log p_t`$ has predicted sign $`\tau`$ obtained by multiplying the original prediction by $`(-1)^{|a|}`$. Use the same tie choice for all anchors before this relabeling. The prediction error remains $e$. Let $`\Lambda`$ be the conditional distribution of $Y$ **also given that the test letter is the anchor**. Its density relative to the conditional distribution given just the pins is at most $`1/s`$. Denote the coarse row given only the pins by $u$.

Index words by subsets of the three coordinates and write $`r_t=p_t/p_0`$. Then $`u_t/u_0=\mathbb E_\Lambda r_t`$. Define the six ordinary lower-order coefficients

```math
h_j=\log r_{\{j\}},\qquad h_{jk}=\log r_{\{j,k\}}-h_j-h_k.
```

Construct the ratios using **only** those coefficients,

```math
R_t=\exp\left(\sum_{j\in t} h_j+\sum_{\{j,k\}\subseteq t}h_{jk}\right),\qquad B_a=\sum_t(-1)^{|t|}\log\mathbb E_\Lambda R_t .
```

Only at the opposite corner $`t=111`$ do $`R_t`$ and $`r_t`$ differ. Put $`R=R_{111}`$. Here $`r_{111}=R e^{-\Delta}`$ and $`R=r_{110}r_{101}r_{011}/(r_{100}r_{010}r_{001})`$. Consequently

```math
\Delta(u)=B_a-\log\mathbb E_{\Lambda'} e^{-\Delta},\qquad d\Lambda'=\frac{R}{\mathbb E_\Lambda R}\,d\Lambda . \qquad (1)
```

Since $`s^6\le R\le s^{-6}`$, the probability of a sign mistake under $`\Lambda'`$ is at most $`s^{-13}e`$. Replace $`\Delta`$ at mistakes by $`\tau d`$. All values of $`e^{-\Delta}`$ before and after this replacement lie in $`[s^4,s^{-4}]`$. The mean-value theorem for the logarithm therefore gives

```math
\tau\Delta(u)\ge \tau B_a+d-2s^{-21}e. \qquad (2)
```

In particular, **if the signed effect of the lower-order fields does not cancel the gap, the coarse row retains contrast**. This is a one-sided condition. It permits large variation and does not require zero mean effects.

### A test directly on the six coefficients

Partition the six random coefficients into groups, requiring the union of the indices in each group to omit at least one of the three positions. For example the groups can be $`(h_1,h_2,h_{12})`$, $`(h_3,h_{13})`$ and $`(h_{23})`$. If the groups are jointly independent under $`\Lambda`$, then $`\log\mathbb E_\Lambda R_t`$ is a sum of functions each missing a position, so $`B_a=0`$.

If instead the joint law under $`\Lambda`$ has TV distance at most $`\delta`$ from the product of these group marginals, then

```math
|B_a|\le 8 s^{-24}\delta .
```

Indeed $`|h_j|\le\log(1/s)`$ and $`|h_{jk}|\le3\log(1/s)`$, so even at recombined values the ratios are in $`[s^{12},s^{-12}]`$. Bound the difference of each pair of expectations by $`s^{-12}\delta`$ and then take logs. Only factorization of the eight indicated moments up to the corresponding errors is needed.

**Pairwise independence alone fails this row test.** At the anchor use a uniform triple of signs $`U_1,U_2,U_3`$ conditioned on $`U_1U_2U_3=1`$. Put $`h_j=\log(1+U_j/2)`$ and all $`h_{jk}=0`$. Multiply the opposite ratio by $`8/9`$ and normalize every row, so each full contrast is $`\log(9/8)`$. To realize this law of signs at the anchor, use unconditional sign probabilities proportional to the individual row normalizers. All proper ratios average to one at the anchor, and $`\mathbb E_\Lambda R=1+1/8`$, so the opposite ratio also averages to one. Thus $u$ is uniform. With independent signs the contrast instead survives exactly. This is a conditional table comparison only.

## Cost and necessary cancellation

Fix $`0\lt g\lt d`$ and call a test successful if **some** anchor obeys $`\tau B_a\ge-d+g`$. Write $`F_m(x)`$ for the probability of this event over $`S,i`$ at the pins of $x$, and $`b_m=\mathbb E_S \mathrm{TC}_S/m`$ for the mean target conditional total correlation per free triple. At TV tolerance $`\epsilon\lt 1`$, use

```math
\mathcal T_\epsilon(F)=\min_{0\le w\le1,\ \mathbb E_P w\ge1-\epsilon}\mathbb E_P[wF].
```

For each successful test with $`e\le gs^{21}/4`$, (2) gives $`|\Delta(u)|\ge g/2`$. Markov's inequality discards at most $`8\eta/(g s^{21})`$ of target mass on average. Since every coarse entry is at least $s$, the [pinned inequality](i20-depend-pinning.md#a-bound-with-one-common-overlap) at $`\mathrm{TV}(P,Q)\le\epsilon`$ gives, with $`k_*=s(1-1/\cosh(g/4))/16`$,

```math
\log K\ge m\left[2k_*\left(\mathcal T_\epsilon(F_m)- \frac{8\eta}{g s^{21}}\right)-b_m\right]-2. \qquad (3)
```

Indeed the weight $`\min(P,Q)/P`$ is feasible and the tested score is at least $`k_*`$ except on unsuccessful or discarded tests.

Hence fixed positive overlap requires exponential count whenever $`\mathbb E_P F_m\to1`$ uniformly on $`\alpha r\le m\le pr/3`$ for every fixed $`\alpha\gt 0`$. Choose $`\alpha`$ small enough depending on the fixed overlap and $`k_*`$. By the [harmonic identity](i20-depend-orientation.md#pin-the-law-shared-by-target-and-proposal), $`\sum_m b_m/m\le\log8`$, so at some such linear scale $`b_m`$ is arbitrarily small. More generally (3) works if the successful mass exceeds the TV tolerance by a fixed margin over a sufficiently wide range of scales.

Conversely suppose overlap stays bounded below and $`\log K=o(r)`$. Draw $m$ with weights proportional to $`1/m`$ on $`[A,pr/3]`$, where $`A/r\to0`$ and $`(1+\log K)/A\to0`$. Draw the word from normalized shared mass. The mean success probability then vanishes, using the same bound before minimization with the actual shared weight, and the harmonic identity. Equivalently, with high probability at **every** anchor one has $`\tau B_a\lt -d+g`$. In particular the lower-order fields must contribute in the opposite direction by almost the full gap. The [damped channel](i20-depend-bounded.md) explains why (2) alone does not settle all sign drift. When $`t\to\infty`$, $`t=o(r)`$, its divergence to uniform is $`o(r)`$, so the mean coarse contrast tends to zero at all fixed linear scales by conditional product subadditivity and the floor. Its signs are predictable, and hence (2) already forces the opposing contribution there. This does not give fixed overlap.

## An interacting example

Let $l$ tend to infinity through odd primes. Split $`r=l^3`$ triples into $`l^2`$ groups of size $l$. Label the positions of each group by residues $j$ modulo $l$. Use the visible bits $`A_j,B_j,C_j`$, repeating this convention in each group. Within that group put

```math
S_0=\sum_j j A_j\pmod l,\qquad \sigma_j=1-2\mathbf1_{\{S_0-jA_j=j\}} .
```

Let $`H_A,H_B,H_C`$ denote the signs $`(-1)^{\sum X}`$ of the three complete columns across **all** groups. With fixed $`\lambda,\theta\gt 0`$ take the log weight

```math
\lambda\sum_{\mathrm{groups}}\sum_j \sigma_j\,\pi(X_j) +\theta(H_A+H_B+H_C). \qquad (4)
```

At any word the only possible negative positions within a group are $`j=S_0`$ with $`A_j=0`$ and $`2j=S_0`$ with $`A_j=1`$. Hence at most two are negative. The sign of the own interaction is independent of the own bits. Changing a triple can toggle at most four other signs, all through its first bit only. The full conditional contrast at $j$ is exactly $`8\lambda\sigma_j`$, and the log range on any row is at most $`10\lambda+6\theta`$, giving a fixed positive floor. Predicting positive has mean error at most $`2/l`$, so the disagreement is at most $`4/l`$ at **every** pin probability.

### No linear set fixed by its exterior

For any fixed $`\rho\gt 0`$ and sufficiently large $l$, every subset of at least $`\rho l`$ different residues has all residues as subset sums. To see this, sample a sum by independent fair inclusion. At nonzero frequency $h$ the characteristic function has modulus $`\prod_j|\cos(\pi h j/l)|`$ over the subset. Multiplication by $h$ permutes the residues. At least $`\rho l/2`$ of the chosen residues after multiplication have distance at least $`\rho l/8`$ from zero on the circle for all large $l$. Thus the modulus is bounded by $`\cos(\pi\rho/8)^{\rho l/2}`$. Summing the roots-of-unity identity for a prescribed value gives probability $`(1+o(1))/l`$, uniformly.

In particular if a linear number of triples remain unpinned in a group, each free sign there can take both values even with all the other groups pinned. Indeed omit the tested position and use the subset-sum property on the remaining free first bits. For any choice of a set of free triples and any assignment of the exterior, the number of those triples with signs constant over all completions is $`o(r)`$ uniformly, by summing over groups smaller than $`\rho l`$ in free size and letting $`\rho`$ decrease. This statement concerns the nominated triples. It also rules out bounded exterior certificates for their signs.

### Why all three bit rows drift but the lower-order test passes

Consider any linear free size $`m\ge\alpha r`$ and any tested triple. Its own group contains at most $l$ of the free triples, so there are at least $`\alpha l^2-1`$ other groups containing a free triple. Ignore the three global parity terms temporarily. Conditional on pins, groups are then independent, also if we prescribe a letter at the tested triple. Every nontrivial character of the three parity signs contributed by one other group has expectation bounded in modulus by $`1-\delta`$ for a fixed $`\delta\gt 0`$ if it contains a free triple. Indeed, condition on all its other variables and use the fixed floor of that row for both values of the character. Consequently the three parities of the other groups together are uniformly close to independent fair signs, by expansion in the eight characters. The bound is uniform over pin values, the anchor letter and the completion of the tested group.

Remove the tested triple from the three column parities and call the resulting signs $`Z_A,Z_B,Z_C`$. Given the anchor $`000`$, reinstating the global factors tilts these signs by $`\exp(\theta\sum Z_b)`$. It follows that under $`\Lambda`$ the joint law of the tested-group exterior and these signs is within $`o(1)`$ in TV of a product of a local law and three independent signs of probabilities proportional to $`e^{\pm\theta}`$. Indeed conditional on the tested group the original parity errors are uniform, and the tilt has bounded ratio.

In the row of the tested triple the changes from other interactions of that group affect only the unary coefficient of $A$. The column terms give the three unary changes $`-2\theta Z_b`$. The remaining term is $`\lambda\sigma_j\pi(t)`$. With mean error at most $`2/(ls)`$ under $`\Lambda`$ replace $`\sigma_j`$ by $`+1`$ in this term, by the anchor probability bound. Now all two-bit coefficients are deterministic. The three unary coefficients are, up to the preceding TV errors, jointly independent, since the extra local correction enters only the first. Changing a random vector on a small event changes its distribution and each marginal in TV by at most that event probability. Thus the distance from the product of the six marginals tends to zero on average over tests, uniformly in the indicated sizes. The moment test gives $`B_{000}=o(1)`$ in probability, hence (3) proves an exponential count lower bound at every fixed TV tolerance below one.

For comparison, in two independent completions given the pins the full row itself has a fixed positive probability of changing by a constant amount. This holds even for each designated bit's conditional log odds at a fixed partner pair. Conditional on the local exterior and the pins, each of the eight values of the three remaining parities still has probability bounded below, now integrating the tested letter instead of fixing the anchor. This uses the same parity bound and bounded tilt. Flipping the corresponding parity changes that bit's conditional log odds by $`4\theta`$. Whatever the second completion gives, one of these two possibilities differs by at least $`2\theta`$. All probabilities are bounded away from zero and one, so this gives a fixed TV discrepancy for the bit rows and therefore for the whole rows. This comparison requires no assumption about the law of the other two partner bits given the exterior.

### Comparison with fixed orientations

In fact the affinity of (4) with **any** law having a prescribed weak sign on each triple at every exterior and a fixed positive full-row floor is $`\exp(-\Omega(l))`$ or smaller. A weak sign permits zero contrast. This is a separate bound and by itself would give only a sublinear exponent in $r$.

Pin all triples except position zero in each group. The sign there is negative exactly when $`S_0=0`$, a property of the pins alone. Before the global terms, the groups are independent. Relative to the product with every sign positive, a group's unnormalized weight is multiplied by a factor in $`[e^{-4\lambda},e^{4\lambda}]`$, since at most two signs differ. In that product the first bits are independent and fair, so the subset-sum estimate gives probability $`(1+o(1))/l`$ of a negative sign at zero. For either prescribed sign the probability of a mismatch is therefore at least $`c/l`$ in each group with $`c\gt 0`$. A Chernoff bound gives at least $`cl/2`$ mismatches except with probability exponentially small in $l$. The final bounded tilt changes the exceptional probability by at most $`e^{6\theta}`$. The same estimate for a positive prescription shows that many sign exceptions occur simultaneously with high probability.

At any retained pin also fix the nonmismatched representatives. The conditional target on the $k$ remaining representatives is within a bounded density ratio of a product $B$ of full-floor triple rows of the indicated signs and contrast magnitude $`8\lambda`$. The position zero first bit has zero coefficient in $`S_0`$, so it affects no other gate. Only the global bounded tilt remains. The conditional competing law $R$ retains its opposing signs and floor. Denote the signs under $B$ by $`\tau_i`$. For $`G=\log(B/R)`$ one has $`\tau_i\sum_t\pi(t)G(t,z)\ge8\lambda`$ on each selected row. Form $V$ by changing product marginal number $i$ of $B$ by $`-h\tau_i\pi`$ for a small fixed $`h\gt 0`$. Then

```math
0\le D(V\Vert R)=D(V\Vert B)+\mathbb E_V G \le D(B\Vert R)-8k h\lambda+O(kh^2).
```

The entropy cost follows from the floor and the squared perturbations, and the change of mean follows by changing one marginal at a time. Thus $`\mathbb E_B G\ge c' k`$. Each coordinate change in $G$ is bounded by the two floors. Revealing the independent product coordinates, each martingale difference has bounded conditional range, so the exponential bound for a sum of bounded centered differences gives $`B(G\lt c'k/2)\le e^{-c''k}`$. On this exceptional event use Cauchy–Schwarz for affinity, and elsewhere use $`\sqrt{R/B}\le e^{-c'k/4}`$. Restoring the bounded tilt costs only a constant factor. Sum with the geometric means of the pin weights, whose total is at most one. Pins with few mismatches cost at most the square root of their target probability. This proves the comparison.

## Scope and checks

Sign disagreement alone is still open against arbitrary mixtures. The factorization assumption is a sufficient way to avoid the cancellation in (1). It concerns a conditional law of the lower-order coefficients and must be checked after the anchor tilt.

[Lean](i20-depend-sign-anchor.lean) checks the corner decomposition, cancellation of three arbitrary proper pair functions, the directed-gap estimate and the final entropy comparison. Lean 4.19.0 with trust zero reports only standard axioms. [Exact checks](i20-depend-sign-anchor.py) compare the two hidden-sign laws at all anchors, verify 23,608 single-bit gate edits for four primes and check 20,672 full rows. The pin transfer, concentration, asymptotic example and affinity argument are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-anchor.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-anchor.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
