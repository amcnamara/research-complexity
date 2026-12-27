# CHECK of the pair construction

**Verdict and scope.** Confirmed for the statement on `sb-check-pairs`. I checked the [parent result](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-short-input.json), [proof](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md), [transfer](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/transfer.md) and the remaining five files of `sb-short-input` at `9d20bcc38cae2f78083b45fe3da375358b599753`. I read those eight files with `git show` and matched the pin digests. Only this source set supplies the claim under review. For each sufficiently large power of two $N$, one balanced public coloring works for the whole task. The cover weight is $N$, the three private lengths are at most $`N^8`$, the separate codes use nine bits with pointwise error at most $`1/3`$ and one exact bit respectively, and the exact second budget is optimal. There is a chain with $`p=9,q=N`$. Every chain at the stated error has

```math
p\gt N/2^{16}\quad\text{or}\quad q\gt N/2^{21}.
```

The maps have the forms $`D_1(\alpha(x),y,i)`$, $`D_2(\beta(x,y),i)`$ and $`D(B(A(x),y),i)`$. They receive only the displayed arguments and public coins drawn independently after the legal triple is fixed. Lengths include all control. Public descriptions and local work are free. In particular there is no bound here on the size of the public coloring table. This verdict leaves the optional refinements and other controls in the parent outside the claim.

**Prior exposure.** The adverse test and exposure were frozen before receiving the pin. This session reviewed ten earlier statements in the same run, from the opening and public coins through the polynomial gate and linear restriction. I already knew the restriction probes, a residual comparison with a maximum over messages and a planted block comparison at these thresholds. I had also seen related program material and searches. This is an informed replication. The new tests concern the simultaneous law for all ordered pair labels, leakage across overlapping views and the precise private sizes. The block argument below reuses the idea from the earlier review and derives it here from the definitions.

## Gate, weight and size

Put $`s=N/4096`$, $`k=N^2`$, $`J=[N]^2`$, $`F=\mathbb F_2^{10N}`$ and $`E(A)=\{(r,t)\in A^2:r\ne t\}`$. Write $`R_{j,v,l}=R(e_{v,l})_j`$ and $`D_j=(R_{j,v,j})_{v\in[k]}`$. The required colors are $`c(D_j)=[j\in E(S)]`$. A loop such as $`(1,1)`$ never belongs to $`E(G)`$. It supplies a pivot for the normal of $`H_{u,G}`$ even when $`G=[N]`$. The unit $`e_{v,j}`$ belongs to this hyperplane precisely if $`v\ne u`$ or $`j\in E(G)`$. Thus all requested tuples can be read from a true restriction. For an unrequested label the ambient row may be changed by the normal times any block, allowing a change to that diagonal at slot $u$ while preserving the restriction. Color constraints on completions are addressed below.

The observer checks that all tuples it reads for $`j\in E(G)`$ have color zero. On a true proposal the check passes exactly if $`E(S)\cap E(G)=E(S\cap G)=\varnothing`$. Two common elements would supply both ordered pairs. Legality requires $`i\in S\cap G`$, supplying a common element, so passing means a singleton. On a false proposal the stipulated answer is zero even if every color read by the observer passes.

For the first code, use nine independent pairs of a uniform ambient vector $z$ and a uniform dual functional $`\lambda`$ on the binary output space. The supplier sends $`\lambda(Rz)`$ each time. Compare to $`\lambda(Wz)`$ only on the hyperplane. A true proposal survives. For a difference of rank $`r\ge1`$ on the hyperplane the rejection probability per pair is

```math
\frac12(1-2^{-r})\frac12\ge\frac18.
```

The factors are domain membership, a nonzero value conditional on membership, and detection by the functional. Return $`V_i`$ only on survival and a passing color check, otherwise zero. Even a forged passing check has error at most $`(7/8)^9=40353607/134217728\lt1/3`$. A chain sends the entire table or the zero table under the same rule. For the exact second code, the sender knows both inputs and sends the sole relevant bit on a true singleton and zero otherwise. Holding that reader fixed and varying its table bit forces at least one bit.

