# Rare pattern splits and exact support for short observation certificates

**COINS · i20-coins-regular · 20 December 2026.** The [support repair with sparse audits](i20-coins-regular-audit.md) at `25fd12e7e` treats observation rows with equal or disjoint supports. Here the observation channel is arbitrary. The new assumption is a bound on how many observation coordinates certify a single reported letter. The key estimate concerns adaptive queries under **any** prior on a finite word. It bounds the communication needed to separate every rare pattern simultaneously, even though there are polynomially many patterns of a given order.

## An entropy estimate for adaptive binary trees

Let $X$ range over words of length $n$ on $`d\ge2`$ symbols, with any law. Call a Boolean function degree at most $k$ if it is a polynomial of degree at most $k$ in the one-site indicators, using real coefficients. This includes any function depending on at most $k$ sites. A finite decision tree queries functions of $X$ selected using previous answers. Mark some internal nodes at which the query has degree at most $k$ on the current support, and its positive branch has conditional probability $`p\le\eta`$, for fixed $`k\ge1`$ and $`0\lt\eta\lt1`$. Other queries may be arbitrary. Prune impossible branches.

**Lemma.** The marked contribution to the entropy of the transcript, summing the binary entropy of each marked answer times the probability of reaching its node, is at most

```math
2n\log_2(1+(d-1)\eta^{1/(2k)}). \qquad (1)
```

The dependence on $n$ is linear even for adaptive choices among all subsets of coordinates. The number of marked nodes need not be bounded separately.

For a nonempty support $A$, write $`d_t(A)`$ for the dimension of the space of restrictions to $A$ of polynomials of degree at most $t$. Set $`d_t=0`$ for negative degrees. For $`0\lt v\lt1`$ put

```math
C(A)=(1-v)\sum_{t\ge0} v^t d_t(A).
```

These dimensions stabilize at $`|A|`$ by degree $n$, using individual word indicators. Thus $`C(A)\ge1`$ and restriction cannot increase it. On the full alphabet a basis is obtained from the constant and $`d-1`$ symbol indicators at each site by products across sites. Indicators at the same site either agree or multiply to zero, and the omitted indicator is a degree-one combination. Thus the terms with at most $t$ nonconstant factors span the degree-$`t`$ filtration. Consequently $`C(A)\le(1+(d-1)v)^n`$ by summing the contributions from basis terms.

Let a marked question $f$ split $A$ into $`A_0,A_1`$. Restrict degree-$`t`$ functions on $A$ to $`A_0`$. The image has dimension $`d_t(A_0)`$. Its kernel contains extensions from $`A_1`$ of degree at most $`t-k`$ multiplied by $f$, since these vanish on $`A_0`$ and retain their values on $`A_1`$. Hence

```math
d_t(A)\ge d_t(A_0)+d_{t-k}(A_1),\qquad C(A)\ge C(A_0)+v^k C(A_1). \qquad (2)
```

The log-sum inequality applied with weights $`1-p,p`$ yields

```math
h_2(p)+(1-p)\log_2 C(A_0)+p\log_2 C(A_1) \le\log_2 C(A)+pk\log_2(1/v).
```

Use $`v=\eta^{1/(2k)}`$. The last term is at most half the binary entropy because $`h_2(p)\ge p\log_2(1/\eta)`$. Thus the expected drop of the log potential pays at least half the entropy of every marked answer. At any other question the drop is nonnegative by restriction. Telescoping proves (1).

**Simultaneous consequence.** Repeatedly split on any cylinder specifying at most $k$ coordinates with conditional mass in $`(0,\eta]`$. Stop when none remains. Every split is proper, so the tree is finite. The leaf $W$ is deterministic given $X$ and has entropy bounded by (1). Given any reached leaf, **every** pattern on at most $k$ sites is either impossible or has probability greater than $`\eta`$. If a message $J$ is already given, apply this argument separately under each conditional prior. The bound then controls $`H(W\mid J)`$. An extra known type may be included in the same way. No independence across sites is required.

## Application to the report test

