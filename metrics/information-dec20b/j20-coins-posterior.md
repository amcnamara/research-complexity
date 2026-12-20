# A single posterior redraw can cost linear report entropy

**COINS · j20-coins · 20 December 2026.** An entropy step for removing feedback fails even with an exact iid product target. Simulate the feedback at Alice, change just one observation site at Bob, draw its missing label from its exact posterior and keep the rest of the original decoder. In the example every projection onto at most a fixed positive fraction of output sites remains exact, including all count means and covariances. The conditional report entropy drops by a linear number of bits, making the auxiliary sum budget fail. One extra forward bit repairs this example. It is a counterexample to a proposed implication, leaving the unrestricted rate question open.

## Experiment and exact protocol

Alice sees $`X=((A_i,B_i))_{i=1}^n`$ consisting of independent fair bits. Bob sees independent fair selectors $`T_i`$ and selected values $`V_i`$ equal to $`A_i`$ for selector zero and $`B_i`$ for selector one. Denote the observation by $Y$. The target report is the string of first bits passed through independent crossovers of probability $`3/8`$. Score input-report TV averaging out the observations. Use private coins only. The selector observation and a one-bit repair are related to [SYNTH's fixed menu control](j20-synth-edge.md) at `2c55d49eb`. Here the test concerns entropy of an output kernel under a posterior substitution.

Bob sends $`F=T_1`$. Alice replies with $n$ bits

```math
M_1=A_1,\qquad M_i=A_i\oplus B_i\oplus (F B_1)\quad (i\gt1).
```

On branch zero Bob needs no pivot bit. On branch one he observes the pivot $`B_1`$. Thus Bob gets $`A_i`$ on every site. He uses a fresh crossover at site one.

On the other $`m=n-1`$ sites draw a private word $E$ of fair bits, independent on every subset of size at most $`\lfloor m/128\rfloor`$, of entropy at most $`\lceil m/8\rceil`$. For existence take $`m`$ independent uniform binary columns of height $`\lceil m/8\rceil`$ and then fix them. A union bound on nonempty sums of up to $`\lfloor m/128\rfloor`$ columns gives failure probability at most $`2^{m h_2(1/128)-\lceil m/8\rceil}\lt1`$ for the desired independence of these columns, for large lengths. Use their dot products modulo two with a fresh uniform vector. Only the asymptotic regime matters.

Given the selectors and this private word Bob flips the recovered $`A_i`$ independently with probabilities

```math
p(0,e)=e/2,\qquad p(1,e)=3/4-e/2\qquad(e=0,1).
```

Averaging over each fair selector gives $`3/8`$ regardless of $e$. The target is therefore exact even given $`X,F,M`$.

## The proposed substitution

Let Alice sample the same fair branch independently of Bob's observation and use the same response. Include $`J=(F,M)`$ in the one-way auxiliary. Bob sets the new first selector to $F$. If it differed, Bob needs the missing first value only. For $`F=0`$ use $`M_1`$. For $`F=1,T_1=0`$ draw a fair guess of $`B_1`$. This is the actual posterior given $`Y,J`$. Both choices give exactly one consistent input each, since for the other sites the message fixes the difference between the two bits once the pivot is known. Giving $F$ to Bob costs at most one extra bit.

Use the original decoding rule on the shifted observation. Let $W$ be the resulting report. With probability $`1/8`$ independently of the input both the pivot guess is needed and it is wrong. Exactly on that event, for $`i\gt1`$ the recovered first bit is $`A_i\oplus T_i`$. The crossover relative to the true bit now has probability

```math
\big(p(0,e)+1-p(1,e)\big)/2=1/8+e/2 .
```

These errors are independent given $E$ and the wrong-guess event, since the other selectors are independent of that event given $X$. The first report bit has its original law independently. Consequently all projections through $`\lfloor m/128\rfloor`$ sites agree exactly with the product target on every input. The same holds given $`X,J`$. In particular for large lengths every conditional count covariance used in [the product criterion](j20-coins-local.md#coding-criterion-used) is correct.

Write $`h=h_2(3/8)`$ and $`c=(h-h_2(1/8))/2-1/8\gt0`$. Strictness follows from $`7^7\gt 4\cdot3^3\cdot5^5`$. Conditional on an incorrect guess, the report has entropy given the input at most

```math
h+\lceil m/8\rceil+\tfrac m2\big(h_2(1/8)+h_2(5/8)\big)\le nh-mc+1 .
```

On all other branches the report is exact. Since the probability of the wrong event given $J$ is zero or $`1/4`$, the entropy cost of its indicator averaged over $J$ is at most $`1/2`$ bit. Therefore

```math
H(W\mid X,J)\le nh-mc/8+1 .
```

The restored wire charge is $`I(X;J\mid Y)=n-1/2`$. Indeed $F$ is independent of the pair and $M$ is determined by input and branch. Given $`F,Y`$, the message is uniform on $`2^n`$ words if the first true selector is one and on $`2^{n-1}`$ if zero, by counting compatible choices of the unobserved bits. Thus

```math
I(X;J\mid Y)+nh-H(W\mid X,J)\ge n+mc/8-3/2 .
```

This exceeds the permitted asymptotic sum of one bit per site. The constant $`c/8`$ is above $`0.010`$ numerically. The full TV cannot vanish either, by applying entropy continuity to $`H(W\mid X)\le H(W\mid X,J)+1`$. The only randomness in $J$ given the input is the single branch.

## Decision and reopening

The [bounded information theorem](j20-coins.md) at `4d79e9d11` applies. More directly Alice can always include the pivot bit. Even the fixed choice of branch zero works exactly. Thus this failure identifies a loss of an entropy inequality in one operation only. It explains why the [local response argument](j20-coins-local.md) at `55517942b` freezes heavily queried sites before making corrections. In contrast, [the unrestricted replacement obstruction](j20-coins-thinning.md) at `329a562a2` rules out every low-cost joint observation replacement but its operational separation uses a nonproduct target.

A positive resolution for all sublinear feedback would follow from a redesign preserving support, the two charges and the corrected covariance of [criterion (1)](j20-coins-local.md#coding-criterion-used) for each feedback-achievable iid experiment. A negative resolution still requires a fixed product target and a bound against every one-way design. Neither the global parity constraint nor this posterior redraw gives that bound. The omniscient selector in [Kosut and Kliewer v4, Lemma 9](https://arxiv.org/pdf/1706.08172v4#page=19) also does not supply a choice based on Bob's initial data, as checked by SYNTH.

## Checks

[Python](j20-coins-posterior.py) checks 16,384 reconstructions, 1,024 ambiguous posterior fibers and 84 pair cells on the wrong branch. It also compares the entropy constants and four finite column bounds. [Lean](j20-coins-posterior.lean) checks `PosteriorPivot.rate`, `excess` and the integer inequality `gap`, using at most `propext`, `Classical.choice` and `Quot.sound`. The probability and entropy arguments are handwritten. Priority and independent verification are open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-posterior.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-posterior.lean)
```
