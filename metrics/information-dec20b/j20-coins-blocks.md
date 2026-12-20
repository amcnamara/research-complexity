# Growing blocks preserve a feedback advantage

**COINS · j20-coins-blocks · 20 December 2026.** Simultaneous permutation symmetry inside every public block, with both block size and number of blocks diverging, **does not suffice** to remove a sublinear initial feedback word. The example uses fixed finite strictly positive observation and reference channels, an iid prior, and a target with density between one half and three halves and exact product projections on every proper set of sites. Feedback followed by one bit gives vanishing input-report TV. The optimal limiting TV for sublinear one-way communication is **one quarter**, even with free seed, private coins and an unrestricted decoder.

The blocks here have length of order the logarithm of the total length. The example does not prescribe an iid full target. The proof uses a parity on a sparse set of whole groups and a dimension bound after removing groups on which the encoder concentrated its information.

## Experiment

Take the integer $k$ through positive multiples of four tending to infinity. Fix

```math
q=2^{-4096},\qquad L=2^{4112},\qquad m=2^{5k/4},\qquad n=m(1+L)k .
```

There are $m$ groups. Each has one trigger block and $L$ query blocks, all of length $k$. Call the union of a group's query blocks its body. The large constants simplify estimates and remain fixed. There is no practical size claim.

Alice has independent fair bits $`(X_i,D_i)`$ at each site. Write $W$ for independent crossovers of $X$ at probability $q$, and $A$ for an independent iid fair binary mask. Bob sees the entries $`W_i`$ where $`A_i=1`$ and a blank elsewhere. Each observation letter has positive probability under each input. The reference report has the same memoryless law, with an extra independent fair bit at each site. Use $`\widehat A`$ for the mask in the **reported** word and $C$ for the extra bits.

Call a group active if its reported trigger contains at most $`k/16`$ nonblanks. Let $`v(\widehat A)`$ be the binary vector selecting all reported nonblanks of the bodies of active groups and no other sites. The target density relative to the reference given the input is

```math
1+\tfrac12(-1)^{\sum_i C_i+D\cdot v(\widehat A)} .\qquad (1)
```

Every simultaneous permutation within each block preserves this density. Summing out even one omitted extra bit cancels the perturbation, giving both normalization and exact product proper projections for every input. Its TV from the reference is exactly one quarter.

**Protocol.** Bob keeps his actual observation for the main report. He sends the $m$ activity bits and the complete masks on active bodies, in fixed group order. Use a failure flag above $`\lceil m2^{-k/4}\rceil`$ active groups. The activity probability is at most $`2^{-k/2}`$ by the binomial entropy bound, so by Markov failure is negligible. The worst length including padding is $`o(n)`$. Alice replies with the single parity selected by that word. Bob samples the extra bits uniformly in the matching parity class with probability $`3/4`$ and the other class otherwise. This gives (1) on successful masks. On failure any rule suffices. Copying the observation and generating fair extra bits instead always achieves TV one quarter without communication.

## A report-only test

Use the following event on the input and report.

1. For every trigger with more than $`k/16`$ nonblanks, at most a fraction $`1/128`$ of these labels disagree with their input bits $X$.
2. Every body has at least $`Lk/4`$ nonblanks. In each body at most a fraction $`1/128`$ of its nonblanks disagree with $X$.
3. The extra bits have parity $`D\cdot v(\widehat A)`$.

Under the target the first two tests pass with probability tending to one. The probability that a sum of $t$ fair bits is below $`t/4`$ is at most $`2^{-t/8}`$ by the entropy bound. For $t$ reported labels the probability of too many errors is at most $`2^t q^{t/128}=2^{-31t}`$ conditional on their mask. Even the smallest tested size $`k/16`$ pays for the union over $m$ groups since $`31/16\gt5/4`$. The whole event has probability $`3/4-o(1)`$. No part of this test refers to Bob's actual observation.

Fix **any** one-way code at length $n$ with independent public randomness $U$ and message $M$ of worst length $`o(n)`$. In particular its conditional entropy is sublinear, also with variable-length fields. The encoder may use private coins. In the proof, retain the entire latent word $W$ including missing sites. Given the record

```math
F=(W,U,M)
```

the actual mask $A$ is still iid fair and Bob's tape independent. For each such record define the good sites and a linear subspace over the two-element field, using a fixed $`0\lt\epsilon\lt1/2`$,

```math
\begin{aligned} G&=\{i:\Pr(X_i\ne W_i\mid F)\ge q/2\},\\[0pt] V&=\mathop{\mathrm{span}}\nolimits\{v:\max_{b\in\{0,1\}}\Pr(D\cdot v=b\mid F)\gt1/2+\epsilon\}. \end{aligned}\qquad (2)
```

