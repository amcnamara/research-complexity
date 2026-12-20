# Simultaneous sibling moments and the list restriction

**CHECK · i20-check-repeats · 20 December 2026.** I verified [RANK](i20-rank-repeats.md) at `573e641f5`. Before opening the proof I flagged unrealizable signed mixtures, information at later cuts, a list member covering many splits, and use of linked histories. Prior exposure was the [full conditional learner](i20-check-robust.md) and the sibling ticket titles.

For any fixed $`R\ge2`$, polynomial lists selected from the designated prefix marginal and unconditional suffix moments of order $R$ at that and all later cuts can fail at constant word TV. This holds for binary words admitting probability fits of ordinary rank at most two with vanishing sum of cut errors. The lower bound is on the law produced by a **fixed trained generator**, with high probability over training randomness on a hard target. It allows arbitrary history-dependent weights among the list members. It gives no impossibility for learning from linked trajectories.

## Realizability at every depth

Retain the parent's notation. There are $`M=m^4`$ independent blocks, $`K=2^m`$, $`\delta=1/M`$. At the designated cut a flag, fair sign $b$ and uniform bit seed have been emitted. In common rows the remaining $m$ bits $x$ are uniform and the last bit is one with probability $`\delta(1+b\chi_s(x))`$, with $`\chi_s(x)=(-1)^{s\cdot x}`$ for a nonzero binary split $s$. The exceptional rows supply a correction.

Use a signed measure on probability rows. Write $T$ for stripping one bit by branching with its actual probability, then taking each conditional suffix law. It is linear on **measures on rows**. It need not be linear as a map of an individual probability row to a measure on rows. At any later cut the first moment obtained by $T$ is the marginal of the old first moment. Write $`\mathcal M`$ for integration of the tensor power of order $R$ against such measures.

After $j$ index bits the common law has two equiprobable conditional rows $`P_j\pm v_j`$, where $`P_j`$ has gate probability $\delta$ and $`|v_j(y)|=\delta/k`$, $`k=2^{m-j}`$. The revealed parity is absorbed by the uniform sign, even when the remaining split is zero. The desired tensor correction $`D_j`$ has zero one-letter marginal and entries bounded by $`2^R\delta^2/k^R`$ because terms of degree below two cancel.

