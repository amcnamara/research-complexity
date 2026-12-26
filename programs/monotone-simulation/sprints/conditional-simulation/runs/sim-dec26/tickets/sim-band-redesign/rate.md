# Sharp information cost when the reserve can collide

## Decision and experiment

There is an explicit way to approximate the endpoints of [the filled order (28)](filled.md) under **every** pair law, using the given signed family alone. A fixed improvement in its leading information coefficient, at one polynomial degree and every start and law, suffices for the requested redesign. We allow an arbitrary extra positive correction at the endpoints in this implication. No upper bound on its decrease is required.

Use [the one-cell experiment](information.md#experiment) with $`a=1`$ and exactly the scales, roles and signed premise of [the filled construction](filled.md#source-and-conclusion). Thus $`P=2^q=n^{1-o(1)}=o(n)`$, $`p=m+1`$, $`b=p^3`$, $`H=\Theta(n/b)`$, both $p$ and $H$ grow at least as powers of $n$, and $`G,D,C,d`$ are as in (27). One role is the enable. A cell program assigns the $p$ roles to positions in distinct buckets of size $p$. The $H$ cells are independently and uniformly programmed.

Use the actual global rank $E$ of (28) on the placed program. One may also use the rank recounted on the program, or [the separately retained lists of (31)](filled.md#separate-lists-and-the-cost-at-the-endpoints), fixed through the reserve and **before** drawing the spare count. Charge the sum $`\mu`$ of the two omitted pivot probabilities for retained lists. It is zero for the full order. Compare an increasing integer predictor $`U=U_V\in[0,W]`$, $`W\le n`$, with $`E+B+c_0`$ at the two endpoints, with exactly the one-sided loss $`e_2`$ and tolerance $`1/8`$ of (19). The increasing correction $B$ may be real valued. All its upper cuts and those of $U$ must have positive circuits of cost at most $s$. The offset $`c_0`$ and $B$ can depend on the filled setup, including the program. Fix them before the pair draw. **Collisions are free** as in (19). Use total loss
```math
\mathcal L=\mu+\mathbb E e_2.
```
This test needs no promise about classification by retained lists. With the full order the available $`A=E+F_\Sigma`$ already classifies exactly.

For $`0\le e\le1`$ let
```math
r=3-2\sqrt 2,\qquad
\mathcal R(e)=
\begin{cases}
3-\sqrt e & 0\le e\le r^2,\\[0pt]
(1-e)/(2r) & r^2\le e\le1 .
\end{cases} \qquad (39)
```
The information unit in this note is $`H\log_2 p`$ bits.

* **Supply.** For every law one can attain $`\mathcal L\le e`$ with normalized information at most $`\mathcal R(e)+o(1)`$, using the full rank, $`B=0`$ and polynomial positive cuts.
* **Necessity on a hard law.** Take $`\ell=p^{o(1)}`$ consecutive ballot weights, $`\eta=n^{-2}`$ and $`s\ge1`$. If a pair law has yes-minus-no gap at most $`\eta`$ on every positive test of cost at most $`s_0=(n+1)(2s+2)`$, then every scheme above with $`\mathcal L\le e+o(1)`$ has normalized information at least $`\mathcal R(e)-o(1)`$. This includes schemes with new corrections. No existence of a hard law is asserted.
* **Rare collisions.** Under the same hard-law hypothesis the matching coefficient is $`3(1-e)`$ if the probability of collision must tend to zero. There is a code attaining this on every law.
* **Control without hardness.** For a deterministic equal-weight yes/no swap and $`B=0`$ the same lower bound holds unconditionally under the signed premise, even with computationally unrestricted increasing predictors. Allowing an arbitrary $B$ on this point law would be false. The old swapped bit multiplied by the global run count drops enough to cover the entire rank change, as in [the one-swap control](swap.md#where-retaining-the-rank-matters).

The coefficient at zero error is three, improving the coefficient two in (34) under the stated conditions. For example at $`e=1/100`$ the coefficient is $`2.9`$. The nonlinear part comes from the posterior sampling of the reserve.

## An address whose role is hidden

Choose $`0\le t\le1`$. In every cell independently report the enable position with probability $`1-t`$ or the position of a uniformly chosen data role with probability $t$. Do not say which. Let $V$ be the vector of reported positions. Each position is marginally uniform among $b$ choices. Conditional on the program its entropy is $`h_2(t)+t\log_2(p-1)`$, where $`h_2`$ is binary entropy. Thus
```math
I(\Sigma;V)/H=\log_2 b-h_2(t)-t\log_2(p-1)
=(3-t)\log_2 p+O(1). \qquad (40)
```

Let $U$ be $`D+C`$ times the number of ones at the reported positions, so $`W=H(D+C)=o(n)`$. Its cuts are ordinary positive counting thresholds. On any noncollision where the current enable was reported, $`U(X^-)`$ is already known before the draw and $U$ increases by $`D+C`$. The largest possible end rank is at most the smallest possible start rank plus $`D+C`$. Indeed both endpoints have answer zero, (29) gives this bound for their addresses and there can be at most one fall per intervening address. Take $`c_0=U(X^-)-\min E(X^-)`$ with the minimum over possible start words. Both endpoint tests pass.

When a data role was reported, taking $`c_0=W`$ makes the start pass, leaving at most one error. The posterior enable of the independent reserve equals the reported position with probability $`1-t`$, since the position is uniform under either reporting choice. It then necessarily collides. Earlier programs convey no extra information in this independent code. An error therefore costs at most $`t^2`$ in expectation. More precisely, conditional on the reserve reporting a data role, its enable is uniform outside the reported bucket. A further $`(p-1)/(b-p)`$ fraction collide. This explains why the quadratic bound survives the bucket constraint.

Set $`t=\sqrt e`$ for $`e\le r^2`$. For larger $e$, choose the code at $`t=r`$ with probability $`(1-e)/(1-r^2)`$, otherwise send nothing and use $`U=B=c_0=0`$ for at most one error. Include this independent branch choice in $V$. It scales the information by the probability of using the code. The identity $`1-6r+r^2=0`$ gives (39).

## Extracting an observable mark despite arbitrary corrections

Let the context be $`J=(i,V,\Sigma_{\lt i})`$ and the measured injection $`\pi=\Sigma_i`$. Denote their joint law by $`\mathsf P`$. Under $`\mathsf Q`$ keep the context marginal and use an independent uniform good injection. The [prefix calculation](information.md#the-information-cost) gives
```math
D_{\rm KL}(\mathsf P\Vert\mathsf Q)=I(\Sigma;V)/H \quad\text{in bits}.
```
At a fixed context and injection let $c$ be the conditional collision probability under the independent posterior reserve. We construct a function $`g(J,\pi)\in[0,1-c]`$ satisfying
```math
\mathbb E_{\mathsf P}(1-c-g)\le \mathcal L+o(1),\qquad
\mathbb E_{\mathsf Q}g\le p^{-3+o(1)} . \qquad (41)
```
It does not use the rest of the program. In particular we can price it on independently resampled injections without having to guess their classifiers.

On a noncollision with the reserve and fills fixed, form
```math
m_*=\min\left\{1,\,
\frac{\mathbb E[U(X^+)-U(X^-)]+\eta W}{d}\right\}. \qquad (42)
```
Here the expectation uses just the original pair law, with the measured roles in their indicated positions. Let $g$ average this mark over the reserve and fillings, using zero on collisions.

First, (42) is nonnegative even on unrestricted injections before conditioning on distinct buckets. The enable increases $U$ and every cut of $U$ has gap at most $`\eta`$ for the replacement. All other positions are constants at this comparison.

For the lower estimate on (42), now fix a full actual setup through all choices before the pair draw. Compare $`(U,B)`$ at the start and end. Every upper set of these two values can be tested with at most $`n+1`$ conjunctions of an upper cut of $U$ and an upper cut of $B$. For each integer value of $U$ take the least accepted $B$ on the finite grid, skipping empty rows. This explains the price $`s_0`$, independent of the magnitude of $B$. To invoke the pair law use the same high enable for both ballot words. The actual start with enable low only reduces the acceptance probability there.

As in [the joint coupling argument](information.md#one-common-comparison-of-four-quantities), the endpoint laws have a coupling with both values nondecreasing except on mass at most $`\eta`$. Equivalently route each start atom to weakly higher end atoms. The maximum unsent mass is bounded by the largest excess on an upper set, by the minimum cut. Complete the coupling arbitrarily and lift to the original words conditionally on the two values at each endpoint. Each endpoint marginal, including its test failure probability, is preserved.

When $`z\ge D`$ in (29), the rank rise $`d-1-L_z`$ in (31) holds for **every** combination of start and end words, so also after this coupling. Here $`L_z`$ counts the missing addresses in the retained window. When both tests pass on a nondecreasing link, $U$ rises by at least $`d-5/4-L_z`$. On all other nondecreasing links the gain is nonnegative. The $`\eta W`$ in (42) covers every remaining loss in expectation. It follows that
```math
m_*\ge 1-\eta-\mathbb E[e_2\mid\text{setup}]
-\frac{5/4+L_z}{d}.
```
By (32) the exceptional $`z\lt D`$ cost is $o(1)$ and $`\mathbb E L_z/d\le(1+o(1))\mu`$. This proves the first inequality in (41). It is precisely the joint comparison with the **new** term $B$ that avoids charging its possible decrease from (34).

For the other inequality apply [the independent sweep](information.md#comparison-after-independent-resampling) to the nonnegative expression in (42). The uniform initial and final subset sizes lie between the common $`t'+l`$ and $`t'+l+\ell`$, where $l$ is the first ballot weight. Summing over filler counts crosses each rise at most $`\ell`$ times. The sampled reserve completes the actual prefix in distribution conditional on $V$, so the mean full change over cells is at most $`W/H`$. Conditioning on good injections costs at most a factor of two. Thus
```math
\mathbb E_{\mathsf Q}g
\le \frac2d\left(\frac{\ell W}{H(b-p)}+\eta W\right)
\le p^{-3+o(1)}
```
by $`H(b-p)=\Theta(n)`$, $`d=p^{3-o(1)}`$ and $`W\le n`$. There is no collision term here because the mark vanishes there.

For the unconditional swap control replace (42) by the clipped gain from $`X^-`$ to $`X^-\lor X^+`$ divided by $d$. The start and end comparisons with $`B=0`$ imply the same first bound. The union adds two positions, so [the two-position sweep](swap.md#the-lower-bound) gives the second bound with two in place of $`\ell`$ and no $`\eta W`$ correction.

## Pricing collisions without treating them as successes under the comparison law

Write $`L=\lceil\log_2 p\rceil`$ in this section. In a context $J$, let $`r_j`$ be the posterior probability that the measured enable is at position $j$. The independent reserve has the same probabilities. Let
```math
A=\{j:r_j\ge 1/L\},\qquad S=\text{image of }\pi,\qquad
\lambda=\sum_{j\in S\setminus A}r_j.
```
Thus $`|A|\le L`$, $`c=\sum_{j\in S}r_j`$, and $`\lambda`$ is the part of the collision probability from less likely positions.

For any positive function $f$ of the observed context and injection we use
```math
I(\Sigma;V)/H\ge
\mathbb E_{\mathsf P}\log_2 f-\log_2\mathbb E_{\mathsf Q} f . \qquad (43)
```
Apply concavity of the logarithm to $`f\,\mathsf Q/\mathsf P`$ on the support of $`\mathsf P`$.

We may assume $`I/H\le4\log_2 p`$ since otherwise the claimed lower bound is immediate. Given $J$, sample $p$ positions independently with replacement and condition on distinct buckets to get the law under $`\mathsf Q`$. This event has probability at least $`1-\binom p2/p^2\ge1/2`$. On that event $`L\lambda`$ is the sum of $p$ individual weights $`Lr_j[j\notin A]\in[0,1]`$. Without the conditioning each weight has mean at most $`L/b`$. The chord bound $`p^x\le1+(p-1)x`$ on this interval gives
```math
\mathbb E_{\mathsf Q}p^{L\lambda}
\le 2(1+(p-1)L/b)^p\le 2\exp(L/p).
```
Using (43) with this exponential gives $`\mathbb E_{\mathsf P}\lambda=O(1/L)`$. This handles correlations between the measured data roles and the reserve caused by conditioning on the description.

Assign an integer $k$ to each context and measured injection in this order.

1. Set $`k=3`$ if the enable lies in $A$ or $`g\ge1/L`$.
2. Otherwise set $`k=2`$ if any data role lies in $A$.
3. In the remaining cases set $`k=0`$.

Under $`\mathsf Q`$ the first case has probability at most $`L/b+L\mathbb E_{\mathsf Q} g`$, the second at most $`pL/b`$, by uniformity of individual roles. Thus $`\mathbb E_{\mathsf Q}p^k\le 1+2L+bL\mathbb E_{\mathsf Q} g=p^{o(1)}`$. By (43),
```math
\frac{I(\Sigma;V)}{H\log_2 p}\ge\mathbb E_{\mathsf P}k-o(1). \qquad (44)
```

For a fixed context let $t,w$ be the **actual** conditional probabilities of $`k=2,0`$ respectively. The posterior mass of $A$ is at most $`1-t-w`$, since an enable there implies $`k=3`$. Thus on $`k=2`$ the noncollision probability is at least $`t+w-\lambda`$, and on $`k=0`$ it is $`1-\lambda`$. Both cases have $`g\lt1/L`$. Hence
```math
\begin{aligned}
x&=w+t(t+w),& \mathbb E x&\le\mathcal L+o(1),\\[0pt]
&& \mathbb E_{\mathsf P}[k\mid J]&=3-t-3w .
\end{aligned} \qquad (45)
```
The first line follows by averaging $`1-c-g`$ and using (41) and the bound for $`\lambda`$. This step uses the **independently redrawn** enable of the conditional copy. Charging each collision at the comparison probability $`p/b`$ directly would lose a factor in (44).

For any $`0\lt z\le r`$ one has
```math
2z(3-t-3w)+x-(6z-z^2)
=(t-z)^2+w(1+t-6z)\ge0 . \qquad (46)
```
The right side is affine in $w$. At $`w=0`$ it is a square. At $`w=1-t`$ it is $`1-6z+z^2+4zt\ge0`$. Average (46) and use (44)–(45) to obtain a lower bound of $`3-z/2-e/(2z)-o(1)`$ for fixed $z$. Choose $`z=\min(r,\sqrt e)`$ for positive $e$, or take the lower limit and then let $z$ tend to zero for $`e=0`$. This proves (39).

## Requiring collisions to be rare

The leading coefficient becomes $`3(1-e)`$ if the collision probability must be $o(1)$. The lower bound uses the same hard law or restricted swap control. Indeed (41) now gives $`\mathbb E_{\mathsf P}g\ge1-e-o(1)`$. Append a common conditional Bernoulli variable of parameter $g$ in the two experiments. The binary comparison in [the information calculation](information.md#the-information-cost) gives at least $`(1-e-o(1))(3-o(1))\log_2 p-1`$ bits per cell.

To attain this, divide **each** bucket of size $p$ into $`\lceil p/L\rceil`$ bins of sizes differing by at most one, with $`L=\lceil\log_2 p\rceil`$. Report the bin of each enable, including the bucket. The bins have sizes between $`\lfloor L/2\rfloor`$ and $L$ for large $p$. The posterior enable is uniform within its reported bin. Distinct buckets for the roles keep every data role out of that bin. Thus a collision has probability at most $`1/\lfloor L/2\rfloor`$. Use $`D+C`$ times the count of ones in the reported bins. Its range is at most $`HL(D+C)\sim P=o(n)`$. Before sampling, every bit in the current reported bin except the enable is already fixed. The rise on noncollisions is exactly $`D+C`$ and the same offset as for (40) works. Mix this scheme with silence of probability $e$, which has collision probability $`p/b`$ conditional on that branch. This gives the upper bound and also realizes the zero-error coefficient three on a fraction tending to one of actual trials. In contrast, at $`t=0`$ in (40) all trials collide.

## What would suffice for the redesign

Use the native ballot and [one fixed dimension schedule (36)](result.md#a-different-sufficient-test-and-its-converse) with $`D_0=0`$. Assume the near-linear signed premise above. The following are equivalent at family scale.

* The separate counts in the question are attainable by a polynomial redesign at one degree.
* For some fixed $`e\in[0,1)`$ and $`\epsilon\gt0`$, every sufficiently large native order has a growing width $`\ell=p^{o(1)}`$ such that at **every** start and **every** pair law there are choices above with one polynomial price $s$, $`\mathcal L\le e+o(1)`$ and
```math
I(\Sigma;V)\le (\mathcal R(e)-\epsilon)H\log_2 p. \qquad (47)
```
All bounds are uniform. A one-label band is vacuous in this test.

Indeed, if the exact positive price
```math
T s_0+T(T-1),\qquad T=8pn^4,\qquad s_0=(n+1)(2s+2)
```
failed, [pair rounding (3)](mass.md#a-sufficient-condition-with-losses) would give a hard law as above, contradicting (47) eventually. The same [majority lift and interval readout](result.md#from-native-answers-to-a-new-global-order) give the full K3 redesign with one run per layer. In reverse [the separate layer transfer and the single extra term](result.md#returning-to-the-supplied-order) work on this filled source as well. Truncate the positive width to at most $`\lceil\log_2 p\rceil`$ and take $`e=0`$, $`I=0`$. Thus the condition tests a strict improvement on (40), without requiring bounded information per cell as in (37). It allows $`W=n`$.

The simple code already meets the leading coefficient, so substituting a non-strict asymptotic bound in the sufficient test would need a new argument. We have not shown that the signed source always beats this coefficient. The hard-law alternative is conditional, and the swap control has the additional restriction on $B$. This leaves the existence of other exact circuits open.

## Checks and scope

[Rate.lean](Rate.lean) checks (46) after clearing denominators, the equality point, the local miss bound, the common offset and the payment under joint comparison. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [rate.py](rate.py) enumerated 327,360 program and report cases and 40,920 bin and reserve cases at two and three roles. It checked both entropy inequalities and the miss bound for 315 seeded conditional distributions, 91,880 supporting comparisons, 10,001 mixtures and 46,377 endpoint choices. At 1,027 of the sampled boundary points the code strictly improved over mixing a zero-error code with silence. The general probability, arithmetic limit and circuit implications are hand proofs.

This uses the earlier [posterior reserve calculation](information.md#the-information-cost), with a different treatment of collisions from [the single-swap calculation](swap.md#the-lower-bound). Follow the [source comparison and limitations](result.md#alignment-attribution-and-remaining-decision) for the transfer and related results. Searches on posterior collisions and conditional reserves in the shared index and the incomplete local academic index did not establish priority.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Rate.lean")
python3 -B "$dir/rate.py"
node graph/github_math.cjs "$dir/rate.md"
```
