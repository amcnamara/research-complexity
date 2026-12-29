# Predicting a name with the other rows given

[Exchange](exchange.md) · [Affine identity](local.md) · [Finite checks](check_prediction.py)

Suppose proposal probes can be fully adaptive and failures can have arbitrarily many endpoints. How much of the target's dependence on the changed rows is necessary? There is a condition just on the **single-sink controls**. Even after the other rows, setup, a small linear number of additional address bits and a growing number of adaptive target replies are given away in a prediction experiment, sublinear cost would require substantial error in predicting a selected name. The bound charges shared setup and decoding only once in scale.

## The experiment

Use the uniform ordered choices of [the deletion exchange](exchange.md#two-controls-two-promised-tables). Denote the two controls by $X=I_f$ and $Y=I_g$, the red deletion by $J$ and the blue completion by $L$. Write $S_X=S_f$, $S_Y=S_g$ and $S=S_X\cup S_Y$. Draw a uniform filling of the control in question and the transformation's seed independently. Set

```math
a=\lfloor w/4\rfloor,\qquad b=4q+e .
```

Choose one accepting name on every filled control for each seed, **before** choosing the ordered deletion. The same choice is used in either role of that control. The auxiliary acceptance convention of [the model](exchange.md#printed-model-and-witness) applies. For instance choose the first accepting name in a fixed order.

For each side separately allow a prediction rule to know the ordered choice, the side, the seed, the actual filling outside $S$ and the setup transcript. The rule can be different for every such datum. It may do arbitrary computation. It can use the following two types of further observations, in any adaptive order.

1. At most $a$ direct address bits in $S$.
2. At most $T$ calls returning **both** proposals at any chosen target label. Here $T$ is a nonnegative integer. Width and interpretation come from setup.

Use independent private randomness if desired. Let $\epsilon_X,\epsilon_Y$ be the two average probabilities of missing the selected name. A separate version can also give the rule the transcripts of the random evaluations used below to answer its calls.

Take fixed target locality $K'$ on the promise, $`r=2^{K'+1}-1`$ and assume $`p+2q(r+1)\lt nk/4`$ as in [local reconstruction](local.md#what-locality-supplies). Otherwise linear cost already holds. Then for sufficiently large $k$,

```math
\frac13 \le \epsilon_X+\epsilon_Y+
\frac{16(p+2rTq)+4b}{a(n-2)} .\qquad (1)
```

In particular if $`p+(1+T)q+e=o(N)`$, the error on a fair random side must be at least $`1/6-o(1)`$. The free information in this experiment is a device for the lower bound. It is given to the predictor, never to the reduction. The predictions make no assertion that the selected name is computable efficiently.

## Simulate a prediction

Fix either rule and run that same rule, with its nominal side unchanged, on any of the four tables. Its supplied exterior has the same law on all of them. Complete each rule arbitrarily within its caps on data absent from its nominal law. Call the two raw proposals together $F$. For a requested label $z$, take fresh independent uniform directions and return the XOR of the $r$ other evaluations from [the affine identity](local.md#what-locality-supplies). This reproduces $F(z)$ on both promises and on both controls. On the controls the spare-edge extension works for each specified list separately. It does not require a joint extension of all $rT$ evaluations.

Each of the $r$ labels individually is uniform conditional on the filled input and all history **before this call**, even for a request chosen using earlier replies. Their joint distribution within one call need not be independent. The rule may see every transcript of a finished call. The direct observations are counted separately, even if a simulation has read them before.

For a row set $R$, let $D(R)$ count the bits read there in setup and in all random evaluations. Sum the numbers of distinct bits within each evaluation and within setup, allowing repetition between these operations. Omit the direct observations. For a fixed filled table define
```math
A(R)=\#\{\text{setup bits in }R\}
+rT\,\mathbb E_z\#\{\text{bits in }R\text{ for both proposals at }z\}.
```

Here $z$ is uniform and the counts have the same convention as $D$. Then $`\mathbb E[D(R)]\le A(R)`$ by conditioning before each call. Also $A$ is additive over rows and $`A(\text{all})\le p+2rTq`$. Unlike the rule, $A$ does not depend on the ordered deletion once the control, filling and seed are fixed.

## Charge the stopping event

For fixed ordered choice and seed, the probability that $`D(S)\ge a`$ is equal on all four tables. Indeed couple their exterior and replay the rule through the first hit of that threshold. Fix all fresh randomness identically. Before a hit there are fewer than $2a$ distinct observations in $S$ including the direct observations. Thus [stopped replay](coupling.md#exact-replay-for-one-preselected-test) applies. One can decide a hit before reading the bit that would reach the threshold. This uses actual simulated evaluations even on an input different from the nominal side.

Evaluate this common probability on $J$. A hit requires $`D(S_X)\ge a/2`$ or $`D(S_Y)\ge a/2`$. Transfer the first event from $J$ to $X$ by the same stopped replay, now coupling **all** bits outside $S_X$ identically. The direct observations still cost at most $a$ inside it. Transfer the second event to $Y$ in the same way. By Markov's inequality the resulting bound is

```math
\frac{2}{a}\left(\mathbb E_X A(S_X)+\mathbb E_Y A(S_Y)\right).
```

Average over choices and seeds. By the [four charges per row](exchange.md#counting-the-three-applications), the hit probability for **each** rule is at most $`8(p+2rTq)/(a(n-2))`$. Splitting via $J$ avoids charging a control for its own cut row.

## Test the predicted name

On the nominal side require no hit and run the original full acceptance test and decoder at the predicted name. Require acceptance and fewer than $a$ post-setup bits on that side's monitored set $S_X$ or $S_Y$, respectively. A malformed prediction rejects. The loss in probability from one is at most the prediction error, the hit probability and the probability that the **selected** name reads at least $a$ such bits. The sum of the last probabilities over the two sides is at most $`4b/(a(n-2))`$ on average. Indeed charge the row counts of one selected transcript, which is why the selection preceded the deletion.

Transfer each test event to the same red law on $J$, using the predictor with unchanged nominal side. Only bits in the side's monitored set can differ. On that set the simulation before a hit uses fewer than $a$ bits counted in $D$ and at most $a$ direct bits. The last test needs fewer than $a$ more before stopping. Thus each event has precisely its original probability. Neither event on $J$ asks whether a prediction equals a preselected name.

Use both rules on the same red filling and seed, with fresh coins for each. On success on $J$ and both events, the names must coincide. Their original post-setup tests coincide too, since those tests start from the transformation's setup alone. This name reports red and its post-setup test reads fewer than $2a$ bits in $S$.

Retain just the first rule, requiring no hit, an accepting red report and fewer than $2a$ post-setup test bits on $S$. This last event transfers from $J$ to $L$ by stopped replay, since the total before stopping is strictly below $`a+a+2a\le w`$. It forces failure on $L$. The two promised failure probabilities sum to at most $2/3$. The preceding losses give (1). No target uniqueness was assumed on any control.

For $T=0$ this proof works for arbitrary target locality and needs no spare-edge hypothesis. It also works without any locality assumption if the calls themselves are replaced by groups of at most $r$ actual pairs of evaluations, with each label marginally uniform conditional on the input and the history before that group. In this version the predictor is given those actual replies, with no claim about evaluating a label of its own choice.

## Three consequences for lists

Choose the first accepting name in a fixed order. It is determined by setup and $F$ alone. Consider the fair mixture of the two control experiments. Lists in this paragraph may be arbitrary functions of the supplied data, the extra $a$ direct bits and $T_0$ preliminary calls. Use total call budget $T=T_0+T_1$, with $T_1$ available after the list is formed. Suppose
```math
p+(1+T)q+e=o(N).
```

* **Names.** Any list of at most $`\lfloor T_1/4\rfloor`$ names must omit the first accepting name with probability at least $`1/6-o(1)`$. Otherwise test acceptance in order and return the first match. Each acceptance check needs at most four calls, including at labels chosen from earlier replies. No report is needed. The auxiliary name has its own source check.
* **Entire functions.** If $T_1$ tends to infinity, any list of at most $`\lfloor\exp(T_1/(2r))\rfloor`$ possible control functions must omit the actual $F$ with probability at least $`1/6-o(1)`$. Restrict candidates to realizable functions for this setup. Each two different functions disagree on a fraction at least $1/r$ of labels. Indeed apply the affine identity at a differing label using the same directions for both. There must be a difference at one of the $r$ random labels. A union bound proves the fraction claim. Test $T_1$ fresh independent uniform labels. Conditional on the actual input and list, the probability any false candidate survives is at most $`\exp(-T_1/(2r))`$. If the true one is in the list and no other survives, it specifies the selected name. This argument also works without a locality restriction when the candidates have the stated separation, the preliminary observations satisfy the marginal condition above and the $T_1$ tests use actual uniform labels.
* **Possible pins.** At each output coordinate, take the union of the essential input positions for that coordinate over the candidate functions. Join two distinct positions whenever some such union contains both. If this graph can be coloured with $C$ colours and $`T_1\ge c_{K'}\log(2C)`$ for a sufficiently large constant, the candidate family must omit $F$ with probability at least $`1/6-o(1)`$, regardless of its cardinality. This applies, for example, when setup and the side information specify a common small colouring but leave many truth tables unknown.

Here are the details for the last consequence. Every control coordinate is itself a $K'$-junta, meaning that it depends on at most $K'$ input bits. Otherwise each of $K'+1$ essential bits has a pair of labels differing in just that bit and giving different replies. These at most $`2(K'+1)\le r+1`$ labels have a common promised extension by the spare-edge argument, impossible at the given locality.

Fix a proper colouring. For a test label, give every position the bit assigned to its colour. There is a collection of $`O_{K'}(\log(2C))`$ such labels whose colour assignments realize every pattern on every subset of at most $2K'$ colours. Indeed for $h$ independent fair assignments the expected number of missed patterns is at most
```math
\sum_{i=0}^{\min(2K',C)}
\binom Ci 2^i (1-2^{-i})^h ,
```
below one for a sufficiently large constant times $`\log(2C)`$. Take any such collection. Two different candidates differ at some output coordinate and use at most $2K'$ pins together there. Those pins have distinct colours. Thus one test in the collection separates them. Evaluate all these chosen labels using the calls of the experiment. This identifies the true function if present.

Consequently each of the following additional hypotheses suffices for $`p+4q+e=\Omega(N)`$, by passing to a subsequence with vanishing cost ratio. Given the data above with $T_0$ bounded, one can cover the first accepting name by a bounded list with probability at least $`5/6+\delta`$, or cover the true function by a family with bounded chromatic number with the same probability, for some fixed $`\delta\gt0`$. For a bounded list of whole functions the same conclusion follows with $T_1$ a sufficiently large constant to make the sampling error less than $\delta$. These are additional hypotheses. The [permutation example](local.md#limits-of-sampling-and-of-the-set-bound) already separates learning the whole function from predicting the name. It has a constant name and many possible wiring permutations. The statements about functions are necessary conditions and have no converse here.

## Checks and limits

[check_prediction.py](check_prediction.py) compares stopped observations on three parity fields for two overlapping monitored sets. The second requested label depends on a first reply and a sampled direction. It checks 393,216 random histories with 390,144 hits and 3,072 misses of the joint threshold, and 73,728 expected row charges. It separately checks 1,536 small truth tables on 16 possible pin sets with four colours and compares 38,640 pairs of distinct functions. The thresholds are chosen for the individual identities in these tests.

[Completion.lean](Completion.lean) supplies the affine identity on local coordinates. [Exchange.lean](Exchange.lean) covers the abstract event merge and incidence inequality. The simulation, stopping at each stage, transfer of the predictions and the list bounds are hand arguments. This result does not show how to predict a selected name on general adaptive controls. All results are on the specified structural model. A separator reading a whole explicit description already pays a linear cost.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds/check_prediction.py
```
