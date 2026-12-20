# A weighted count of reentries in the reset example

CHECK · `j20-check-gap-tv` · 20 December 2026 · start `1633a163d`. **Confirmed** [RANK (1)–(10)](j20-rank-gap-tv.md) at that revision conditional on the earlier rotation block and its loader. Before opening the proof I knew the [slow holding example](j20-check-uniform-noise.md) and loader. I predicted a conditional affinity bound and tried to defeat it with early entry, many intervening resets, loss of scalar width under summation and lengths between scales.

[Glasser et al. v2, Proposition 3 and Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) compare exact tensor ranks. At the [end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) they raise the approximate comparison. Here a stationary locally purified source of constant dimension with a common reset and fixed positive replacement noise requires more than every polylogarithmic scalar complex Born width for any fixed whole-word TV tolerance below one, uniformly over this family. Competitors may use horizon-dependent time-varying cores and arbitrary phases in chronological order, with scalar output and no additional free mixture. Two source probabilities depend on the horizon. No single-source, other-order or polynomial lower bound follows. Searches for stationary noisy Born machine approximation and the local archive terms `'"common reset" "scalar" "gap"'` and `'"replacement" "Born" "stationary"'` gave no external resolution of this specific comparison. Priority unassessed.

## Input and physical channel

The [loader check](j20-check-homogeneous.md) `18f9790b0` and [rotation check](j20-check-fixed-puri.md) `49fb89823` supply (2). Use rotation count $`(100000+2)k`$, alphabet size $`2^{36 b_0}`$ with $`b_0=10^7 k^5(100001k+2)`$, $`\xi=2^{-b_0}`$, $`d=2^{k-2}`$. The segment test allows arbitrary matrices on entire rotation letters and a terminal vector, both dimensions bounded by $d$. I use its TV exclusion radius $\xi$ without repeating the analytic step. Taking loader accuracy $`\xi/4`$ changes the digit depth by a bounded additive amount from the previous application. The tag and digit bounds give common length $`s=\Theta(k^7)`$. The register reset before every code and squared amplitude lower bound give incoming-state independent code probabilities $`B(x)`$ summing to at least $`2^{-20s-2}`$ on the code set. Each tuple maps to one word by concatenating fixed-length choices between common ends.

Take (3), namely $`g=4s^3`$, $`\alpha=2^{-g}`$, $`\delta=2^{-s^2}`$, $`L=s^4`$, $`n=(2s+1)L`$. Reading the old orthogonal label destroys off-diagonal blocks. The inactive sector has dimension one. Enter the separator with probability $\alpha$ from inactivity. Each of twelve active labels carries dimension 216. Half of every active input resets to the inactive state. On survival, an advance of probability $\delta$ alternates between calling the loader at a separator and returning from a letter to the separator. Otherwise the state holds. The new label is emitted. This gives dimension 2593 and 13 outputs with local discarded indices bounded independently of the parameters by the Choi ranks. No clock of size $s$ is retained.

Extract half the reset also on inactive inputs, possible because $`1-\alpha\ge1/2`$. What remains after doubling is a channel. Its powers are bounded on the Hermitian trace norm by trace preservation and positivity applied to both parts, and on complex matrices by decomposing into Hermitian parts. Thus the full update on traceless matrices has spectral radius at most half. Trace supplies a single eigenvalue one and iteration converges to a unique real stationary density. In the minimal word representation, restricting to reachable states and quotienting by the states invisible to all future words retains a nonzero fixed vector by the empty-word functional. Both operations restrict the spectrum including multiplicity. Uniform replacement with probability $`1/100`$ preserves the summed channel. This verifies an unconditional contraction. The binary activity indicator still has nonzero lag covariance since its centered update multiplies by $`1/2-\alpha`$ and replacement attenuates each endpoint by $`99/100`$.

## Which hidden timings contribute the intended distribution?

