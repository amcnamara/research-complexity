# What a nearly minimum report forces on a pair

[Prospective comparison](prediction.md) · [Singleton benchmark](../sb-slack/proof.md)

## Model and conclusion

Write $`m=2n`$. The physical word consists of pairs $`(A_i,B_i)`$. The two possible answers from pair $i$ are $`A_i`$ and $`A_i\oplus B_i`$. Before learning the question the observer reads individual **physical** bits, each independently correct with probability $`3/4`$. Repetitions, adaptive scheduling, independent public and private randomness and free computation are allowed. The reader receives only public coins and a binary report of at most $`q=\lfloor m(R+\eta)\rfloor`$ bits, including all retained control, with $`R=1-H_2(1/3)`$ in bits. For each fixed word and one fixed question require error at most $`1/3`$. Let $`T_m(\eta)`$ minimize the maximum reads over all histories, with infinite cost for infeasibility.

For even lengths tending to infinity first, the lower bound is

```math
\liminf_{n\to\infty}\frac{T_{2n}(\eta)}{2n}
\ \ge\ \frac{14}{9}\log_3(1/\eta)-O(1)
\qquad (\eta\downarrow0).
\qquad (1)
```

The key is to price a physical bit by whether a change to it can alter the **number** of answer errors. Fewer reads can be sufficient even though the clean answers still range over the whole cube.

## A constraint from the available messages

For a converse let the physical word be uniform. Couple hypothetical reader answers to all questions, fixing their random tapes in advance along with the public and observer coins. These tapes exclude the observation noise. There is no simultaneous success assumption. For each answer pair write the two predicted bits as $`(\widehat A_i,\widehat A_i\oplus\widehat B_i)`$. Let $`E_i`$ be the pair of answer errors and $`D_i`$ its Hamming weight. Then $`\sum_i\mathbb E D_i\le 2n/3`$. We have the identity

```math
D_i =
\begin{cases}
1 & B_i\ne\widehat B_i,\\[0pt]
2\,\mathbf 1\{A_i\ne\widehat A_i\} & B_i=\widehat B_i .
\end{cases}
\qquad (2)
```

Write $`Q`$ for two independent Bernoulli errors of probability $`1/3`$. Under $Q$ the chance of equal errors, equivalent in (2) to a correct physical $B$ prediction, is $`c=5/9`$. Let $W$ include the random tapes and be independent of the input. Initially take just the tapes. Put $`k_i(W)=\Pr(B_i=\widehat B_i\mid W)`$, $`\gamma=(\eta+1/m)\ln 2`$. Use natural logs and nats except where marked. We claim

```math
\frac1n\sum_i\mathbb E(k_i(W)-c)^2\le\gamma .
\qquad (3)
```

Indeed the answer word is uniform given $W$. Given $W$, the report and all errors determine that word. Even allowing every length through $q$, the number of reports is below $`2^{q+1}`$, hence $`H(E_1,\ldots,E_n\mid W)\ge (m-q-1)\ln 2`$. The cross entropy against $`Q^{\otimes n}`$ is at most $`mH_2(1/3)\ln 2`$ because each additional error adds $`\ln 2`$ to the negative log probability. Conditional subadditivity now gives

```math
\sum_i\mathbb E\,D_{\mathrm{KL}}(P_{E_i\mid W}\,\Vert\,Q)
\le (q+1-mR)\ln 2\le 2n\gamma .
```

Grouping into equal and unequal errors reduces relative entropy by the log-sum inequality. Binary relative entropy to $c$ is at least $`2(k-c)^2`$ at probability $k$, since it has value and slope zero at $c$ and second derivative at least four in the interior. This proves (3). In the fixed-length convention the extra bit and $`1/m`$ can be dropped.

## A different constraint from the whole observation path

Let $Z$ include all tapes and the full path of chosen positions and noisy replies, including the stopping decision. After fixing tapes, a consistent path has likelihood equal to the product of its read probabilities. Choices and stopping depend only on earlier replies. Thus given $Z$ all physical bits remain independent, including within a pair. The answer bits within a pair may be dependent. At fixed finite read cap, tapes can equally be represented by a distribution on finitely many trees and reader maps.

For each $i$ set $`p_i=\Pr(A_i\ne\widehat A_i\mid Z)`$, $`h_i=\Pr(B_i=\widehat B_i\mid Z)`$. These hats are fixed given $Z$. The two physical posterior variances are $`v_{Ai}=p_i(1-p_i)`$ and $`v_{Bi}=h_i(1-h_i)`$. Suppress $i$ momentarily. The conditional probabilities of losses zero, one and two in (2) are $`h(1-p),1-h,hp`$. Consequently

```math
\begin{aligned}
\mathrm{Var}(D\mid Z)
 &=h(1-h)+4h^2 p(1-p)\\[0pt]
 &=4h p(1-p)+h(1-h)(1-2p)^2 .
\end{aligned}
\qquad (4)
```

Thus the variance dominates both $`v_B`$ and $`4h v_A`$. The factor $h$ is essential.

For the entire coupled decoder let $`D_{\mathrm{tot}}=\sum_i D_i`$. With tapes fixed, sum $`2^{-D_{\mathrm{tot}}}`$ over the possible reconstruction words as an upper bound on the selected term. For any one fixed word the mean term is $`(3/4)^m`$ by uniformity of the clean answers. Hence

```math
\mathbb E\,2^{-D_{\mathrm{tot}}}\le 2^{q+1}(3/4)^m .
```

On the other hand, the conditional moment given $Z$ is the product over **pairs** of $`\mu_i=\mathbb E[2^{-D_i}\mid Z]`$. Taking logs after averaging and applying Jensen to that product gives

