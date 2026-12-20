# Worst-input and iid exponents by separation

CHECK · `i20-check-priorlift` · 20 December 2026 · start `9a64d320e`. I confirm [COINS (1) and (2)](i20-coins-priorlift.md) `34dd847cc`. Prior exposure was the private observation and seed reviews and the ticket synopsis. Before reading I flagged support changes, seed and wire floors, hidden permutation choices altering Bob's observations, and multiplicative losses at fixed error. I give a dual argument by hypograph separation and a ternary zero-budget control.

## Distinguish the two statements

Alice sees a word, Bob alone gets product observations with rows $A$. Given independent private tapes and independent uniform seed, Alice sends one fixed-length message. Bob samples one reusable report. Overlap at each word is one minus TV from the product target with rows $B$, averaging observations and coins first. The alphabets are fixed and finite. Write $d,l$ for the input and report sizes. Use bits, except for $`\ln`$.

At exact nonnegative budgets $`\lfloor nR\rfloor,\lfloor nS\rfloor`$, let $`w_n`$ maximize worst-word overlap and $`b_n(p)`$ maximize mean overlap under iid input with prior $p$. Then

```math
\lim_n -n^{-1}\log w_n=\max_p E(p),\qquad E(p)=\lim_n -n^{-1}\log b_n(p).
```

The iid convergence is uniform over the closed simplex. Perturbing either budget by a sublinear number of bits leaves the exponents unchanged. Separately, with **asymptotic rate caps**, worst-word error of limsup at most $`\epsilon\in[0,1)`$ is achievable exactly when this same mean error cap is achievable for every fixed iid prior. The latter permits a paid sublinear header and is not a finite-budget minimax identity.

## Permutations, deletion and concavity

Write $`T(c)`$ for the optimal **sum** of row overlaps on words of counts $c$ with $`n=|c|`$, $`N(c)`$ for class size and $`m(c)=T(c)/N(c)`$. The one-word empty class has value one. Guessed missing message bits cost at most a factor of two per bit in overlap, since agreement yields a submeasure proportional to the old report law. Missing uniform seed bits can be privately drawn by Alice and independently guessed by Bob. Even at literal zero seed or wire these guesses are legal. The correct guesses have constant probability across the original tapes, inputs and observations. This also gives stability under sublinear budget changes in either direction by passing through the coordinatewise larger budgets.

For a type optimizer let $`a_1\ge\cdots\ge a_N`$ be its sorted overlaps. Some $k$ has $`ka_k\ge T(c)/(1+\ln N)`$ by the harmonic sum. The top $k$ form a good subset. At every step some permutation maps at least fraction $`k/N`$ of the still uncovered words into this subset, by averaging over permutations. Thus $`\lceil(1+\ln N)N/k\rceil`$ choices suffice. Alice selects a good permutation using only her word and fixed tables. Bob guesses type and list index independently of his actual data. On success, his permuted observation has exactly the product law at the permuted word. He inverts the output permutation. Overlap of the averaged report dominates the success fraction times $`a_k`$, even though agreement can be very rare. Hence

```math
\frac{\min_c m(c)}{(n+1)^d(1+n\ln d)(2+n\ln d)}\le w_n\le\min_c m(c).
```

The minimum is over types of length $n$. Exponential list length is allowed in this argument because no list index is transmitted and processing is unrestricted.

Concatenation with disjoint seeds fits both floors. The minimum of two products dominates the product of the corresponding minima. Summing over the designated segment types gives $`T(c+c')\ge T(c)T(c')`$. For a subcount $`b\le c`$ missing $h$ letters, a uniform report on the missing sites gives $`T(c)\ge l^{-h}T(b)`$. In the other direction insert the missing multiset in uniform positions in uniform order in a uniform shorter word. The result is uniform on the longer type, so fix one insertion preserving at least the mean overlap there. Bob supplies independent dummy observations for the known inserted letters and projects out those reports. This needs no common randomness. The shorter budgets require guessing at most $`h(R+S)+2`$ excess bits. Every longer word can be described by a shorter word, a deletion set and the removed letters. Thus

```math
T(c)\le\binom nh d^h 2^{h(R+S)+2}T(b).
```

On a rational type ray the normalized log sums have a limit $f$ by superadditivity. It is concave on rational points by concatenation in rational proportions. Two frequencies of length $n$ at TV distance $u$ have common subcounts missing $`nu`$ letters each, so their normalized logs differ by at most $`h_2(u)+u(\log d+\log l+R+S)+2/n`$. This extends $f$ continuously and concavely to the entire simplex. Near any fixed rational type, fill out its largest fitting multiple by boundedly many letters. The preceding deletion bounds preserve the limit. Approximate any limiting frequency by such rationals to get convergence along every convergent frequency sequence, hence uniform convergence on the type grids. In particular the worst exponent is $`\max_t(H(t)-f(t))`$ by the polynomial class bounds and uniform multinomial entropy estimate.

## A dual proof without differentiability

Define

```math
F(y)=\max_t\{f(t)+\langle t,y\rangle\},\qquad G(y)=\log\sum_i2^{y_i}=\max_t\{H(t)+\langle t,y\rangle\}.
```

The last equality follows by nonnegative divergence to the normalized exponential weights. For any real $c$,

```math
H\le f+c\quad\Longleftrightarrow\quad G\le F+c .
```

