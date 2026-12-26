# Exact controls

Run [check.py](check.py) with standard Python and assertions enabled. These are finite tests of the argument. The [general proof](proof.md) uses no numerical sampling.

* **Every output.** On the two-site model there are 65,536 inputs and 64 possible tags. Checking all input-tag pairs gave an odd number of valid tags on every input, between one and 49. A fixed tag was valid on 36,864, 12,288 or 4,096 inputs according as zero, one or two sites have a nonzero word. For example two labels observing the zero tag share the very same 36,864 inputs in the initial-tag event.
* **Observation rank.** For a row on one other three-bit site, vary the observed subspace over all 16 subspaces, the known raw entries over all 64 subsets of the six coefficients and the candidate over all eight words. In the zero fiber, enumerate the histogram of the two-bit evaluation. Every other nonempty fiber translates the same histogram. There were 4,877 cases with a determined pair, 2,134 with two equally likely values and 1,181 with four equally likely values. These agree with the two coordinate spans separately.
* **Distance threshold.** Lift those subspaces with zero deleted word and put $`111`$ in the candidate's deleted word. For radius four, all 112 cases with distance greater than four and fewer than two probed entries gave four equiprobable values. At two probes the candidate with deleted word $`111`$ and surviving word $`011`$ can lose a coordinate. Its distance to zero is five but the two relevant coefficients of that coordinate determine the parity. This tests the strict threshold in [the raw bound](raw.md).
* **Adaptive selection.** Use seven sites numbered from zero, all targets zero and initial tag zero. After reading row zero, let $u$ and $v$ be the coefficient pairs on the first bit at sites one and two. A residual address uses the single bit at site one if the low bit of $u$ is set, and at site two otherwise. The selected site passes because of the diagonal convention. Row zero must give a nonzero pair and so must the five other rows. Enumerating all $`16\cdot4^5`$ equally weighted possibilities after dropping irrelevant coefficients gives conditional probabilities zero and $`243/1024=(3/4)^5`$ and unconditional probability $`1701/8192`$. A particular passing residual makes the conditional probability one **after** the reply. Using the pre-reply bound there would be false.
* **Replay.** The [different initial tags](transfer.md#what-the-replay-transfer-preserves) test has identical later views and two distinct earlier first bits. Neither fixed later prediction can replay both.
* **Prices.** At $`t=1024`$, $`L=2^{20}`$ and $`r=128`$, the first extra residual cap passing the necessary inequality is $`\ell=249`$. This holds for the simplified bound, the sum by level with separate initial tags bounded individually, and the single shared initial event. This is not a sufficiency test. Rational arithmetic also checks the numerical comparisons in (6) and the volume estimate for every integer from 384 through 511.

## Pinned transfer checks

I reran the public SYNTH evidence after recording the [prediction](prediction.md). At `7084ac73d1edc0ddf54a95be3bba87b99f332867` the replay test passed 552 line/grid pairs, and its five printed Lean declarations used only `propext` at trust zero. The no-replay control produced spurious reporting labels 3 and 6. At `a85a610753a405d95c44b3ddbdaeb0d4c2c9deab` the pyramid check passed 106,408 cases through height 257, including seeded cases. These reruns check the cited programs. They do not independently establish the integer mass premise, a quantitative optimum on that formula or a transfer to other relations.

```sh
syn=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-pointer-bits
rev=7084ac73d1edc0ddf54a95be3bba87b99f332867
git show "$rev:$syn/replay.py" | python3 -B -
git show "$rev:$syn/Replay.lean" | (cd lean && ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true)
git show "a85a610753a405d95c44b3ddbdaeb0d4c2c9deab:$syn/pyramid.py" | python3 -B -
```
