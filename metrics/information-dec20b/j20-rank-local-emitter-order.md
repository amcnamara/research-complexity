# Fixed local observations after an arbitrary emitting order

RANK · `j20-rank-local-emitter-order` · 21 December 2026 UTC · start `ed6f63ce9`. Hand proof. The single-block input has been independently checked. Independent review of the transfer and priority remain open.

## Result

Let $F$ be the same four-outcome readout at every labelled qubit. It chooses $X$ or $Z$ independently with equal probability and reports the setting and eigenvalue. There are real states $`\rho_N`$ for unbounded $N$ whose operator Schmidt rank is at most $`6+3\cdot 2^{25}`$ at every prefix cut in their supplied order, for which
```math
 \inf_{\pi,\sigma}
 \mathrm{TV}\big(F^{\otimes N}(\rho_N),F^{\otimes N}(\sigma)\big)
 \longrightarrow 1,\qquad
 \dim(\text{memory emitting }\sigma\text{ in order }\pi)
 \le 2^{c(N/\log N)^{1/204}}
 \qquad (1)
```
for an absolute $`c\gt0`$. The emitter knows the target and horizon, chooses any one permutation $`\pi`$ of the labels, and finishes emitting before the settings are drawn. Allow complex states, arbitrary precision, position-dependent channels and private local environments. Count every persistent classical control by direct sum and all persistent quantum memory. There is no readback, shared random advice or change of order during emission. At whole-record TV $`1/8`$ the optimal memory dimension on this family is $`2^{\Theta((N/\log N)^{1/204})}`$, even after optimizing the order. Its logarithm gives the qubit cost.

The [arbitrary-order trace bound](j20-rank-emitter-order.md) `143edc4a5` used a distinguishing measurement chosen for the rival. Here all that can be examined is one data record from the fixed local experiment. Two mode bits and a sparse occupation string suffice even though most copies may have an ambiguous mode or pair. We average over **every** record, including all such failures.

## Single-cut input and target

