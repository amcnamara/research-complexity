# Independent projection test using the average over leaves

CHECK · `j20-check-projections` · 20 December 2026 · start `86f506536`

**Confirmed** for [VALUE](j20-value.md) at `25f91fea0`. There is one fixed additional TV allowance $`\delta\gt0`$ below one tenth for which no finite universal number of branches suffices in the announced-pair formula at the original operational price for TV $`2/5`$. The examples have a constant baseline and decoder-only observations. The obstruction covers redesigned channels and arbitrary joint decoders. It concerns support of a shared lottery in the formula. No claim about the total coin budget of block protocols or the case without observations follows.

I knew the title and assignment, [announced-pair criterion](../information-dec20/i20-check-subsets.md) at `445f7a961`, [relative-price obstruction](j20-check-relative.md) at `10b170b2e` and [recommendation smoothing](j20-check-recommendations.md) at `6e59cf7b2`. Before reading the proof I froze risks from unbounded growth of the proposed branch bound, posterior selection, hidden correlations, nonuniform truncation, tree rank and all-prior calibration. I replace the auxiliary success flag with conditional entropy of a selected string and compare a leaf trace directly to the root through three weighted tests.

## Uniform experiment and achievable price

The message precedes a fixed ordered pair of distinct announced positions. Bob receives independent observation rows. Score report TV after averaging coins and observations at every input word and pair. Use the prior-wise formula in the pin, with independent copies of the same channel inside each branch, conditional information charged in each branch, and unlimited independent randomness. All information here is in bits.

Take the pin's $`\epsilon=D^{-10}`$, $`\delta_D=\epsilon^2/D`$, $`L=D`$, $`K=D^{30}`$ and $`N=D^4`$. For any finite proposed $`k=k(D)`$ take a full binary tree with $`n\ge Dk`$ vertices and all leaves at equal depth. Quantize the matching sums and differences of independent standard normals with coordinate RMS error at most $`1/n`$ and conditional-mean reconstruction. Such a finite partition follows by bounding the second moment outside a compact interval, then meshing inside. Gaussian orthogonal invariance and disjoint edges ensure that each opposite pair of binned vectors has **exact** product law. Include the root sign. Use $`\pi`$ on the positive-probability finite indices and the eight nonplain projections $`I,R,\pm1,\pm2,\pm3`$ of the pin.

The observation selects type and block independently with probabilities $`q_i/N`$. It discloses an anchor and, on nonplain types, a list of sums modulo two of each $`W_\theta`$ with the field indexed by its projection. The target uses probabilities $`a_i/N`$ and asks for the corresponding anchor and where applicable a label and its field. The extra target-only type $F$ is never observed. All state fields range freely. At the calibrated $`b\in[.77,.78]`$ the total of typewise minimum masses is $`H=3/5+\epsilon^2/\sqrt D`$. Existence follows by continuity since the $`B,B`$ term tends uniformly to $`b^2`$ and all other available masses sum to $`o(1)`$.

In the .64 shared part fix a common index of marginal law $`\pi`$ by the branch. In the .36 remaining branch draw indices independently at the two sites. Each local record retains its index and one selected string, with information at most $L$ even given the observation, at every prior. The array gives the correct field and the anchor is available. Blocks and types are drawn at the observation frequencies. The overlap comparison therefore reduces to the labels.

* Against $B$, marginals suffice. In particular $`0.64b\lt1/2`$ and $`0.10b\lt1/2`$ cover the sign coefficients, and $`a_I a_B=q_Iq_B`$.
* At $`R,R`$ the supplied coefficients $`(.41,.09,.09,.41)`$ dominate $`(.4096,.064,.064,.01)`$ in units of $`\epsilon^2`$. Against a negative integer the independent part covers both signs since $`.64/100\lt.36/2`$. Against a positive integer each supplied sign cell is bounded by the integer label marginal and the smaller target coefficient multiplier is at least ten.
* Opposite integers give independent projected labels under either index rule. For negative integer sum the target costs at most .01 of the independent product label law times the supply type mass, covered by .36.
* Integer pairs of positive sum cost at most $`36\epsilon^2/D`$ in total. The nonplain pairs touching $I$ cost at most $`2D^{-15}(6\epsilon D^3+\epsilon)+D^{-30}\le15\epsilon^2/D^2`$. Their sum is below the extra amount in $H$ for large $D$.

This gives a universal upper bound $L$ on the operational price for the original tolerance. The obstruction below grants the larger cap $`L+1`$.

## Forcing an index without conditioning on success

Use the full-support prior of independent fair fields at each site. Draw two states independently within a common branch. Each record $U$ is generated without the observation given the state. The decoder can randomize jointly using both records and observations. Suppose the TV guarantee is $`2/5+2\delta_D`$.