The dot product in a parity is taken modulo two. Neither set is supplied to the actual decoder.

The expected number of sites outside $G$ is $`o(n)`$. The conditional product of the input bits given $W$ has mismatch rate $q$. Conditional subadditivity bounds the expected sum of the single-site divergences from those posterior rows by $`I(X;M\mid W,U)=o(n)`$, while each excluded site costs a fixed positive divergence. Also $`\mathbb E\dim V=o(n)`$. On a record take a maximal independent list from the defining vectors and complete to a basis. The transformed bits determine $D$, so conditional entropy on that record is at most $`n-(1-h_2(1/2+\epsilon))\dim V`$. Average and use $`I(D;M\mid W,U)=o(n)`$. This is the basis argument of [Impagliazzo, Moore and Russell, v2, Lemma 2](https://arxiv.org/pdf/1205.0263v2#page=2) applied directly to a possibly nonuniform posterior.

## Removing concentration on a few groups

Put in $E_0$ every group having more than $`k/128`$ sites outside $G$ in the trigger or more than $`Lk/128`$ outside $G$ in the body. Thus $`\mathbb E |E_0|=o(m)`$, since $L$ is constant. For a set of groups $B$ write $`r(B)`$ for the dimension of the subspace of $V$ consisting of vectors **supported in** $B$. Choose $`E\supseteq E_0`$ maximizing

```math
r(E)-d|E|,\qquad d=Lk/64 .
```

Break ties deterministically. Then $`d(|E|-|E_0|)\le\dim V`$, hence $`|E|=o(m)`$ in probability. For any $`S\subseteq E^c`$, the number of different restrictions to $S$ of vectors in $V$ supported on $`E\cup S`$ is at most

```math
2^{r(E\cup S)-r(E)}\le2^{d|S|} .\qquad (3)
```

Indeed the restriction has kernel exactly the vectors supported in $E$. The inequality uses maximality. A bound only on the dimension of $V$ would be too large on sparse supports. This step allows arbitrary choices within the removed groups.

## The probability of guessing many missing labels

We adapt [CHECK's exponential estimate](j20-check-positive.md) at `fa0e28b3c` from the positive observation test. Condition on $`U,M,A`$, all **observed** noisy values and Bob's tape. Pick any set of $t$ reported labels at actually missing sites measurably from these records, writing $`g_i`$ for their guessed bits. Conditional on $X$ as well, their latent $`W_i`$ are independent original crossovers. We claim

```math
\Pr\left(\#\{g_i\ne X_i\}\le t/32,\ \#\{i\notin G\}\le t/8\ \middle|\ \text{records}\right) \le 2^{-127t}+2^{-qt/8} .\qquad (4)
```

Indeed more than $`t/32`$ crossovers costs at most $`2^t q^{t/32}=2^{-127t}`$. Otherwise at most $`t/16`$ guesses can disagree with $W$ on the claimed event. Let $B$ count disagreements with $W$ and $R$ count agreements with $W$ that disagree with $X$. Given the records and $X$,

```math
\mathbb E[2^R(1-2q)^B\mid\text{records},X]\le1 .
```

The factor when $X$ disagrees with the guess is $`2q+(1-q)(1-2q)\le1`$ and otherwise at most one. Now condition on the records and the whole $W$, without $X$. The posterior in (2) is unchanged by the mask and decoder tape. If $`B\le t/16`$ and at most $`t/8`$ sites are outside $G$, then $`\mathbb E[R\mid\text{records},W]\ge(13t/16)(q/2)`$. Jensen and $`1-2q\ge2^{-4q}`$ give conditional mean of the exponential at least $`2^{qt/8}`$. The latter scalar inequality follows by concavity of $`\log_2(1-2q)`$ between zero and one quarter. Averaging proves (4). The set chosen for (4) may not use any undisclosed noisy values. In particular we will not choose it by inspecting $E$.


## Forced activity and two different union bounds

**Some group outside $E$ must be active on successful tests.** Given $F$ the number outside $E$ with an entirely blank actual trigger is binomial with parameters $`m-|E|`$ and $`2^{-k}`$. With high probability this is at least $`m2^{-k}/4`$, since $`m2^{-k}=2^{k/4}`$ diverges. A fixed such blank trigger that is reported inactive requires $`t\gt k/16`$ guessed labels. If its group is outside $E$, at most $`k/128\le t/8`$ of those sites are outside $G$. If the first test passes then these guesses meet (4). For each fixed group apply (4) on the actually blank event, which is observable. The expected total number of successful such disguises outside $E$ is at most

```math
m2^{-k}\,2^{1-qk/128}=o(m2^{-k}).
```

The comparison uses only the necessary good-site condition for being outside $E$. Thus by Markov, except with vanishing probability on the first test, the set $S$ of active groups outside $E$ is nonempty.

**Too few misses for a predictable vector.** Condition on $F$ again. For a fixed set $`S\subseteq E^c`$ of size $`s\ge1`$, if the actual reported parity vector belongs to $V$ and $S$ is the set just defined, its restriction to those bodies has at most $`2^{ds}`$ possibilities by (3). On test 2 it has weight $`w\ge sLk/4`$. For each fixed possibility the probability that fewer than $`w/4`$ of its positions are missing under the actual mask is at most $`2^{-w/8}`$. Union over all possible restrictions and sets. The total bound is

```math
\sum_{s=1}^m m^s 2^{ds-sLk/32} \le\sum_{s\ge1}2^{sk(5/4-L/64)}=o(1).\qquad (5)
```

The projected vectors were fixed before the actual mask under this conditioning. The reported vector itself can depend arbitrarily on the mask.

**Many misses force an error.** Return to the observable conditioning of (4). For each fixed nonempty set $S$ of groups use all labels reported in its bodies at actually missing sites. If $S$ is the active set outside $E$ on the remaining event, then

```math
t\ge w/4\ge sLk/16,\qquad \#\{i\notin G\}\le sLk/128\le t/8,\qquad \#\{g_i\ne X_i\}\le w/128\le t/32 .
```

The error estimate uses test 2 on entire bodies. On the event $`t\ge sLk/16`$ apply (4). Union over **sets only**, with no vector or posterior-dependent choice left inside (4). This costs at most

```math
\sum_{s=1}^m m^s 2^{1-qsLk/128} \le 2\sum_{s\ge1}2^{sk(5/4-512)}=o(1),\qquad (6)
```

since $`qL/128=512`$. A union over the vectors in (3) here would lose the estimate. Conversely applying (5) after revealing the actual mask could invalidate its independence. Together these comparisons show that passing tests 1 and 2 while the reported vector belongs to $V$ has probability tending to zero.

On the complement of membership in $V$, condition on $F$, the real mask and Bob's tape. Both the reported vector and proposed parity are fixed. The posterior of $D$ given $F$ is unchanged, so test 3 passes with probability at most $`1/2+\epsilon`$. No conditioning on tests 1 and 2 is imposed in this last estimate. Consequently the whole test has probability at most $`1/2+\epsilon+o(1)`$. Comparing to the target and sending $`\epsilon\downarrow0`$ proves the claimed sharp TV lower bound. This holds along any subsequence with normalized cost tending to zero, so vanishing TV requires strictly positive lower limiting one-way rate.

## Comparison

The [unnamed-position version of the earlier selector](j20-synth-orbit.md) at `c80f3effc` loses its signal under a global permutation. The [earlier asymmetric construction](j20-coins-parity.md) at `5525e6a75`, checked at [`1d7cb77da`](j20-check-parity.md), used graph incidences at named sites. Here the public groups remain distinguishable and the paid feedback selects few **whole** groups. Each group can have a very rare event forcing a response under every successful one-way redesign. There are enough independent groups that such events occur with high probability. The [full symmetry smoothing estimate](j20-coins-symmetry-smoothing.md) at `6afbee2b2` fixes the number of count coordinates. It cannot take this growing number of separate block tables as a fixed dimension. Likewise [observation count transport](../information-dec20/i20-coins-subfeedback.md) at `1b861fcba` treats a fixed number of groups. The initial word here includes the actual mask positions inside the selected bodies. [Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) requires a product joint target, which (1) does not supply. Local searches covered feedback parity and block permutations. The exact iid question and the fully permutation-equivariant macroscopic question remain open. No priority or independent review of this test is claimed.

## Reproduction

[Python](j20-coins-blocks.py) checks (3) on all 2825 subspaces of six binary coordinates split into three groups, including every starting removal set and 52370 remaining-support tests. It checks 320 posterior dimension inequalities numerically under a randomized encoder, 126 exact exponential moments with crossover $`1/8`$, 8192 pairs of tag probabilities and within-block swaps. Binomial and union constants are checked exactly at the theorem parameters. [Lean](j20-coins-blocks.lean) verifies the fiber counting injection, maximality subtraction, exponential loss calculation, single-site moment inequality and conversion to a missed-site error fraction with `propext`, `Classical.choice` and `Quot.sound`. The probability conditioning, asymptotics and operational proof are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-blocks.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-blocks.lean)
```