For the fractional cover take one compatible supplier for each cyclic interval of length $s$ and mark its incidence with the starting position. Balance and disjoint diagonal entries ensure compatibility. A complete rectangle inside the incidence relation cannot contain two marks. Both directed cyclic distances would be at most $`s-1`$, whereas their sum is $N$. Summing the covering constraints on the marks gives weight at least $N$. One rectangle per position suffices.

With $`M=|J|=N^2`$ there are $`kM=N^4`$ input bits for the linear map and $`10NM=10N^3`$ output bits. Each of the $M$ disjoint tuples cuts the number of maps in half at fixed $S$. Every proposal is a map from a space of dimension $`N^4-1`$. The exact alphabet counts give

```math
\begin{aligned}
\log_2|X| &= \log_2\binom Ns + 10N^7-N^2,\\[0pt]
\log_2|Y| &= 2\log_2 N+2N+10N^3(N^4-1),\\[0pt]
\log_2|Z| &= \log_2 N.
\end{aligned}
```

Each fits $`N^8`$ eventually, including rounding up. All $`2^N`$ observer sets remain possible.

## A common residual for all changed labels

Fix $S$ and, for each slot $v$, a possibly different set $`G_v`$ with $`|G_v\cap S|\le1`$. Write $`D=E(S)`$ and $`L=|F|`$. Every label in $D$ lies outside every $`E(G_v)`$. Impose color zero outside $D$ and an arbitrary pattern of colors on $D$. Make the substitution

```math
R_{j,v,l} =
\begin{cases}
 C_{j,v,l}+[l\notin E(G_v)]t_{j,v} & j\in D,\\[0pt]
 C_{j,v,l} & j\notin D .
\end{cases}
```

Here $C$ has zero diagonal **values** on $D$ and color zero on every other diagonal. Each $`t_j`$ ranges over its prescribed color fiber. The inverse reads all the changed diagonals then subtracts their shifts. For fixed tuples the off-diagonal entries undergo a bijective translation, including those indexed by reversed pairs. For each admissible selection of the tuples the number of residuals is

```math
L^{kM(M-1)}(L^k/2)^{M-|D|}.
```

Multiplication by $`(L^k/2)^{|D|}`$ gives the same total for every pattern. Thus a uniform compatible array comes from a common uniform residual and independent uniform tuples in their fibers. For a single changed label this also justifies the reciprocal count and normalization at the end of the pinned proof, using the current colors of the other labels.

In the view for slot $u$ the term containing $`t_{j,u}`$ for each changed output is

```math
\left(\sum_{l\notin E(G_u)}z_{u,l}\right)t_{j,u}=0
\qquad (z\in H_{u,G_u}).
```

The entire restricted map ignores these entries at fixed residual. This applies to overlapping sets and repeated labels. It concerns one set for each slot. At the **same** slot, two distinct normals give hyperplanes whose sum is the ambient space. The two restrictions together determine the map. A test allowed to inspect both could therefore defeat this step. The sampling order below uses exactly one.

[PairLaw.lean](PairLaw.lean) proves the constrained equivalence `split`, the equality of normalized finite averages `uniform`, and equality of every output on the hyperplane across different diagonal predicates `sameView`. In the last lemma the values agree off the tested slot. The lemmas allow arbitrary predicates on the unchanged labels.

## A direct score comparison

The parent uses Boolean list membership. I checked a version with the actual prediction scores on the grid $`\mathcal B=\{0,1,\ldots,2^N\}/2^N`$. This avoids choosing a list threshold in the replication.

### A single coloring

On $`F^k`$ consider every function

```math
B(t)=\max_m\frac1k\sum_{u=1}^k b_{u,m}(t_{-u}),
\qquad b_{u,m}:F^{k-1}\to\mathcal B ,
```

using up to $`2^N`$ messages, padded by repetition. The grid count bounds the number by $`(2^N+1)^{k2^N L^{k-1}}`$. Assign independent fair signs $`\sigma_t`$ to all $`d=L^k`$ tuples. Conditional on exact balance, the difference of the two conditional means of $B$ equals

