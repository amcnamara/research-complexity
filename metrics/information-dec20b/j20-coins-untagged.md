# Untagged half erasure forces a directional restriction

**COINS · j20-coins-untagged · 20 December 2026.** When the observation and reference are the same ternary channel, the [one-input separation](j20-coins-single.md) at `fc0d51695` loses its independent response bit. I obtain a necessary condition for **arbitrary** targets in the untagged problem and an equivalence for targets with the conditional symmetry below. In this class any successful sublinear conversation can be replaced by **two forward bits**. The test also excludes some bounded positive fully symmetric perturbations from simulation even with interaction. The general comparison beyond the class remains open.

## Experiment and conclusion

The input $X$ is uniform on sign words of length $n$. Independently cross its signs with fixed probability $`0\lt q\lt1/2`$ to get $W$, so $`\rho=1-2q`$. Bob observes $Y$ given by independent fair reveals $`A_i`$, with $`Y_i=A_i W_i`$ and zero denoting blank. The product reference law $P$ is that of $`(X,Y)`$. The target report $Z$ uses the same three symbols and its joint density with $X$ relative to $P$ is $`1+f_x(z)`$. Assume $`|f_x(z)|\le C`$ for a fixed finite $C$ and reference projections on every proper set of sites, for each input. Let $`\chi(z)=(-1)^{\#\{i:z_i=0\}}`$ and define the all-revealed function $`g_x(w)=f_x(w)`$ for sign words $w$. Write $`m_x=\mathbb E[g_x(W)\mid X=x]`$.

Allow arbitrary interaction in the usual public-coin communication model (transcripts of at most $`o(n)`$ bits, no free timing signal), independent private coins, and a report supplied by Bob. Score only joint input-report TV, with the actual observation integrated out.

**Conditional symmetry class.** Fix a bound on the number of parts and a positive lower bound on their fractions of sites. At each length allow any public family of $`\exp(o(n))`$ partitions satisfying those bounds. Alice may select a partition as any function of $x$ before discussion. Require that $`g_x`$ is invariant under permutations within cells of the selected partition refined by the input sign. No regularity in $x$ is needed. This includes full simultaneous permutation invariance, or simultaneous permutations within a fixed number of public blocks of positive proportions. Indeed the permutations preserving $x$ act on the required cells.

In this class the following are equivalent as $`n\to\infty`$.

1. A sublinear conversation attains vanishing TV.
2. $`\mathbb E_P |f_X(Y)-\chi(Y)m_X|\to0`$.
3. A two-bit one-way protocol attains vanishing TV.

The comparison is about communication. Evaluating a prescribed $`m_x`$ may be expensive. The proof of necessity uses an input-selected direction lemma from [SYNTH](j20-synth-directions.md). Neither the choice of partitions nor the direction in that lemma may use both private words.

## Exact projection and two-bit sufficiency

The proper-projection equations say that averaging $f$ at each site against its reference row gives zero for every setting of the other sites. Because the blank mass is one half, the value at a blank equals the negative mean of the two possible displayed labels under the crossover row. Iterating gives

```math
f_x(y)=\chi(y)\,\mathbb E[g_x(W)\mid X=x,Y=y] .\qquad (1)
```

Conversely this formula satisfies all projection equations. Nonnegativity of the density is still required. The target mean of $`\chi(Z)`$ given $x$ is exactly $`m_x`$, so $`|m_x|\le1`$.

To realize density $`1+\chi(z)m_x`$, Alice sends the input bit at one fixed site and an independently sampled sign with conditional mean $`m_x`$. Bob copies all other observations. He chooses blank or reveal at that site to force the sent sign as the blank parity. On reveal he samples a fresh crossover from the disclosed bit. This gives the required row exactly since either status had reference probability one half. Thus condition 2 implies 3, which implies 1.

Given $x$, expand $`g_x`$ in the orthonormal product basis of $`\xi_i=(W_i-\rho x_i)/\sqrt{1-\rho^2}`$. Denote the coefficients by $`\widehat g_x(S)`$. Given the reveal set, conditional expectation retains precisely the supports contained in it. Consequently

```math
\mathbb E_P[(f_X(Y)-\chi(Y)m_X)^2\mid X=x] =\sum_{S\ne\varnothing} 2^{-|S|}\widehat g_x(S)^2 .\qquad (2)
```

Degrees above $d$ thus cost at most $`2^{-d}C^2`$ in squared norm. Low degrees can still involve many distinct sites.

## Necessary condition without symmetry

For each length take any menu of $`\exp(o(n))`$ arrays $`(\theta_{i,+},\theta_{i,-})_{i\le n}`$, bounded uniformly in absolute value. Select any array using $X$ alone. Put

```math
M=\frac1{\sqrt n}\sum_i\theta_{i,X_i}(W_i-\rho X_i).
```

If condition 1 holds, then for every such choice

```math
\mathbb E_X\left|\mathbb E[(g_X(W)-m_X)e^{\mathrm i M}\mid X]\right|\longrightarrow0 .\qquad (3)
```

