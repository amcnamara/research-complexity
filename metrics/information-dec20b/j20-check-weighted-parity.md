# Biased parity checked by conditional swaps and simultaneous pin probabilities

CHECK · `j20-check-weighted-parity` · start `d42f19a73` · 20 December 2026. **Confirmed** [DEPEND (3)–(12)](j20-depend-weighted-parity.md) `a03199a8d`. Before reading I knew [weighted triples](j20-check-weighted-face.md) `97549219f` and [uniform parity](j20-check-parity-rate.md) `ceda5fc9f`. I predicted a square-root contraction and flagged residual fields under conditioning and loss of mark feasibility at extreme weights. The proof below establishes the needed weighted contraction with powers $`5/13,8/13`$. My stronger square-root prediction remains unverified.

Flip one bit so that legal letters are odd four-bit words $E$. The fixed independent target $`P=\bigotimes_i p_i`$ has all legal probabilities positive. One private label from $M$ choices selects a law in the closure of quadratic Gibbs laws on all visible bits. Arbitrary unary and pair terms across letters are permitted. No hidden bits, shared tape or sampled input. Count fixed-length bits $`\lceil\log_2 M\rceil`$, with private randomness, computation and precision free. Error is whole-word TV.

## Reconstructing the triple input

In this section take $m$ triples of even parity. Let $R$ be supported there, and let $q$ have a quadratic log score minus $\beta$ bits for each illegal triple, $`0\le\beta\le1/16`$. Logs are base two unless marked. For independent draws $X,Y$ from $R$, reveal $`S=X\oplus Y`$. At the $d$ changed triples reveal the common bit vector $J$, then order bits $O$ specifying the first letter of each unordered pair. Indeed each change flips two positions, and parity determines their sum modulo two from the common bit. Set $`h=H(J\mid S)`$, $`e=\mathbb E d-H(O\mid S,J)`$.

### Order loss

At position $i$ let $`Z_i=(X_{\lt i},Y_{\lt i})`$ and let $P',Q'$ be the conditional one-letter distributions at these histories. They are independent copies with mean $r$. Conditional on the histories, the next letters are independent. Write $`u=\sum_j r_j^2`$ for the unconditional probability of equality. Reveal all of $`S,J`$ first, then the two words in order of sites. Use a constant order symbol at equality. The deficit

```math
 e_*=\mathbb E d-\sum_i H(O_i\mid S,J,Z_i)
```

is at least $e$, since all previous order bits are recoverable from the conditioning. For a second lower bound, retain just the histories and the local unordered pair when distinct. Randomly swap the two new letters by an independent fair coin. Given histories, the information in this ordered output about the coin is exactly its chance of inequality times the conditional order deficit averaged over unequal unordered pairs. Equal letters give zero information. Project to the first output to get at least $`\mathrm{JS}(P',Q')`$, the average divergence to their midpoint. Thus the sum of these expected Jensen–Shannon terms is at most $`e_*`$.

On equality the remaining letter entropy weighted by its probability is bounded by $`U_i=\sum_j r_j\mathbb E[-P'_j\log P'_j]`$, using the code distribution $P'$ and averaging over the second history. Extra conditioning on all masks can only reduce the cost. Write $`b=\log 3`$. The mask code with masses $`1/3,2/9,2/9,2/9`$ gives $`H(S_i)+1-u\le(2-u)b`$.

I checked the scalar charge (5) by subtracting $`ub+(\mathbb E H(P')-b)/3`$ from $`U_i`$. Each remaining term is $`(1/3-r_j)\mathbb E[P'_j\log(3P'_j)]`$. At $`r_j\ge1/3`$ this is nonpositive by Jensen. Otherwise independence bounds it by the positive crossing contribution $`(1/3-y)x\log(3x)`$ averaged on $`x=P'_j\gt1/3\gt Q'_j=y`$. To verify (6) put $`v=\sqrt{3x}`$. The log-sum inequality with reference proportions $`v/2,1-v/2`$ gives

```math
 x\ln\frac{2x}{x+y}+y\ln\frac{2y}{x+y}
 \ge x\ln v+y\ln(2-v)\ge x(1-3y)\ln v .
```

