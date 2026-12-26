# What is lost during acquisition and encoding?

MIX · cr-early · controls for [the acquisition theorem](acquisition.md) and [adaptive converse](converse.md). All comparisons keep a single balanced partition, joint answers and the conditional independence of the partition from the measurement tape. A change of observation is labeled explicitly. The loss definitions follow the [sprint diagnostic](../../../../observation-loss.md).

## Three disclosure times, one success event

Fix $`0\lt\varepsilon\le1/4096`$. Write $`B_0=d n^3/T^2`$. Constants in this table may depend on tolerance. The exposure entries for the first row are upper bounds and match the converse in order for $`T\ge24\ln n`$.

| Partition disclosed | Duration | Fixed report bits |
|---|---|---|
| Before measurements | $`O(B_0(d/n+T/n))`$ for $`T\ge24\ln n`$, $`O(B_0(d/n+T/\sqrt n))`$ otherwise | $`\Theta(d)`$ |
| After measurements, before encoding | $`\Theta(B_0)`$ | $`\Theta(d)`$ |
| After the report | $`\Theta(B_0)`$ | $`\Theta(d\log_2(1+n/d))`$ |

The prices in each row are attained together. For the blind rows freeze **the same policy** from the last paragraph of [the proof](acquisition.md#from-noisy-totals-to-one-report). At most $`O_\varepsilon(d)`$ sites survive. For disclosure before encoding aggregate into a cell histogram. For disclosure afterward, normalize the nonnegative sparse site estimate, then round on its support with total count $`O_\varepsilon(d)`$ large enough that the change in TV is at most $`\varepsilon/4`$. On zero total or abort use a fixed fallback. The accuracy argument before rounding can target $`\varepsilon/2`$. Encoding the histogram on all $n$ sites by its rank costs $`O_\varepsilon(d\log_2(1+n/d))`$ by stars and bars. Both reports are fixed length and assume the decoder receives the partition. The middle and late measurement procedures can also keep the entire bounded transcript with unrestricted report length. The [expected-cost converse](converse.md#blind-acquisition-on-the-same-parameter-space) gives the decoder the stopped record directly, so requires no claim about encoding a random-length transcript into a fixed number of bits.

For an encoder given the partition the actual bit price is $`\Theta(d\log_2(1/\varepsilon))`$. For the lower bound take $`g=d/2`$ pairs with cell masses $`(1\pm x_j)/(2g)`$ spread uniformly within a cell and $x$ uniform on the cube $`[-1,1]^g`$. This meets the cap for large $n$. Fix public and decoder coins. Successful inputs for one report have $`\ell_1`$ diameter at most $`4g\varepsilon`$ by comparing every union, hence occupy at most $`(4g\varepsilon)^g/g!\le(4e\varepsilon)^g`$ of the cube. Sum over reports and average over coins. The upper bound follows from rounding. This is the [earlier volume argument](../../../../../../../../metrics/information-dec20b/j20-supervisor-report-check.md#what-early-disclosure-saves) at `d27f426d35af5163930612aee2e0b325535e9bec`.

Here is a direct fixed-accuracy version of the [support argument](../../../../../../../../metrics/information-dec20b/j20-supervisor-report-check.md#storage-forced-by-the-same-cell-sizes) at that revision. Split the sites into $g$ groups, each a pair of balanced cells. Put $`u=\lceil\sqrt n/g\rceil`$, $`b=\lfloor\log_2(\lfloor n/d\rfloor/u)\rfloor`$. In each group reserve $`2^b`$ disjoint blocks of $u$ sites. A uniform independent $b$-bit address chooses one block to carry mass $`1/g`$ uniformly, meeting the cap. All other masses vanish. Here $`b=\Theta(\log_2(1+n/d))`$ since $`gu`$ lies between $`\max(g,\sqrt n)`$ and twice that quantity. For each bit column put the two block halves defined by that column into the two cells, padding with sites outside the reserved blocks. Only that column influences the answer list. Two columns as possible answers for the same question have maximum union discrepancy equal to their normalized Hamming distance. A closest list recovers the column to expected Hamming fraction at most $`1/3+2\varepsilon\lt1/2`$. For independent fair bits, the entropy chain rule and concavity of binary entropy force $`\Omega(g)`$ bits of information on each column, since the conditional entropy of a bit is bounded by the entropy of its prediction error. Sum over the independent columns on the **same** report including public coins. This lower bound allows exact input access.

Consequently for fixed $d$ and $`T=\lceil\sqrt n\rceil`$ two different losses can be isolated. At duration of order $`n^{3/2}`$ with a sufficiently large constant and unlimited bits the first row succeeds while both blind rows fail asymptotically to meet the uniform guarantee. At a sufficient multiple of $`n^2`$ with a sufficiently large constant number of bits the middle row succeeds while the last fails. At fixed budgets the successive reductions in optimal failure telescope by nesting. The two losses computed for a fixed experiment below must not be added to these reductions.

## Calibrated direct observations on the same sites

Change just the responses to fresh independent $`\mathrm{Bernoulli}(p_i)`$ and charge one per bipartition. Longer shots would give identical information. For the same input space and tolerance range the optimum is $`\Theta(d^2/\varepsilon^2)`$ early and $`\Theta(nd/\varepsilon^2)`$ blind, allowing expected cost and adaptive stopping.

* Early, average $`\lceil C d/\varepsilon^2\rceil`$ counts per cell, measuring that cell alone. Blind, average this many singleton bits at **each site**. For any fixed partition either procedure has sum of cell variances at most $`\varepsilon^2/(Cd)`$, so Cauchy–Schwarz and Markov suffice. Report rounding and normalization work as before. For late disclosure one can resample $`O(d/\varepsilon^2)`$ labels from the normalized vector before seeing the partition. The same variance argument conditional on the vector bounds the additional cell error.
* Use the paired sites of the [blind construction](converse.md#blind-acquisition-on-the-same-parameter-space) with total active mass one, relative offset $`r=64\varepsilon`$ instead of one fifth, and fixed nuisance parameters. For early acquisition fix the physical swaps. Each pair of cells contains $h$ site pairs as in that construction. Their probabilities are comparable to $`1/n`$ and each affected probability changes by $`O(r/n)`$. The second bound in (3) of the converse, using just the first-deletion derivative with these new changes, becomes $`C r^2 k_j^2/(nk)`$ per pool. Summing over cell pairs costs $`O(r^2/d)`$ per shot. Averaged neighbor TV is thus at most $`1/8`$ below a small multiple of $`d^2/r^2`$. For blind acquisition restore independent fair physical swaps. The replacement information bound is $`O(r^2/n)`$ per shot over all site pairs, forcing at least $`7/16`$ expected error fraction below a small multiple of $`nd/r^2`$. In both cases TV is $r$ times the fraction of changed cell bits. Nearest-list decoding on success would make at most $`2\varepsilon/r`$ fractional errors, a contradiction after including failures.

If instead the direct device supplied **labeled categorical draws** from $p$, the partition could simply be applied after acquisition. The sample histogram gives $`O(d/\varepsilon^2)`$ draws and either timing can simulate the other with the same draw budget and unlimited storage. Thus the two counts and the lack of labels matter even without calibration.

## Posterior disagreement on all unions

Let $Y$ be the true cell vector, $A$ the full record with partition and tape, and $R$ the report with decoding side information including partition and public coins. For any one protocol, if two posterior draws given $Z$ differ by TV more than $t$ their lists of answers differ by more than $t$ on some union, and conversely. Write $`D_Z(t)`$ for this probability and $`e_Z`$ for optimal Bayes failure. The same decoder coins on both draws and posterior sampling respectively give $`D_Z(2\varepsilon)/2\le e_Z\le D_Z(\varepsilon)`$.

On the heterogeneous prior of the converse below either lower threshold, the posterior probability of disagreement on a given bit with posterior parameter $v$ is $`2v(1-v)\ge\min(v,1-v)`$. Thus the posterior expected Hamming fraction between draws is at least $`7/16`$. Writing $`\tau=198/4096`$ gives

```math
 D_A(2\varepsilon)\ge\frac{7/16-\tau}{1-\tau}.
```

The same argument uses $`10/4096`$ on the blind prior and $`2/64`$ on the calibrated prior. For any encoding the bit error bound persists by data processing and gives the same lower bound for $R$. This tests the true tolerance. The disagreement inequality alone would not force failure above one third here. The nearest-list proof in the converse does. In the other direction on the **same priors**, tune each successful uniform policy to failure at most $`1/12`$ at half tolerance by changing constants. Its common report gives $`D_R(\varepsilon)\le1/6`$ by coupling both inputs to that answer, and the same bound holds for $A$ by simulating the report. No general monotonicity of $D$ is assumed.

For squared Euclidean error the optimal risk from $R$ is

```math
 \mathbb E\|Y-\mathbb E[Y\mid A]\|_2^2
 +\mathbb E\|\mathbb E[Y\mid A]-\mathbb E[Y\mid R]\|_2^2.
```

This follows by conditioning on $`A,R`$ since encoding uses only the record, available side information and fresh coins. For the heterogeneous prior the first term is at least $`g(2a/(99d))^2(7/16)`$ by the identity with half the posterior squared pair distance. This scale goes to zero with growing $d$ even though simultaneous failure stays high. To isolate encoding on the very same inputs, reveal the truth in a noiseless control and keep only a constant report. The first term vanishes, the second is $`g(2a/(99d))^2/2`$, and disagreement at twice tolerance is the probability that $`\mathrm{Bin}(g,1/2)/g\gt\tau`$. It is zero before compression.

## Computation and checks

All constructive decoders output a vector. An individual union takes at most $d$ additions, and enumerating all answers takes at least $`2^d`$ output entries. Naively one can generate masks with a scan of $n$ labels per shot and store running statistics and the site assignment in $`O(n+d)`$ words, excluding any stored transcript. The statistical bounds assume free local operations, real evaluation, inversion and temporary storage. There is no bit-complexity or decoding-time lower bound beyond explicit output length.

From the repository root run the following with the pinned Lean 4.19 dependencies and mpmath 1.3.0.

```sh
D=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-early
.research-cache/venv/bin/python -B "$D/checks.py"
src="$PWD/$D/Counts.lean"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src")
```

[Checks](checks.py) include 2,790 rational comparisons of the polynomial identities and contraction on synthetic responses, an exact independent-mask mixture, 648 short and 1,458 long numerical weight tests with prescribed pilot perturbations. Maximum relative errors on the grids were 0.000678 and 0.002201 rounded up. These scale tests leave minimax success to the proof. The adaptive control sums 126 assignments and 18 leaves per bit value, with one or two shots and unused complement outcomes marginalized. It checks the Hellinger expansion and a predictable information charge numerically.

The separate `joint_control` uses both counts, $`n=40960`$, ten cells, one nine-site block per cell with $`a=1/5`$, 200 equal positive fillers and zeros elsewhere. Use the table in the converse with $`b=1`$ instead of its asymptotic block count. This is an admissible small prior with $`\varepsilon=a/4096`$. Measure four positions of the first cell in each pair once, using duration 320 or one calibrated direct observation. Other pairs contribute invariant multisets to the complement. Because bits are fresh, the five posterior bits factor given the full transcript. Encode only whether the first count in each shot is positive. Flipping even one cell bit changes a union by more than twice tolerance. Thus Bayes success is exact bit-string recovery and posterior disagreement is the same at both thresholds. The control integrates both counts and checks the squared-loss decomposition numerically.

| Device | Full failure | Five flags failure | Full disagreement | Five flags disagreement | Extra squared loss |
|---|---|---|---|---|---|
| Physical | 0.968563934 | 0.968632617 | 0.968749650 | 0.968749896 | $`6.43\cdot10^{-13}`$ |
| Direct | 0.968722118 | 0.968722118 | 0.968749857 | 0.968749858 | $`4.57\cdot10^{-15}`$ |

The high failure is intentional. This frozen low-budget policy illustrates an acquisition loss that changing the report barely affects. The two rows have different duration charges. Neither estimates the optimized comparison.

[Lean](Counts.lean) at `111dd67a3430daa2fea6be4eb29521560d651e14` proves finite score contraction through a common observation, the product version used for the second deletion, the anchor identity and the finite predictable quota inequality given its drift hypothesis. All four declarations print only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The statistical, physical and asymptotic proofs remain by hand.