```math
\sum_i\mathbb E\!\left[\ln\mu_i+(\ln 2)\mathbb E[D_i\mid Z]\right]
\le (q+1)\ln 2 + m\ln(3/4)+(m/3)\ln 2
\le 2n\gamma .
\qquad (5)
```

The last step uses $`R\ln 2=\ln(4/3)-(\ln 2)/3`$. Here is the needed scalar inequality, with expectations under any distribution on $`D\in\{0,1,2\}`$ and $`S=2^{-D/2}`$.

```math
\ln\mathbb E S^2-2\mathbb E\ln S
\ \ge\ -\ln\frac{(\mathbb E S)^2}{\mathbb E S^2}
\ \ge\ \frac{\mathrm{Var}(S)}{\mathbb E S^2}
\ \ge\ \frac{\mathrm{Var}(D)}{25}.
\qquad (6)
```

The first two steps use concavity of log and $`-\ln u\ge1-u`$. For the last step $`S\le1`$ and consecutive values among $`1,1/\sqrt2,1/2`$ differ by at least $`1/5`$. Use half the mean squared difference of independent copies to compare the variances.

From now on take a uniform independent pair index and omit it inside expectations. Equations (3)–(6) give, with $`H=\mathbb E h`$ and $`\delta=50\gamma`$,

```math
|H-5/9|\le\sqrt{\gamma},\qquad
\mathbb E v_B\le\delta,\qquad
4\mathbb E[h v_A]\le\delta .
\qquad (7)
```

In the first inequality $`\mathbb E h=\mathbb E k`$ by averaging. This argument allows both deliberate reconstruction errors and scheduling based on past replies.

## Charging adaptive reads

For either physical bit in the random pair let $N$ count its reads and let $`\ell`$ be its absolute posterior log odds given the full path. For its posterior variance $v$,

```math
v=\frac{e^{-\ell}}{(1+e^{-\ell})^2}\ge e^{-\ell}/4,\qquad
\mathbb E\ell\le \tfrac12(\ln 3)\mathbb E N+2 .
\qquad (8)
```

To see the cost inequality, sign the log odds toward the true bit. Each scheduled read contributes $`\ln 3`$ if correct and $`-\ln 3`$ otherwise. Conditional on the word and the past its expected contribution is $`(\ln 3)/2`$. Pad stopped paths with null steps. Given the path the expected signed value is $`\ell-2\ell/(1+e^\ell)\ge\ell-2`$. This is the [singleton likelihood calculation](https://github.com/amcnamara/research-complexity/blob/cd100aae043fd13d7907224606e8ec32d3579684/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-slack/proof.md#how-much-posterior-uncertainty-survives).

By (7), (8) and Jensen, first under the original law and then under density $`h/H`$,

```math
\mathbb E\ell_B \ge \ln(1/(4\delta)),\qquad
\mathbb E\ell_A\ge\mathbb E[h\ell_A]\ge H\ln(H/\delta).
```

In fact $`\mathbb E[h e^{-\ell_A}]\le\delta`$, and $`H\ge 1/3`$ already by (2) and the distortion budget. No change of measure is applied to the signed read increments. The maximum total reads divided by $m$ is at least

```math
\frac{\mathbb E N_A+\mathbb E N_B}{2}
\ge \frac{\ln(1/(4\delta))+H\ln(H/\delta)-4}{\ln 3}.
\qquad (9)
```

Taking even length to infinity first gives (1) since $`1+5/9=14/9`$ and $`\sqrt{\eta}\ln(1/\eta)`$ stays bounded near zero.

## Why a schedule fixed before replies pays more

Allow randomized schedules chosen before acquisition, with arbitrary subsequent compression of all replies. For this case take $W$ in (3) to include all absolute vote gaps along with the tapes. Conditional on the schedule, complementing the true bit at any position simply complements all its replies. The gaps therefore have the same joint law for every input. Both physical posterior variances are functions of $W$, since a gap of $j$ gives absolute log odds $`j\ln 3`$. Thus $`\mathbb E[h v_A]=\mathbb E[k v_A]`$ where $`k=\mathbb E[h\mid W,i]`$ for the random pair. On $`k\ge c/2`$ use $`v_A\le 2k v_A/c`$. On the complement use $`v_A\le1/4`$ and (3). This yields

```math
\mathbb E v_A\le\frac{\delta}{2c}+\frac{\gamma}{c^2},\qquad
\mathbb E v_B\le\delta .
\qquad (10)
```

For general adaptive schedules, gaps together with tapes can reveal information about the input. The construction will choose which first bits to read using second-bit replies.

For a fixed count $j$ and a uniform bit, let $`\rho=\sqrt3/2`$. The mean optimal bit error is half the sum over all reply strings of the smaller likelihood under the two truths. The geometric mean of the likelihoods is $`(\sqrt3/4)^j`$ on each string. At a central vote count the likelihood ratio in either direction is at most three, and there are at least $`2^j/(j+1)`$ such strings. Consequently the mean optimal bit error lies in

```math
\left[\frac{\rho^j}{2\sqrt3(1+j)},\ \frac{\rho^j}{2}\right].
```

Posterior variance is at least half the smaller posterior probability. Apply the lower estimate conditional on the chosen schedule. Average over both physical bit types and use convexity of $`\rho^x/(1+x)`$ for $`x\ge0`$ to see that a normalized cap $t$ must satisfy $`\rho^t/(1+t)=O(\gamma)`$. Thus with the stated order of limits the leading lower bound for a fixed schedule is $`(1-o(1))\ln(1/\eta)/\ln(2/\sqrt3)`$ reads per physical bit. The test allows the encoder to see all vote margins and to choose which positions to distort after seeing them.
