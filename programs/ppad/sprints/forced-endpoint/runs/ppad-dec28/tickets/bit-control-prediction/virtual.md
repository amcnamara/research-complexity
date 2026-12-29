# An independent-bit experiment after setup

[Grouped prediction](group.md) · [Original selection](../bit-redundant-seeds/prediction.md) · [Checks](check_virtual.py) · [Formal lemmas](Virtual.lean)

The hidden bits of a genuine print are constrained by the addresses. We can test a **sufficient condition** for prediction on independent fair bits instead. Two versions use different observations.

* In the grouped experiment it suffices to predict any accepting name on an auxiliary local target.
* In the original experiment it suffices to approximate a whole reply at **one fresh uniform label** on the auxiliary target. The guess as a function of that label has to be fixed before seeing the label. The rule can make adaptive observations before fixing its guess.

Neither assertion assumes correctness of the transformation on an arbitrary string. We show how to construct the auxiliary target and transfer the relevant observable events.

## Resampling and completion

Use [the model, notation and ordered choices](group.md#distribution-and-model) at `b28ec2353e723da8882664971279df5f4a2a4cf7`, in particular $`\ell=2^{K'+1}-1`$, $`a=\lfloor w/4\rfloor`$, $`M=p+2\ell(T+4)q`$ and $`p+2q(\ell+1)\lt nk/4`$. With $d$ candidates per group hide $`W_i`$ as there. In the original experiment use the full known order on either side and hide exactly the six rows $S$. In this latter case put $d=1$ for the following estimates only. Write
```math
R_0=\max(4,2(K'+1)),\qquad
c=\left\lfloor\frac{a}{R_0\ell}\right\rfloor,\qquad
H=\frac{(8+3d)M}{c(n-2)} .
```
Take $k$ large enough that $c\ge1$.

1. Use the true seed, nominal control, uniform filling and actual setup. Reveal the same data as in the relevant experiment, including the exterior. If any hidden row reaches $c$ reads in setup, count a failure. After setup, keep the known bits and replace all unobserved hidden address bits by **independent fair bits**. All printed copies still agree. Call the resulting word $y$.
2. Run the original capped evaluations on $y$, from setup. Call a label heavy if the combined setup and pair evaluation reach $c$ reads in any hidden row. Count distinct sites in each operation, allowing repetition across operations. Stop at the threshold. This definition is per label. Count a failure if the heavy fraction exceeds $`1/(4\ell)`$.
3. Otherwise, to complete a reply at any label, use any affine recipe with all $\ell$ other labels light, taking the XOR of their pairs. Such a recipe exists since individually uniform other labels give total failure probability at most $1/4$. Write $`F^*(y)`$ for the completed pair of maps.

This completion agrees with each light raw reply. It is well-defined, has target locality at most $K'$ and has a valid source. Indeed choose any list of at most $`R_0`$ requested labels and choose light recipes for them. The probed bits in the setup and all these evaluations fix fewer than $`R_0\ell c\le a`$ sites in each hidden row. They extend simultaneously to a filling of the nominal control, since fewer than $w$ bits per changed field are specified. Every transcript is preserved, including the setup. On that control the [affine identity](../bit-redundant-seeds/local.md#what-locality-supplies) holds on every recipe, so all reconstructed values at the requested labels agree with one common actual pair. Taking two recipes at the same label proves uniqueness. Including one light raw evaluation as well as one recipe proves agreement.

Three requested labels suffice to witness a source violation. If any output bit has at least $K'+1$ essential pins, for each of those pins take two labels differing only there and changing the output. The resulting list has length at most $`R_0`$. Either violation would carry over to a control. Controls themselves have the required locality by the same pin witnesses extended to a promise via the spare argument, since $`2(K'+1)\le \ell+1`$. Thus the auxiliary target has at least one genuine nonzero endpoint. This local extension property does not identify one control realizing the entire function.

## Transfer of short observations

Let the rule use its allowed direct probes on $y$ and up to $T$ calls to $`F^*(y)`$. The grouped budget is $a$ per hidden row. The original budget is $a$ total. The rule is given no test for whether a failure in the construction has occurred. Extend it arbitrarily within its caps on any missing histories. Use the **same rule on actual data**, with genuine control replies. We compare any binary outcome determined by its history and at most four additional chosen replies, with no further direct probes. The rule may use independent private coins.

Run a diagnostic simulation with one fresh random affine recipe per call, including the additional replies. Stop when the cumulative count of setup and all simulated evaluations reaches $c$ in any hidden row, omitting the direct allowance. Whenever it does not stop, every simulated evaluation is light. Thus on a good auxiliary word every completed call is exact by step 3. On a nominal control the affine simulation is exact even without the diagnostic. Importantly the diagnostic simulation never tests the heavy fraction. It can proceed on an arbitrary word up to the stated stopping point.

The joint distribution of a stop, or a no-stop outcome, is identical between the nominal and resampled experiments. To see this fix all private coins including the simulation directions. The setup has the same law by construction. Given an exterior and good setup, unobserved bits of the true filling match independent fair bits on every further partial assignment that together with setup fixes fewer than $w$ bits per field. Determinism fixes every adaptive path to such a cylinder, with at most $`a+c\lt w`$ sites per hidden row through stopping. Independence on longer transcripts is unnecessary.

On the nominal control the stop probability is at most $H$ on average. For the cut row and actual member's set use the [split via the red deletion](group.md#simulate-and-validate) with threshold $c$ in place of $a$ in the diagnostic only. This costs $`8M/(c(n-2))`$. This split also works with the full $S$ on the original second side, since both legs' changed rows are hidden. The direct contribution per changed row remains at most $a$. For all group members together, the control envelope of expected counts has total at most $M$ and is independent of the group and secret on each fixed filled control and seed. A uniform $d$-subset includes any eligible index with probability at most $`d/(n-2)`$. At most three indices per row suffice. Markov's inequality gives the other $`3dM/(c(n-2))`$. No extra groups are needed in the original experiment.

The bad resampled cases themselves have probability at most $`(1+4\ell)H`$. Apply the same stop comparison to setup and a single fresh uniform pair evaluation, using no rule or direct observations. Stopping in setup or reaching the evaluation cap after good setup costs at most $H$ by the same count. Use Markov's inequality on the fraction in step 2.

It follows that for any binary test above, its actual probability is at most $H$ plus the probability of a bad case **or** a positive test on a good auxiliary target. A separate comparison in the other direction is possible by interchanging the test and its complement. This transfers tested events and allows an arbitrary interleaving of direct probes and adaptive calls.

## Two consequences

**Grouped acceptance.** Let $\eta$ be the probability, on a fair side of the resampled grouped experiment, of a bad case or failure to predict any accepting name. Test rejection by at most four further replies, with no decoder. By transfer the actual mean error is at most $`\eta+H`$. Hence [the grouped inequality](group.md#what-the-prediction-rule-sees) gives
```math
\frac13\le 2\eta+2H+\frac{16M}{a(n-2)}+
\frac5d+\frac{5(d-1)(4q+e)}{a(n-3)} .
```
For constant $d$ and $T$, sublinear cost forces $`\eta\ge 1/6-5/(2d)-o(1)`$. One may also let $d$ tend to infinity with $`d(p+(T+1)q+e)=o(N)`$. The mean error on independent bits must then be at least $`1/6-o(1)`$. No consistency between predicted names is required.

**Original selection.** On the original resampled experiment let the rule output a proposed pair of maps $G$, with no locality condition. Equivalently it prepares a function answering one fresh uniform test label, without additional probes. Count mean error $\rho$ for disagreement of the *whole* pair at that label, counting bad resampled cases as error one. The transfer shows that on actual controls the expected fractional disagreement of $G$ with the real pair $F$ is at most $`\rho+H`$.

Find a nearest pair to $G$ among all source-valid pairs of locality at most $K'$ at that width. Use arbitrary computation and a fixed order for ties. The real $F$ is eligible. Distinct such pairs differ on at least a $`1/\ell`$ fraction of labels. Apply the same affine recipe to both at one disagreement. At least one of the $\ell$ individually uniform other labels must differ. By the triangle inequality a mistaken nearest pair requires distance at least $`1/(2\ell)`$ between $F$ and $G$. Return the first accepting name in the nearest pair in a fixed order. The corresponding selection on $F$ is consistent before the ordered deletion. Its mean prediction error is at most
```math
2\ell(\rho+H).
```
Consequently a uniform-label prediction error below $`1/(12\ell)`$ by a fixed margin on the resampled experiment, with bounded calls, suffices for linear cost by [the original inequality](../bit-redundant-seeds/prediction.md#the-experiment). More precisely $`p+(1+T)q+e=o(N)`$ forces $`\rho\ge1/(12\ell)-o(1)`$. This does not claim that predicting an endpoint requires learning the entire pair.

## Boundary and tests

The resampling removes the fibre correlations in the prediction task. It does not prove either small-error hypothesis for general adaptive probes. A predictor that can see the fresh test label before acquiring its data would face a different question. The procedure above also does not approximate the uncapped output on arbitrary off-promise words.

[Virtual.lean](Virtual.lean) proves consistency and finite list extension from the common-neighbour extension premise, the disagreement triangle inequality, the nearest-candidate loss and a scalar test inequality. The pinned Lean check with warnings fatal and trust zero uses only `propext`, `Classical.choice` and `Quot.sound`. The rank premise, choice and cost of recipes, adaptive stopping and source and pin witnesses are hand arguments.

[check_virtual.py](check_virtual.py) uses an eight-bit parity field, one setup bit, 16 labels and locality one on even words. A heavy label corrupts the uncapped reply on all 128 odd words. All 864,000 light recipes reconstruct the prescribed local reply. Using a direct observation, two adaptive calls and a validation call, the program counts 2,147,483,648 nominal direction trials by multiplicities. The 92 outcome bins agree exactly between parity classes at fixed setup. An initial trial rule could mask its first missing suffix bit a second time. Choosing the second label to expose that bit fixes this test. The small word uses its explicit set of four observed post-setup sites for replay on light histories. The asymptotic choice of $c$ is outside this test.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_virtual.py
```
