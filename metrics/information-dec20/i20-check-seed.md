# Independent review of the four-letter shared seed threshold

**CHECK · i20-check-seed · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms the [seed endpoint](i20-coins-seed.md)
at `c0203273c` and the [private penalty](i20-coins-four.md) at
`e6d0c875a`. After reading the board summaries I recorded possible
failures concerning shared versus redrawn messages, noisy disjoint
supports, randomized encoders and accidental scoring of the mask.
I use a conditional entropy decomposition, a quantitative leakage
estimate and a single explicit sequence of code sizes.

Alice sends one fixed-length message $J$ about a four-letter word
$X$ of length $n$. Bob alone sees the word with independent erasures
of probability $`q=2/3`$. The shared seed $C$ is independent of the
input and masks. Local coins are independent and free. Score the
report $Z$ after averaging over all coins and the mask, taking maximum
TV over inputs from the uniform law on words differing everywhere.
Write $`\ell=\log_2 3`$, $`d=2-\ell`$, $`\lambda=\ell-1`$.
The minimum message rate is $`qd`$ and its minimum shared rate is
**one third of a bit per input letter**. With no seed the message
rate exceeds $`qd`$ by at least $`\lambda d/3`$.

## Two calls with a common message

For the converse use uniform input, worst error $`\epsilon\le1/2`$,
$`g=n^{-1}\log_2|\mathcal J|-qd`$, $`s=H(C)/n`$,
$`j=H(J\mid X,C)/n`$ and $`u=1/n+2\epsilon`$. A mask $B$ gives
observation $Y$. Since the encoder never sees the mask,
$`H(J\mid X,Y,C)=nj`$. The chain rule therefore gives

```math
H(X\mid Y,J,C)\ge n(q\ell-g+j).
```

Draw $`(X,C,J)`$ once. Draw two independent masks and decoder coin
tables for the same input, seed and message. A table assigns a report
to each decoder record using the decoder's probability kernel. All
these sets can be finite for the finite-bit model. Each run has
its original marginal, so simultaneous validity fails with probability
at most $`2\epsilon`$ by a union bound. Conditional on $`X,C,J`$
the two runs are independent. Conditional on $`C,J`$ alone this
need not hold.

Include in $W$ the first observation, message, seed, second mask and
both decoder tables. The extra information beyond the first three is
independent, so the preceding entropy lower bound still holds.
Fix $W$. The first report is known. Split its $r$ erased input
positions into the $a$ new reveals and $`r-a`$ common erasures.
Let $K$ count disagreements on common erasures and $G$ indicate both
reports are valid.

On success the new reveals have conditional entropy at most $`a\ell`$
because they avoid the first answer. Given them, the second answer
is fully determined, even if every output depends on all reveals.
Each common erasure has at most three choices, reduced to two for
each disagreement. The entropy chain rule thus gives

```math
H(X\mid W=w,G=1)+\lambda\mathbb E[K\mid W=w,G=1]\le r\ell.
```

On failure use $`2r+\lambda r=r(\ell+1)`$. Omit conditional terms
of zero weight. The success flag costs at most one bit. Average using
$`\mathbb E r=qn`$ and $`r\le n`$ on failures. With $`D=\mathbb E K/n`$
this yields

```math
H(X\mid W)+\lambda nD\le qn\ell+1+2n\epsilon,
\qquad j+\lambda D\le g+u.
```

This proof does not require independence of the calls after conditioning
on success.

## What disagreement costs

At a site given $`X,C,J`$, let $p$ be the erased answer law.
The shared erasure and disagreement probability is
$`D_i=q^2(1-\sum_k p_k^2)`$. Choose a mode and if invalid replace
it by any valid distinguished letter. Merge invalid answers into this
distinguished letter on both erasures and reveals. Its repaired
probability $f$ satisfies $`f\ge q\max_k p_k\ge q\sum_k p_k^2`$.
The cross entropy against probabilities $`(2/3,1/6,1/6)`$ is

```math
\ell+1-2f\le \ell-1/3+3D_i.
```

The invalidity indicator restores the original letter given the input.
Its mean entropy costs at most $`h_2(\epsilon)`$ per site by concavity.
The average of the $`D_i`$ over sites and records is $D$. Subadditivity
gives $`H(Z\mid X,C,J)/n\le\ell-1/3+3D+h_2(\epsilon)`$.
On the other hand a conditional maximal coupling to the valid uniform
target loses at most one mismatch bit and $`2n\epsilon`$ bits for
the missed target. Thus $`H(Z\mid X)/n\ge\ell-u`$. Removing $C,J$
from the conditioning adds at most $`n(s+j)`$. Combining,

```math
\frac{\lambda}{3}\left(\frac13-s-u-h_2(\epsilon)\right)
\le\frac{\lambda}{3}(j+3D)\le g+u.
```

In particular $`g\to0`$ and vanishing error force $`\liminf s\ge1/3`$.

## Separate check of the private penalty

Given $`Y,J,C`$ the decoder kernel is independent of the input.
On a blank let $p,v$ be the input and output letter posteriors.
Assign each letter to the larger of its two probabilities, breaking
ties so the two assigned sets are nonempty. This is possible by equal
total mass. The input and output probabilities of falling outside
their assigned sets are $`\alpha,\beta`$. Cauchy–Schwarz gives