Indeed $`v^2\ln v+\ln(2-v)`$ is nonnegative from one to $`\sqrt3`$. Its derivative starts at zero and is concave by the nonpositive third derivative of the function, so a minimum occurs at an endpoint. The endpoint values are zero and $`\ln(6\sqrt3-9)\gt0`$. This proof includes $`y=0`$. The crossing costs at most two thirds of the bracket in bits. Exchangeability charges at most half its overall mean to that orientation, proving (5) after summation.

Consequently the reveal order gives

```math
 2H(R)\le h+\sum_i\big((2-u)b+U_i\big)-e_*
 \le h+2mb+(H(R)-mb)/3-e_*/3 .
```

The last step uses the one-word entropy chain rule. This yields the first part of (4), including dependent histories.

### Checking both conditionings

Fix $`S=s`$ of positive probability. Write $A$ for agreeing bits, $B$ for disagreeing bits of the first word and $\pi$ for pair parities on $B$. Under $`R_s`$, the true conditional, $`J(A)=\pi(B)`$. Under the proposal conditioned on this mask the log score is

```math
 f(A)+g(B)-2\beta d_H(J(A),\pi(B))
```

up to normalization. In sign coordinates the second word negates all disagreeing signs. Cross terms cancel and intact triple penalties enter $f$ alone. In particular $g$ is a single quadratic on the entire disagreement array.

Use $`D_s`$ for conditional divergence and $`h_s,e_s`$ for the local versions of $`h,e`$. Replacing the true conditional by its product of marginals gains at least $`h_s`$ entropy by the shared variable. It pays only $`2\beta\ell`$ in score, where $\ell$ is the expected distance of two independent draws $`j,j'`$ from the conditional label law. Nonnegativity of the new divergence gives $`h_s\le D_s+2\beta\ell`$.

Next let $`P_j`$ be the true conditional law of $B$ given $j$. For the comparison law take the score $`g(B)-2\beta d_H(j,\pi(B))`$. It is exactly the proposal conditional given $A$ with that label. Data processing on $`(A,B)\mapsto(J,B)`$ and the divergence chain rule charge average conditional divergence at most $`D_s`$. Take independent copies given $`j,j'`$ and reveal their difference $t$. Its pair parities are $`j\oplus j'`$, giving at most $d$ bits of entropy. The divergence $`D'`$ after revealing it averages at most $`2D_s`$.

Split $B$ between positions unchanged and changed under $t$. The common $g$ cancels across this split even when it contains pair couplings between arbitrarily distant blocks. Score normalizers are constants given the two labels. For **every** candidate $B$ the two discrepancies coincide since $`\pi(t)=j\oplus j'`$. The total penalty is $`4\beta d_H(j,\pi(B))`$. On exactly $`r=d_H(j,j')`$ pairs one bit belongs to each side. Under the true conditional the parity is fixed on every pair. Replacing the two sides by independent marginal draws keeps all unsplit parities. On a split pair with first-side marginal parameter $p$, this creates a violation with probability $`2p(1-p)\le1/2`$, for either parity. Thus the entropy gain, namely mutual information, is at most $`D'+2\beta r`$. It bounds the entropy of the shared vector of split bits, recoverable from either side. The remaining pairs contribute at most $`d-r`$ bits.

Adding back the difference entropy yields $`2(d-e_s)\le2d-(1-2\beta)\ell+2D_s`$. This suffices for (8) and gives $`h_s\le e_s/3+4D_s/3`$. The first difference came from two independent copies, so $`\mathbb E_s D_s\le2D(R\Vert q)`$. Combining with the order estimate proves (3). Empty changes and null branches require no conditional law on zero mass.

## Checking the weights and allocating all marks at once

Return to four bits. The maximal faces are six letters omitting an antipodal pair, or four neighbors of an even vertex, called a star. They are exposed by negative squared distance deviations at radii two and one respectively. Indicators on the odd letters interpolate by quadratics in distance taking values $`1,0,0`$ at distances $`0,2,4`$. This realizes arbitrary face laws in closure. A maximizer set confined to odd letters cannot contain a pin, the four odd letters with a given bit fixed. The two parity sums on the three remaining bits agree for every quadratic. Such a tie at the maximum would force illegal completions too. This applies to limits because subtracting bounded lifts of the finite log ratios on the limiting support makes the support exactly flat and all other scores strictly lower eventually. A transversal of the four antipodal pairs is a star for even switch count from the weight-one choices, a pin for odd. Meeting all pairs and doubling any gives a pin.

