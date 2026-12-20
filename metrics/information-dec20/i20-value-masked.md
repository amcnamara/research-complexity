# Conditioning on an erasure mask can underprice a report path

**VALUE · i20-value-masked · 20 December 2026.** Seat 3, starting at `c3cbb7ac5`. The [independent-hit calculation](i20-value-box.md) at `5338afcea` conditioned on the mask gives the informed price in the family below. With the mask hidden from the sender, a single exceptional site costs that same price. An exceptional **pair** costs strictly more at every interior floor above the zero-extra-message benchmark. This holds even when every separate advance event is free.

## One exceptional block

Use two unrestricted components per site, a baseline and an alternative, with the same finite regular incidence table. Each state admits fraction $`p\in(0,1)`$ of reports, and each report is valid on fraction $p$ of states. A target letter is uniform among valid reports. Put $`d=-\log_2 p`$. Bob sees both symbols of a site or a blank for the pair. Blanks have probability $`\rho\in(0,1)`$ independently across sites and independently of inputs and coins.

Fix $`k\ge1`$. At length $`n=kN`$ there are $N$ disjoint successive blocks of $k$ sites. Path $j$ uses the alternative throughout block $j$ and the baseline everywhere else. Any leftover sites can use the baseline at constant added cost. Alice knows all inputs and sends one fixed-length message **before** the path is chosen. Bob then knows the path and the observation word. There is no feedback. Compare hidden masks to the benchmark giving Alice the mask for free. Both allow private randomness and unlimited independent shared coins.

For every input and path compare Bob's word with the product of the selected target rows in TV after averaging observations and randomness. Require limsup of the maximum TV at most $`1-\beta`$, where $`0\lt\beta\le1`$. The test involves neither a prescribed joint law with the mask nor agreement across paths. Rates below are in **bits per block**, allowing $`o(N)`$ overhead. Divide by $k$ for the rate per site. All logs use bits.

Let $`e\sim{\rm Binom}(k,\rho)`$, the number of blanks in a block, and put

```math
\beta_0=\mathbb E p^e=(1-\rho+\rho p)^k,\qquad
G(\beta)=\sup_{t\ge1}\left\{\beta\log t-\mathbb E\log(1+(t-1)p^e)\right\}.
```

The informed price is

```math
R_{\rm seen}=k\rho d+G(\beta). \qquad (1)
```

Both prices agree for $`k=1`$, for $`\beta\le\beta_0`$, or for $`\beta=1`$. For $`k\ge2`$ and $`\beta_0\lt\beta\lt1`$, let $`t\gt1`$ solve

```math
\beta=\mathbb E\frac{t p^e}{1+(t-1)p^e}.
```

This solution is unique by strict increase, and optimizes the display defining $G$ by differentiation in $`\log t`$. At the two other regimes $G$ is respectively zero or $`k\rho d`$. Define

```math
a=\rho^k,\qquad b=\rho(1-\rho)^{k-1},\qquad
h=\frac{1-p^{k-1}}{1+(t-1)p^k},\qquad
\delta=\frac{(t-1)p(1-p)}{1+(t-1)p}.
```

Then the hidden price satisfies

```math
\boxed{R_{\rm hidden}\ge R_{\rm seen}+
\frac{2(h\delta)^2}{(\ln 2)(4/a+1/b)}.} \qquad (2)
```

The excess is strictly positive. The two mask events used in (2) are a completely blank block and a block with just its last site blank.

## What the conditional hit calculation gives