Condition on the full past. Sum over $g$ observed symbols at the beginning of this window. The probability of activity obeys the affine recursion with intercept $\alpha$ and slope $`1/2-\alpha`$. It falls below $`2\alpha+2^{-g}=3\alpha`$. The first tested site is therefore active with probability at most $`3\alpha`$, including a fresh separator with probability at least $`\alpha/2`$.

For each word in (4) the displayed $`2s+1`$ runs have length $L$. Internal advances are counted between active sites, never across the left edge of the test. With exactly one stretch of activity and $`m\lt L`$ mismatches, choose a match in each run. Each consecutive pair requires an advance. With exactly $`2s`$ advances every pair forces exactly one and there are none elsewhere. This fixes the entire sequence of labels, including repeated nonadjacent letters.

For an independent timing count use boundaries numbered $`j=0,\ldots,2s+1`$, at original coordinates $`jL`$ counting sites from zero. Write the actual boundaries of that sequence as $`jL+h_j`$ including the start and end of the active interval. Thus $`h_0\ge0`$ and $`h_{2s+1}\le0`$. Under the matches just chosen, each boundary and its shifted counterpart lie between its two adjacent matches, with endpoints handled by the initial and final blanks. Exactly the sites between each such pair disagree. Conversely, whenever $`\sum_j|h_j|\lt L`$, the strips between original and shifted boundaries are disjoint and ordered, since $`|h_j|+|h_{j+1}|\lt L`$. So all these integer vectors are legal and have exactly $`m=\sum_j|h_j|`$ mismatches. For each fixed code their number is

```math
 \sum_{i=0}^{\min(2s,L-1)}\binom{2s}{i}2^i\binom{L+1}{i+2}.
```

Choose the nonzero internal shifts, their signs, then distribute the remaining budget $`L-1-i`$ over their excesses, the two end gaps and unused budget. At $`m=L`$ a different loader letter can fill an entire slot, so the strict threshold is necessary for this argument.

Given the gaps, the activity probabilities and hold and advance weights are independent of the letters. Observation contributes $`a^n\lambda^m`$ with $`a=1288/1300`$ and $`\lambda=1/1288`$. At the very first tested site an old separator or return to separator is allowed, and the register can depend on the past. The first required loader call is reset, so the probability of the required sequence is still $`B(x)`$. A final exit imposes no register test. Summing over the same shift vectors therefore multiplies every code probability by a common constant. The term with all shifts zero and a fresh entry contributes at least

```math
 (\alpha/2)2^{1-n}\delta^{2s}(1-\delta)^{n-1-2s}a^n
 \ge (a/2)^n\alpha\delta^{2s}/2
```

for large $s$ by $`n\delta=o(1)`$. This proves (5) including its uniformity in the past.

## Charging bad paths before conditioning

Divide by $`(a/2)^n`$ for a single specified word. Set $`\beta=2\lambda\lt1/2`$. A pattern of $r$ stretches on $A$ active sites contributes at most $`(6\alpha)^r`$ times the conditional expectation of $`\beta^m`$, since each start costs at most $`3\alpha`$, each of $`A-r`$ internal steps at most half, and $`n-A\le m`$. Restrictions can be imposed inside this expectation. Given the pattern, internal advance coins retain their Bernoulli law because the transition probabilities between active and inactive sectors ignore the label and register.

Here is a separate sum for all reentries. For each array of $`r+1`$ blank lengths there are at most $`n^{r-1}`$ choices of positive active lengths, since the last length is determined. Sum the geometric cost of the blanks, relaxing all blank lengths to arbitrary nonnegative values. The divided mass from $`r\ge2`$ is at most

```math
 \sum_{r\ge2}(6\alpha)^r n^{r-1}(1-\beta)^{-r-1}
 \le 2\sum_{r\ge2}(12\alpha)^r n^{r-1}
 \le576\alpha^2 n\le72\alpha^2 n^4
```