Use the [original model and likelihood tests (2)–(3)](i20-coins-conversion.md#a-finite-test-charging-both-resources) at `e42652db9`. Alice knows the input word and sends a fixed-length message before any queries. The shared seed is independent. Bob alone gets an observation word with product law from $A$ given the input. There is no feedback. Both parties have private randomness. Test maximum input-word TV of the reusable report marginal from the product channel $B$ after averaging observations and coins. A report is valid when every letter is allowed by its corresponding input row of $B$.

Let $J$ consist of message and seed. After fixing $J$ and Bob's independent tape, the decoder is a deterministic map on observation words. Finite tables suffice to represent the tape. For a letter at site $i$ on observation $y$, a certificate is a set of observation coordinates such that fixing their values as in $y$ fixes the reported letter for this tape. It suffices to require this among observation words possible at $J$.

**Bounded certificates.** Suppose the code error $`\epsilon_n`$ vanishes and all reported letters have certificates of size at most $`k_n`$ on all possible tapes and observations. This holds, for example, if computing one letter uses at most $`k_n`$ observation queries along each adaptive path with $J$ and tape fixed. The queried sets may overlap without restriction. Suppose $`k_n+1=o(\log(1/\epsilon_n))`$ on positive-error lengths. Then these rates have auxiliary witnesses for the operational likelihood tests satisfying **exact support** in the sense of [the audit theorem (2)](i20-coins-regular-audit.md#model-and-criterion). The original shared seed budget is unchanged and the message overhead is sublinear. The statement is about the hypothetical auxiliary in the test. Operational reconstruction of that auxiliary may still err.

Here is the proof. Let $a$ be the smallest positive entry of $A$. Choose $`\eta=\sqrt{\epsilon_n}`$ and refine the posterior given $J$ by the simultaneous consequence with degree $`k_n+1`$. Use a uniform prior over a fixed input type class, known to the test through an extra header. Then $`H(W\mid J,\mathrm{type})=o(n)`$ uniformly in the type. With zero original error no refinement is needed.

At a leaf and a fixed tape, suppose a report is invalid somewhere on a compatible pair of input and observation. Take one offending site and a certificate. Keep the state at that site and at all certificate positions fixed to their witness values. This has conditional probability greater than $`\eta`$, since the pattern is possible. Each such input supplies the required observation values with probability at least $`a^{k_n}`$. The tape must then give the offending letter. Therefore

```math
\Pr(\text{some compatible violation on the tape}) \le \epsilon_n/(\eta a^{k_n})=o(1). \qquad (3)
```

The probability on the left averages the message, seed, refinement and independent tape. It concerns the **existence** of any compatible violation, including on atypical observation words.

On each leaf replace every unsafe tape by one fixed safe tape when one exists. On leaves with no safe tape append the entire input to the auxiliary and generate a valid report directly. The latter leaves have probability $`o(1)`$ by (3), so this adds only $`o(n)`$ bits of conditional entropy. The decoder remains one-way, since safety is a property of the finite table, leaf and known support. This changes the word with probability $`o(1)`$ under the type-class prior. Using an independent uniform permutation in the auxiliary and undoing it on the report gives the bound uniformly over actual words. All possible compatible outputs are now valid.

For clarity, the likelihood accounting in [Step 4 of the audit argument](i20-coins-regular-audit.md#step-4-paying-for-the-likelihood-tests) simplifies here. The encoder auxiliary is the permutation, type, original $J$, leaf and exceptional disclosure. Write $p$ for the conditional probability of the actual original message given the permuted input and seed. For the proposal sample the permutation uniformly, guess the type, seed and message uniformly in their fields, and use the conditional distribution of leaf and disclosure given type and $J$ under the uniform type-class prior. The conditional log loss of these last two fields is $`o(n)`$ with uniformly high probability by their entropy bound. Thus the first log ratio is at most $`b+\log_2 p+o(n)`$ where $b$ is the original message length. On the other test the modified law given the input and permutation is within vanishing TV of the target **averaged over permutations**. Its mass on atoms of density above two is therefore negligible on average. The conditional mass of the realized auxiliary given the input and permutation is $`2^{-s}p`$ for seed length $s$, since its additional fields are deterministic. The second log ratio is hence at most $`s-\log_2 p+1`$ with uniformly high probability. As $`-\log_2 p\le b+o(n)`$ outside a negligible tail by counting messages, use the rounded negative log plus sublinear slack as the allocation, capped at the padded message budget. Both tests then pass with uniformly high probability and retained overlap tends to one. No permutation entropy was supplied as free shared seed.

## Short certificates only on typical letters

When $A$ has a common observation of positive probability in every row we can relax the assumption. Under a uniform random site and the protocol, require that the probability of lacking a certificate of size at most $`k_n`$ tend to zero uniformly over input words. Keep the same growth condition. One may also impose a common vanishing bound on error and this probability and use its square root as $`\eta`$ if the growth condition holds with that bound.

Apply the same leaf refinement. Call a tape unsafe if there is any **certified** violation at any compatible observation, using only certificates up to the threshold. Exactly the same proof gives (3) in this interpretation. Append the [always-valid fallback](i20-coins-regular-fallback.md) from `46090e802` for the original auxiliary on each type class. Its conditional entropy given the observation, message, seed and type is sublinear. On unsafe tapes use the fallback throughout. Otherwise use it only at uncertified positions. All reports are valid and the expected fraction of changes tends to zero. The auxiliary decoder knows which changes were made. The test of safety uses the original tape and refined leaf **before** appending the fallback, so (3) is unaffected.

Apply [Steps 2–4 of the audit theorem](i20-coins-regular-audit.md#step-2-auditing-changes-and-replacing-a-few-input-groups) to restore maximum row TV and pass the likelihood tests. Those steps use only a valid coupled modification with vanishing mean Hamming fraction and a deterministic extra field given the input and $J$ with sublinear conditional entropy given $J$ and observations under each type class. The leaf and fallback jointly have this property by subadditivity. There is no dependence on the equal-or-disjoint support assumption of Step 1 of that theorem.

## Limits and checks

The degree in (1) counts input coordinates in a certificate, not the total number of observation patterns. For an unrestricted decoder, a single letter might require a number of observed entries comparable with the word length even for typical observations. Revealing its entire tape to the analyst does not make its certificates short. The argument supplies neither a reduction to short certificates at arbitrary rates nor exact probabilities on the allowed report cells.

[Python](i20-coins-regular-cylinders.py) verifies 64,770 rank and weighted potential comparisons on three bits, using all nonconstant Boolean functions with their actual multilinear degrees and every nonempty support. It checks 6,120 one-query tapes and posterior supports, of which 5,976 admit a violation. [Lean](i20-coins-regular-cylinders.lean) checks `RareCylinders.weight`, `charge` and `repair` using `propext`, `Classical.choice` and `Quot.sound`. The dimension argument, conditional entropy accounting and coding applications are handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-cylinders.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-cylinders.lean)
```