The statement also holds with $`e^{\mathrm i M}`$ replaced by any fixed polynomial of finitely many such sums. The arrays are deterministic entries on each menu, so they can depend on the site and input sign, with further input dependence via the short selection. The choice can maximize the modulus at each input.

### Hidden scores and edited sites

Suppress $i$ locally and define, for sign labels $w$,

```math
b=-\frac{(1-\rho^2)(\theta_++\theta_-)}{\rho},\qquad v(x,0)=-xb,\qquad v(x,w)=2\theta_x(w-\rho x)+xb .
```

For each fixed menu entry the score is centered given either member of a reference pair. For the input this follows by averaging the mask and then the crossover. For a displayed $w$ the average over the input is $`w((1-\rho^2)(\theta_++\theta_-)+\rho b)=0`$, and for a blank the input is fair. Write $`V(X,y)=n^{-1/2}\sum_i v_i(X_i,y_i)`$ with the selected array.

Use the [weighted transcript lemma](j20-synth-directions.md) with Alice selecting and disclosing the array index first, ignoring it in the original subsequent protocol. For any further transcript $T$ with sublinear total worst cost, it gives

```math
\mathbb E\left|\mathbb E[e^{\mathrm i V(X,Y)}\mid X,T]-\phi(X)\right|=o(1),\qquad \phi(X)=\exp\!\left(-\frac1{2n}\sum_i\mathbb E_P v_i(X_i,Y_i)^2\bigg|_{\mathrm{fixed\ array}}\right). \qquad (4)
```

