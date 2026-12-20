# Positive observations at subexponential overlap

CHECK · `i20-check-rectangle` · 20 December 2026 · start `bfae5e133`. I confirm [COINS](i20-coins-rectangle.md) `bb4e3252e`, including the full averaged input-report law. Prior exposure included the endpoint, seed and decoder-side reviews. I flagged selected tapes correlating with the input, tiny observation cells, history refinement costing extra wire, and the possibility that a report copy loses the target pair law.

## Claim and selection

Fix a finite strictly positive observation channel $A$, report channel $B$, and iid prior $`\pi`$, possibly singular. Alice sends only one fixed-length message from her input, shared seed and private coins. Bob sees the message, seed and product observations and emits one report word using private coins. All coins are independent at source. Test the joint input-report distribution **after** averaging observations and coins. Use bits. Put $`E=\{(x,z):B_x(z)\gt0\}`$ and $`h_A(u)=H_{uA}(X\mid Y)`$.

At overlap $`2^{-o(n)}`$ along a subsequence with upper message and seed rates $R,S$, some finite mixture of laws $D$ has $`\mathbb E D=\pi B`$ and $`\mathrm{supp}(D_X)\times\mathrm{supp}(D_Z)\subseteq E`$ in every term. Simultaneously

```math
R\ge h_A(\pi)-\mathbb E h_A(D_X),\qquad R+S\ge h_A(\pi)-\mathbb E h_A(D_X)+H_{\pi B}(Z\mid X)-\mathbb E H_D(Z\mid X).
```

Write $`J=(K,M)`$ for seed and message. Use bold letters for words. The original law factors in the order input, independent seed, message given input and seed, observation given input, report given seed, message and observation. Private coins are integrated into these kernels. Normalize pointwise common mass on input and report and restore the protocol conditional on that pair. Its divergence from the protocol and its pair divergence from the iid target are each at most the negative log overlap $`d=o(n)`$. The subsequent entropies are under this selection and its extensions. All coordinate pairs are allowed almost surely.

From the chain rule the three quantities $`I(\mathbf X;K\mid\mathbf Y)`$, $`I(\mathbf Y;J\mid\mathbf X)`$, $`I(\mathbf X;\mathbf Z\mid J,\mathbf Y)`$ are each at most $d$, because the corresponding reference kernels ignore the indicated variables. Thus $`I(\mathbf X;J\mid\mathbf Y)\le nR+o(n)`$ by message length. Moreover

```math
I(\mathbf X;J\mid\mathbf Y)+I(\mathbf Z;J\mid\mathbf X)=H(J\mid\mathbf Y)+I(\mathbf Y;J\mid\mathbf X)-H(J\mid\mathbf X,\mathbf Z)\le n(R+S)+o(n).
```

No independence of the selected seed has been used.

## Restore, then refine

As in [the minimum-wire argument](i20-coins-endpoint-overlap.md) `09c1a6897`, conditional divergence of $`\mathbf Y`$ given $`\mathbf X,J`$ from the true product channel is at most $d$ on average. Couple sequentially to fresh product observations $`\mathbf W`$, using maximal coupling of the actual next observation given its past with the stipulated row. Both marginal kernels ignore the other past. The expected edit fraction is at most $`\sqrt{d\ln 2/(2n)}`$ by Pinsker and Cauchy–Schwarz. Describing positions and values costs $`o(n)`$ entropy in either direction. In the lift draw the coupled word conditional on input, record and observations only, leaving the report unchanged. Therefore

```math
I(\mathbf X;J\mid\mathbf W)\le I(\mathbf X;J\mid\mathbf Y)+o(n),\qquad I(\mathbf X;\mathbf Z\mid J,\mathbf W)\le H(\mathbf Y\mid\mathbf W)+I(\mathbf X;\mathbf Z\mid J,\mathbf Y)=o(n).
```

For the latter add the old observation first. Its conditioned report entropy given both records of observations only decreases, and the entropy also given input is unchanged.

Fix $`0\lt\delta\lt\min(1,|\mathcal Y|\min A)`$. Write $`A=CL`$ where $L$ retains its argument except with probability $`\delta`$ of a uniform refresh and $`C_x(t)=(A_x(t)-\delta/|\mathcal Y|)/(1-\delta)`$. Draw $`\mathbf T`$ by the product posterior of this factorization given $`\mathbf X,\mathbf W`$ alone. The marginal chain $`J,\mathbf X,\mathbf T,\mathbf W`$ implies

```math
I(\mathbf X;J\mid\mathbf T)=H(J\mid\mathbf T)-H(J\mid\mathbf X)\le I(\mathbf X;J\mid\mathbf W).
```