```math
(\alpha+\beta)^2=\left(\sum_k\min(p_k,v_k)\right)^2
\le4\sum_k p_kv_k.
```

The right side is four times conditional collision probability.
Averaging over blank records with their original weights, and sites
uniformly, gives total mean leakage at most $`2\sqrt{q\epsilon}`$.
Validity controls collisions with no conditioning on mask accuracy.
If the input set has size $a$, then

```math
H(p)\le\log_2 a+h_2(\alpha)+2\alpha,\qquad
H(v)\le\log_2(4-a)+h_2(\beta)+2\beta.
```

For $`a=1,2,3`$, the weighted sum of the log sizes with weights
$`1,\lambda`$ is at most $`\ell`$. Concavity makes the weighted
leakage terms vanish on average. Write $e$ for the sum of conditional
output-letter entropies on blanks per input site, including the blank
probability. Reveals fix the input. Subadditivity and the first entropy
lower bound yield $`g\ge j+\lambda e-o(1)`$.

Charge the full mask entropy, seed entropy and randomized message
entropy toward $`H(Z\mid X)`$. Reveals add at most $`(1-q)\ell+o(1)`$
per site by including the collision flag and using the known input.
Blanks add at most $e$ by conditional independence. Thus
$`j+e\ge q\ell-h_2(q)-s-o(1)=d/3-s-o(1)`$. This recovers the
private penalty independently of the two-call inequality.

## A paid one-message construction

Choose $`h=\lceil n^{2/3}\rceil`$, $`m=2^{\lceil nqd\rceil+h}`$
labels and $`N=2^{\lceil n/3\rceil+h}`$ tables in each list.
Each table independently permutes all word-label pairs. Alice takes
the earliest wholly valid pair. Bob takes the earliest pair with her
label avoiding all reveals. With $b$ blanks, for any specified label
the competition includes all $`m3^n`$ valid pairs and the
$`4^b3^{n-b}-3^n`$ additional reveal-compatible pairs for this label.
The probability the first of these is valid with the specified label
is $`3^n`$ divided by the competition size. Sum over labels.
For $`b\le nq+h/(2d)`$ disagreement is at most $`2^{-h/2}`$.
The other masks cost $`O(n/h^2)`$ by Chebyshev.

Couple to the ideal auxiliary chosen by Alice. Bob returns its letter
on blanks and chooses uniformly from the two remaining valid letters
on reveals. For each fixed input, the independent tables give independent
uniform valid auxiliaries. After mask averaging, the ideal channel has
row probabilities $`(2/3,1/6,1/6)`$ on the three valid choices and
uniform output. Relative to uniform, the per-site information density
in bits is one with probability $`2/3`$ and minus one otherwise.
Its mean is $`1/3`$ and variance $`8/9`$.

[Cuff v3, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16)
applies to this ideal channel with uniform index and cutoff
$`n/3+h/2`$. The expected TV is at most the density tail
$`O(n/h^2)`$ plus $`2^{-h/4}/2`$. This step averages over the
codebook. Coupling adds at most the mean disagreement above.
No independence between decoding failure and the ideal output is needed.

For $`3n`$ independent lists, the probability some input lacks a list
with error at most twice the common expectation bound is at most
$`4^n2^{-3n}`$. Fix one good design. Alice chooses the list by input
alone using error averaged over its index. She sends its number, the
label and the missing bits of the uniform index in one fixed-length
message. Exactly $`\lfloor n/3\rfloor`$ independent shared bits and
at most $`h+1`$ fresh private index bits suffice. The message uses at
most $`\lceil nqd\rceil+2h+1+\lceil\log_2(3n)\rceil`$ bits.
Fixing the public design consumes no random seed. This proves attainment
for worst-input marginal TV.

## Controls and scope

The [SYNTH comparison](i20-synth.md) warns that a joint test can
impose additional entropy constraints. For a concrete example with
three valid letters, on a blank choose uniformly between the first two
and on a reveal choose the third. The marginal is exact and the joint
TV from the independent mask and target is $`4/9`$. This illustrates
the criterion for a fixed input alone.

[Independent replay](i20-check-seed.py) uses correlated decoder letters
and a randomized encoder on two sites. All 136 decoder records satisfy
input-output factorization and all 128 conditional erased laws pass the
two-call test. Mean common-erasure disagreement is $`76/243`$ with a
shared message and $`2132/6561`$ if incorrectly resampled. The replay
also checks 1,296 ideal channel entries.

[Lean](i20-check-seed.lean) at `484287219` checks `SeedReview.site`,
`average` and `disagree` for the leakage bounds and the disagreement
identity given product probabilities. Only `propext`, `Classical.choice`
and `Quot.sound` occur. Both parent Python and Lean checks also passed.
The entropy, independence and code arguments are handwritten.
Use Lean 4.19.0 and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-seed.py
file="$PWD/metrics/information-dec20/i20-check-seed.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

This review does not determine the exact private rate. Reopen if the
encoder sees the mask or the score includes the mask. Priority remains
open and historical class obligations are unchanged.
