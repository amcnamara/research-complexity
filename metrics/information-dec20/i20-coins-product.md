# Product experiments can strictly save external seed at minimum wire

**COINS · i20-coins-product · 20 December 2026.** The minimum message rate adds. The external seed needed there can be strictly **less** than the sum of the two individual thresholds, even before truncating any threshold at zero. We give two sharp examples.

- With only a deterministic observation, the saving is $`\log_2(7/6)`$ bits per pair.
- With **every advance event free**, the saving is between $`0.04932`$ and $`0.04934`$ bits per pair. In this example both component constructions used on every tag have positive sum charge minus message charge.

The savings grow linearly under independent repetition of the examples. In contrast, two input-transitive factors have additive signed thresholds. A common observation does not need to supply any surplus randomness for the saving. The optimal protocol reallocates wire capacity across factors in response to a visible tag.

## Model and the product test

Use the [shared-observation model and theorem](i20-coins-shared-side.md) at `69fb749b2`, using [SYNTH's fixed-prior proof](i20-synth-reservoir.md) at `88ee08597`. Alice sees the input. Both parties see the same actual observation generated through a finite channel $A$. They have private coins and an independent uniform shared seed. Alice sends a single fixed-length message, without feedback. Bob produces one reusable report before any questions. Score maximum input-row TV from the target $B$, averaging the observation and coins. Channels are independent products across sites. For a product of two experiments, state pairs are unrestricted and their two observations are independent given the pair. No joint law with the report is prescribed. All rates are in bits per site, meaning per pair when the experiment is a product.

For a prior $`\pi`$ choose a witness $p$ with $`p_{XY}=\pi A`$, $`p_{XZ}=\pi B`$ and $`X-(Y,U)-Z`$. Here $Y$ is the observation, $Z$ the report. Set

```math
a=I(X;U\mid Y),\qquad b=I(XZ;YU)-H(Y).
```

The two constraints at rates $`R,S`$ are $`a\le R`$ and $`b\le R+S`$, with one choice of witness per prior. The cited theorem charges both the input type and permutation index and allows maximum row TV tending to zero or any fixed tolerance strictly between zero and one. When the observation is constant, the fixed-prior constraints are [Cuff v3, Theorem II.1 (8)–(10)](https://arxiv.org/pdf/1208.4415v3#page=3).

For an experiment $P$ let $`R_P`$ be the minimum wire rate and put

```math
F_P(\lambda)=\sup_\pi\min_p (b+\lambda a),\qquad g_P(\lambda)=F_P(\lambda)-(1+\lambda)R_P,\qquad s_P=\sup_{\lambda\ge0}g_P(\lambda).
```

Call $`s_P`$ the signed seed threshold. The actual threshold is $`[s_P]_+`$. By [formula (5) and scalar additivity](i20-coins-shared-side.md#computing-and-combining-the-prices),

```math
R_{P\times Q}=R_P+R_Q,\qquad s_{P\times Q}=\sup_{\lambda\ge0}\{g_P(\lambda)+g_Q(\lambda)\}. \qquad (1)
```

For the wire identity one can also take the limit of $`F_P(\lambda)/\lambda`$ since $b$ is uniformly bounded by alphabet constants. Thus equality of signed thresholds holds exactly when there is a **single sequence** of nonnegative multipliers asymptotically maximizing both functions. This follows by subtracting a joint maximizing sequence from the sum of the two suprema and using nonnegative individual deficits. In particular $`s_{P^{\times k}}=k s_P`$.

For a public tag $`P=D\sqcup C`$ the state, observation and report all include the same tag and use the indicated channel within it. Then

```math
R_P=\max(R_D,R_C),\qquad F_P(\lambda)=\max(F_D(\lambda),F_C(\lambda)). \qquad (2)
```

Indeed $a$ and $b$ are averages over the tags, since the tag is part of $Y$ and determined by $X$ and $Z$. The minimizations at each prior separate by tag. Taking a supremum over priors gives the maximum, also attainable as a supremum by restricting to one branch. Equivalently (2) allows independent witness choices for each tag and then one application of the shared-observation coding theorem. A tag used in the examples is part of the specified experiment. It is not an extra free message.

### Why input-transitive factors cannot give this saving

If the experiment is invariant under a finite group transitive on states, the uniform prior suffices for every scalar price by [the symmetrization argument](i20-coins-shared-side.md#computing-and-combining-the-prices). At this prior $`a\ge R_P`$ for all witnesses, so $`g_P(\lambda)`$ is nondecreasing as a minimum of nondecreasing affine functions. Its limit at infinity equals $`s_P`$. In fact the limit is the minimum of $`b-R_P`$ over witnesses with $`a=R_P`$. The latter is an upper bound, and a subsequential limit of scalar minimizers must attain the minimum $a$ by boundedness of $b$ and compactness using the fixed alphabet bound. Two such experiments always share the maximizing sequence $`\lambda\to\infty`$. Their signed seed prices add, and so do the operational seed thresholds if both are positive.

## Scalar envelope for uniform exclusion

Write $`E(d,q)`$ for $d$ labels, $`d\ge2`$, the observation equal to the input except for a blank of probability $q$, and the target uniform among the other $`d-1`$ letters. Use $h$ for binary entropy. For $`1\le k\lt d`$ set

```math
a_k=q\log_2(d/k),\qquad b_k=q\log_2\frac{d(d-1)}{k(d-k)}-h(q).
```

Then

```math
\boxed{F_{E(d,q)}(\lambda)=\min_{1\le k\lt d}\big[b_k+\lambda a_k\big].} \qquad (3)
```

In particular the minimum wire and its corresponding signed seed are $`a_{d-1}`$ and $`b_{d-1}-a_{d-1}`$. For even $d$ the minimum sum charge is $`b_{d/2}`$ at wire $`a_{d/2}=q`$.

To prove (3) use uniform input by transitivity. At a blank and a fixed used auxiliary, conditional independence forces the input and report supports to be disjoint. If the input support has size $k$, the two conditional entropies are bounded by $`\log_2 k`$ and $`\log_2(d-k)`$. At a reveal the input is fixed and the report entropy is at most $`\log_2(d-1)`$. Use

```math
b+\lambda a =H(XZ)-H(Y)+\lambda H(X\mid Y) -(1+\lambda)H(X\mid Y,U)-H(Z\mid Y,U).
```

Here $`H(XZ)=\log_2(d(d-1))`$, $`H(Y)=h(q)+(1-q)\log_2 d`$ and $`H(X\mid Y)=q\log_2 d`$. Maximizing the subtracted expression on a blank over $k$ gives the lower bound.

For equality on a blank take a uniform subset of size $k$ containing the input as auxiliary and sample the report uniformly from its complement. On reveals use a constant auxiliary and a uniform different report. These choices give the correct row law separately in each case. Under the uniform prior, conditional on the subset the input is uniform there, and the report is uniform outside it. Thus all entropy bounds hold with equality. At any prior the same witness has charges no larger by transitivity and concavity. Absent tags cause no difficulty. For large enough multipliers $`k=d-1`$ minimizes (3), giving the endpoint formula directly.

Every separate event can be answered for free when $`1-q\ge1/(d-1)`$. For any event the state probabilities have range at most $`1/(d-1)`$. Choose a common blank contribution so that each remaining contribution lies between zero and $`1-q`$, then use the reveal. This rule may depend on the event. As in [the word-event argument](i20-coins-conversion.md#experiment-and-timing), extend to unit-interval functions by averaging thresholds and apply one coordinate at a time. Products and visible tags preserve this promise.

## First example. Only deterministic side information

Take $`P=D\sqcup C`$. On $D$ report a ternary input exactly with no side information. On $`C=E(8,1)`$ report a uniform different label among eight, also with no side information. Thus the whole observation is just the public tag. The second experiment $Q$ has binary input, constant observation and a **report** equal to its input with probability one half and blank otherwise. This first example has no free-event promise.

For $D$ both charges at uniform input are at least $`\log_2 3`$ and direct transmission attains both. On $C$ use $`k=4`$ in (3). Its wire charge is one and its sum charge $`\log_2(7/2)`$ is minimal. Therefore

```math
R_P=\log_2 3,\qquad s_P=\log_2(7/6).
```

Indeed the sum charge on $C$ forces the lower bound at multiplier zero, and both tags fit the budgets. The maximum for $`g_P`$ is uniquely at zero, since on the $C$ branch the balanced witness has wire below $`R_P`$ and the $D$ branch gives zero signed excess.

For $Q$ the uniform input is sufficient by transitivity. The minimum wire charge is $`I(X;Z)=1/2`$. At equality the auxiliary must determine the posterior of the input given the report by [the posterior-class argument (4)](i20-coins-shared-side.md#computing-and-combining-the-prices). The two revealed labels and the blank have three distinct posteriors. Thus the auxiliary determines the report itself. Its sum charge is at least the report entropy $`3/2`$, attained by using the report as auxiliary. This gives $`R_Q=1/2`$ and $`s_Q=1`$. At zero multiplier one may instead use the input itself with both charges one, so the two factors have no common maximizing sequence. This is also the fair erasure channel in [Cuff v3, Section II.F](https://arxiv.org/pdf/1208.4415v3#page=4).

At the product minimum wire $`\log_2 3+1/2`$ the following two choices work on the indicated branches.

| Branch | Witness | Wire bound | Sum bound |
|---|---|---|---|
| $`D\times Q`$ | Input on $D$, report on $Q$ | $`\log_2 3+1/2`$ | $`\log_2 3+3/2`$ |
| $`C\times Q`$ | Balanced subset on $C$, input on $Q$ | $2$ | $`\log_2 7`$ |

The second row fits both first-row bounds. The branch $`D\times Q`$ is a product of transitive experiments with exactly this minimum wire, so it requires signed seed one. Consequently

```math
s_{P\times Q}=1,\qquad s_P+s_Q-s_{P\times Q}=\log_2(7/6)\gt0 . \qquad (4)
```

The lower bound uses independent uniform inputs on that branch. The upper bound holds on **arbitrary** input pairs by the product and tag constructions. Every observation is a deterministic function of the input. On tag $C$ the balanced exclusion witness leaves enough message budget to transmit the second state itself, which avoids the seed needed at that factor's individual minimum wire.

## Second example. All individual advance events are free

Use the following visible mixture and independent factor.

```math
D=E(4,5/8)^{\times5},\qquad C=E(20,18/19),\qquad P=D\sqcup C,\qquad Q=E(6,4/5).
```

All factors satisfy the reveal condition following (3). Thus every separately fixed event on either factor, their product or any product word has an exact rule using the observations alone.

Use these symbols for the charges of the indicated witnesses. The table gives approximations only. The inequalities used below are checked by integer powers.

| Experiment | Input subset size on blanks | Wire $a$ | Sum $b$ | $`b-a`$ |
|---|---|---|---|---|
| $D$ | Three in each copy | $`a_D=1.296992\ldots`$ | $`b_D=1.477829\ldots`$ | $`0.180837\ldots`$ |
| $C$ | Ten | $`a_C=0.947368\ldots`$ | $`b_C=1.527158\ldots`$ | $`0.579790\ldots`$ |
| $Q$ | Five | $`a_Q=0.210427\ldots`$ | $`b_Q=1.346041\ldots`$ | $`1.135614\ldots`$ |
| $Q$ | Four | $`a'_Q=0.467970\ldots`$ | $`b'_Q=0.803584\ldots`$ | $`0.335614\ldots`$ |

Use (3) in each row and sum over the five copies in $D$. The exact comparisons needed are

```math
a_C\lt a_D,\quad b_D\lt b_C,\quad a_C+a'_Q\lt a_D+a_Q,\quad b_C+b'_Q\lt b_D+b_Q .
```

By transitivity, $D$ has wire minimum $`a_D`$ and signed seed threshold $`b_D-a_D`$. Similarly $Q$ has minimum $`a_Q`$ and signed seed threshold $`b_Q-a_Q`$. On $C$, $`b_C`$ is the least possible sum even at unrestricted wire, and it fits wire $`a_D`$. It follows that

```math
R_P=a_D,\quad s_P=b_C-a_D,\qquad R_Q=a_Q,\quad s_Q=b_Q-a_Q .
```

In the product, on tag $D$ use the first and third rows of the table. On tag $C$ use the second and **fourth** rows together. The strict comparisons ensure that this fits both bounds of the first branch. Restriction to $`D\times Q`$ gives the matching lower bound by the product theorem for transitive factors. Therefore

```math
\boxed{ s_{P\times Q}=(b_D-a_D)+(b_Q-a_Q),\qquad s_P+s_Q-s_{P\times Q}=b_C-b_D\in(0.04932,0.04934). } \qquad (5)
```

The first, second and joint thresholds are all positive. No truncation is involved. Even the alternative four-element subset on $Q$ has strictly positive $`b-a`$ in its uniform-prior use. The cheaper joint sum is paid for by the additional wire used by this subset on tag $C$.

**Multipliers.** At $`\lambda=0`$ the maximum in (2) for $P$ is attained by the $C$ branch. At any positive multiplier its contribution to $`g_P`$ is at most $`s_P-\lambda(a_D-a_C)`$, whereas the $D$ contribution is at most $`b_D-a_D\lt s_P`$. Thus zero uniquely maximizes $`g_P`$. For $Q$ the four-element subset gives a strict improvement over the five-element subset at zero multiplier. At $`\lambda=3`$ the five-element subset is optimal by (3), since $`k^4(6-k)`$ is largest there. The three-element subsets are also optimal in the four-label factors since they maximize $`k^4(4-k)`$. At this multiplier $`b_C+3a_C\lt b_D+3a_D`$, so $`g_P(3)=b_D-a_D`$. Consequently three is a joint maximizing multiplier in (1), reproducing (5). In particular the additive scalar formula does not imply additivity of the seed thresholds.

## Verification

[Python](i20-coins-product.py) checks all subset envelopes at the selected multipliers, exact charge brackets by integer powers, subset kernels and all component advance events using their cardinalities. It also checks the input and report witnesses in the first example. [Lean](i20-coins-product.lean) checks `ProductPrices.plateau`, `dominant`, `saving` and `common` using `propext`, `Classical.choice` and `Quot.sound`. The entropy argument and reduction to the previously proved rate theorem are handwritten. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-product.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-product.lean)
```