```math
\frac1d\sum_t \sigma_t(2B(t)-1)
```

up to sign. Before conditioning, for any fixed $B$ the probability that this last expression has magnitude above $`\epsilon=2^{-2N}`$ is at most $`2\exp(-d\epsilon^2/2)`$. Indeed the moment generating function of each summand before division is bounded by $`\cosh a\le\exp(a^2/2)`$ at parameter $a$, by the power series. Multiply these bounds and apply the exponential tail inequality at $`\pm\epsilon`$. Exact balance has probability at least $`1/(d+1)`$ since the central binomial probability is largest. The union bound after conditioning is therefore at most

```math
2(d+1)(2^N+1)^{k2^N L^{k-1}}\exp(-d\epsilon^2/2)=o(1).
```

Indeed $`\epsilon^2 L=2^{6N}`$ dominates $`k2^N\ln(2^N+1)`$. Fix one good balanced coloring. A protocol designed with full knowledge of it still selects functions in the counted class. The count already includes every possible choice of the residual, tests and auxiliary parameters through their induced functions.

### From one sample per slot to a public reference

For fixed $S$, let $`\nu`$ be any law of $G$ supported on at most one hit. Write $`R_S`$ for a uniform compatible array and $`R^0`$ for a uniform array with every color zero, independent of $S$. For any functions $`T_{u,m,G}`$ of a single restriction with values in $`\mathcal B`$, define

```math
\mu_m(R)=\frac1k\sum_u \mathbb E_{G\sim\nu}T_{u,m,G}(R|_{H_{u,G}}).
```

The tests may also use fixed $S$. Independently of the array, draw one independent $`G_u\sim\nu`$ per slot and let $`\widehat\mu_m`$ use these samples instead of the expectations. For $`2^p\le2^N`$ messages we obtain

```math
\begin{aligned}
\mathbb E\max_m\mu_m(R_S)
&\le \mathbb E\max_m\widehat\mu_m(R_S)\\[0pt]
&\le \mathbb E\max_m\widehat\mu_m(R^0)+|D|\epsilon\\[0pt]
&\le \mathbb E\max_m\mu_m(R^0)+|D|\epsilon+\sqrt{\frac{p\ln 2}{2k}} .
\end{aligned}
\qquad (1)
```

For the first inequality a population maximizer is one available message after sampling. For the second, condition on the set vector. Change the colors in $D$ one at a time, conditioning on the common residual and all other tuples. At each step the sampled maximum is of the counted form as a function of the remaining tuple, because summand $u$ ignores coordinate $u$. The filling formula defines this same function on the whole tuple space. The two color averages differ by at most $`\epsilon`$. Sum and then average over the samples. The uniform array law for each pattern conditional on the samples is the original law for that pattern. In particular $`R^0`$ is still independent of the samples.

Here is a proof of the last inequality using entropy in bits. For probability laws $`P,Q`$ write $`d_{\rm TV}`$ for total variation and $`D_{\rm KL}(P\Vert Q)`$ for relative entropy in bits. We use

```math
d_{\rm TV}(P,Q)^2\le \frac{\ln2}{2}D_{\rm KL}(P\Vert Q).
```

Group the outcomes according to $`P\ge Q`$ using convexity of $`x\ln x`$. The resulting binary relative entropy in nats has second derivative $`1/(x(1-x))\ge4`$ in its first parameter, with zero value and derivative at equality. This gives the bound, including endpoints by limits.

Condition on $`R^0`$ and let $`C_*`$ be a tie-broken empirical winner. The difference between its expected empirical and population scores is bounded by the average over $u$ of

```math
\mathbb E_{C_*}d_{\rm TV}\big(\mathcal L(G_u\mid C_*),\nu\big).
```