1. Replace one site's record by a sample from its law conditional only on its observation and branch. The divergence cost is at most $`L+1`$. Every other anchor of that state is then independent uniform given the decoder's data. This remains true when it selects which other anchor to name. The binary event inequality $`D_{\rm Ber}(p\Vert q)\ge p\log_2(1/q)-1`$ bounds the original probability of correctly changing type or block by $`(L+2)/K`$. This is a probability bound before any thinning.

2. Lift the pointwise overlap sublaw in each state pair by accepting a proposed report with the ratio of retained to proposed mass, taking zero on nulls. Every retained letter is correct as a target report. Drop changes of observed type or block. The remaining mass in each observed type pair is at most the minimum of its target and supply masses. The sum of all deficits from those minima is at most
```math
\epsilon^2/\sqrt D+2\delta_D+2(L+2)/K=o(\epsilon^2).
```
The retained measure may depend strongly on the states. The next estimates apply to the original unthinned distribution conditional on types.

3. Within a branch write $`J_*=I(W,T;U)`$ with $T$ the $N$ independent block tables. Since these are conditionally independent given $W$, the sum of $`I(T_s;U\mid W)`$ is at most $`J_*`$. At types $B,I$ the observation given the selected block is independent of $W$ by the use of distinct independent fields at identity. Adding $W$ to the record bounds the observation information about $U$ by $`I(T_s;U\mid W)`$. At other types add $W$ to the observation to get the same bound plus $`I(W;U)`$. Therefore
```math
(q_B+q_I-1/N)J_*\le I(W,T;U\mid Y)\le L+1 .
```
In particular $`J_*\le L+o(L)`$. At any prescribed type replace the chosen table by a fresh one keeping $`U,W,s`$ and recompute that observation and its field checks. The average TV cost is at most $`\sqrt{(\ln 2)J_*/(2N)}`$ by Pinsker, independently of the type's rarity. One must apply this **after** dividing a deficit by the relevant type mass. It need not be small relative to $`\epsilon^2`$.

4. In $`I,B`$ the first record must recover a correct field with probability $`1-o(1)`$ since $`q_I q_B`$ dominates the deficit scale. With fresh tables that field and the observation array give a correct selected string. The fresh identity array and other site's data are independent of $`(W,U)`$ conditional on branch. Choosing deterministically, from the branch and $U$, the most probable index-value pair $`J,w`$ thus gives $`\Pr(W_J\ne w)=o(1)`$ averaged over branches. This choice can discard all independent randomization of the guess, even when the decoder chooses its index using the array.

**Keep the selected value even on failures.** Given the branch $b$ and record $U$, reorder the list to put $`W_J`$ first. Under a comparison law keep its actual conditional distribution and replace all remaining strings by independent uniform ones. The divergence cost including the branch is
```math
(|\Omega|-1)L-H(W\mid U,b)+H(W_J\mid U,b)= I(W;U\mid b)-L+H(W_J\mid U,b)=o(L).
```
The last entropy is at most $`1+L\Pr(W_J\ne w)`$ by recording success and sending a value only on failure. There is no factor depending on the number of indices. Under the comparison law any different projected group consists entirely of independent uniform strings. Every field for such a group stays uniform after presenting the whole fresh array, since conditional on that field the corresponding entries are independent uniform and disjoint from all other groups. This holds given $`U,b,W_J`$ and the second site's data. An adaptively selected different label is thus right with probability at most $`2^{-L}`$. Binary data processing gives $`o(1)`$ original probability of being correct and different for each fixed type pair. Restore the tables by step 3. This argument deals with both orientations of the decoder and does not charge a union over labels.

## The coupling and the tree

The two selected indices have law $M$ independent of the observed types. It is a mixture of at most $k$ products of two copies of a common distribution in each branch. Apply the deficit bound on $`I,B`$ and each $`j,-j`$, divide by the common available and target type mass and remove the correct-but-different events. The resulting sublaw of mass $`1-o(1)`$ is dominated both by the selected projection law and by the target projection law. This proves the marginal and opposite-pair TV assertions of (6). At $`R,R`$ charge the entire deficit to the two-plus cell and divide by $`\epsilon^2`$. This gives selected two-plus probability at least $`.4096-o(1)`$.