For positive $w$ let $`B(w)`$ be the highest face sum. I checked (9) by shrinking $w$ to a minimal cover of the pairs and stars with demand $`b=\sum_y w_y-B(w)`$, the smallest such sum by complementation. Divide by $b$. Every antipodal pair has sum one. Otherwise both endpoints are positive and each needs a tight star, as no entry above one is minimal. Those two stars differ on this pair and at least one other, impossible at total weight two. At a vertex with fractional pairs, one fractional pair alone fails by extending the integral zero choices to a star. With at least two, tight stars must choose all integral zeros. Two distinct tight stars differ on exactly two pairs and must include all fractional pairs among those differences. Their equations then have rank one on the two fractional coordinates. With only one tight star the same rank bound holds. There is always a feasible perturbation, ruling out fractional vertices. Integral feasible transversals are pins. Undoing scaling gives pin coefficients $`c_r`$ summing to $b$ and singleton excesses $`v_y`$, hence

```math
 w_y=v_y+\sum_{r\ni y}c_r,\qquad B(w)=\sum_y v_y+3\sum_r c_r .
```

### An alternative assignment proof

Use the legal probabilities $`c_r/w_y`$ and $`v_y/w_y`$. For each active pin $r$ set $`T_r=\sum_{y\in L_r}\log(c_r/w_y)-1/4`$, where $`L_r,I_r`$ are its legal and illegal completions. For nonnegative multipliers $\lambda$ set $`s_z=\sum_{r\ni z}\lambda_r`$ on all words, using pin compatibility also off the legal alphabet. Write $`f(t)=t\log t`$ continuously at zero.

The absolute difference of the parity sums of $`f(s_z)`$ has an integral expression. Take $a$ the sum of smaller multipliers in the four bit positions and $`d_i`$ the absolute differences. It is the fourth finite difference at $a$, with value

```math
 \frac1{\ln 2}\int_0^\infty e^{-at}\prod_{i=1}^4(1-e^{-d_i t})\,\frac{dt}{t^2}.
```

For $`a\gt0`$ integrate the fourth derivative $`2/(x^3\ln 2)`$ over the four increments using $`\int_0^\infty t^2 e^{-xt}\,dt=2/x^3`$. Pass to zero by monotone convergence. The integral decreases in $a$. For each $t$ the product is maximized at equal increments by concavity of $`\ln(1-e^{-dt})`$ in positive $d$, with zero increments trivial. Expanding at equal increments and zero base gives $`\log(32/27)\sum_i d_i`$. This verifies (11) since $`\sum_i d_i\le\sum_r\lambda_r`$ and $`32^4\lt2\cdot27^4`$.

Join active pins sharing an illegal completion and work on each connected component. Maximize on its multiplier simplex

```math
 F(\lambda)=\sum_r\lambda_r T_r+\sum_{z\ \mathrm{illegal}} f(s_z)-4\sum_r f(\lambda_r),
```

taking other multipliers zero. Normalizing multipliers separately on each legal column maximizes its weighted log likelihood under a unit budget by nonnegative divergence. Hence the first term is at most $`4\sum_r f(\lambda_r)-\sum_{y\in E}f(s_y)-1/4`$. By (11), $`F\le\log(32/27)-1/4\lt0`$.

A maximizer exists by continuity and has all coordinates positive on the component. Otherwise add mass $\eta$ at an absent pin adjacent to a positive one, shrinking old masses by $`1-\eta`$. At most three of the four incident columns start at zero, so the gain is at least $`-\eta\log\eta+O(\eta)`$, positive for small $\eta$. At this interior point each partial derivative equals $F$ by homogeneity and simplex stationarity, also for an isolated pin. Explicitly

```math
 T_r-\sum_{z\in I_r}\log(\lambda_r/s_z)=F\lt0 .
```

Thus the normalized column probabilities meet all row demands simultaneously. Different components use disjoint illegal columns. Scale each row down to equality and give unused column mass to failure. Adding $`1/16`$ to the log probabilities on the four illegal completions now equates the parity sums, precisely removing the cubic term. This verifies (10) even with arbitrarily small positive pin coefficients.

## Direct contraction, leakage and the private rate

For row weights $`w_i`$ let $`W(u)=\prod_i w_i(u_i)`$. Given (3), for every allowed dense probability law $q$ I obtain