Indeed the test now fixed by the winner has range in $`[0,1]`$. Independence gives $`\sum_u I(C_*;G_u)\le I(C_*;(G_u)_u)\le p`$ by subadditivity of conditional entropy. Squaring the average and using the divergence bound gives at most $`p\ln2/(2k)`$. The population score of the winner is at most the population maximum. This proves (1), with the direction of the last comparison justified after conditioning on the reference.

The pinned [transfer, inequality (4)](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/transfer.md) also follows directly with its own constants. For Boolean tests its pairing of opposite signs gives $`d/2`$ independent centered differences of magnitude at most one, hence a tail bound $`2\exp(-d\epsilon^2/4)`$ for their average. Its count $`2^{k2^N L^{k-1}}`$ suffices. At a fixed reference and message the centered log moment of each indicator is at most $`a^2/8`$ because the second derivative is a Bernoulli variance. Using $`a=4N^{-1/4}`$ and summing the upward tails over the menu costs at most $`\exp(N\ln 2-2N^{3/2})`$. Add $`N^{-1/4}`$ on the complementary event and at most $`N^2\epsilon`$ for the color changes.

## A planted match and a direct contradiction

Assume $`p\le N/2^{16}`$ and $`q\le N/2^{21}`$. Partition the positions into $s$ blocks of size $`b=4096`$. In this section $`X,Y`$ are words of length $s$ over $`[b]`$. Choose $X$ uniformly and let $S$ consist of the positions $`(j,X_j)`$. Plant a match in a uniformly chosen block $T$. Set $`Y_T=X_T`$ and choose the other letters independently, each uniformly excluding the corresponding letter of $X$. The set $G$ consists of the positions $`(j,Y_j)`$. Conditional on $S$, draw $`R_S`$ independently of these choices. Use an independent uniform slot $u$, a true restriction, a fair independent table $V$ and reader $`i=(T,Y_T)`$. This is a distribution of legal singletons fixed before the public coins, so some tape gives mean success at least $`2/3`$. Fix it and extend unused inputs by arbitrary defaults.

For fixed $`m,u,G,W`$ let $B$ be the resulting report on the random table, and define

```math
g_i=\max\{0,2\Pr_V[D(B,i)=V_i]-1\}.
```

These scores belong to $`\mathcal B`$. For any reader the signed advantage is bounded above by twice the mean absolute deviation of $`\Pr[V_i=1\mid B]`$ from $`1/2`$. The same bound holds after taking the positive part. Applying the binary divergence inequality and using independence of the table entries gives

```math
\sum_i g_i^2\le 2\ln 2\sum_i I(V_i;B)
 \le 2\ln 2\, I(V;B)\le 2q\ln 2 .
\qquad (2)
```

For each fixed $S$ the target $i$ is determined by $`S,G`$ on the support. Use its score as the test in (1), taking zero elsewhere. The mean for the actual first message $`A(S,R_S)`$ is at least $`1/3`$. Its score is bounded above by the menu maximum even when the message depends on every block of $`R_S`$. Thus on the reference law the mean population maximum is at least

```math
\frac13-s(s-1)2^{-2N}-\sqrt{\frac{p\ln 2}{2k}}\gt\frac14
```

eventually. The reference is independent of $S$, so fix one reference retaining this average over $S$. Choose $`U=U(X)`$ as a maximizing population message for this fixed reference, using a fixed tie rule. Its length is $p$. It depends on neither $Y$ nor the slot. One can now fix a common slot retaining the mean. The score vector is a function of $`U,Y`$ alone and satisfies (2) pointwise. There is no need to evaluate the supplier encoder on an incompatible input or require any correctness for the reference.

### Remove the planted match

Under a comparison law let every letter of $Y$ miss its corresponding $X$ letter by the same uniform rule. Keep the independent dummy block $T$. Conditional on $`T=t`$, the background $`(U,Y_{-t})`$ and $`X_t`$ together have identical law in both experiments. Write $`\pi`$ for the posterior of $`X_t`$ given that background, $`\rho`$ for uniform on $`[b]`$ and $`v=d_{\rm TV}(\pi,\rho)`$. The planted letter has law $`\pi`$. The comparison letter has masses $`(1-\pi(a))/(b-1)`$, and their distance is $`bv/(b-1)`$. This bounds the change in conditional expected target score since for fixed background and $t$ it is a function of the proposed letter in $`[0,1]`$.