Lift each index independently to a Gaussian vector conditional on it. Multiply both sides of the lifted measure by the same one-site weight $`\min(1,\pi/M_1)`$ on positive atoms of the common marginal $`M_1`$. This deletes at most twice the marginal TV discrepancy. The remaining symmetric measure $`\lambda_0`$ has each marginal dominated by standard product Gaussian law $`\nu`$. It is still a nonnegative sum of at most $k$ products of equal finite measures. Thus the matrix
```math
C_{uv}=\int Z_u Z'_v\,d\lambda_0
```
is positive semidefinite of rank at most $k$, directly by outer products. Marginal domination and Cauchy give $`C\preceq I`$. In particular its trace on the leaves is at most $k$. Compare the normalized operator in [Calmon et al. v1, Theorem 1](https://arxiv.org/pdf/1704.00820v1#page=9). Only this finite matrix and a seminorm are needed here.

At the root $o$ the sign correlation is at least $`4(.4096)-1-o(1)`$ since each marginal positive mass is at most one half and total mass tends to one. For the seminorm $`\|f\|_*^2=\int f(Z)f(Z')d\lambda_0`$ the equal-factor decomposition gives triangle inequality and domination by the Gaussian quadratic norm. The squared Gaussian distance between root and sign is $`2-2\sqrt{2/\pi_{\rm circ}}\lt.41`$. It follows that
```math
\sqrt{C_{oo}}\ge\sqrt{.6384-o(1)}-\sqrt{.41},\qquad C_{oo}\gt .02
```
eventually.

Trim each of the six ordered projection tables to its product upper bound by proportional thinning of overloaded cells. Previous operations can only decrease positive excess. Total new loss is $`o(1)`$. Average with the transpose, preserving all bounds and domination by $`\lambda_0`$. Write $`\lambda_1`$ for this submeasure and $`\gamma=1-\lambda_1(\text{all})`$. The new diagonal $`d_v=\int Z_vZ'_v\,d\lambda_1`$ differs from $`C_{vv}`$ by at most $`\sqrt{3\gamma}`$ simultaneously in $v$, since the mixed second moment of the product is at most three by marginal domination and Gaussian fourth moments. Thus
```math
d_o\gt .01,\qquad \frac{1}{|\mathcal L|}\sum_{v\in\mathcal L}d_v\le \frac{2k}{n+1}+\sqrt{3\gamma}=o(1)
```
for the leaf set $`\mathcal L`$. This uses $`n\ge Dk`$. No rank or positivity of the trimmed matrix is assumed.

**A single weighted test per color.** Give an edge ending at depth $l$ weight $`w_e=2^{-l}`$. On each matching take the sum of $`w_e\bar A_e(Z)\bar B_e(Z')`$ over its edges, using the two reconstructions from the bins. Under the product projection law this test has mean zero and second moment at most $`\sum_e w_e^2\le\sum_{l\ge1}2^{-l}=1`$ by independence and conditional averaging. The projected sublaw is dominated by this product. Integrating the test against the missing mass costs at most $`\sqrt\gamma`$ by Cauchy. Replacing the two binned factors by the true normals in the integral costs at most $`2/n`$ per edge before weighting, using marginal domination. The total of the weights is the height $h$ of the tree. Symmetry gives the identity $`\int A_e B'_e\,d\lambda_1=(d_u-d_v)/2`$ for parent $u$ and child $v$. Therefore
```math
\left|d_o-\frac1{|\mathcal L|}\sum_{v\in\mathcal L}d_v\right|=\left|\sum_{e=(u,v)}w_e(d_u-d_v)\right|\le 6\sqrt{\gamma}+4h/n=o(1).
```
Internal terms cancel since each weight splits equally between the two children. This contradicts the leaf and root bounds. The test uses joint domination on the whole matching. Separate coordinate bounds would leave a height-dependent loss.

Every small quantity above is uniform in the proposed $`k(D)`$. If arbitrarily large $D$ admitted a universal finite bound at extra error $`\delta_D`$, choose that bound first and then the tree for each such $D$. The contradiction applies along the sequence. Thus one may fix a sufficiently large $D$ before varying $k$. The lower test allowed an extra bit beyond the attainable price bound and twice the stated extra TV, absorbing arbitrarily small further slacks.

## Controls

[Python](j20-check-projections.py) verifies the entropy comparison on all 255 nonempty flat posteriors on three bits, including 193 with imperfect best guess. It checks 1,020 nonselected marginal probabilities, omitted type budgets and weighted trees through 32,768 leaves. A symmetric product of mass .9 with normalized marginal $`(.55,.45)`$ has dominated marginals relative to uniform. Trimming just its first diagonal cell to $`1/4`$ removes $`89/4000`$ and makes its determinant negative. This would defeat an argument reusing positive semidefiniteness after trimming. Entropy checks use floating logarithms and all other controls use exact arithmetic.

[Lean](j20-check-projections.lean) verifies the dominated test and trace perturbation bounds with standard axioms at trust zero. The parent diagnostics and six declarations passed. The prior formula, conditional entropy, Gaussian and asymptotic reasoning remain hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-projections.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-projections.lean)
```