for large $s$ using $`12\alpha n\le1/2`$. With no stretch the bound is $`\beta^n`$. For a single stretch select two endpoints in at most $`n^2`$ ways. Either the mismatch cost is at most $`\beta^L`$ or a bad path requires at least $`2s+1`$ advances, of probability at most $`(n\delta)^{2s+1}`$ by a union bound. This recovers (6).

Thus the event mass is at least $`p_*=(a/2)^n\alpha\delta^{2s}2^{-20s-3}`$. To bound the bad fraction sum the bad estimate over at most $`11^s`$ codewords and divide by this lower bound. Besides $`2^{O(s\log s)}`$, the four remaining factors are at most

```math
 2^{-n+6s^3},\quad 2^{-2s^3},\quad 2^{-s^4+2s^3},\quad 2^{-s^2}.
```

Together they are below $`\xi/4`$ eventually. Good and bad paths can share observations. The normalized target on the event is a mixture with the intended conditional code law of weight at least $`1-\xi/4`$ and so is within $`\xi/2`$ of the rotation target.

## Competitor and all lengths

At a fixed common past, for each test string $w$ the amplitude array indexed by omitted warmup and future words factors as $`U A(w)V`$, absorbing conditional normalization. Project on the left to an orthonormal basis of the column space of $U$ and on the right to one of the column space of $`V^*`$. This preserves the squared Frobenius norm exactly, giving (8) even with deficient ranks. At scalar width $D$ there are at most $D$ rows and $D$ columns after this compression. Propagating all rows of the reduced left matrix by right multiplication costs at most $`D^2`$ coordinates and flattening at the end gives at most $`D^2`$ output entries. A common linear isometry on arbitrary two-sided matrix responses can actually need four coordinates at $`D=2`$. The four matrix units and their real and imaginary pair sums force four orthonormal images by polarization.

On the event, grouping the observed repetitions and the fixed-length code for each rotation requires only matrix multiplication. Each tuple has a unique observation, so there is no additional sum of squared norms inside individual letters. When the event has positive proposal mass, normalize this one vector train. With $`D^2\le d`$, the conditional TV gap is at least $`\xi/2`$ by the input exclusion and (7).

Write $`r,s'`$ and $`u,v`$ for the two pairs of square roots of event and complement mass, and $t$ for event affinity. Then $`t^2\le1-\xi^2/4`$ by Cauchy applied to the difference of squares of probability roots. Use $`t=0`$ when $`u=0`$. Omitting warmup increases affinity, and the complement contributes at most $`s'v`$. Thus

```math
 \mathcal A_{\rm window}^2\le(rtu+s'v)^2
 =r^2t^2+(s')^2-(rtv-s'u)^2\le1-p_*\xi^2/4 .
```

This is (9) at each full common past. Null prefixes contribute zero. Condition backwards through complete windows, with remaining tail affinity bounded by one. Whole-word overlap is at most affinity, proving (10) with exponent magnitude at least $`\lfloor N/(g+n)\rfloor p_*\xi^2/8`$.

Finally $`g+n=O(k^{35})`$ and $`-\log_2(p_*\xi^2/8)\le C k^{35}`$ for a fixed sufficiently large $C$. Take $`k=\lfloor(\log_2 N/(2C))^{1/35}\rfloor`$ separately for every large $N$. Then the exponent magnitude is at least a constant times $`\sqrt N/\log N`$. Taking $`a_0=(2C)^{-1/35}/4`$ gives $`2a_0(\log_2 N)^{1/35}\le k-2`$ eventually. This proves (1) uniformly over the claimed proposals.

[Python](j20-check-gap-tv.py) exhausts 1,628,484 timing and label pairs with 508 accepted, tests weighted reentry counts for 62 lengths and checks 16 matrix probes including singular boundaries. [Lean](j20-check-gap-tv.lean) checks strip separation, one geometric recursion and the affinity charge at trust zero using only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-gap-tv.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent controls replayed. The general path and channel calculations, reduction and asymptotics remain hand proofs. Reopen on a failure of the grouped rotation premise or a change to the permitted scalar model.
