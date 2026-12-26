# The support scale at an available band margin

Use [the two placements and scores](support.md). In this note exact positive bands of width $`D`$ at **every start** on ambient $`\mathrm{HC}_t`$ are an explicit premise. Use one polynomial degree over the lengths considered and $`1\le D\le(\log_2 N)^A`$ for fixed $`A`$. The constructions below are conditional on this premise. They give actual laws on all inputs in the model, with guarantees in (11) of the parent on **every** required source population.

Write $`h=DR/N`$, $`R=(\log_2 N)^{3/2}`$. For $`1\le m\le b^4`$ there is a law with full disclosure of all draw and exterior information allowed by the test such that

```math
H_m=\Omega\big(\min(h,m^{-1/2})\big),\qquad H=O(V^{-9/4}). \qquad (12)
```

There is a second law, with the entire draw hidden, such that for $`2m+1\le |I_N|/2`$,

```math
H_m=\Omega\big(\min(h,1/m)\big),\qquad H\le 2^{-\Omega(V)}. \qquad (13)
```

Here $`I_N`$ is the middle ambient interval. Both also hold for the multiset test $`U_m`$. The laws may depend on $`m`$. They preserve the full logarithmic NOT cap and polynomial size, even in the worst case. No existential assertion about growing $`D`$ is made.

## The common main branch