Compute information under the comparison law. Independence of the $`X_t`$ and the fact that $`U,Y_{-t}`$ is part of $`U,Y`$ give

```math
\begin{aligned}
\mathbb E v^2
&\le\frac{\ln 2}{2s}\sum_t I(X_t;U,Y_{-t})\\[0pt]
&\le\frac{\ln 2}{2s} I(X;U,Y)\\[0pt]
&\le\frac{\ln 2}{2}\left(\frac ps+\log_2\frac b{b-1}\right)
\le \frac{65}{2048}.
\end{aligned}
```

Indeed $`H(U)\le p`$ and $`H(Y)-H(Y\mid X)=s\log_2(b/(b-1))`$ by the independent miss channel. Use $`p/s\le1/16`$ and $`\log_2(4096/4095)\le 2/4095\lt 1/1024`$. In the comparison law $T$ is independent of $`U,Y`$. Averaging the squared score over $s$ distinct candidate positions and using (2) gives at most $`2q\ln2/s\le1/256`$. Cauchy–Schwarz now bounds the planted mean by

```math
\frac1{16}+\frac{4096}{4095}\sqrt{\frac{65}{2048}}
\lt \frac1{16}+\frac3{16}=\frac14 .
```

This contradicts the transfer. The comparison law is used only for bounded scores, with no accuracy assumption on an empty intersection.

## Check of the pinned list argument

I separately checked the route in the [parent proof](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md), where $S$ is uniform over all $s$-sets. Its signed biases also satisfy (2) by the same bound on absolute posterior deviation. Threshold $`1/6`$ gives lists of size at most $`72q`$ and a mean bias of at least $`1/3`$ forces hit probability at least $`1/5`$. The sampled comparison with Boolean tests therefore yields mean list success $`1/5-o(1)`$ or better. The preceding order of fixing a public reference, choosing the maximizing $p$-bit message and then fixing a common slot applies unchanged.

Write $`G=Z_0\cup\{i\}`$ with $`Z_0`$ a uniform $`\ell=N/2`$ element subset of the complement of $S$ and $i$ chosen independently and uniformly in $S$. At a fixed background, $S$ is a uniform $s$-subset of the remaining $`N/2`$ positions. For each message at most $`4s`$ positions have posterior above $`1/4`$ given message and background. Expose $S$ in random order. For $`t=s/16`$ the probability that at least $t$ of its members are heavy for the actual message is bounded by a union over **all** messages and prescribed slots,

```math
2^p\binom st(8s/N)^t\le(e/16)^t .
```

This avoids conditioning the uniform exposure on the message. The target remains uniform given $S$, the message and background. Thus its heavy probability is at most $`1/16+(e/16)^t`$.

For light hits fix a positive-probability message. Given only this message let $`a(Z)`$ be the probability of avoiding $Z$ and $`b_i(Z)`$ the joint probability of avoiding $Z$ and containing $i$. The background likelihood is constant on avoiders, so lightness gives $`4b_i(Z)\le a(Z)`$, whence $`3b_i(Z)\le a(Z\cup\{i\})`$. The joint mass for a given background and target is $`b_i(Z)/(s\binom{N-s}{\ell})`$. Group by $G$. At most $`72q`$ listed targets contribute to a group and each determines the background. Summing $`a(G)`$ over all groups counts $`\binom{N-s}{\ell+1}`$ avoiding sets per supplier. The light hit bound is therefore

```math
\frac{24q}{s}\frac{\binom{N-s}{\ell+1}}{\binom{N-s}{\ell}}
 \le\frac{24q}{s}\le\frac3{64}.
```

The total is at most $`7/64+o(1)`$, contradicting the transferred guarantee. Neither argument needs an assumption on the format of the report.

## Adverse tests and replay