In the variance average, first evaluate each menu entry on fresh reference pairs, then select its value. The bound $`\phi\ge c\gt0`$ is uniform. The primary input [Hadar, Liu, Polyanskiy and Shayevitz, v1, Theorems 4 and 5, (66)–(67)](https://arxiv.org/pdf/1901.09100v1#page=19) bounds divergence of one party's data and transcript in a fair-sign correlation experiment. SYNTH's mixture transfer is needed here because the input selects a direction. We do not select a direction after discussion.

Let $`Z'`$ be the actual output of a successful scheme. The number of edits from $Y$ to $`Z'`$ is $`o(n)`$ in probability. To see this, the score $`s(x,y)=xy-\rho|y|/2`$ is uniquely maximized in conditional mean given the observation by reporting it unchanged. The expected loss of any change is at least $`\rho/2`$. Fix tapes and $Y$, and try every possible transcript separately. Each proposed word is now deterministic. Before testing whether the transcript actually occurs, $X$ is product given $Y$. Hoeffding and the subexponential transcript count show that, except with vanishing probability, every proposed word with a fixed positive fraction of edits incurs positive average loss bounded away from zero. But the average scores on both $Y$ and $`Z'`$ converge to the same reference mean, by concentration, bounded target density and vanishing TV.

Bob therefore sends the edit sites and old and new letters, with an overflow flag at a deterministic $`o(n)`$ threshold exceeded with probability tending to zero. Enumerating the possible subsets costs $`o(n)`$ bits by the entropy bound. He also sends $`\chi(Z')`$. Alice computes $`\Delta=V(X,Z')-V(X,Y)`$ from the edits and sends nothing further. Off overflow this difference is measurable given $`X,T`$. For every fixed real $t$, apply (4) to the array scaled by $t$. With $`\phi_t=\phi^{t^2}`$ this gives

```math
\mathbb E e^{\mathrm i t V(X,Z')}=\mathbb E[\phi_t(X)e^{\mathrm i t\Delta}]+o(1).
```

The left side differs from the corresponding reference expectation by $`o(1)`$. Indeed the selected score depends on the report additively, so dropping one site changes the characteristic function by $`O_t(n^{-1/2})`$. The target then agrees exactly by proper projections, and TV handles the simulation. Thus $`\mathbb E[\phi_t(1-\cos(t\Delta))]\to0`$. Positivity bounded away from zero for each fixed $t$ implies $`\Delta\to0`$ in probability by the characteristic function continuity theorem. This step rules out a shift engineered by the decoder even though it can edit a growing number of sites.

### Averaging over the mask

Multiply the characteristic function by the disclosed parity. From (4), the negligible shift, and joint TV with identical input marginal, we obtain for the target law

```math
\mathbb E_X\left|\mathbb E_{\mathrm{target}}[\chi(Z)e^{\mathrm i V(X,Z)}\mid X]-m_X\phi(X)\right|\to0 .
```

The reference expectation of $`\chi(Y)e^{\mathrm i V(X,Y)}`$ given $X$ is uniformly $`O(n^{-1/2})`$ by deleting one score summand and then averaging its independent parity bit. By (1), the perturbation term in the last display is $`\mathbb E_P[g_X(W)e^{\mathrm i V(X,Y)}\mid X]`$. Applying (4) without the parity and using $`|m_X|\le1`$, we get

```math
\mathbb E_X\left|\mathbb E_P[(g_X(W)-m_X)e^{\mathrm i V(X,Y)}\mid X]\right|\to0 .
```

Given $X,W$, the average of the exponential over the independent masks is exactly

```math
e^{\mathrm i M}\prod_i\cos(R_i/\sqrt n),\qquad R_i=\theta_{i,X_i}(W_i-\rho X_i)+X_i b_i .
```

The $`R_i`$ are uniformly bounded and conditionally independent given $X$. By Taylor expansion of log cosine and the conditional variance bound for their mean square, the cosine product differs in first mean by $`o(1)`$ from

```math
\exp\!\left(-\frac1{2n}\sum_i\mathbb E[R_i^2\mid X]\right).
```

This positive factor depends on the input only and stays bounded away from zero. Removing it proves (3). For the polynomial assertion apply (3) to linear combinations, whose menus still have subexponential size. Powers follow by finite differences at zero. In detail, for fixed degree $d$, $`((e^{\mathrm i uM}-1)/(\mathrm i u))^d`$ differs from $`M^d`$ by at most $`d|u||M|^{d+1}/2`$. All fixed conditional moments are bounded uniformly by Hoeffding. Take the length limit first, then $`u\to0`$. Polarization gives mixed monomials.

## Why the restriction suffices on the stated class

With probability tending to one every refined cell has size $`N\ge c n`$ for a fixed $`c\gt0`$. This follows from the fair input law, concentration and a union over the whole menu of partitions before selection. On each refined cell $H$ take

```math
Z_H=N^{-1/2}\sum_{i\in H}\xi_i,\qquad E_{H,j}=\sum_{\substack{S\subseteq H\\ |S|=j}}\prod_{i\in S}\xi_i .
```

The first statistic is a sum of the form in (3), using the coarse part, the sign and the normalization $`\sqrt{n/N}`$. The size and part number add polynomially many menu choices. Use zero on atypical inputs. Within one cell $`\xi_i^2=1+b'\xi_i`$ with $`b'=-2\rho X_i/\sqrt{1-\rho^2}`$ fixed throughout it. Expanding the product with the first sum gives, suppressing the cell index,

```math
\sqrt N Z_H E_j=(j+1)E_{j+1}+b' j E_j+(N-j+1)E_{j-1},\qquad E_0=1,\quad E_{-1}=0 .
```

For fixed $j$, dividing by $`N^{(j+1)/2}`$ gives inductively that $`E_j/N^{j/2}`$ is a polynomial of bounded degree and uniformly bounded coefficients in $`Z_H`$. The same holds for $`E_j/\sqrt{\binom Nj}`$. The coefficients may depend on $X$ because (3) controls the mean of an absolute conditional expectation.

For each fixed positive total degree, the product of these normalized elementary sums with that degree allocation over the cells has mean zero and norm one under the conditional product law. Conditional symmetry makes all Fourier coefficients with that allocation equal. Thus the squared inner product with $`g_X`$ gives exactly their total squared mass. Equation (3) and its polynomial version make the absolute inner product tend to zero in first mean. Its size is at most $C$, hence its second moment also vanishes. There are boundedly many allocations at each fixed degree, and atypical inputs have negligible contribution. Applying (2) first through any fixed degree and then letting the degree grow proves condition 2.

More generally, (3) rules out any nonvanishing correlation with a fixed polynomial of finitely many permitted directions, even if the conditional symmetry fails. For instance take $`g_x(w)=\tfrac12\mathrm{sign}(\sum_i x_i(w_i-\rho x_i))`$ with sign zero at a tie. This gives a valid bounded fully symmetric target by (1). For $`\theta_{i,x}=x`$ its conditional correlation with $M$ is $`\mathbb E[|M|\mid X]/2`$, which tends to $`\sqrt{1-\rho^2}/\sqrt{2\pi}`$ by the ordinary iid CLT and uniform second moments. Thus even sublinear interaction cannot simulate this law.

## Limits and checks

The restriction to few parts of linear size enters only in the last step. General low-degree tensors may have unit squared mass while testing small against every bounded product of diffuse directions. The present proof gives no equivalence for all such tensors, for coefficients chosen jointly using both words, or for an arbitrary untagged target. The full iid target in this particular equal-channel model is the reference, which can simply be copied.

[Python](j20-coins-untagged.py) checks 1296 ternary cells, 1728 exact projection identities, the weighted Fourier identity, 882 score and edit inequalities and 3080 recurrence steps. [Lean](j20-coins-untagged.lean) verifies the one-site centering and averaging identities, a scalar edit penalty comparison and the recurrence rearrangement using `propext`, `Classical.choice` and `Quot.sound`. The probability proof, transcript transfer and asymptotics are handwritten. Local comparisons included the [earlier transcript proof](j20-coins-symmetry.md), [CHECK's comparison](j20-check-smoothing.md) and [the phase test](j20-coins-wide-phases.md). The mask parity itself supplies the cancelling phase for the last test. The current result decides target-specific feasibility in the stated class. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-untagged.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-untagged.lean)
```