Take the [bucket construction](../sim-limit-crossover/clips.md#a-single-construction-on-both-sides-of-the-crossover) at `cfe522e7296fa4286cb5f4fd6b0f24b4654a279d` with the stated band premise and cap $`q=\lfloor\log_2 N\rfloor`$. We use its hand-proof lower bound and these implementation details.

* It starts with a nested bucket search using $`\lfloor\log_2\log_2 N\rfloor`$ NOTs for large $`N`$. The remaining $`\Theta(\log N)`$ NOTs test fresh families at an index determined by the bucket. Each family uses constant coins and independently sampled uniform input positions with replacement. At fixed decisions every next guard has depth at most two. Gate count and the total of all prefix descriptions are polynomial. All randomness precedes the input.
* Conditional on all non-position coins and on the transcript, the response $`F`$ is a positive clip on one interval of length at most $`D`$ determined by synthetic marks and the transcript. It is zero below, one above, and the exact HC bit inside. Trimming or empty intervals use the original endpoint conventions. With the same tests define $`F^+`$ by using one for the bit inside the interval. This is just the lower weight cut in each branch. It is obtained by the same positive selection logic with the **same** NOT outputs, so there is no extra NOT or prefix cost. The comparison $`F\le F^+`$ holds everywhere and there is equality on every yes.
* With ambient weight $`w`$ fixed, $`F^+`$ is a bounded function of the sampled bits and non-position coins only. It makes no use of position identities beyond reading those bits. Allocate slots in advance to every potential query, including unused ones. Reused slots are wired once. The ordinary clipped responses on a fixed label also depend only on the sampled bits, other coins, weight and label. Thus the unconditional yes and no means $`p_w,q_w`$ are independent of the word within that weight and label. The earlier advantage calculation gives $`p_w-q_w\ge c h`$ throughout $`I_N`$. The mean of $`F^+`$ is $`p_w`$ on either label.

Let $`T`$ be the OR of the $`2m`$ [positive markers (5)](tags.md#many-mutually-exclusive-no-markers) at `dc0dd2b6f272485182054974ce1132bb8d59c48a`. Use

```math
F\ \vee\ (T\wedge F^+). \qquad (14)
```

All label statements apply on the actual safe pad. For the ideal markers on the true core, every yes has mean $`p_w`$, each marked no also has mean $`p_w`$, and every other no has mean $`q_w`$ when averaging the main draw. A no population with mass $`z`$ on marked graphs therefore gives difference at least $`c(1-z)h`$ against **any** yes population, even at each weight pair. The implementation differs by $`2^{-\Omega(V)}`$ in each score from core detection. For a lower bound one may always average revealed draw information before taking the positive part by convexity.

## Revealed positions

Mix (14) equally with the second branch of [the marker transformation](tags.md#transforming-any-supplied-law). Reveal which branch was used. That second branch gives at least $`c'z/\sqrt m`$ by (6) there. Every no in the source domain either pays in the main branch or belongs to one of the mutually exclusive marked classes. Therefore

```math
H_m\ge \tfrac12\min(c h,c'/\sqrt m)-2^{-\Omega(V)} .
```

For the upper bound on $`H`$ take the comparison yes $`Y_*`$ and uniform mixture of the $`2m`$ realized no graphs from the same note. In the second branch all these no graphs together have ideal mean $`1/2`$ per column and $`Y_*`$ has mean at most $`1/2`$. In the first branch the actual response agrees with $`F^+`$ on the yes and, except for decoding error, on every one of the named no populations. The unconditional equality of their means would not control the positive part after revealing the positions. Instead condition on weights, exterior choices and non-position coins. Apply [the exposed-slot bound (7)](overlap.md) at `d525926affe412e816d514c3b9ae3b4a987936c0` to $`F^+`$ on $`Y_*`$ and each tag. Average the absolute differences, using Cauchy–Schwarz and convexity for the mixture. This gives $`O(V^{-9/4})`$ including decoding error, proving (12).

## Hidden draw

Retain (14) with probability $`1/2`$. With the remaining probability choose one of two positive circuits with equal chances. Write $`L=2m`$ and $`s=\lfloor |I_N|/(2(L+1))\rfloor`$. Use the first $`2s(L+1)`$ ambient weights in $`I_N`$ for two consecutive phases, each consisting of $`L+1`$ blocks of $`s`$ weights, numbered $`i=0,\ldots,L`$. The first circuit uses the forward phase and the second uses the reverse phase.

In a circuit's own phase, order the $`L`$ markers forward or backward as indicated. At block $`i`$ output the OR of the first $`i`$ markers and the term $`C\wedge [J\le i]`$ for a fresh uniform $`J\in\{1,\ldots,L\}`$. Recall $`C`$ accepts all yes and rejects every marked no. Output zero below the phase and one above. The branch is positive by taking a weight threshold for the first appearance of each term and adding the upper cutoff as an OR term. Only one of the two circuits is active at each selected weight.

Write $`P_i`$ for the cumulative share of the marked no mass on the first $`i`$ indices in forward order, conditioning on this mass when $`z\gt0`$. Put $`d_i=i/L-P_i`$. At a forward block $`i`$ the ideal mean difference in the active circuit is at least $`z d_i`$. For the reverse block $`L-i`$ it is at least $`-z d_i`$. Indeed every yes gets at least the uniform threshold probability and every unmarked no gets at most that probability. The other phase contributes equally on either label, and the main difference is nonnegative at **every** weight. Thus taking the positive part after mixing retains at least $`z|d_i|/4`$ over the two matched blocks per weight within a block. The ambient weight is uniform in both placements.

At least $`m`$ of the $`L`$ indices have zero marked mass. At each such step $`d_i-d_{i-1}=1/L`$, so the sum of the two absolute discrepancies is at least $`1/L`$. Each endpoint occurs at most twice. Hence

```math
\sum_{i=0}^L |d_i|\ge\frac{m}{2L}=\frac14,\qquad
\frac{s}{|I_N|}\ge\frac1{4(L+1)} .
```

This gives a normalized lower bound of order $`z/m`$ after mixing, interpreted as zero for $`z=0`$. Also the mean of the two signed phase contributions over weights is nonnegative by the same pairing, so the mixed positive part has average at least $`c(1-z)h/2`$. Use the larger bound, then subtract the exponentially small decoding costs. Against the same $`Y_*`$ and uniform tag population the ideal differences vanish at every weight, including in (14) with the draw hidden. This proves (13).

## What this distinguishes

At linear $`b`$ the scale $`b^2`$ is $`\Theta(N)`$ in both placements. If one polynomial degree supplies growing exact widths, trim them to at most $`\lfloor\log_2 N\rfloor`$ by taking enclosing bands. For **any** schedule $`m=o(b^4/R^2)`$, (12) gives $`b^2H_m/R\to\infty`$ but $`b^2H/R\to0`$. Thus the general sufficient scale in (3) cannot be decreased in this regime. Even (13) gives this separation up to $`m=o(b^2/R)`$ with no information beyond the weights. At a specified attainable $`h=DR/N`$, (12) keeps a constant fraction of $`h`$ through $`m=O(h^{-2})`$. These examples take the very band supply as a premise. They do not refute the existence of positive bands.

Even assuming only **ordinary polynomial HC size**, width one is available at all starts by computing a missing bit as a threshold on the others at the known weight and using both rails. Thus the construction at the nondiverging scale $`R/N`$ is conditional only on ordinary size. Unconditionally the marker transformation (4) is available on any law, and the table loss (1) needs no gate hypothesis.

[Margin.lean](Margin.lean) checks the two-class mixture inequality, the missing step, the sum with two endpoint occurrences and the two orientations. All four declarations passed with only propext, Classical.choice and Quot.sound in [the pinned setup](support.md#actual-band-scale). [margin.py](margin.py) checks 5,660 nonuniform marker populations, 2,820 clip placements and 11,312 mixture bounds. The inherited bucket calculation, guard wiring, analytic comparisons and implications are hand proofs.