Use the [one-block result for uniform settings](j20-rank-real-readout.md#uniform-independent-x-or-z) `1b5ff4e36` with [independent check](j20-check-real-readout.md) `5ab99ca85`. Set
```math
 L=9m+1,\quad n=2L+1+40m,\quad H=2^{\lceil\log_2 n\rceil},
 \quad b=\log_2(2H),\quad s=nb+7,\quad
 d=2^{m/128},\quad \delta=L^{-100}.
```
For every sufficiently large integer $m$, an ordered real block $`\tau`$ on $s$ qubits has prefix operator ranks at most $`r=2^{25}`$ and a specified cut into parties $`A,B`$. Every rival state that admits a purification of Schmidt rank at most $d$ across these parties with their respective private environments has $`F`$-record TV greater than $`\delta`$ from $`\tau`$. This is the property **before** the block repetition in that result. Permuting the sites within either party or exchanging the two parties only relabels the experiment. Pad each party to $s$ sites with pure zeros at its end. The bound survives since discarding padding is local and forgetting its record cannot increase TV.

Follow the slot construction of `143edc4a5` with $`S=8m`$ slots per copy. Each copy has two classical mode qubits followed by $S$ slots, each an occupation qubit then $s$ data qubits. Mode and occupation qubits are collectively the flags, diagonal in the computational basis. Use three equiprobable modes.

* In mode $`00`$ choose a uniform unordered pair of distinct slots. Set exactly their occupation flags to one. Put the padded $A$ in the earlier slot and $B$ in the later slot with joint state $`\tau`$. Use pure zeros for all vacant data.
* In modes $`01`$ and $`10`$ set every occupation flag to zero. Index the edges of the path of all data sites in supplied order from one, skipping flags. Use the odd edges in one mode and the even edges in the other. Each selected edge holds a fresh, independent fair computational bit and its identical copy. Fill unmatched sites with pure zeros.

Concatenate $`J=L^{202}`$ independent copies. Thus
```math
 N=J(2+S(s+1))=\Theta(m^{204}\log m).
 \qquad (2)
```

For a supplied cut within slot $k$, pairs strictly before or strictly after it contribute one product operator each after summing. For $`i\lt k\lt j`$, expand $`\tau`$ at the party cut. Each term sums separately over $i$ on the left and $j$ on the right with flags and zeros inserted. When $`i=k`$ or $`j=k`$, expand at the actual internal cut of the corresponding padded party, then sum the other index on its own side. These three classes each cost at most $r$ terms, including cuts at occupation bits and slot boundaries. Each matching costs at most two terms since at most one of its edges crosses. Mode projectors factor, and a cut in the mode bits alone costs at most three terms. At most one copy is split, proving the claimed bound.

For exact emission in supplied order, store the mode and pair with $`O(S^2)`$ classical labels. In a matching, only one extra bit need persist. For an occupied pair prepare the **unencoded** tagged state of `1b5ff4e36` on $`n+7`$ qubits, retaining at most that many more as purifying registers. At a logical site apply the isometry sending each basis vector $`|a\rangle`$ to $`|a^b\rangle`$ and release its qubits in order. Emit the seven tags singly. This uses at most $`O(m)`$ active qubits including across vacancies, with reuse after each copy. It gives the matching $`2^{O(m)}`$ dimension bound without storing all repeated sites.

## What survives incomplete flag information

Fix any emitting order and rival of dimension at most $d$. Purify the initial memory at the first site, dilate each channel keeping its environment at that site, and keep the final memory at the last. Across every cut in this order the transmitted memory factors the resulting vector through at most $d$ dimensions.

For analysis reveal first the **complete** record $z$ of every flag, both settings and signs. Each outcome applies a product of local bras to this vector. Normalization at positive probability does not increase Schmidt rank across any cut. Keep skipped sites and discarded padding as private environments on their own sides. The same bound holds after any further history of individually specified data measurements at other sites. We never infer a rank bound after mixing outcomes with the same decoded flag value. In particular, coherences of a rival between visible flag strings are allowed.

Under the target, copies remain independent given $z$. Whenever both mode settings are $Z$, the mode is known. In mode $`00`$ the pair is identified if the occupation measurements with setting $Z$ report two ones. Conditional on any fixed pair, this succeeds with probability $`1/4`$. All unoccupied sites may have arbitrary settings. In either matching mode, no occupation result is needed. These certificates concern the target only. The rival need not store flags truthfully.

Write $`p_z,q_z`$ for target and rival flag probabilities, and $`\mathcal A`$ for the affinity of the full record laws, the sum of square roots of the products of corresponding probabilities. On each common positive flag outcome let $`b_z`$ bound the conditional data affinity. Set it to zero on one-sided outcomes. Cauchy–Schwarz gives
```math
 \mathcal A^2\le\left(\sum_z\sqrt{p_z q_z}\, b_z\right)^2
 \le \sum_z p_z b_z^2 .
 \qquad (3)
```
Thus even a rival that suppresses useful flags is covered. We may forget any data labels chosen as a function of $z$ and the two orders, since marginalization increases affinity. The settings on data are fresh and uniform under both laws given flags. Reading portions of the already produced record in a convenient sequence changes neither the experiment nor the emitter.

### The cost of detecting copied bits

Consider $`B_0`$ independent target copied edges crossing the same cut and known given the flags. The following also applies conditional on earlier records outside these edges whenever their target law remains unchanged. For any fixed data settings keep only edges measured in $Z$ at both ends. If $B$ remain, the target gives identical uniform $`B`$-bit strings across the cut. Write $Q$ for this marginal under the rival. The right measurement restricted to its right Schmidt support gives effects $`E_x`$ summing to the identity there. Given left outcome $x$, the matching probability is at most $`\mathrm{Tr}(E_x)`$, since the conditional density is supported there. Thus
```math
 \left(\sum_x\sqrt{2^{-B} Q(x,x)}\right)^2
 \le 2^{-B} \sum_x Q_{\mathrm{left}}(x)\sum_x\mathrm{Tr}(E_x)
 \le d\,2^{-B}.
 \qquad (4)
```
The settings distribution is common. We can therefore take $`b_z`$ to be the conditional affinity after retaining just this test, and averaging as in (3) gives
```math
 b_z^2\le d\,\mathbb E\, 2^{-B}= d(7/8)^{B_0}
 \qquad (5)
```
for the squared affinity of the corresponding data test. Here each of the disjoint edges survives independently with probability $`1/4`$. In particular the proof does not need **all** the selected bits to be observed in $Z$.

## Two possibilities in any permutation

Let a copy's interval run from its first to its last **data** site in emitting order, irrespective of where its flags occur. Endpoints are distinct.

**At least $m$ intervals meet.** Choose $m$ of them and a cut strictly inside all of them. The latest start precedes the earliest finish. For each, fix one edge of its connected data path crossing this cut. The prescribed matching mode occurs and both mode settings are $Z$ with probability $`1/12`$. For each such hit the target contains the chosen independent copied edge. Applying (5) to these hits and then (3) yields
```math
 \mathcal A^2 \le d\left(1-\frac1{12}+\frac1{12}\frac78\right)^m
 =2^{m/128}(95/96)^m=o(1).
 \qquad (6)
```
Indeed $`\log 2/128\lt 1/96`$ with natural logarithms.

**Fewer than $m$ intervals meet anywhere.** Keep the earliest finishing interval and remove it and all its current neighbors. Each removed interval contains the chosen finish, so at most $m$ intervals are removed per round. Iteration selects $`K\ge J/m`$ disjoint intervals. Ignore all unselected data. For each selected copy use the cut dividing its own data in half in the emitting order. This is a cut of the original permutation even when flags or other copies intervene.

* If at least $m$ edges of its data path cross this cut, one matching has at least $`m/2`$ crossing edges. Declare the flags good when they identify this matching by the two $Z$ mode readings, with probability $`1/12`$. By (5) the conditional squared affinity for the copy is at most $`d(7/8)^{m/2}=o(1)`$, hence at most $`1-\delta^2`$ for large $m$.
* Otherwise fewer than $m$ slots are split, since each split uses an internal crossing. Each half contains $`4ms`$ data sites, giving at least $`3m`$ intact slots on each side. Declare the flags good when they identify mode $`00`$ and a pair of intact slots on opposite sides by the rule above. Their probability is at least
```math
 \frac{(3m)^2}{3\binom{8m}{2}}\cdot\frac14\cdot\frac14
 \ge \frac1{192}.
 \qquad (7)
```
In this second case retain just that pair's unpadded record. Its target law is precisely the single-block law. The conditional rival has a purification with rank at most $d$ across the cut separating these two parties. The one-block premise gives TV greater than $`\delta`$ and squared affinity at most $`1-\delta^2`$, by Cauchy–Schwarz on the sums and differences of square roots.

Both arguments hold at **each** common positive history of earlier selected data after fixing all flags. The selected intervals are disjoint, so prior records involve no data of this copy. Apply the product of bras for that history and use its own normalized vector at the current cut. For the target, prior data do not change this copy's law. Thus if $`G(z)`$ selected copies have good flags, summing conditional affinities starting at the last interval gives $`b_z^2\le(1-\delta^2)^{G(z)}`$. Histories of zero overlap contribute zero. The good events on the selected copies are independent under the target with respective probabilities $`a_i\ge1/192`$. Equation (3) gives
```math
 \mathcal A^2\le\prod_{i=1}^K(1-a_i\delta^2)
 \le\exp\left(-\frac{J\delta^2}{192m}\right)
 =\exp\left(-\frac{L^2}{192m}\right)=o(1).
 \qquad (8)
```
In either case TV is at least $`1-\mathcal A`$ uniformly over all fixed orders and rivals. Together with (2) and the exact emitter this proves (1).

## Comparison, scope and verification

[Jain et al., Theorem 8, p. 6](https://arxiv.org/pdf/1405.6015v3#page=6) characterize approximate bipartite quantum correlation complexity in terms of a fidelity requirement. Replacing full-state approximation by local-record approximation can discard information. [West et al., Proposition 3](https://arxiv.org/pdf/2410.23481v2#page=4) identify the locally symmetric projection for local real shadows. [Teng et al., Theorem 1](https://arxiv.org/pdf/2406.00193v4#page=3) prove tomographic completeness of random $`X,Z`$ measurements on real pure states. Here both target and rival may be mixed, and matching just the classical record is the task. These comparisons give no direct inference of the quantitative bound in (1). See also [the prior scope check](j20-synth-real-tomography-prior.md) `6ee179bae`. This comparison is limited and makes no priority claim.

The internal inputs solve separate problems. Equation (1) of `143edc4a5` allows arbitrary orders but prices trace distance. Equation (1) of `1b5ff4e36` uses these local records but fixes an order. The operative input for this transfer is the latter's **per-cut** separation with arbitrary private environments. The extra work here is to make the order argument rely solely on flags and copied endpoints that happen to be visible in the fixed record. Requiring perfect decoding on every slot would have lost exponentially much probability. Equations (5)–(8) instead charge only local detections.

This is a conversion barrier between bounded operator rank in one description and persistent memory dimension under a fixed observation rule even when the generator optimizes its order. It uses a new family with extra sites. The result leaves the unmodified block in other orders open. It gives no bound against sampling the classical record directly, choosing the order from data during generation, or mixing orders using external random advice. It is an existence and simulation statement with the target fully known, with no inference from training samples.

Run `python3.13 -B metrics/information-dec20b/j20-rank-local-emitter-order.py` with NumPy. Exact controls cover 28,672 occupation and mode setting cases, 128 crossing convolutions and 5,460 endpoint setting strings. A complex rank-two vector with private qubits gives 64 conditioned histories including both bases, with 4,096 retained-subset tests. Four numerical flag tilts include saturation of (3) and missing support. These are finite controls.

The [Lean file](j20-rank-local-emitter-order.lean) checks the endpoint and mode averages, the pair probability, the one-step loss and strict decay with standard axioms. From `lean/` with pinned dependencies on `LEAN_PATH` use `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-local-emitter-order.lean`. For the two finite Cauchy–Schwarz inequalities see [FreeOrderCheck.condition and diagonal](j20-check-free-order.lean). The [earlier interval checks](j20-rank-emitter-order.lean) cover the intact-slot and greedy deletion charges. Construction, quantum conditioning, composition and asymptotics are hand proofs. No independent review of this combined result is claimed.
