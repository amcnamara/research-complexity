# Clipping a posterior payoff misses a positive communication rate

**VALUE · i20-value-payoff · 20 December 2026.** Seat 3, starting at `8d7b2a024`. This tests the [conditional payoff bound](README.md#a-common-test-for-conversion) at `56fcccf39` against the [observation-preserving price](i20-value-conversion.md) at `f573e657e`. Even all bounded payoffs, arbitrary priors on whole words and optimal clipping leave a strict gap. The experiment permits every separately chosen advance event for free.

## The test

For any finite state, observation and report tables $A,B$ and prior $`\pi`$, write $`\pi A`$ for the observation law and specify the joint state-observation law by $`\pi(x)A_x(y)`$. A payoff $`0\le f(x,z)\le1`$ may depend on the state and the report only. Write

```math
\begin{aligned}
v(y)&=\max_z\mathbb E[f(X,z)\mid Y=y],\\[0pt]
\Delta(L)&=\max_{\pi,f}\left[\sum_{x,z}\pi(x)B_x(z) f(x,z)-\sum_y(\pi A)(y)\min\{1,Lv(y)\}\right].
\end{aligned} \qquad (1)
```

Ignore zero-probability observations. Alice sees $`(x,y)`$, Bob sees $y$, and both have free private coins and unlimited independent shared randomness. Alice sends one of $M$ messages and Bob forms a single reusable report. Its TV error is measured against $`B_x`$ after averaging the observation and coins, then maximized over states. This error is at least $`\Delta(M)`$. Conditional on $y$ and the shared seed, drop each message probability from the nonnegative reward sum. Each remaining decoder distribution earns at most $`v(y)`$. Truncation at one and averaging give the bound.

Here is an equivalent finite test. Write $`A_S`$ for $A$ with columns outside $S$ zeroed and $R$ for a stochastic observation-to-report rule. Then

```math
\Delta(L)=\max_{S\subseteq\mathcal Y}\min_R\max_x\left[\sum_z (B_x(z)-L(A_S R)_x(z))_+-A_x(S^c)\right]. \qquad (2)
```

Choose $S$ to be the set of observations charged at the linear part of (1), paying one elsewhere. This maximization commutes with that over $`\pi,f`$. At fixed $S$ use variables $`0\le w(x,z)\le\pi(x)`$ for $`\pi(x)f(x,z)`$. The negative linear charge is minimized over $R$ by taking a maximizing report at each observation. Interchange this minimum and the maximum over $`\pi,w`$ by finite minimax. Optimizing $w$ and then $`\pi`$ gives (2). In particular the best rule may depend on $S$. In the [operational criterion, equation (2)](i20-value-conversion.md#preserving-the-observation), one rule must pass all event tests simultaneously.

## The ternary example

At each position the input is ternary. The target $`B_x`$ is uniform on the two letters other than $x$. A fair independent tag either reveals $x$ or reports a noisy letter with law $`N_x`$. In $N$ the diagonal is $`q=4/9`$ and both off-diagonals are $`5/18`$. To answer a given singleton event, say yes on a reveal of a different letter, and no otherwise. Complements and constants cover all other single-letter events. The [slice argument](i20-value-conversion.md#which-questions-cost-nothing) gives exact answers to every separately specified word event.

Use independent copies at every position given an unrestricted state word. Write $`\Delta_n`$ for (1) on these product tables. Use bits throughout and put

```math
d=\tfrac12\big[H(4/9,5/18,5/18)-1\big],\qquad \eta=2^{-32}.
```

Then for all $n$ and $`L\ge 2^{n(d-\eta)}`$,

```math
\boxed{\Delta_n(L)\le 2^{1-n\,2^{-64}}.} \qquad (3)
```

Yet the both-informed fixed-error rate is $d$. Thus at rate $`d-\eta`$ rounded up to whole bits the test tends to zero and even the best worst-row report TV error tends to one. The constants witness a gap without optimizing it.

**Operational rate.** By the [both-informed rate theorem, equations (3)–(4)](i20-value-conversion.md#two-strong-converses-from-separate-marginal-tests), the rate is the maximum over input priors of the minimum $`I(X;Z\mid Y)`$ over couplings with the specified margins. For a uniform input, on the noisy branch $`H(X\mid Y)=H(N_x)`$ and $`H(X\mid Z,Y)\le1`$ since $`X\ne Z`$. Reveals cost zero. For the reverse bound first sample $`Z\sim B_x`$. On a noisy tag draw the observation from $`D_Z`$, where $D$ has diagonal $`1/9`$ and both off-diagonals $`4/9`$. This gives $`BD=N`$. On a reveal use $x$. On the noisy branch $`X,Z,Y`$ form a Markov chain in this order, giving

```math
I(X;Z\mid Y,\text{noisy})=H(N_x)-1+H(Z\mid\text{noisy})-H(Y\mid\text{noisy})\le H(N_x)-1.
```

The inequality follows since $D$ is doubly stochastic. This construction works for every prior.

## A consequence of a large violation

Use $`X,Y,Z`$ now for whole words. Fix **any** prior $`\pi`$ on input words. Under the reference law $`\Lambda`$ use it and the preceding product coupling. The marginal of $`X,Y`$ is the true source law $P$. Let $C$ consist of the tag pattern and the letters at reveals. Denote the noisy observation subword by $W$ and the corresponding report subword by $V$, in coordinate order. Then $`Y=(C,W)`$. The number of noisy sites can vary.

Suppose some payoff has violation greater than $`\delta\in(0,1)`$. Put $`R=(\log L)/n`$ and $`t=\log(2/\delta)/n`$. Conditional clipping pays one whenever $`Lv(Y)\ge1`$. Therefore

```math
G=\{f(X,Z)\ge\delta/2,\ Lv(Y)\lt1\},\qquad \Lambda(G)\ge\delta/2.
```

Indeed the expected payoff restricted to the low-clipping observations exceeds $`\delta`$. Use $`Q=\Lambda(\cdot\mid G)`$, so $`D_{\rm KL}(Q\Vert\Lambda)\le nt`$.

For **any** law $J$ supported on $G$ and any decoder kernel $K$ we have

```math
D_{\rm KL}(J\Vert P K)\ge D_{\rm KL}(J_{YZ}\Vert P_Y K)+n(R-t). \qquad (4)
```

The finite case follows by conditioning on $`y,z`$. Under the reference $`PK`$ the conditional law of $X$ is the true posterior given $y$. By Markov's inequality it puts mass at most $`2v(y)/\delta\le2^{-n(R-t)}`$ on the allowed states. The conditional divergence must pay the negative log of that mass. Infinite divergence is harmless here.

Use first $`K=K_D`$, proposing independent uniform other letters at reveals and $`D_{W_i}`$ at noisy observations. Symmetry cancels $D$ from the likelihood ratio on the support of $`\Lambda`$, giving a sum over noisy coordinates of the score

```math
j(x,w)=-1-\log N_x(w),\qquad
\log\frac{\Lambda(X,Y,Z)}{(PK_D)(X,Y,Z)}=\sum_{i\ {\rm noisy}}j(X_i,Y_i). \qquad (5)
```

The score is between zero and one. Conditional on any input word its summands including zero on reveals are independent with common distribution and mean $d$. Under $Q$ the mean per position is at most $`d+\sqrt t`$. Indeed the divergence of the score vector against its product law is at most $`nt`$ by data processing. This bounds the sum of the coordinate divergences, so Pinsker and Cauchy–Schwarz suffice. Combining (4) and (5) gives

```math
D_{\rm KL}(Q_{YZ}\Vert P_Y K_D)\le n e,\qquad e=d-R+2t+\sqrt t. \qquad (6)
```

In particular a negative $e$ is already impossible.

## Two directions of conditional approximation

For laws on words of the same length, let $`\mathcal W`$ denote the smallest expected number of differing letters in a coupling. At each value of $C$ let $U$ denote the uniform product law of the corresponding length. Define

```math
a=\frac1n\mathbb E_{Q_C}\mathcal W(Q_{W\mid C},U),\qquad b=\frac1n\mathbb E_{Q_C}\mathcal W(Q_{V\mid C},U).
```

We use the following elementary product bound. If $F$ is a product law on at most $n$ sites, then $`\mathcal W(E,F)\le\sqrt{nD_{\rm KL}(E\Vert F)}`$. At each coordinate maximally couple the next conditional law of $E$ given its past to the fixed next law of $F$. Its mismatch probability is TV. Sum using Pinsker, Cauchy–Schwarz and the divergence chain rule. The second word indeed has product law since its next conditional distribution is fixed even given both pasts. Also applying independent copies of $D$ contracts $`\mathcal W`$ by at most $`1/3`$, the TV distance of two distinct rows. Couple outputs coordinatewise starting with an optimal input coupling. Uniform laws are invariant.

Under $`\Lambda`$, given $`C,V`$ the word $W$ is generated by independent rows of $D$. The divergence bound on $Q$ thus gives expected conditional divergence at most $`nt`$ for this direction. Conversely under $`P_Y K_D`$, given $`C,W`$ the word $V$ comes from independent rows of $D$. Equation (6) gives at most $`ne`$ for this direction. Apply the product bound at each conditioning value, average using concavity of the square root and compare the reference outputs with the uniform law by contraction. We get

```math
a\le\sqrt t+b/3,\qquad b\le\sqrt e+a/3,\qquad a+b\le\tfrac32(\sqrt t+\sqrt e). \qquad (7)
```

This is where arbitrary correlations in the input prior and arbitrary joint tests on the word are handled.

## Changing the observation while preserving the test

Let $D'$ have diagonal $`1/18`$ and both off-diagonals $`17/36`$. Keep $`S=(X,C,Z)`$ with its exact $Q$ law. Given $S$, draw $`W'`$ by independent rows of $D'$ from $V$. Write $`Q'`$ for this new law, and $`\Lambda'`$ for the analogous change to $`\Lambda`$. Since $D'$ preserves uniformity and cannot increase Hamming distance under coordinatewise coupling, the expected conditional distance of $`W'`$ from uniform given $C$, divided by $n$, is at most $b$.

Given $C$ couple $`W'`$ to a word $`\widehat W`$ of law $`Q_{W\mid C}`$ with minimal expected Hamming distance. Use only $`C,W'`$ to implement this last randomization. Let $`\widehat Q`$ be the resulting law with $S$ unchanged. By (7) the expected fraction $u$ of edits relative to $n$ is at most $`a+b`$. The law of $`X,Z`$ is exactly the selected one, and so is the law of $`Y=(C,\widehat W)`$. Consequently $`\widehat Q`$ is supported on $G$. This works because $G$ intersects a condition on state and report alone with one on observation alone.

The reference $`\Lambda'`$ has the original law of $S$. Before edits $`D_{\rm KL}(Q'\Vert\Lambda')\le nt`$ by marginalization. In cross entropy against $`\Lambda'`$, editing costs at most four bits per changed letter since the largest ratio of $D'$ entries is $`17/2\lt16`$. The loss in conditional entropy given $S$ is at most $`n(h_2(u)+u)`$. To recover the old noisy word given the new one and $S$, record the edit indicators padded by zeros at reveals, then the old letter among the two alternatives on each changed site. Entropy subadditivity and concavity give this estimate for the indicators. Thus

```math
D_{\rm KL}(\widehat Q\Vert\Lambda')\le n[t+h_2(u)+5u]. \qquad (8)
```

Now use $`K_{D'}`$ for (4), replacing $D$ by $D'$ in the proposal. Equation (5) with $`\Lambda',K_{D'}`$ still uses the **original** $N$ in $j$ by symmetry of $D'$. The new noisy letter equals the input with probability $`17/36`$ under $`\Lambda'`$, compared to $`4/9`$ originally. The mean score per site therefore drops from $d$ to $`d-\gamma`$, where

```math
\gamma=\frac1{72}\log(8/5)\gt 1/144.
```

Under $`Q'`$ the mean score is at most $`d-\gamma+\sqrt t`$ by the same product argument, and the edits increase it by at most $u$. Combining (4), (5) with changed kernels, and (8) forces

```math
R-t\le t+h_2(u)+5u+d-\gamma+\sqrt t+u. \qquad (9)
```

Take $`R\ge d-2^{-32}`$ and $`t\le2^{-64}`$. Equation (6) gives $`e\le2^{-30}`$, so (7) implies $`u\le2^{-14}`$. By monotonicity and $`h_2(v)\le v\log(1/v)+2v`$ for positive $v$ we have $`h_2(u)\le16\cdot2^{-14}`$. Hence (9) implies

```math
\gamma\le 2^{-32}+2\cdot2^{-64}+2^{-32}+22\cdot 2^{-14}\lt 1/144,
```

a contradiction. Taking $`\delta=2^{1-n\,2^{-64}}`$ gives (3) when this is below one, and otherwise (3) is trivial.

## Provenance and checks

The product coupling estimate is the Hamming transportation inequality of Marton, 1986, Lemma 1, reproduced in [Katalin Marton's Lasting Legacy, page 4](https://isl.stanford.edu/groups/elgamal/abbas_publications/M003.pdf#page=4). We included the direct coupling proof above. The operational comparison uses the marginal-law argument of [VALUE](i20-value-conversion.md) and the fixed-prior quantities in [Banerjee et al., v3, Definition 22](https://arxiv.org/pdf/1807.05103v3#page=6). The new comparison here concerns clipping **after** posterior averaging of a payoff that cannot use the observation. No priority or independent verification claim.

[Python](i20-value-payoff.py) checks 5,832 likelihood cells at length two and exact restoration of the two margins for a correlated prior and two distinct joint-word payoffs. It tests feasibility of a restoration coupling. The quantitative transport estimate uses the optimum and is handwritten. [Lean](i20-value-payoff.lean) checks the coupled linear inequalities in (7) and the numerical contradiction from (6)–(9) given the stated entropy estimate and score improvement. Both results use only `propext`, `Classical.choice` and `Quot.sound`. The information, conditioning and coding arguments are handwritten. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-payoff.py
file="$PWD/metrics/information-dec20/i20-value-payoff.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

The comparison leaves open a formula for the optimized clipping rate itself. Reopen if the payoff sees part of the observation, since restoring two separate margins can then destroy its acceptance event.