Also, by adding $`\mathbf W`$ to the report, $`I(\mathbf X;\mathbf Z\mid J,\mathbf T)\le I(\mathbf X;\mathbf Z\mid J,\mathbf T,\mathbf W)\le I(\mathbf X;\mathbf Z\mid J,\mathbf W)`$. The first added term is zero and the last step uses fresh posterior randomness. The refined data are never supplied to the encoder.

## A different product proof

For each coordinate let the pair law dominate $`\gamma`$ times the product of its marginals, $`0\lt\gamma\lt1`$. For independent such pairs with vectors $`\mathbf T,\mathbf W`$, any integer $`k\ge2/\gamma^2`$ and functions into $`[0,1]`$,

```math
\mathbb E[f(\mathbf T)g(\mathbf W)]\ge\big(\mathbb E f^{1/k}\,\mathbb E g^{1/k}\big)^k\ge(\mathbb E f\,\mathbb E g)^k .
```

Here is an elementary demonstration avoiding any dependence on the least refined marginal atom. At one site normalize $`x=f^{1/k}`$ and $`y=g^{1/k}`$ each to mean one, with zero means trivial. Put $`D(x)=x^k-1-k(x-1)`$. The recursion for consecutive powers $`D_{j+1}(x)=xD_j(x)+j(x-1)^2`$ gives $`D(x)\ge(k-1)(x-1)^2`$ for $`x\ge0`$, and $`D(x)\ge k(k-1)(x-1)^2/2`$ when $`x\ge1`$. Consequently

```math
k(x-1)(y-1)\ge-\gamma(D(x)+D(y)).
```

Only opposite deviations matter. For $`u=1-x\ge0`$ and $`v=y-1\ge0`$, $`kuv\le\gamma(ku^2/2+k^2v^2/4)`$ by squaring $`\gamma u-v`$ and using the choice of $k$. Interchanging the arguments covers the other order.

The residual law after removing fraction $`\gamma`$ of independent draws has the same margins. Its average of $`(xy)^k`$ is at least $`1-\gamma(\mathbb E D(x)+\mathbb E D(y))`$ by the tangent at one. Under independent draws the average is $`(1+\mathbb E D(x))(1+\mathbb E D(y))`$. Combining yields at least one. Undo normalization and iterate on the remaining coordinates with functions $`(\mathbb E_{\rm first}f^{1/k})^k`$ and the corresponding function for $g$. This proves the vector bound.

Conditionally on $`\mathbf X,J`$ the pair at each site has mass $`C_x(t)L(t,w)\ge\gamma C_x(t)A_x(w)`$ with $`\gamma=\delta/|\mathcal Y|`$. The exponent above can replace the pin's product exponent for convergence. The pin's coupling calculation also checks out. Two marginal repairs by maximal coupling cost at most the sum of their TVs in joint TV. Squaring, using the least positive joint atom in the divergence bound and Pinsker in nats gives the factor four divided by that atom. Sequential repairs with one marginal kernel for each own past preserve both vector marginals. The final change of measure uses the reweighted divergence sum at most minus the log product of means. Neither proof makes a uniform claim as $`\delta`$ vanishes.

## Keeping the pair law and the entropy

Take $`U_i=(J,X_{\lt i},T_{\gt i})`$. The past refined observations provide no further input information because past inputs are given and the channel is exact. Also $`T_i`$ is drawn from $`C_{X_i}`$ conditional on $`X_i,U_i`$. Write $`P_i=\mathcal L(X_i\mid U_i)`$ and $`b_i=I(X_i;Z_i\mid U_i,T_i)`$. Expanding input entropies forward gives

```math
H(\mathbf X\mid J,\mathbf T)=\sum_i\mathbb E h_C(P_i),\qquad \sum_i b_i\le I(\mathbf X;\mathbf Z\mid J,\mathbf T)=o(n).
```

Only in the input entropy also conditioned on the reports do we drop past refined observations and other reports, increasing the subtracted quantity.

For fixed $z$ let $`F_i=P_i\{x:(x,z)\notin E\}`$. The corresponding posterior forbidden probability after observing $`T_i`$ is at least $`cF_i`$ with $`c=\min C_x(t)\gt0`$. Replacing the conditional input-report joint law by the product of its conditional marginals costs $`b_i`$ bits in forward divergence on average. The original law puts zero mass on forbidden entries. By binary data processing on the full law including histories, the replacement therefore puts at most $`1-2^{-b_i}\le b_i\ln2`$ there. In particular $`c\mathbb E[F_i\mathbf1_{\{Z_i=z\}}]\le b_i\ln2`$.