[The finite checks](audit.py) use two slots, binary scalar blocks and parity as a deliberately weak balanced color. A binary row restricted to a hyperplane has a unique representative with its pivot bit zero, obtained by adding its normal if necessary. This tests whole linear forms.

* With five positions and a fixed three-element supplier set, I used every ordered choice of two sets meeting it once. For each I varied both bits in each of the six changed rows at a fixed residual. All 589,824 cases passed the bijection, flag and single-view checks. In a separate test giving both sets the same slot, 126 of the 144 choices had distinct normals and determined the whole map. The other 18 had equal normals.
* For one changed row let the two bits be $`x_0,x_1`$. Slot zero tests $`m=x_1`$ and slot one tests $`m\ne x_0`$. Each fixed message has mean $`1/2`$ under either parity. Maximizing after seeing the array gives one under odd parity and $`1/2`$ under even parity. This falsifies the shortcut of testing each message separately with a merely balanced coloring. The uniform maximum bound is essential to the proof here.
* With four positions the check constructed rank-one false proposals passing every visible color test in 216 singleton and 134 multiple-hit cases. With several hits a single output direction flips all shared diagonal bits in slot zero. The escape probability attains $`(7/8)^9`$.
* With two blocks of three letters, the planted comparison checked every one of 512 one-bit encoders and 6,048 positive backgrounds in total. The best success in guessing the planted block across these encoders was $`5/6`$. The largest joint total variation was $`4/9`$. These tests check the likelihood identity and the direction of the comparison. The asymptotic coloring is proved by counting.

I replayed the pinned [Python checks](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/replay.py) and the pinned [pair algebra](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/PairViews.lean) and [color step](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/Step.lean). The replay reproduced the reported counts including 131,072 legal cases and 40,948 erroneous one outputs before testing. I isolated the two local Lean units from [the wrapper](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/verify.sh) because its other three units come from outside the pin. All named axiom reports, including those in `PairLaw.lean`, used only `propext`, `Classical.choice` and `Quot.sound`. The coloring, sampling, entropy and dense list estimates, code analysis, numerical limits and theorem assembly remain hand proofs.

From the checkout root with the pinned Mathlib build, the new checks run as follows.

```sh
set -e
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-pairs
python3 -B "$here/audit.py"
pkgs="$HOME/Workspace/math/.lake/packages"
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/PairLaw.lean"
```

## Attribution and limits

This comparison is separate from the proof. [Lee and Shraibman, v2, Definition 1](https://arxiv.org/pdf/0712.4279v2#page=7) give the coordinate omission property of cylinders. Here that property holds for individual tests at fixed residual, and the counted object is a maximum of averages. [Sundaresan, ITCS 2025, Definition 1 and Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=2) studies total communication for indexed bits promised equal. Crossing the first two inputs from constant-zero and constant-one instances can violate that promise even at a fixed final index. Here legality at a fixed reader factors into separate memberships.

[Du, Mitzenmacher, Woodruff and Yang, Theory of Computing 19(10), Theorem 3.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) use a promise of pairwise disjointness or a unique common position for the player separation. Their [Theorem 5.7](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=15) uses a product distribution. The hard input law here correlates the proposal with the supplier map, and the pointwise requirement also includes multiple intersections and arbitrary false proposals.

I searched the public, program and local semantic index for one-way set intersection, Chained Index, cylinder discrepancy, linear restrictions and private lengths. The pair query returned the pinned parent. The discovery graph reported S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv links of July 2026 and arXiv 316 with updates through 25 December. I queried citations and references in both directions for the preprint and publication identifiers. S2AG showed seven citations and no references for Lee and Shraibman under both identifiers, four and 32 for the Chained Index preprint with no ITCS DOI match, and two and zero for the Du et al. preprint and conference identifiers with neither for the journal record. These partial matches do not resolve edition differences or priority.

**Decision.** Accept the stated example as evidence for the chain obligation at polynomial private lengths. Requiring a short public description would need a separate argument for the coloring. No minimality of the first budget or private exponent, priority finding or result about a complexity class follows from this check.
