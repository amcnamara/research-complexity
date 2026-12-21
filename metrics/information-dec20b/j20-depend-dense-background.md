# Weak triple prices under dense quadratic interactions

DEPEND · j20-depend-dense-background · 21 December 2026 UTC · start `bc7e7a37f`. Hand proof, with partial Lean and finite checks. Independent review and priority open.

## Whole-word simulation

Let $`n=3m`$ and $F$ be a partition into triples. The word consists of signs. Put

```math
 P(x)\propto\exp(A(x)+D(x)),\qquad  A(x)=\sum_{1\le |S|\le2}a_S\prod_{i\in S}x_i,\qquad  D(x)=\rho\sum_{e\in F}\epsilon_e\prod_{i\in e}x_i ,
```

where $`\epsilon_e=\pm1`$ and $`\rho\gt 0`$. Use natural logs. For a known target, a randomized encoder selects one of $M$ labels. A decoder with independent private randomness samples from the indicated visible quadratic Gibbs law, allowing arbitrary fields and all pair interactions, or a limit of such laws. Charge $`\lceil\log_2 M\rceil`$ bits for the index. The list, weights and computation are free. There is no shared seed, side information or hidden site in a component. Error is total variation of the entire resulting word law $Q$ from $P$.

Define

```math
 W=\sum_S |a_S|,\qquad w_e=\sum_{S:S\cap e\ne\varnothing}|a_S|,\qquad  H=\sum_{e\in F} e^{-2w_e},\qquad b=\tanh \rho.
```

**If $`W=O(n)`$, $`\rho\to0`$ and $`n\rho^2\to\infty`$, the optimal log count is $`\Theta(n\rho)`$ at every fixed TV tolerance in $`(0,1)`$, including $`1/8`$.** This covers bounded absolute row sums and bounded fields, with no uniqueness or mixing condition. The upper bound holds for arbitrary $A$. The linear order of the total background bound is sharp for a guarantee over all backgrounds. Every superlinear allowance admits examples with zero fields, pair magnitudes at most one and cost $`o(n\rho)`$ at fixed TV.

More precisely for $`0\lt b\le1/8`$ the overlap satisfies

```math
 \ln M\le H b/32\quad\Longrightarrow\quad  1-\mathrm{TV}(P,Q)\le e^{-H/16}+2e^{-H b^2/2048}. \qquad (1)
```

We have $`\sum_e w_e\le2W`$, so Jensen gives $`H\ge m e^{-4W/m}`$. For independent copies on disjoint coordinates, these background weights and $H$ add. Lists multiply and independent sampling adds at most the sum of the TV errors. The converse (1) already allows a single joint decoder with edges across the copies for the common magnitude $`\rho`$.

The initial prediction used [the sparse-background estimate](j20-depend-sparse-weak.md) at `f318767b7`. Its four-copy cancellation can leave same-pattern interactions between retained blocks. I expected stability and considered a cheap hidden phase mixture as falsifier. A more direct observation removes the background and preserves quadratic competition. The growing-weight counterexample below tests the limit of that transfer.

## Removing the background on both sides

For each nonzero background term $S$, independently propose a mark with probability $`1-e^{-2|a_S|}`$. Retain it only when $`a_S\prod_{i\in S}x_i\gt 0`$. Report the retained set $K$ and reveal **every** bit of every triple touched by $K$. Keep the other triples free. Discard all information about proposed marks that failed the sign test.

For any possible record $z$ with the prescribed values $v$ on the union $U$ of touched triples, the observation kernel is

```math
 B(z\mid x)=\mathbf1_{\{x_U=v\}}\,e^{-W-A(x)}        \prod_{S\in K}(e^{2|a_S|}-1). \qquad (2)
```

Indeed the probability of no retained mark on a term is $`\exp(-|a_S|-a_S\prod_{i\in S}x_i)`$, whether or not it is satisfied. Replacing this probability by the mark probability multiplies it by $`e^{2|a_S|}-1`$ on a satisfied term. All marked terms are satisfied throughout the indicated section. Only possible records enter (2).

Apply the **same kernel** to the target and to every competitor and keep the word together with the record. This preserves TV exactly, since summing the common conditional probabilities over records gives one for each word. The target given $z$ reduces to $`e^D`$ on the section. The free triples are independent with parity bias $b$ after orienting signs by flips. Under a positive quadratic competitor with score $C$, the conditional score is $`C-A`$ on this same section, still quadratic even if its couplings are unbounded. For a limit law take positive approximants on each record of positive limiting mass. Posterior reweighting of a mixture leaves at most $M$ components. Null records on either side contribute zero overlap. This auxiliary observation is used only for the converse and is never sent to the decoder.