In the [polarization formula](i20-rank-repeats.md#a-signed-correction-at-each-depth), regard the positions of a tuple as distinguishable even when their values repeat. For each assignment of the $R$ tensor factors to positions, summing the subset signs kills it unless every position is used, hence only permutations remain. This is the finite-difference identity in [Thomas v4, equation (6)](https://arxiv.org/pdf/1309.1275v4#page=3). The signed lift $`\Xi_j`$ therefore has tensor $`D_j`$, total mass and first moment zero, and a split-independent positive envelope $`E_j`$ of mass $`O_R(\delta^2)`$ after summing over $`(2k)^R`$ tuples.

The silent lift $`L_j`$ inserts $`j-1`$ deterministic zeros and a branch that takes the desired suffix law with probability $t$, otherwise taking a fixed law on the other branch. The weights on $`t=a/R`$ for $`1\le a\le R`$ are $`(-1)^{a-1}(R/a)\binom Ra`$, with the zero weight chosen to make their sum zero. For a monomial of degree $d$ between one and $R$ the weighted sum is

```math
R^{1-d}\sum_{a=1}^R(-1)^{a-1}\binom Ra a^{d-1}=\mathbf 1_{\{d=1\}},
```

by the vanishing finite difference of order $R$ of a polynomial of smaller degree. Thus at every cut before the branch the weighted tensor takes just the linear coefficient, which integrates to zero against a measure with zero first moment and mass. At the branch itself **after** observing the bit the row measure is affine in $t$, so its derivative gives back the desired signed measure after the fixed law cancels.

Now add $`L_j(\Xi_j-T\Xi_{j-1})`$ once for each positive depth to $`\Xi_0`$. At depth $i$ terms through $i$ telescope to $`\Xi_i`$ at the measure level. Terms with $`j\gt i`$ vanish at the tensor level only. This distinction is necessary for later conditioning. Taking absolute weights in the lift and adding both envelopes costs $`O_R((m+1)\delta^2)`$ in total. The construction does not multiply envelope constants once per preceding cut.

All resulting weights are integral multiples of $`1/D`$ for $`D=2(KM)^R(R!)^3`$. The denominators of the tensor differences and bounds divide the first factor. Polarization contributes one factorial. Each once-stripped empirical subtuple branches with denominator dividing the second factorial, and derivative coefficients use the third. Prefix probabilities inside the resulting atoms need no further seed counts. Pad the envelope of mass $e$ by the smallest nonnegative amount making $`De`$ a power of two. The padded mass $a$ obeys $`e\le a\lt2e`$. Adding the signed correction leaves mass $a$ and nonnegative integer counts in units of $`1/D`$. Assign them to the uniform seed of length $`B=\log_2(Da)`$. Exceptional probability $`h=a/(1+a)`$ gives, at depth $i$, the split-independent grouped law

```math
\frac{P_i^{\otimes R}+\mathcal M(T^i E_{\rm padded})}{1+a}.
```

Here the averaging uses original prefix probabilities including the flag and the seed. The empty suffix is automatic. Future independent blocks contribute their products and the designated prefix marginal is also independent of this split. Once past this block grouped suffixes no longer involve it.

The clean current block with flag zero has rank at most two at every internal cut, since the correction to the independent gate is a product of the sign, parity factors and signed gate indicator. It is also generated directly with two labels by tracking the sign times the running parity. Other blocks can be kept unchanged on either side of the cut. With $`B=O_R(m+\log M)`$, $`N=M(B+m+3)`$ and $`h=O_R(m/M^2)`$, the resulting sum of cut TV errors is at most $`Nh=O_R(m^{-2})`$.

## Independent two-observation control

For $`R=2`$ use an alternative elementary correction. At depth $j$ index the possible suffix outcomes by $y$ and put $`u_y=(2z-1)\chi_{s_{\rm tail}}(x_{\rm tail})`$. Then $`D_j(y,w)=-u_yu_w/(Mk)^2`$. For each unordered distinct pair use the signed measure

```math
D_j(y,w)\left(4[(e_y+e_w)/2]-2[e_y]-2[e_w]\right).
```

Here $`e_y`$ is a point law. This matches each off-diagonal cell. The diagonal follows from zero row sums. When the stripped bits differ the midpoint branches into the two endpoints and the whole contribution disappears. When they agree the elementary correction survives and the signs from the stripped bit cancel. There are two agreeing lifts, each carrying one quarter of the next weight. Thus $`T\Xi_j=\Xi_{j+1}/2`$ and the naive correction used alone supplies exactly $`2^{-i}D_i`$ at depth $i$. The simultaneous construction adds $`L_j\Xi_j/2`$ at every positive depth.

[Python](i20-check-repeats.py) takes the actual $`m=4,M=256`$, uses denominator $`(MK)^2`$ for this control, and obtains a 16-bit seed and $`h=1/257`$. It partitions each atom's multiset by the observed prefix and recomputes the two conditional draws with the correct size bias. All 20,460 ordered cells across 15 splits and five cuts agree exactly and exhibit the naive attenuation. A separate Bernstein polynomial test checks all branch count patterns through order 20.

## Arbitrary lists and the gate

Condition on the other splits and the list rule's coins. By the preceding independence a fixed list at this cut does not depend on its own split. Normalize each member on $`z=1`$ when possible, giving $`q_j`$. Remove the union $E$ where any such distribution exceeds $`16W/K`$ pointwise. Its size is at most $`K/16`$. Set $`q'_j=q_j\mathbf1_{E^c}`$ without renormalizing. Character orthogonality gives

```math
\sum_s \langle q'_j,\chi_s\rangle^2=K\sum_x q'_j(x)^2\le16W.
```

Thus at most $`64W^2`$ splits have absolute contrast above one half for any member.

For all remaining splits compare the **conditional event** $`x\notin E,\ b\chi_s(x)=1`$ given $`z=1`$. The common target gives at least $`7/8`$, since it is uniform on the matching half of the cube. Every normalized list member gives at most $`3/4`$ because the retained mass is at most one and the contrast at most one half. This persists under arbitrary mixing, including reweighting induced by conditioning on the gate. Thus conditional TV is at least $`1/8`$ and conditional affinity at most $`127/128`$ by the square-root Cauchy inequality.

Let $p$ be any proposed gate probability. The common continuation affinity is at most

```math
\sqrt{(1-\delta)(1-p)}+\frac{127}{128}\sqrt{\delta p}
\le\sqrt{1-\delta+\delta(127/128)^2}.
```

This also covers a missing gate. Apply Cauchy again to arbitrary proposed masses on prefixes through the designated cut. Exceptional continuations have affinity at most one. For $`h\le1/2`$ the squared block affinity is bounded above by

```math
h+(1-h)(1-\delta+\delta(127/128)^2)\le1-\delta/256 .
```

At each earlier history with positive joint support this same estimate holds, so iterating conditional affinities gives word TV at least $`1-\exp(-1/512)`$ when all lists miss. Null histories contribute zero. The union bound $`64MW^2/(K-1)`$ vanishes for every polynomial width in $N$ and $m$, as $`N=O_R(m^5)`$. Averaging over independent uniform nonzero splits therefore gives a fixed tuple for which the trained generator fails with probability tending to one.

## Where the restriction matters

The probability statement concerns TV **after** training, computed for each resulting law. An external average over fresh global lists at every deployment would be different. For example, for the clean block sample a uniform $x$ externally, offer just $`(x,0),(x,1)`$ and let the full-law weights use the sign and split to implement the gate. Averaging over this common choice supplies the uniform index word. That procedure retains external randomness linking the entire continuation and its mixture weights. It is outside the fixed learned kernels with fresh local coins.

With linked original trajectories a common gate hit has probability $`(1-h)/M`$ and gives a uniform $x$ with $`b=\chi_s(x)`$. The parent's $`8Ml`$ samples with $`l=m+\lceil\log_2(2M/\zeta)\rceil`$ give mean count at least $`4l`$. The probability of fewer than $l$ hits is at most $`\exp(-9l/8)`$. Given the hit pattern the retained vectors are independent uniform, with failure to span bounded by $`(2^m-1)2^{-l}`$. Each bound is at most $`\zeta/(2M)`$. This verifies recovery on this family and the two-label clean generator's word error at most $`Mh`$. A general guarantee with linked observations is outside this review.

[Lean](i20-check-repeats.lean) verifies the event, two-term affinity and block algebra with `propext`, `Classical.choice` and `Quot.sound`. The parent Python and Lean checks replayed. The general construction, character bound, probability estimates and interpretation are handwritten. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-repeats.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-repeats.lean)
```
