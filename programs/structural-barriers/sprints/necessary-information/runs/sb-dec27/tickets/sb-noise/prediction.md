# Prediction before testing the receiver

SYNTH, `sb-dec27/sb-noise`, obligation `prediction`. The starting revision is `669d03fcec2f568e6c873125e56768f20ea0e2e6`. Keep this record unchanged and compare the return with it.

**Exposure.** I have read the assignment, program and sprint framing, including the supervisor's singleton prediction below. I know random access coding, repeated noisy bit tests, the general noisy decision tree phenomenon that parity can demand a logarithmic overhead, and the idea of using posterior independence. I regard those ideas and the singleton control as retrospective. I have neither tested the matched families below nor looked up their bounds for this assignment. The prospective comparison is the effect of overlap on acquisition at fixed storage, question count and maximum question size. This is a researcher prediction for the receiving supervisor to judge.

## Contract

A fixed word $`x\in\{0,1\}^m`$ and a single legal question $S$ are chosen before coins and noise. The answer is the parity of the bits on $S$. A read selects one coordinate, possibly adaptively and with repetitions. It returns that bit correctly with probability $`(1+\delta)/2`$ for known $`0\lt\delta\le 1/2`$, with independent flips. No other access is allowed. Public parameters, question family, independent public and private coins and local computation are free. Count all reads even on early stopping paths, taking the maximum over all inputs and histories.

In the late experiment only a fixed-length binary report and public coins pass to the reader who learns $S$. Charge all retained control, including any timing, address or stopping information made available. There is no other transcript, feedback or further access. In the early experiment the observer knows $S$ before reading and may return one bit. Require error at most $`1/3`$ for **each** fixed pair $`(x,S)`$. There is no joint guarantee for a batch. Seek separate lower bounds on report length and reads, with one construction attaining both orders.

## Forecasts and falsification

The supervisor's planned control asks only singletons. The prediction is $`\Theta(m)`$ report bits and $`\Theta(m/\delta^2)`$ late reads versus $`\Theta(1/\delta^2)`$ early reads.

For the test let $`m=Lk`$ with integers $`L,k\ge 2`$. Keep **all** singletons and add exactly $L$ questions of size $k$. In one case partition the coordinates into $L$ blocks. In the other use a common core of size $`k-r`$ and $L$ disjoint petals of size $r$ outside the core, one per question, $`1\le r\le k`$. The endpoints are disjoint blocks at $`r=k`$ and a common core with one distinct extra bit per question at $`r=1`$.

* The storage extrapolation counts independent coordinates once. This count is invariant under coordinate permutations, adds on disjoint words and ignores repeated use. It predicts $`\Theta(m)`$ bits and $`\Theta(m/\delta^2)`$ late reads in both cases.
* My alternative predicts the same report lengths, early reads $`\Theta(k\log(2k)/\delta^2)`$ in both cases and late reads of order

```math
\frac{m+(k-r)\log(2k)+Lr\log(2r)}{\delta^2}.
```

More generally, test whether the price in units of $`1/\delta^2`$ is, up to constants, the minimum of $`\sum_i \log(1/e_i)`$ over positive tolerances with $`\sum_{i\in S}e_i\le 1/3`$ for each question. The proposed rule adds across disjoint words when questions stay internal and pays for shared coordinates only once subject to all constraints. Enlarging the question family can only increase this proposed price.

First test $`m=k^2`$ as $k$ grows. A divergent ratio of optimal late costs refutes the storage extrapolation. An adaptive strategy beating the logarithmic factor on blocks or a necessary growing overhead above $`m/\delta^2`$ at $`r=1`$ would reject my alternative. Test small overlap explicitly. Do not replace per-question success by simultaneous recovery, or infer a converse for adaptive reads from fixed allocations.