### How many free triples survive

Let $`Y_e`$ indicate that no mark was even proposed on a term incident to $e$. The number $R$ of free triples is at least $`\sum_e Y_e`$, with $`\mathbb E Y_e=e^{-2w_e}`$. The indicators need not be independent. Each independent proposal enters at most two of them. This is the read-two setting of [Gavinsky, Lovett, Saks and Srinivasan, Theorem 1.1](https://arxiv.org/pdf/1205.1478#page=2).

Here is a direct check of the constants. For nonnegative functions $`f_e`$ of the corresponding incident proposals,

```math
 \mathbb E\prod_e f_e\le \prod_e(\mathbb E f_e^2)^{1/2}.
```

Integrate one independent coordinate at a time. It occurs in at most two factors, so apply Cauchy to those two, padding with a constant if needed. Each affected factor becomes its root mean square in that coordinate. Repeating integrates its square over all its coordinates. Taking $`f_e=e^{-Y_e/2}`$ gives

```math
 \Pr(R\lt H/2)\le e^{H/4}  \prod_e (1-(1-e^{-1})\mathbb E Y_e)^{1/2}  \le e^{-H/16}.
```

The last step uses $`e^{-1}\le3/8`$. This argument never conditions the unseen proposals into the target section.

### Pricing the conditional tests

By [the product overlap estimate (3)](j20-depend-sparse-weak.md#from-one-component-to-a-product-target) at `f318767b7`, a product of $r$ uniform-within-parity triples of bias $`b\le1/8`$ has overlap at most $`\exp(-rb^2/1024)`$ with any mixture of at most $`\exp(rb/16)`$ visible quadratic components, including arbitrary cross edges. On every record with $`R\ge H/2`$ this applies under the premise of (1). If the two record masses are $`p,q`$ and the conditional densities are $`u,v`$, then $`\min(pu,qv)\le(p+q)\min(u,v)`$. Summing over good records thus costs at most twice the conditional bound. Bad records cost at most their target mass. This proves (1) without a uniform lower bound on the probability of any single record.

## A list bound with no background assumption

Instead mark each **cubic** term independently when satisfied with probability $`p=1-e^{-2\rho}`$. Report retained terms and the exact values on their triples. The conditional target is now the background $`e^A`$ pinned to those values, by the same calculation as (2). Denote this new kernel by $`J(z\mid x)`$, its record distribution by $`\pi`$ and the conditional word law by $`Q_z`$.

Draw $M$ iid records from $`\pi`$ to form a fixed list and use uniform index weights. With $`\widehat Q`$ the resulting mixture, variance followed by Cauchy gives

```math
 4M\big(\mathbb E\,\mathrm{TV}(\widehat Q,P)\big)^2  \le \sum_{x,z}\pi(z) Q_z(x)^2/P(x)-1  =\sum_{x,z} Q_z(x)J(z\mid x)-1  \le (1+4p)^m-1 . \qquad (3)
```

Indeed $P$ is the mean mixture. The square of its sampled TV is bounded by a quarter of chi-square divergence to $P$, whose expectation uses the sum of the coordinate variances divided by $M$. In the last step each term has one blank report with likelihood at most one or four possible satisfied assignments with likelihood at most $p$ each. Sum the suprema over all records. All uses of $`Q_z`$ omit null records. Taking $`M=\lceil e^{10m\rho}\rceil`$ gives expected error at most $`e^{-m\rho}/2`$. Some fixed list achieves this error. The construction never transmits a separate list of locations. The proof avoids even a lower bound on singleton conditional probabilities.

## Why a superlinear allowance can fail

Let an arbitrary budget $`W_n`$ satisfy $`W_n/n\to\infty`$. Take integers $`k\to\infty`$ with $`k\le m/2`$ and $`4mk\le W_n`$. Partition the $m$ triples into groups of sizes $d$ between $k$ and $`2k`$ by distributing the remainder. Set every cubic sign negative. Write $`(x_i,y_i,z_i)`$ for triple $i$. Within each group take the complete graph with unit ferromagnetic interactions on the $`2d`$ signed variables $`x_i,-y_i`$. In original coordinates the pair magnitudes are one. All other background terms including fields vanish. The total weight is at most $`4mk`$.

Let $`I_i`$ indicate $`(x_i,y_i,z_i)=(-1,-1,-1)`$. Expanding the indicator shows

```math
 -\rho x_i y_i z_i-8\rho I_i  =\rho(-1+x_i+y_i+z_i-x_iy_i-x_iz_i-y_iz_i).
```

Define the quadratic score $`C=A+D-8\rho\sum_i I_i`$. Interpolate to the target by the scores $`C+t\sum_i I_i`$ for $`0\le t\le8\rho`$, and let $`Z_t`$ be the normalizer.

Throughout this interpolation each $`I_i`$ has probability at most $`e^{-k}`$ for all large $n$. To see this, the groups remain independent. Within one group, $`I_i=1`$ forces disagreement among the $`2d`$ signed variables, so at least $`2d-1`$ edges disagree. The loss from the maximum background score is at least $`2(2d-1)`$. The perturbation per triple, $`-\rho x_i y_i z_i-(8\rho-t)I_i`$, lies between $`-7\rho`$ and $`\rho`$. Comparing the at most $`2^{3d}`$ words to a single aligned word gives the bound

```math
 2^{3d} e^{-4d+2+8\rho d}\le e^{-d}
```

eventually because $`\rho\to0`$ and $`k\to\infty`$. In particular the log normalizer difference is at most $`8m\rho e^{-k}`$ by integrating its derivative.

For a target word mark each occurrence of $`I_i=1`$ independently with probability $`1-e^{-8\rho}`$. Report the set $K$ of marked indices. The posterior word law is $`e^C`$ normalized under the pins $`I_i=1`$ for $`i\in K`$. This follows by cancelling the unmarked factors as before. With $`Q_K`$ this posterior, on its support

```math
 \ln(Q_K(x)/P(x))  \le \ln Z_{8\rho}-\ln Z_0-\ln\Pr_C(I_i=1\text{ for all }i\in K)  \le 8m\rho e^{-k}+c k |K|
```

for an absolute constant $c$. Indeed each site under $C$ has absolute incident pair weight plus absolute field at most $`4k+3\rho`$. Its full conditional probability of either value is at least $`\tfrac12 e^{-2(4k+3\rho)}`$. The same floor holds after partial conditioning, so multiply it over at most $`3|K|`$ pins. Meanwhile $`\mathbb E|K|\le8m\rho e^{-k}`$.

Fix TV tolerance $`\delta\gt 0`$. The nonnegative right side of the density bound exceeds $`\tau=16m\rho e^{-k}(1+ck)/\delta`$ with probability at most $`\delta/2`$. Apply [Cuff, Corollary VII.2, equation (106)](https://arxiv.org/pdf/1208.4415#page=16) to the channel from $K$ to $`Q_K`$. The expected TV of a list of $M$ iid entries is at most this tail plus $`\tfrac12\sqrt{e^\tau/M}`$. Thus $`M=\lceil e^\tau/\delta^2\rceil`$ suffices. Since $`m\rho\to\infty`$, this yields log count $`o(n\rho)`$, for every diverging ratio $`W_n/n`$. The example concerns the worst-case guarantee. It does not assert that all heavy backgrounds are cheap.

## Relation to prior results and checks

[Edwards and Sokal](https://doi.org/10.1103/PhysRevD.38.2009) introduced a general bond representation. [De Candia, Cataudella and Coniglio, after equation (3)](https://arxiv.org/pdf/cond-mat/9812107#page=2) give the same satisfied-edge marking rule for signed Ising couplings of common magnitude. The elementary extension to varying coefficients and unary terms is (2). The additional operation here is to retain the pins, apply **one common observation to both laws**, and account for the resulting posterior label count at fixed TV. Neither a simulation of the target alone nor concentration alone gives that comparison. Cuff supplies the random-list bound in the counterexample. The explicit estimate (3) controls its own list directly. The sparse predecessor supplies the product converse, so no separate claim of independent verification for that step is made. No assertion about efficient construction of the list or literature priority follows.

The [exact replay](j20-depend-dense-background.py) tests common-kernel posteriors for both signs and a dense rival across 11664 word and record pairs. It also tests read-two survival, the list estimate on 250 records and the adverse group on 1880 words containing at least one rare corner. The [Lean checks](j20-depend-dense-background.lean) cover mark cancellation, section overlap, a binary Cauchy step, Bayes balance and the rare-corner expansion. The general probability argument and asymptotics are handwritten. Independent review open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-dense-background.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-dense-background.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