One direction takes suprema. For the reverse, if $`H(t)-c\gt f(t)`$, strictly separate $`(t,H(t)-c)`$ above the closed convex hypograph of $f$. Write the separating functional as $`\langle x,y\rangle+r z`$. The vertical coefficient $r$ is nonnegative by downward closure and strictly positive by comparison with $`(t,f(t))`$. Division by $r$ contradicts $`G(y/r)\le F(y/r)+c`$. Thus the worst exponent equals $`\sup_y(G(y)-F(y))`$.

For fixed $p$, the optimal mean overlap lies between the largest $`T(c)\prod_i p_i^{c_i}`$ and that quantity times $`(n+1)^d`$. The first uses a single type optimizer and the second bounds each class separately. Taking the limit within the supported face gives

```math
E(p)=-\max_{t\ll p}\{f(t)+\langle t,\log p\rangle\}.
```

A zero coordinate of $t$ contributes zero. At $`p_i=2^{y_i-G(y)}`$ this is $`G(y)-F(y)`$. Continuity to the boundary follows by approximating from below in the log maximum with a fixed supported optimizer. Conversely along any convergent sequence take a convergent subsequence of maximizing frequencies. Positive limiting weight at a vanishing prior coordinate drives the score to minus infinity, impossible by the uniform report lower bound. Terms where both prior and frequency vanish are nonpositive and can be dropped for the upper limit. Thus the supremum over full-support priors is a maximum over all priors. The stronger contact assertion at the pin also follows on the face of each maximizing $t$. Any supergradient of concave $f$ in its relative interior must support the differentiable lower function $`H-\max(H-f)`$ there, hence must agree with its tangential derivative. Conversely $`E(p)\le H(p)-f(p)`$ by testing $`t=p`$.

Here is another uniform convergence check. The continuous functions $`D_n(p)=-\log b_n(p)`$ are subadditive in length, by product coding and the floors. They are bounded between zero and $`n\log l`$. Repeating a fixed length arbitrarily many times gives $`D_n/n\ge E`$ by the limit already established. For any positive slack choose at each prior a fixed length with per-letter cost less than $E$ plus half the slack. By continuity this inequality with full slack holds on a neighborhood. A finite subcover gives a bounded list of lengths. Repeat the chosen length and pay at most the largest length times $`\log l`$ on the residual, proving a uniform upper bound. This handles even prior entries vanishing faster than exponentially.

## Fixed error uses paid information

Fix a small positive $`\delta`$. The priors $`p=(t+\delta u_d)/(1+\delta)`$ with $`u_d`$ uniform give a finite menu by compactness, with some menu prior satisfying $`(1+\delta)p_i-v_i\ge\delta/(2d)`$ at each frequency $v$. At $`m=\lceil(1+\delta)n\rceil`$ all menu codes eventually meet mean error $`\epsilon+\delta`$ and both rate caps with slack $`\delta`$. A draw at the selected prior has counts dominating $`nv`$ with probability tending to one uniformly. Some such dominating type has mean error at most $`\epsilon+2\delta`$ for large lengths. Append the missing letters deterministically.

By Markov, at least fraction $`\delta/(\epsilon+3\delta)`$ of this padded type has error at most $`\epsilon+3\delta`$. The greedy covering argument above now needs only $`O_\delta(n)`$ permutations for each original type. Alice sends the original type and chosen index using $`O_{d,\delta}(\log n)`$ paid extra bits. Bob generates the dummy observations and uses the indicated permutation exactly. Dropping dummy reports cannot increase TV. Decrease $`\delta`$ slowly in length ranges to absorb both multiplicative rate slack and this header, even at zero limiting wire. This also covers $`\epsilon=0`$. Worst-input implies mean bounds immediately.

[The endpoint theorem](i20-coins-endpoint-overlap.md) `09c1a6897` uses the same iid score with decoder-only observations but constrains seed at a prior's own minimum wire. It cannot replace the all-prior test at general wire levels. [Shared observations](i20-coins-shared-side.md) `69fb749b2` permit the encoder to condition on the observation and use exponentially small mean error for type conditioning. Here neither step is needed. No equality between different fixed error tolerances is asserted.

## Ternary adverse control

Use identity report, zero wire and zero seed. Inputs zero and one give the corresponding observation deterministically. Input two gives a uniform bit. At counts $`(a,b,k)`$ and length $`n=a+b+k`$, every compatible observation has likelihood $`2^{-k}`$. It must contain between $a$ and $`a+k`$ zeros, and each such observation has a compatible word. Hence by maximum likelihood

```math
T(a,b,k)=2^{-k}\sum_{j=a}^{a+k}\binom nj,\qquad b_n(p)=\big(\max(p_0,p_2/2)+\max(p_1,p_2/2)\big)^n .
```

At $`p=(1/4,1/4,1/2)`$ this gives $`2^{-n}`$. Bob attains this at every word by independently choosing the observed bit or symbol two fairly. Thus the worst exponent is one. At the uniform prior the central type exponent is $`\log 3-2/3`$ while iid gives $`\log(3/2)`$. For words with one ambiguous symbol, put it first by swapping, then have the decoder output two first and copy all other observations. Guessing the swap succeeds exactly with probability $`1/n`$. It preserves the exponential scale but can destroy fixed accuracy.

[Python](i20-check-priorlift.py) verifies 119 type maxima and 769 hidden permutation controls, including iid priors with zeros and probabilities $`2^{-n^2}`$. [Lean](i20-check-priorlift.lean) checks the separator contradiction from its scalar support hypotheses at trust zero with standard axioms. The parent diagnostics replayed. Separation, compactness and the protocol arguments remain hand proofs. No variational formula or priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-priorlift.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-priorlift.lean)
```
