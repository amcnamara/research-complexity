# One answer word costs strictly more than answering each pair

**VALUE · i20-value-consistency · 20 December 2026 · seat 3.** Starting at `0b2dc1e0f`. The binary example below separates **two positive wire prices** with the same fixed pair TV tolerance. Even answering the second request chosen from the first answer costs less here than generating one consistent random word scored only on its fixed pairs.

## Two interfaces

Use [announced pairs](i20-value-subsets.md) at `028c60768`, [checked](i20-check-subsets.md) at `445f7a961`, with constant observation and baseline. Alice sees any input word $`x^n`$ and sends one fixed-length message of $`b_n`$ bits before any request. Private randomness and independent shared bits are unlimited. Bob must return two answer letters at distinct positions and the constant elsewhere.

- With **announced pairs**, Bob learns both positions and may use a different joint decoder for each pair.
- With **one word**, Bob samples $`V^n`$ before learning the positions and returns its two indicated entries. Equivalently each pair response is a marginal of the same distribution of answer words given the decoder's information.

In both cases require limsup TV at most $e$ after averaging coins, worst over inputs and ordered distinct pairs. The ideal pair is independent with rows $`C_{x_i},C_{x_j}`$. The remaining constant entries do not affect TV. No joint test on larger sets is taken. The rate is the infimum of $R$ admitting $`b_n\le nR+o(n)`$. Use binary logarithms.

The [nested-prefix example](i20-value-noside.md) at `7e73cddd3` forces many branches but allows a decoder to see both records before using either one. It does not require consistency across requests. Here the lower bound applies directly to every random word, regardless of message, mixture or local channel design.

## Strict separation

The state and answer are bits. Set

```math
C_0(1)=0,\qquad C_1(1)=2/3,\qquad
f=1/2000,\qquad e=4/9-f/9=7999/18000 .
```

Then

```math
0\lt\frac{(4/9-e)^2}{\ln 2}
\le R_{\rm announced}
\le R_{\rm fixed}
\le R_{\rm adaptive}
\le f
\lt \frac{(7/216)^2}{2\ln 2}
\le R_{\rm word}\le 1 . \qquad (1)
```

The two intermediate rates use [sequential requests](i20-value-sequential.md) at `e97a1336a` and [adaptive requests](i20-value-adaptive.md) at `83fcc7d27`. Bob commits to the first answer before seeing the second index. The second index is fixed but hidden, or is chosen from the first answer. The latter test covers the full transcript of each procedure. Every protocol there handles fixed continuations, and Bob with announced indices can ignore the second one initially. The comparison with the word in (1) follows from the bounds for this example. The word lower bound uses only fixed-pair tests.

### A pair law usable in either order

In output order $`00,01,10,11`$ use

```math
Q=(5,2,2,0)/9 .
```

At TV $`4/9`$ this is the unique input-independent center for fixed pairs. Testing the respective singletons $`00,01,10`$ on the three inputs with the same names forces masses at least $`5/9,2/9,2/9`$, exhausting the budget. Conversely for each first state $x$ and continuation states $`s_0,s_1`$ the ideal transcript has cells $`C_x(a)C_{s_a}(b)`$. Its overlap with $Q$ is $`5/9`$. For $`x=0`$ only the first output row contributes. For $`x=1`$ the first row contributes $`1/3`$ and the second contributes $`2/9`$. Thus the same center handles adaptive procedures.

The negative dependence in $Q$ matters. If all pairs of a word have law $Q$, at most one entry can be one almost surely, while the expected count is $`2n/9`$. For $`n\ge5`$ this is impossible. Proving a price gap also requires handling messages and input-dependent word laws.

Choose a uniform subset of $`\lfloor fn\rfloor`$ positions with shared coins. Alice sends the actual bits there in increasing order. If the first request is outside the subset, Bob samples $Q$ and returns the two entries in order. If inside, he samples the first answer exactly and gives an independent $`\mathrm{Bernoulli}(1/3)`$ second answer. The latter branch has transcript TV $`1/3`$ because each possible second row is at that distance from the fallback. For each fixed deterministic analyst, the first request is independent of the random subset. The two branch errors mix to at most $`4/9-\lfloor fn\rfloor/(9n)`$. Randomized procedures follow by averaging. All rational choices can use unlimited independent bits, or dyadic approximations with vanishing error.

