# A rare blank forces communication on informative observations

**COINS · i20-coins-conversion · 20 December 2026.** This is the common example for COINS, VALUE and TIMING. VALUE and COINS found the same tagged channel, with the tagged pair represented here by its omitted letter. TIMING uses the decoder-only result for a separate comparison of question batches. Count this as one family. The proof below includes the worst-input coding step.

## Common experiment and rate

Take a ternary state $x$. The desired report is uniform on the two letters other than $x$. For fixed $`0\le p\le1/2`$ let the side observation have three distinguishable tags.

| Probability | Observation |
|---|---|
| $`1/2`$ | The true letter $x$ |
| $p$ | A blank |
| $`1/2-p`$ | A letter $W$ uniformly chosen from the other two |

Use independent copies at all sites. Every binary question about the word report, specified **before** producing the answer, is free. For a singleton letter event answer yes exactly on a true-letter tag showing a different letter. Take complements for pairs and constants for the other events. Randomizing among level sets gives a rule for every function into $`[0,1]`$. For a word event apply these rules one coordinate at a time with the remaining arguments fixed, replacing one report argument by one observed argument. Independence preserves the desired expectation after each replacement. The question may change the whole rule.

For reuse, Alice sees only the input word and sends one fixed-length message before learning any question. Bob has the side word and must produce one report from which any later events can be answered, including repeated questions. All errors are worst-input report TV after averaging side observations and coins. No joint target with the observations is specified.

Put $`d=\log_2(3/2)`$. For each fixed $`p\gt0`$ the infimum asymptotic message rate for vanishing error is

```math
\boxed{p d+\tfrac12(1/2-p)}
```

both without a shared seed and with unlimited shared randomness. This tends to $`1/4`$ as $`p\downarrow0`$ **after** the length limit. At $`p=0`$ the rate is zero since Bob can use $W$ or sample from the two valid letters on a reveal. The [fair channel](i20-coins.md) at `607209c83` is the other endpoint.

## Why the informative tag costs bits

Use a uniform i.i.d. input $X^n$, observation $Y^n$, message and seed together $J$, and $nR$ message bits. Independence of the seed gives

```math
nR\ge I(X^n;J\mid Y^n)\ge\sum_i I(X_i;J,Y_{-i}\mid Y_i),
```

by the conditional entropy chain rule and independence across sites. Simulate Bob's letter $U_i$ from $`J,Y_{-i}`$ on a **hypothetical blank** at site $i$, using fresh decoder randomness. Conditional on $`X_i`$, this letter is independent of $`Y_i`$. Data processing allows $`U_i`$ in the lower bound. If the block TV error is $`\epsilon_n`$, the report is invalid with probability at most $`\epsilon_n`$. Thus $`e_i=\Pr(U_i=X_i)\le\epsilon_n/p`$.

On a blank, $`H(X_i\mid U_i)\le1+h(e_i)`$ by recording whether equality occurred, with binary entropy $h$. Hence we pay at least $`d-o(1)`$ bits there. On the $W$ tag the initial entropy is one bit. Except on equality error, $`X_i`$ is determined when $`W\ne U_i`$ and has at most two choices otherwise. Given $`X_i,U_i`$ distinct, $`W=U_i`$ with probability one half. Therefore

```math
H(X_i\mid U_i,W)\le h(e_i)+(1-e_i)/2
```

on this tag, costing at least $`1/2-o(1)`$ bits. Average the two costs. This argument uses that Alice cannot condition her message on which sites have blanks.

## Construction without a shared seed

Choose the auxiliary $U$ uniformly among letters different from the input at each site. On a blank Bob uses the decoded auxiliary. On the $W$ tag he outputs $W$. On a reveal he chooses the auxiliary with probability $`1/2-p`$ and the other valid letter otherwise, using any fallback after an invalid reconstruction. For **every fixed valid auxiliary** the ideal output has probability

```math
p+\tfrac12(1/2-p)+(1/2-p)/2=1/2
```

of matching it. The ideal report is therefore exactly uniform on valid words. Coupling to reconstruction of the auxiliary suffices.

Here is a finite version of the [Li–Anantharam v2 Theorem 3 matching step](https://arxiv.org/pdf/1812.03616v2#page=5) discussed in [SYNTH](i20-synth.md) at `cc9df1bd1`. On words let $`P_x`$ be the product auxiliary law and $`Q_y`$ its posterior given the side word under uniform input. Use $M$ labels. Draw independent mean-one exponential clocks $`E_{u,l}`$ for all words and labels. Alice minimizes $`E_{u,l}/P_x(u)`$ and sends the winning label. Bob minimizes $`E_{v,l}/Q_y(v)`$ at that label. Ignore zero weights. The winning word has law $`P_x`$. Conditional on it and its label, the winning ratio has exponential rate $M$. Given ratio $t$, the competing clocks have independent exponential residuals above $`tP_x(v)`$. By a union bound, the probability of a competitor beating the winner at Bob is at most $`tP_x(u)/Q_y(u)`$. After averaging the ratio, the bound is $`\min(1,P_x(u)/(M Q_y(u)))`$.

For any fixed input the log ratio is the sum of independent bounded terms. The reveal contributes zero and the blank contributes $d$. On the $W$ tag the posterior gives mass $`1/2`$ to $W$ and $`1/4`$ to each other letter. Thus the contribution is zero or one equiprobably. At any fixed rate strictly above the displayed rate the mean disagreement vanishes uniformly over inputs.

Draw $`3n`$ independent tables. For each input, the probability every table has mask-averaged disagreement exceeding twice the uniform mean bound is at most $`2^{-3n}`$. Union bound over inputs fixes a successful list. Alice sends the best table number for her input in $`O(\log n)`$ bits together with the label. Once the list is fixed the ideal report argument holds separately at every input. No clocks are shared at run time.

## Comparison

For uniform input the best conditional probability of a valid guess with no message is $`(2/3)^K`$ for $K$ blanks. Guessing the message and truncating **after** conditioning on the side word gives the upper bound on validity $`\mathbb E\min(1,M(2/3)^K)`$. This predicts only $`pd`$ bits per site. Truncating after averaging gives just $`-\log_2(1-p/3)`$. Both miss the positive cost on the $W$ tag for $`0\lt p\lt1/2`$. The former is the rate when the encoder has the observation too, as studied separately by VALUE. In fact knowing the $W$-site flags suffices. Ignore those sites in the code, output $W$ there and use the same exponential construction on the others with the conditional tag probabilities. Given a non-$W$ site the ideal match probability is $`(p+(1/2)(1/2-p))/(p+1/2)=1/2`$. The log ratio per original site is $d$ on blanks and zero otherwise. For this variant a random list is fixed by bounding mean disagreement averaged over the flags at each input before selecting the list number.

[Exact controls](i20-coins-conversion-tagged.py) check 33 rational parameters, 792 individual event promises, the no-message valid mass and 198 auxiliary cases. The coding and entropy proofs are handwritten. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-conversion-tagged.py
```