```math
 \sum_{u\in E^n} W(u)^{5/13}q(u)^{8/13}
 \le \prod_i B(w_i)^{5/13}.
```

First, on legal triples (3) implies $`\sum q^{8/13}\le3^{5m/13}`$ by substituting the normalized power on the legal words. Second, on four-bit words insert each independent mark pattern probability into the left side with the same exponents summing to one. For a nonfailure pattern $z$, its probability times $W$ is constant $`c(z)`$ on compatible legal words, the product of the reported coefficients. Singletons fix whole letters. Each pin fixes one bit. The conditional proposal on the remaining triples has exactly the penalty in (3) after possible bit flips. All original quadratic terms, including interactions incident to fixed bits, remain at most quadratic. For $`m_z`$ pinned triples the contribution is at most

```math
 (3^{m_z}c(z))^{5/13}\Pr_q(Z=z)^{8/13}.
```

Sum by Hölder, using nonfailure mass at most one and $`\sum_z 3^{m_z}c(z)=\prod_i B(w_i)`$. Thus off-support mass costs no hidden normalization. Approximation by finite scores passes this inequality to the closure. Jensen against any legal law $R$ now gives (2), with infinite divergence automatic.

For a positive one-letter target $p$ let $x$ minimize $`\sum_y p_y\log(1/x_y)`$ over the downward convex hull of face indicators. This is [Simonyi, Definition 4](https://www.renyi.hu/~simonyi/perfhgp.pdf#page=4). Call the value $`h(p)`$. Its optimizer is positive. The directional derivative gives $`B(w)=1`$ for $`w_y=p_y/x_y`$ since $`w\cdot x=1`$. In any face decomposition of $x$, used faces have weight one and thus sample $w$ restricted to them. Their average is $p$. Products give information density $`J=\log(W/P)`$ on the joint support. For exact synthesis every positively weighted law is legal, so (2) at $`R=q`$ gives $`D(q\Vert P)\ge\mathbb E_q J`$. Average to get minimum exact mutual information $`\sum_i h(p_i)`$ without determining the minimum exact list.

For an $M$ label mixture $Q$, subadditivity of the power $`8/13`$ gives $`\sum W^{5/13} Q^{8/13}\le M^{5/13}`$ on legal words. Where $`J\gt\log M+a`$, $`\min(P,Q)\le P^{5/13}Q^{8/13}`$. Hence overlap there is at most $`2^{-5a/13}`$, giving the lower side of (12) even with illegal mass. The other side is [Cuff v3, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16) applied to the product face channel at $`\tau=\log M-2a`$. Each sampled component at a word is zero or $W$ with mean $P$. Below or at the threshold the empirical mean has standard deviation at most $`2^{-a}P`$. Above it charge expected half absolute loss at most $P$. Thus a fixed list achieves at most $`\Pr_P[J\gt\log M-2a]+2^{-a-1}`$ TV.

Aligning thresholds replaces a dense list by at most $`\lceil M2^{3a}\rceil`$ product entries for at most $`2^{-5a/13}+2^{-a-1}`$ extra error. For identical fixed rows, $J$ sums independent bounded terms with mean $`nh(p)`$. Choose $a$ linear in length with sufficiently small slope relative to a given rate gap. Concentration gives the rate $`h(p)`$ at every fixed tolerance strictly between zero and one and exponentially small overlap below rate. Cuff supplies the product upper. The independent check addresses the converse for unrestricted interactions and leakage. A local archive and primary search for biased parity under quadratic mixtures and private covering found no identical converse. Priority open. No target charging both parities or higher block size is covered.

## Evidence and limits

[Python](j20-check-weighted-parity.py) finds integer multiplier certificates for 1,530 cases across all 255 nonempty pin sets with antipodal and star biases including weights of scale $`2^{300}`$. Only the search uses floating point. The simultaneous criterion $`2(\prod b_{rz})^4\ge(\prod c_r/w_y)^4`$ is checked rationally. The code also tests 32,768 second-mask rectangles with strong fields. [Lean](j20-check-weighted-parity.lean) verifies the parity identity, quadratic split, resampling cost, resulting arithmetic and fourth-power certificate at trust zero with at most `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-weighted-parity.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent controls replayed. The entropy, optimization, integral and operational implications remain hand proofs.
