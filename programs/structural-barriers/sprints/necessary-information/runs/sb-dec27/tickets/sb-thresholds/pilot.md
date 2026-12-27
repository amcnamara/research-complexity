# When must a private order change?

[Two-depth notation and contract](bounds.md) · [Common local experiment](coupling.md)

A hidden decision can depend on input bits observed elsewhere. The following test grants an analyst the final report and those other observations. It bounds predictability of the actual high-threshold label, whether or not the observer has an explicit decision stage.

## Statement

Fix a nonnegative integer $k$. For each group predict its high label just **before** the tree would take local pair read number $`k+1`$, counting reads of $a$ and $b$ together. If this never happens, predict at termination. A predictor may use the past, fresh random coins and the analyst's side information $G$ in [the entropy argument](bounds.md#why-sending-the-order-cannot-buy-the-saving). Write $`m_k`$ for its probability of disagreeing with the actual high label conditional on $`V,w=1`$ in a uniform group. Put

```math
e_k=P(Z_k\lt k/2)+\tfrac12 P(Z_k=k/2),\qquad
Z_k\sim\mathrm{Binomial}(k,3/4).
```

Then for every strategy in the original model,

```math
m_k+r_{1,h}\ge e_k-o(1),\qquad
\rho\ge\frac{128}{81}+\frac{20}{81}(e_k-m_k)+\frac{2\alpha}{3}P(U)-o(1).
\qquad (10)
```

Here $U$ is the event from [the switching inequality](bounds.md#a-cost-for-switching). It charges a high-correct group that was wrong at some fractional depth. The errors in (10) are small in the original order of limits. No premise about the predictability of the order is needed to state (10).

* If the tree commits to its high label by $k$ local pair reads, the predictor can use that choice. This gives the lower coefficient $`(128+20e_k)/81`$, even for a private schedule and arbitrary interleaving. It also works for a prediction that misses only a vanishing fraction of these labels.
* At $`k=0`$ we obtain exactly $46/27$ under such preassignment. For attainability choose a fixed first bit and use the [parent protocol](../sb-groups/construction.md#the-frozen-triple). A skipped second measurement or a timeout creates no significant disagreement on relevant groups. For instance choose $b$ before $a$ in every group. The initial high hit is then on $b$ except for timeout, of vanishing probability. With one or two pilot reads the lower coefficient is $133/81$. These last bounds need not be tight.
* If a code saves $`\epsilon`$ below $46/27$, take as the zero-read predictor the first member of the pair actually queried, with the default on untouched groups. Then $`m_0\ge81\epsilon/20-o(1)`$. A positive fraction of these groups must change direction. At $`128/81+o(1)`$, every fixed $k$ still leaves disagreement at least $`e_k-o(1)`$. Yet the first label at **any fixed positive fraction** of the logarithmic depth predicts the high label with vanishing disagreement by [equation (3)](bounds.md#a-cost-for-switching). Thus the order can neither be settled by bounded local sampling nor depend on a positive frequency of reversals between such fractional depths on relevant groups.

## Why interleaving does not eliminate the test

In addition to $G$, give the analyst all orientations on relevant groups with $`w=0`$. Denote the combined information by $`G'`$. Under the backward law the remaining $M'$ orientations on $`V,w=1`$ are independent fair bits conditionally on $`G'`$. Changing this orientation toggles **both** physical bits $a,b$ while keeping $c$ fixed. Indeed $`s=(a\oplus\widehat a\oplus w,b\oplus\widehat b)`$ moves between $10$ and $01$. Knowing $`G'`$, each read of either bit can therefore be simulated from one independent noisy view of the orientation by a known possible complementation.

For each remaining group prepare a list of $k$ such noisy views. Give the analyst all the lists and all independent noise signs needed after the lists or on other positions. Supply the tree only the actual replies. On asking for the next view beyond a list, first record the prediction and then reveal that true orientation to the analyst to continue the simulation. Append unexhausted groups or groups with exactly $k$ local reads at termination in index order, recording the predictions before revealing their orientations.

Formally pre-generate $k$ correctness signs per group and enough independent further signs, using the former for its first $k$ pair reads. This generation works for the actual law *before* conditioning on the report. Under the reference draw the report first and run the same tree ignoring that supplied report. Predictions may use it. Both joint laws use the same observation kernels before imposing report consistency. The actual law of $`G'`$, lists, other signs and orientations therefore has divergence at most $`3n\eta+1`$ bits from the reference by the [report bound](bounds.md#what-one-depth-supplies) and data processing. Additional independent prediction coins cost nothing. This reasoning does not require future signs to be independent after conditioning on the actual report.

Under the reference, given the initial data and any previously revealed orientations, the next index and guess are determined. The still hidden orientations have independent posteriors given their respective lists. For group $i$ let $`b_i`$ be the smaller of the two posterior probabilities. The conditional chance of a mistake on its required bit is at least $`b_i`$. The mean of $`b_i`$ given $`G'`$ is exactly $`e_k`$ by majority decoding, counting half a tie. The lists are independent across the remaining groups under that conditioning.

Let $N$ count predictions disagreeing with the required bit over these groups. For any $`z\in(0,1)`$, under the reference

```math
\mathbb E^\circ[z^N\mid G',\text{lists and additional signs}]
\le\prod_{i=1}^{M'}(1-b_i+b_i z).
```

Use induction over the remaining indices. The next factor is an upper bound on the conditional mean multiplier. The product on the remaining set after that step is the same for either value revealed at the step. Thus the order may depend on earlier orientations. Averaging over lists gives $`\mathbb E^\circ[z^N\mid G']\le(1-e_k+e_kz)^{M'}`$.

Let $`r=\mathbb E_P N/\mathbb E_P M'`$. Tilting the conditional reference by $`z^N`$ and using nonnegativity of divergence from the normalized tilt yields

```math
3n\eta+1\ge
\mathbb E_P M'\left(r\log_2 z-\log_2(1-e_k+e_kz)\right).
```

Here $`\mathbb E_P M'=np_1`$ and $`p_1\to8/27`$. If $`r\lt e_k`$, take $`z=r(1-e_k)/(e_k(1-r))`$ with a limit at zero. The bracket is binary divergence in bits. Pinsker gives

```math
r\ge e_k-\sqrt{\frac{(3\eta+1/n)\ln 2}{2p_1}}.
\qquad (11)
```

The event that this prediction misses the required bit implies a disagreement with the high label or an incorrect high label. This gives the first inequality of (10), and [equation (2)](bounds.md#a-cost-for-switching) gives the second.

This is a necessary timing condition. An observer could spend a growing but sublogarithmic number of local reads before it settles the order. The term $`e_k`$ then vanishes. Inequality (10) by itself cannot distinguish that possibility from a feasible common code.