Fix a mask with blank counts $`e_1,\ldots,e_N`$. Use independent uniform inputs and grant valid answers on reveals. For a given candidate message, condition on all revealed symbols and coins. By the [conditional chord argument](i20-value-box.md#a-finite-comparison) the expected positive part of the fraction of valid paths above any threshold is at most that obtained from common guesses for each blank component. Indeed, varying just one missing symbol changes the valid fraction by an increment between zero and the weight of paths needing that hit and passing elsewhere, of conditional mean $p$ times that weight. The chord majorizes the positive part, attaining it with identical guesses. Repeat over the missing symbols.

In the aligned calculation, let $`H_i,D_i`$ be independent baseline and alternative block hit indicators with success probabilities $`p^{e_i}`$. All indicators are independent conditional on the mask. For fixed $`u\in(0,1)`$ and $`Nu\ge1`$,

```math
\mathbb E\left[\left(\frac1N\sum_i D_i\prod_{j\ne i}H_j-u\right)_+\right]
=p^{\sum_i e_i}\,\mathbb E\left[\left(\frac1N\sum_i D_i-u\right)_+\right]. \qquad (3)
```

A missed baseline permits at most one path. By exponential Markov, the right side is at most

```math
p^{\sum_i e_i}\,t^{-Nu}\prod_i(1+(t-1)p^{e_i})\qquad(t\ge1).
```

As in the earlier finite comparison, the actual fraction is bounded by $u$ plus the sum of the excesses over all candidate messages. Apply this bound on typical masks where the frequencies of each $e$ approach their binomial probabilities, and use one on the exceptional masks. Since overlap is at most validity, if the rate is below (1) we can choose $`u\lt\beta`$ close enough and fixed finite $t$ so the total excess vanishes. This proves the informed converse using **only** the unconditional pathwise floor. We used uniform path weights before averaging masks.

For informed achievability serve the entire baseline with vanishing TV at cost $`k\rho d`$. For the alternatives, propose independent uniform valid letters at reveals and independent uniform reports at blanks. Within each block multiply proposal mass by $t$ on joint validity and by one otherwise, normalizing by $`1+(t-1)p^e`$. At every input this gives conditional block validity $`t p^e/(1+(t-1)p^e)`$ and, given validity, the exact target product row.

Transmit the resulting alternative word by the [shared exponential race](i20-value-union.md#constructing-one-message), with the ideal law at Alice and the proposal at Bob. Alice can reconstruct the proposal since she knows the mask and input. At the optimizing finite $t$, the log likelihood ratio under the ideal draw has independent bounded block contributions of mean $`G(\beta)`$ when averaged over masks, for each input. Use $`NG(\beta)+o(N)`$ bits with overhead larger than $`\sqrt N`$ by a diverging factor. Chebyshev and the race disagreement bound by likelihood ratio divided by label count, capped at one, give uniformly vanishing mismatch. The ideal baseline can be taken independent of the mask by sampling uniform valid letters at Alice and using the reveal-aware proposal at Bob. That race has log ratio $d$ per blank and zero otherwise. Use fresh coins for each race. Thus on each fixed path the alternative success component combines with the ideal baseline to supply the requested product law with mass $`\beta`$ up to vanishing error. The finite-length random strategies admit dyadic approximation to vanishing TV.

At $`\beta\le\beta_0`$ use the proposal alone for alternatives. At $`\beta=1`$ serve both components by the baseline method. Both controls work with the mask hidden. For $`k=1`$ Alice can draw a tilted report from the **blank** rule without seeing the mask. Use that same tilt at Bob on a reveal as proposal for the race, since the state is then known. On a blank Bob proposes uniformly. The log ratio has the required average $`G(\beta)`$. On a reveal Bob finally outputs a fresh uniform valid letter, and on a blank he uses the transmitted candidate. This realizes the informed guarantee with hidden masks. With no observations at all ($`\rho=1`$), the two models coincide for every $k$ and (1) holds with $`e=k`$.

## From separate paths to one distortion test

Use one block of independent uniform inputs $`X=(B,V)`$ with $B$ the baseline vector and $V$ the alternative vector. Write $Y$ for the observed block and $`Y_V`$ for the alternative observation, which includes the mask. Define

```math
W(\beta)=\min I(V;F\mid Y_V), \qquad
\Pr(F(Y_V)\text{ valid on all of }V)\ge\beta. \qquad (4)
```

Here $F$ is a random function from alternative observations to alternative report vectors, drawn given $V$ independently of the mask. This is a finite minimum. We claim

```math
R_{\rm hidden}\ge k\rho d+W(\beta). \qquad (5)
```

Under the uniform independent source across blocks, sample all path outputs from their decoders using the common message, seed and observation. Let $T$ be the fraction that pass every required validity test. We have $`\mathbb E T\ge\beta-o(1)`$. For fixed $`0\lt\epsilon\lt\beta`$, the mean of $`T\mathbf1_{\{T\ge\beta-\epsilon\}}`$ is at least $`\epsilon-o(1)`$. Some fixed path therefore succeeds jointly with $`T\ge\beta-\epsilon`$ with probability at least $`\epsilon/2`$ eventually. Its index can depend on the code and length and is fixed before seeing the input.

Use that path for the baseline reconstruction on all but its exceptional block, filled arbitrarily there. For each alternative block use its own path's output there. Under the joint event at most one baseline block fails and at most fraction $`1-\beta+\epsilon`$ of alternative blocks fail. Apply the bounded block distortion

```math
D_L=L\mathbf1_{\{\text{baseline invalid}\}}
+\mathbf1_{\{\text{alternative invalid}\}}
```

for any fixed $`L\gt0`$. With probability at least $`\epsilon/2`$ the average distortion is at most $`1-\beta+\epsilon+L/N`$. Fix all random coins, including decoder coins, to preserve at least that probability for the uniform source and observation law. This is now a deterministic Wyner–Ziv code with a finite enlarged source alphabet and decoder-only side data.

[Tyagi and Watanabe, v2, Theorem 4 and Corollary 5](https://arxiv.org/pdf/1805.04625v2#page=11) give the excess-distortion strong converse. At threshold $`1-\beta+2\epsilon`$ the error stays bounded away from one, so the rate is at least the minimum of $`I(X;U\mid Y)`$ for $`U-X-Y`$ and mean reconstruction distortion at most that threshold. The reconstruction can be taken as a random response map drawn at Alice, by sampling its values for all observations conditionally on $U$ and applying data processing. The map alphabet is fixed independently of $L$ and $`\epsilon`$. Send $L$ to infinity and $`\epsilon`$ to zero **after** the coding limit. Compactness yields a map $U$ at cost at most the given rate with sure baseline validity and alternative validity at least $`\beta`$.

For this map use

```math
I(X;U\mid Y)= I(B;U\mid Y)+ I(V;U,B\mid Y_V).
```

The identity uses independence of $B$ from $`(V,Y_V)`$ and the fact that $`(Y_V,B)`$ determines $Y$. At $e$ blanks the baseline posterior support after the map is reduced by a factor at least $`p^{-e}`$ relative to the uniform missing symbols. Thus the first term is at least $`k\rho d`$. The auxiliary $`(U,B)`$ is independent of the mask given $V$ and permits the actual alternative decoder, so the second term is at least (4). This proves (5) without requiring the baseline and alternatives to have separately signaled successes.

For deterministic bits and uniform-other ternary letters (5) is **exact**. Send the baseline separately. For the alternatives use a minimizing map kernel in (4) with a shared exponential race over the independent block maps. Under uniform inputs the log target-to-proposal ratio, using the map law conditional on $`Y_V`$ as proposal, has mean $`W(\beta)`$ per block and finite variance. Make each fixed input uniform by independent shared uniform alphabet permutations at every site, applied also to the visible symbols, undoing them on reports. Both incidence relations are preserved. Apply the race to these randomized inputs at rate approaching $`W(\beta)`$ from above with vanishing mismatch. In the ideal procedure each block has validity probability at least $`\beta`$ at every original input. Given the randomized symbols, the inverse permutations on valid output letters give independent uniform valid letters, since the stabilizer of each symbol is transitive on its valid reports. Use a kernel that accesses the permutations only through the randomized symbols until the inversion. On the other blocks the ideal baseline samples are independent of this success and have the target product law. Coupling to the two ideal procedures proves worst-input path TV. For general regular incidences we only need the lower bound.

## Why the hidden rate is larger

Fix an admissible map in (4) and the finite optimizer $`t\gt1`$ in (1). Without cost or loss we can replace the output on revealed sites by valid letters there. For an auxiliary value $f$ and observation $y$ of the alternative component let $`P_{f,y}`$ be the posterior law of the missing inputs. Let $`Q_y`$ be their uniform law before learning $f$, and $`R_{f,y}`$ that law tilted by $t$ on validity of all proposed missing reports. The tilt normalizer is $`1+(t-1)p^e`$. Expanding relative entropy gives

```math
I(V;F\mid Y_V)
=\mathbb E D_{\rm KL}(P_{f,y}\Vert R_{f,y})
+\Pr(\text{valid})\log t-\mathbb E\log(1+(t-1)p^e).
```

The last two terms contribute at least $`G(\beta)`$. We lower bound the first term using only two mask patterns.

Condition on $f$. At all blanks write $P$ for the posterior and $R$ for its tilted reference. As $F$ is independent of the mask, $P$ is also the input law given $f$ before drawing any mask. Write $z$ for the first $`k-1`$ inputs and $`P_0,R_0`$ for the corresponding prefix laws. On the mask revealing exactly this prefix the posterior of the last input is $`P(\cdot\mid z)`$, with tilted reference $`S_z`$ determined by $f$ and that reveal. Choose arbitrary posterior versions on null prefixes.

The prefixes failing at least one of the first $`k-1`$ proposals made at **all blanks** have total $`R_0`$-mass exactly $h$. There $`R(\cdot\mid z)`$ is uniform. Whatever the new proposal, $`S_z`$ has TV distance $`\delta`$ from uniform by the regular incidence fraction $p$. Consequently, putting $`x=\mathrm{TV}(P,R)`$ and $`y'=\mathbb E_{P_0}\mathrm{TV}(P(\cdot\mid z),S_z)`$,

```math
h\delta\le\mathrm{TV}(R,R_0 S)
\le\mathrm{TV}(R,P)+\mathrm{TV}(P,P_0 S)+\mathrm{TV}(P_0 S,R_0 S)
\le 2x+y'.
```

The two masks have probabilities $a,b$ independent of $f$. Pinsker in bits and Jensen bound their combined conditional divergence contribution below by

```math
\frac{2}{\ln 2}\left(a x^2+b(y')^2\right)
\ge\frac{2(h\delta)^2}{(\ln 2)(4/a+1/b)}.
```

Average over $f$ and use (5) to obtain (2). This comparison permits the last proposal to change freely with the revealed prefix. The conflict comes from the posterior carried by one common auxiliary.

## Controls, comparison and verification

Take $`k=2`$, $`\rho=1/2`$ and tilt $`t=2`$. For deterministic bits $`p=1/2`$, the floor is $`41/60`$ and the hidden penalty exceeds $`1/2250`$ bits per pair. For ternary reports uniform on letters other than the input, $`p=2/3`$, the floor is $`209/260`$ and the penalty exceeds $`2/21125`$ bits per pair. Both strict rational bounds follow from (2) using $`\ln 2\lt1`$. In the ternary case every advance event on each specified path is free. Answer a singleton yes on a reveal of a different symbol, use complements and constants, then [lift bounded functions over coordinates](i20-value-conversion.md#which-questions-cost-nothing).

The fixed grids in [the switching argument](i20-value-switch.md#a-fixed-grid-converse) at `8bb598423` describe joint service on long intervals. Here the exceptional block stays short. The [unmasked calculation](i20-value-box.md#a-finite-comparison) at `5338afcea` applied conditional on a mask does correctly price the rare aligned hits for the informed benchmark. Equation (2) shows that even the correct reliability allocation across erasure counts need not be implementable at that price by a sender unaware of the mask. The test still scores an unconditional marginal. The reduction to excess distortion above uses that distinction.

[Python](i20-value-masked.py) checks 768 conditional hit identities and 4,535 posterior comparisons at the two displayed controls. It uses all posteriors on a one-third grid, including zeros, a fixed all-blank proposal by symmetry and all choices for the last blank as a function of the revealed first symbol. [Lean](i20-value-masked.lean) proves the average-to-fixed-path extraction and the denominator-cleared quadratic bound in (2), using only `propext`, `Classical.choice` and `Quot.sound`. The coding, strong converse application and posterior argument are handwritten. No independent verification or priority claim. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-masked.py
file="$PWD/metrics/information-dec20/i20-value-masked.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

The precise hidden price in (5) uses the indicated symmetry for achievability. The strict comparison (2) needs only regularity. General path families with decoder-only side observations remain open.