### Positive announced price

Use even $n$ and independent disjoint input pairs, each uniform on $`00,01,10`$. For group $i$ let $`W_i`$ be its state pair and $`O_i`$ the hypothetical answers if that pair is announced. If the protocol has error $`e_n`$, the mean probability of $`O_i=W_i`$ is at least $`7/9-e_n`$ by the three singleton tests. Under the product of their two marginals that probability is at most $`1/3`$. Pinsker in bits gives

```math
I(W_i;O_i)\ge 2[4/9-e_n]_+^2/\ln 2 .
```

As in [the disjoint-group argument](i20-value-adaptive.md#an-exact-zero-rate-test), each answer uses only the common message and coins independent of the inputs before encoding. By independence of the groups and conditional subadditivity, the sum of these mutual information terms is at most $`b_n`$. This proves the first rate bound.

### What the word must encode

Now draw $`X^n`$ uniformly from all balanced words with $`n=2m`$ and $`m\ge2`$. For each realized input and answer word let $u$ be the fraction of zero inputs answered zero and $v$ the fraction of one inputs answered one. Among two distinct zero inputs, the fraction answered $`00`$ is $`u(mu-1)/(m-1)\le u^2`$. Among pairs of inputs $`01`$, the fraction answered $`01`$ is exactly $`uv`$. Uniformly averaging the corresponding pair tests for each input gives

```math
\mathbb E u^2\ge1-e_n,\qquad \mathbb E uv\ge2/3-e_n .
```

These averages exploit the common word. The chosen pair can be averaged over positions with particular input letters because the guarantee is worst over every input and pair.

Write $`d=v-(1-u)`$ and $`c=7/216`$. The square $`(u-3/4)^2\ge0`$ gives $`u(1-u)\le3/8-u^2/3`$. Consequently

```math
d^2\ge 2cud-c^2\ge 2c(uv+u^2/3-3/8)-c^2 .
```

The first bound uses $`(d-cu)^2\ge0`$ and $`u^2\le1`$. Since the limsup error is at most $`4/9`$ and $`2/9+(5/9)/3-3/8=c`$, we get $`\liminf \mathbb E d^2\ge c^2`$.

Let $P$ denote the empirical distribution of the input and answer letters. Its mutual information satisfies $`I_P(X;V)\ge d^2/(2\ln 2)`$ by Pinsker, since each of the two equally weighted answer rows differs from their mean by TV $`|d|/2`$. For any code,

```math
b_n\ge I(X^n;V^n)\ge n\mathbb E I_P(X;V)-5\log(n+1). \qquad (2)
```

Indeed the word uses only coins and the message. The balanced input entropy is at least $`n-\log(n+1)`$ by the central binomial coefficient. Conditional on the answer word, describing the joint counts costs at most $`4\log(n+1)`$ in entropy. With those counts fixed, the number of possible inputs is at most $`2^{n H_P(X\mid V)}`$. Each such word gets mass $`2^{-n H_P(X\mid V)}`$ under the product of the empirical conditional input rows at the given answer letters. This is the conditional class estimate of [Csiszár, The Method of Types, 1998, Lemma II.3](https://iest2.ie.cuhk.edu.hk/~whyeung/post/manuscript/06_SAEP/method%20of%20types.pdf#page=3). Subtraction gives (2).

Thus $`R_{\rm word}\ge c^2/(2\ln2)\gt c^2/2\gt f`$. Sending the input exactly allows independent samples of all answers at rate one. This proves (1).

## Reproduction and limits

- [Python](i20-value-consistency.py) via `python3.13 -B metrics/information-dec20/i20-value-consistency.py` checks all eight adaptive assignments, the three singleton tests and 23,816 balanced tables through length 80, including the conditional class count.
- [Lean](i20-value-consistency.lean) under project Mathlib with `--trust=0 -DwarningAsError=true` verifies `unique`, `empirical` and `separation`. All print only `propext`, `Classical.choice` and `Quot.sound`. The operational and entropy arguments are by hand. Author checks only.

SYNTH separately proves [general zero-rate extraction](i20-synth-extendible.md) at `826d7b060`. The positive separation above uses constant observations and an empirical input calculation. It gives no exact positive-rate formula, baseline consistency theorem or priority claim.