Given $`\mathbf X,J`$, apply the product bound to $`F_i`$ as a function of $`\mathbf T`$ and to $`g(\mathbf W)=\Pr(Z_i=z\mid\mathbf X,J,\mathbf W)`$. This latter kernel may depend on the full input. By the fresh refinement, their product expectation is the conditional expectation with the original report indicator. Draw an independent report copy $`\mathbf Z'`$ from its conditional law given $`\mathbf X,J`$ alone. With $`D_i=\mathcal L(X_i,Z_i'\mid U_i)`$, Jensen yields

```math
\mathbb E[F_i(D_i)_Z(z)]\le (b_i\ln2/c)^{1/k}.
```

Indeed the left side equals the average product of the two conditional means given the full input and record. The forbidden mass of the product of the two marginals of $`D_i`$ thus tends to zero on average by concavity and finite report alphabet.

Copying preserves $`\mathcal L(X_i,Z_i)`$ exactly at every site before conditioning on $`U_i`$. It also gives

```math
\sum_i\mathbb E H_{D_i}(Z\mid X)\ge\sum_i H(Z'_i\mid\mathbf X,J,U_i)=\sum_i H(Z_i\mid\mathbf X,J)\ge H(\mathbf Z\mid\mathbf X,J).
```

For the product references, normalized divergences vanish and pooled marginals converge by convexity. Subtracting normalized divergence from the pooled cross entropy gives convergence of the normalized block entropies, including on a singular prior by restricting to the positive reference support. This applies to input and report by selection and input and refined observation by data processing. Therefore $`H(\mathbf X\mid\mathbf T)/n\to h_C(\pi)`$, $`H(\mathbf Z\mid\mathbf X)/n\to H_{\pi B}(Z\mid X)`$ and the mean of $`D_i`$ over contexts and sites tends to $`\pi B`$.

Take a subsequential limit of the mixture of these laws. The forbidden product mass is continuous and nonnegative, so it vanishes almost surely in the limit. Both budgets follow from the preceding inequalities with $C$ in place of $A$. Only now let $`\delta\downarrow0`$ and take another compact limit. Joint continuity on the finite simplices gives the two claimed entropy inequalities at $A$. Carathéodory on the pair coordinates and two entropy values gives at most $`|\mathcal X||\mathcal Z|+2`$ components.

## Adverse control and range

Use a ternary prior $`(1/2,1/2,0)`$, with binary symmetric observation crossover $`q\in(0,1/2)`$ on the used letters and a fair third row. The target returns the input and an independent Bernoulli $q$ flag. Include a forbidden report. Alice sends differences of the last bits from the first. Bob guesses the first bit using the shared fair seed, reconstructs the word and forms the observation noise relative to that guess. Use the next site's noise as the current flag, with an independent last flag. Unless an independent private ticket of $`\lceil\sqrt n\rceil`$ fair bits is all zero, emit forbidden reports. Unused input words can be assigned arbitrary encoder behavior.

Only a good ticket and correct guess contribute to overlap, exactly $`2^{-1-\lceil\sqrt n\rceil}`$. The lift now reveals the first input in the seed. Observations keep their true conditional law, so use $`\mathbf W=\mathbf Y`$. With $`\delta=q`$, the last degradation has crossover $`q/2`$. Since $J$ determines the input on this lift, actual flags given the mixed histories have entropy sum $`(n-1)h_2(q/2)+h_2(q)`$. The independent copy has sum $`nh_2(q)`$. The loss without resampling is linear even at tiny fixed positive crossover.

This strengthens the log-support necessity of [the vanishing-error review](i20-coins-regular-support.md) `0d4159ffd` and applies at all budgets. A failing prior excludes subexponential minimum row overlap by averaging. In the uniform edge-transitive case the earlier orbit construction makes a product draw within each allowed rectangle and symmetrizes it. The pair law becomes uniform on the edges. Conditional message information is concave and invariant in the prior and the conditional report information is linear and invariant, so the uniform prior controls both under that construction. The earlier coding result therefore gives the matching region there. No general sufficiency assertion or observation-zero result is made.

[Python](i20-check-rectangle.py) checks 112 histories at $`q=1/4,2^{-40}`$ and 50 product tests by exact arithmetic. [Lean](i20-check-rectangle.lean) checks the two polynomial remainders and the opposite-deviation bound at trust zero using standard axioms. Parent diagnostics passed. Couplings, entropy comparisons and limits remain hand proofs.

```sh
python3.13 -B metrics/information-dec20/i20-check-rectangle.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-rectangle.lean)
```
