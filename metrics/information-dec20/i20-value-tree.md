# A growing hierarchy of supports and observation lists

VALUE · `i20-value-general` · seat 3 · 20 December 2026. Working derivation for independent challenge. Parent [unrestricted lower bound](i20-value-general.md) at `7f34f7a3f`. Compare the [product obstruction](i20-value-boxes.md) at `0c2f2e4d5` and the [exchangeability obstruction](i20-value-exchangeable.md) at `8c0e9fbd1`.

## Claim

In the [finite binary comparison model](i20-value.md#result-and-model) there are experiments on a sequence of alphabets of size $K$ with

```math
N=K^{3/2-1/200000+o(1)},\qquad
\varepsilon=K^{-1/2+o(1)} .
```

Here $N$ counts states and $`\varepsilon`$ is the best worst-state overlap of one common randomized reporting rule. The first sensor has finitely many observations with no size constraint. For **every** event $T$ we must give one answer function with exactly the right means in all states. No prior enters this promise.

The idea is to hide the state among the paths of a sampled tree. A rare observation that reveals a long prefix hides the remaining path in a smaller support. This supplies the different scales of pairwise intersection required by the posterior lower bound. A second, more heavily branching tree handles events sparse even within a terminal group. Its role is to keep the other states' excess probabilities small enough for exact correction.

## Parameters and orders of limits

Fix an integer $`D\gt45000`$. Let $Q$ tend to infinity through even powers of two. Throughout this proof $`o(1)`$ in a power of $Q$ is for **fixed** $D$. Constants may depend on $D$. Write

```math
r=Q^{10000D},\quad K=r^2/Q^{3000},\quad
N=r^3/Q^{D/10},\quad B=Q^{200},\quad W=Q^{1000-D}.
```

Use multiples of ten for $D$. Start with a regular rooted tree of $D$ levels of $B$ children apiece. Call the vertices at depths $`0,\ldots,D`$ groups. Each group at depth $D$ has $`n_*=N/B^D`$ leaves as children. Leaves are the states. A group $v$ at depth $j$ has a set $`C_v`$ of $`L_j=K/Q^j`$ labels. The root has all labels. Each child set is an independent uniform subset of its parent's set of the indicated size, conditional on that parent. A leaf set has size $r$. All sets are fixed once chosen. The labels are never shown as a selected target letter by the first sensor.

The following proof gives overlap at most $`Q^{4100}/r`$ for sufficiently large $Q$ depending on $D$. The sign rule gives the lower bound $`1/\sqrt K`$. Finally take $D$ to infinity along multiples of ten, choosing an admissibly large $Q$ at each step. Then

```math
\log_K N=\frac{(30000-1/10)D}{20000D-3000}
\longrightarrow\frac32-\frac1{200000}.
```

No depth-independent constants in concentration or interpolation are assumed. The posterior law is invariant under rooted tree permutations. The loss at fixed depth is consistent with an obstruction that deteriorates with depth.

## Regularity of the chosen sets

For a set of labels $T$, let $`p_v=|C_v\cap T|/|C_v|`$, writing $`b_x=p_x`$ for leaves. Use $`\bar p=\min(p,1-p)`$ when applied to any scalar probability. We record properties used simultaneously for all tests. A quantity called negligible here is bounded by $`Q^{-A}`$ for every fixed $A$ once $Q$ is sufficiently large for $D,A$.

**Cross intersections.** If $v$ is a group and $a$ any descendant, use $`C_a`$ as an anchor. For every descendant $u$ of $v$,

```math
|C_a\cap C_u|\ge \tfrac12 |C_a|\,|C_u|/|C_v|.
```

For comparable nodes this is deterministic. For incomparable nodes condition on the last common ancestor. The two sets are independent uniform subsets there, so the mean intersection is at least the product divided by $`|C_v|`$, hence at least $`Q^{3000}`$. A binomial lower tail and the polynomial number of nodes give the assertion with probability tending to one. Also for every group and label the fraction of its children containing that label is at most twice the child-to-parent size ratio, by the same tail bound. This includes the transition to leaves since $`n_* r/L_D`$ grows as a positive power of $Q$.

**A simultaneous energy bound.** For each $v,a$ as above and each nonempty $`U\subseteq C_a`$, measure densities $`d_u`$ in $`C_u\cap C_a`$ of membership in $U$. For an edge to $u$ below $v$ put

```math
Z_u= |C_u\cap C_a|\frac{(d_u-d_{\rm parent})^2}{\max(d_u,d_{\rm parent})},
```

with zero for zero denominator. We can require

```math
\sum_{u\ {\rm below}\ v} Z_u 1_{\{Z_u\ge (\log Q)^2\}}
\le |U|(\log Q)^2 . \qquad (1)
```

This includes $a=v$ for ordinary, unanchored densities. To see it, first expose the path from $v$ to $a$. Densities along it are constant. Expose all other edges in ancestral order. Given earlier sets and the size of a new intersection with the anchor, that intersection is a uniform subset of the previous intersection. For a temporary zero size in this probabilistic argument use zero cost. The hit count is hypergeometric, so the [binomial moment bound](i20-value.md#each-advance-event-is-exactly-reproducible) applies. Indeed the moment generating function averages products over distinct population entries, bounded by the power of the arithmetic mean of the positive exponential weights. This follows by pairwise averaging the weights, which preserves their sum and increases the elementary symmetric polynomial, then passing to equal weights. Thus $`\Pr(Z_u\ge z\mid{\rm past})\le2e^{-z/4}`$ for $`z\gt0`$, since the count deviation is at least both $z$ and the square root of $z$ times the mean. Integrating the tail gives conditional exponential moment at $1/8$ of the truncated cost at most $`1+4\exp(-(\log Q)^2/8)`$. Iteration over polynomially many nodes and Markov give failure probability at most

```math
\exp\left(o(1)-|U|(\log Q)^2/8\right).
```

Sum over at most $`K^{|U|}`$ choices for each size and all anchors and roots. This proves simultaneous existence together with the preceding properties. From now on fix any such tree.

## What the first sensor shows

There is a tagged reveal of the leaf with probability $`\Delta=Q^{300}/r`$. We describe the remaining branch, normalized to probability one. For a trial choose a prefix depth $j$, a group sampling count $M$ and a final list length $m$ specified below. Show the true prefix to depth $j$. Starting there, each sampled group of depth less than $D$ displays $M$ child positions with independent uniform child indices, sampled with replacement. At depth $D$ display $m$ independent uniform leaf indices per sampled group. **Plant** the rest of the true path by choosing one uniform slot at each successive group on the path and replacing its index by the true next index. The other draws are independent. Display the tree of indices and the trial type but no planting positions. When a child repeats it has independently drawn descendants. The trial choice is independent of the state.

Under a uniform state in a shown prefix the displayed tree has precisely the unplanted law. The true path is a uniform sequence of positions conditional on the display, including repetitions. This follows inductively since the true child at each step has the same uniform distribution as a filler child. Equivalently one can first draw the unplanted tree and then mark a uniform path as the state. The number of positions at its bottom is $`P=mM^{D-j}`$.

Use dyadic scales $`w=1,1/2,\ldots,w_*=Q^{50}/r`$. The trial masses below sum to one.

| Trial | Mass | Prefix $j$ | $M$ | $m$ |
|---|---|---|---|---|
| Main, $`w\gt W`$ | $w/2$ | $`\lceil\log_Q(1/w)\rceil`$ | $Q$ | $`\lfloor rw/(Q^{40}Q^{D-j})\rfloor`$ |
| Local, $`w\le W`$ | $w/4$ except $`w_*/2`$ at the last | $D$ | unused | $`\lfloor rw/Q^{40}\rfloor`$ |
| Sparse | $W/2$ | 0 | $`Q^{198.5}`$ | $`\lfloor rW/(Q^{40} Q^{198.5D})\rfloor`$ |

The prefix rule in the main trials never exceeds $D$. All floors have arguments tending to infinity. Denote the mass of each main or local trial by $`\alpha_w`$.

### Cost to a common rule

For a fixed report letter in a displayed prefix, the number of its containing child positions at each sampled group is at most $`O((\log Q)^2)M/Q`$ except with negligible probability. Use the child frequency bound, a binomial tail, and a union bound over the polynomial number of positions and letters. Hence the number of positions at depth $D$ carrying this letter is at most $`Q^{o(1)}(M/Q)^{D-j}`$. Conditional on those groups, the total count of containing leaf positions is a sum of independent indicators with mean at most that bound times $`2mr/L_D`$. The same tail bound gives conditional posterior maximum hit probability at most

```math
Q^{o(1)}(1/P+Q^{3000+j}/r)
```

outside a negligible event. For local trials use the same estimate with zero group steps. Average over trials. Each scale pays $`O(Q^{40}/r)`$ for the inverse list length after multiplying by its mass. The main scale satisfies $`wQ^j\le Q`$. Local trials together pay $`O(Q^{4000}/r)`$ for the second term before the subpower factor. Count the reveal at its full probability. For any target within $`O_D(\Delta)`$ TV of uniform on each leaf set, the common-rule overlap is at most $`Q^{4100}/r`$ for large $Q$, since a minimum is bounded by this uniform-prior average and outside mass costs at most the TV tolerance.

## Prescribing conditional answers

Fix a nontrivial event $T$. For this section each trial will have a prescribed mean in every state. In the next sections we realize those means up to controlled error without knowing the state.

### Reference functions for a group

For sparse trials the reference at frequency $p$ is $`F_{\rm sp}(p)=p`$. For the dyadic trials first take $`0\le p\le1/2`$. Put $`t=\max(p,w_*)`$ and

```math
a_w(t)=\min(1,(t/w)^2),\qquad
H(t)=\sum_w\alpha_w a_w(t),\qquad
F_w(p)=p+\frac{p(1-2p)}{100}
\left(\frac{(1-W/2)a_w(t)}{H(t)}-1\right).
```

Use reflection $`F_w(p)=1-F_w(1-p)`$ on the other half. The weighted mean across trials is $p$. The following estimates will be useful.

* For $`w_*\le t\le1/2`$, $`t/8\le H(t)\le 4t`$ by using the largest scale at most $t$ for the lower bound and two geometric sums for the upper bound.
* Both output margins are at least $0.9$ times their input margins. For $`p\le1/2`$ the output is at most $`p+0.08`$. At a scale $`64p\le w\le128p`$, $`p\ge w_*`$, $`p\le1/2`$, the output is bounded away from zero by an absolute constant. This also holds at $w=1$ for $`1/128\le p\le1/2`$.
* Write $`d_w(p)=\min(F_w(p),1-F_w(p))`$. If $`|p'-p|\le\bar p/2`$ and $`\bar p\gt0`$, then
```math
|F_w(p')-F_w(p)|\le C d_w(p)|p'-p|/\bar p .
```
For $`p'\le A p`$ and $`1-p'\le A(1-p)`$, $`A\ge1`$, each output margin at $`p'`$ is at most $`C A^3`$ times the corresponding one at $p$. These estimates follow directly on $`p\le1/4`$ since $`F_w(p)`$ is comparable to $`p(1+a_w(t)/t)`$, and the logarithmic slopes of $`a_w,H`$ lie in $`[0,2]`$ wherever differentiable. The ratio estimate also uses that $`p a_w(t)/t`$ is nondecreasing. On $`[1/4,3/4]`$ the margins are bounded below and the functions uniformly Lipschitz. Crossing to the opposite half with $`p\le1/4`$ costs at most $`O(1/p)\le O(A)`$. For the sparse trial use the sharper ratio $A$.

### Stopping groups and tagged leaves

Set $`h=Q^{100}/r`$ and $`h_i=2^{D-i}h`$. In each trial stop a subtree at the first group of depth $i$ at or below the displayed prefix satisfying $`\bar p_v\lt h_i`$. Call such a group dormant and take its pole to be the nearer of zero and one. In a dormant subtree **every** leaf frequency is within

```math
h_i L_i/r = 2^{D-i} Q^{-2900-i}
```

of that same pole by containment. In a main trial this is at most $`Q^{-2800}w`$ for large $Q$. It follows also that all descendant group frequencies are close to that pole. In particular a descendant terminal group frequency is within $`2^D Q^D h\ll W`$ of it. In all dyadic trials prescribe the pole on a dormant subtree.

For leaves in a terminal group of frequency $`p=p_v`$ with $`\bar p\ge h`$, start with the reference prescription at the individual frequency $b=b_x$ in each trial. Replace it by the pole on every dormant path, **including** a dormant path in the sparse trial. Correct the resulting weighted sum to $b$ as follows.

* For an ordinary leaf, defined by $`|b-p|\le Q^{-1/20}\bar p`$, use the reference at $p$ instead of $b$ on all paths without a stop. Use one dyadic trial to restore the mean to $b$. Choose the smallest listed dyadic $`w\ge64\bar p`$, or $w=1$ if no such scale exists. This means adding the needed signed change divided by $`\alpha_w`$ to the prescription there.
* For any other leaf, called exceptional, keep the references at $b$ on paths without a stop. If a correction for dormant paths is needed and $`\bar b\gt0`$, do it in the same way at the smallest $`w\ge64\bar b`$ (capped at one). For $`64\bar b\lt w_*`$ use $`w_*`$. At an endpoint no correction is needed.

Here are the checks on this prescription. When a path stops, all stops for the state have the same pole. The weighted change due to stops always points toward that pole and has magnitude at most the distance to it of the input $p$ or $b$, by the reference mean identity. For ordinary leaves any stop implies $`\bar p\ll W`$, hence the correcting scale is local and has no stop. It adds at most $`(1+Q^{-1/20})/16`$ in absolute value. The correction for stops moves away from the near pole. The change for $`b-p`$ alone is $`O(Q^{-1/20})`$ and the reference at the selected scale has both margins bounded below. In the absence of stops the same small-change bound holds. For exceptional leaves with stops, $`\bar b\ll1/128`$. A correcting main trial cannot be dormant since $`\bar b\ge w/128`$ there. A correcting local trial has no stop. The change away from the pole is at most $1/16$. Thus exceptional prescriptions on active paths have both margins at least a fixed constant times those of $b$. Also their values are at most $`C b/w`$ and their complements at most $`C(1-b)/w`$ in a dyadic trial.

The remaining leaves lie in terminal groups with $`\bar p\lt h`$, so **every** trial stops somewhere. Write $`b'`$ for the distance of $b$ to the common pole. It is at most $`Q^{-2900-D}\ll W`$. All prescriptions are the pole except in the sparse trial when $`b'\gt Q^{200}/r`$. In this case move the sparse prescription away from the pole by $`2b'/W`$. The overall weighted mean is $b$ apart from dropping distances of at most $`Q^{200}/r`$ at the near endpoint.

### Actual response at a dormant group

In a dyadic trial output the prescribed pole. In the sparse trial examine the sampled leaves below this stop. Output the largest prescribed distance from the pole, measured in the direction of the opposite pole. If all distances vanish, output the pole. Associate a tag with this response. For a positive distance it is the attaining leaf, with ties settled in position order. For a pole response the tag is the stopping group. A displayed probability is the mean of a randomized binary answer.

For a planted path at this stop the error, directed away from the pole, is bounded in expectation, **after multiplying by the sparse trial mass**, by

```math
\frac1r\sum_{u\ {\rm on\ the\ group\ path}}\bar p_u. \qquad (2)
```

In this sum use the path from the stop through its terminal group. Indeed any other sampled leaf first diverges in position from the planted path at some such $u$. In the sibling positions the filler distribution is uniform over leaves below $u$, even with repetitions. If $u$ has depth $i$, the number of these paths is at most $`rW Q^{-40}Q^{-198.5i}`$. Below $u$, the sum of distances $`b'`$ of leaves earning a nonzero prescription is at most $`4(\log Q)^2 L_i\bar p_u/r`$. To see this apply (1) with anchor $u$ and the minority labels in $`C_u`$. The leaf parent has minority frequency less than $h$ while the leaf has frequency greater than $`Q^{200}/r`$, so its edge cost is at least $`rb'/4`$. Empty minority sets need no estimate. The contribution from this divergence point to the expected weighted excess is bounded by

```math
rW Q^{-40-198.5i}\frac{4(\log Q)^2 L_i\bar p_u}{r(N/B^i)}
=\frac{4(\log Q)^2}{r} Q^{1000-D-40-3000+D/10+1.5i-i}\bar p_u
\le\bar p_u/r .
```

Summing proves (2). For later use the unplanted mean distance from the pole at the stop is at most $`C_D\bar p_v`$. Indeed apply the same calculation to all paths below $v$ using $u=v$, then divide by $`W/2`$.

## Interpolation at a branching point

Work up from the bottom separately for each trial. At an active group $v$, a child record consists of its index, its sampled subtree and its already assigned probability $z$. At leaf positions this is just the prescribed probability. Call the child position tagged if it carries a tag from below or its edge has

```math
|p_u-p_v|\gt\theta\bar p_v,\qquad \theta=Q^{-1/20}.
```

In the latter case use the child itself as anchor unless it already has a tag. A stopping group always supplies a tag. If a group child is dormant while its parent is active, the halving of the thresholds guarantees the displayed edge inequality. Untagged positions are called ordinary. A parent display with at least one tag will always propagate one of its tags. The presence of any tag depends only on the sampled tree and event, independently of the numeric interpolation.

For a fixed active group write $l$ for its number of slots ($M$ or $m$) and $`\rho`$ for the chance a single unplanted slot is tagged. The slots are independent and identically distributed in the unplanted model. We will use $`l\rho=o(1)`$ and a bound on the average contributions of tags, proved below.

### Collisions

A tag with anchor $a$ is low if $`p_a\le1/2`$, high otherwise. Compare every opposite pair of tags by the majority of $T$ on the intersection of their anchors, breaking an exact tie for low. For at least two tags, if any tag beats every opposite tag, choose its side. At most one side qualifies. If neither qualifies choose low. On the chosen side return the smallest tagged probability on the low side, or the largest on the high side, propagating that tag. Thus a tag on the losing side lost at least one opposite comparison. Same-side comparisons can only reduce the distance to that side's pole.

**Loss bound.** Given a tagged slot with anchor $a$, the probability of any opposite defeat among the other slots is at most $`Q^{-0.35}\bar p_a`$ for sufficiently large $Q$. For a pole tagged by a dormant group it is zero.

Indeed, let $U$ be the minority of $T$ on $`C_a`$ (use members of $T$ for a low tag). Unless $`\bar p_a\ge1/4`$, defeat requires some node in a sibling subtree to see density at least $1/2$ of $U$ in its intersection with $`C_a`$. At the parent $v$ the density is $`\bar p_a`$. Along a witnessing path some edge increases it by at least $`1/(4(D+1))`$. For a group descendant at distance $k$, the cross-intersection bound and (1) show that at most

```math
C_D(\log Q)^2 \bar p_a Q^k
```

such vertices can have that edge increase. Its cost exceeds the truncation threshold since all intersections have at least $`Q^{3000}/2`$ elements. Each vertex is exposed in sibling subtrees with probability at most $`(M/B)^k\le Q^{-1.5k}`$ by expected position count. For leaf descendants below a parent at depth $i$, the corresponding number is at most $`C_D(\log Q)^2\bar p_a L_i/r`$, and the exposure probability per leaf is at most

```math
(M/B)^{D-i}m/n_* .
```

The product of $`L_i/r`$ and this exposure is at most $`r^{-0.9}`$ since $`m\le r`$ and $`Q^{201D}\le r^{0.021}`$. This gives the bound for small minority. For $`\bar p_a\ge1/4`$ use the tag probability bound below, with $`l\rho\le Q^{-0.39}`$ initially. This implies the stated bound. For the dormant pole case, the minority has size below $`2^D h |C_a|`$, less than half the size of any possible intersection, by the cross-intersection bound with $`|C_u|/|C_v|\ge r/K`$. Thus that pole never loses. Empty minorities also never lose. The estimates include draws of the same child identity across slots.

### Correcting a unique tagged position

For a tagged record with input $z$, let $c$ be its conditional expected answer contribution from cases with at least one **other** tag, including the probability of those cases. This is defined already by the collision rule. Write $`s_0=(1-\rho)^{l-1}`$. On displays with this unique tag output

```math
(z-c)/s_0.
```

This makes the conditional mean given the tagged record equal to $z$. It is a probability for the following reason. At first use, except for the protected poles, a tag probability has both margins at least a constant times the corresponding margins of $`p_a`$. This holds for leaf prescriptions on active paths, for positive distances at dormant stops, and for ordinary group answers newly tagged at their incoming edge by the ordinary clipping rule below. For a low tag the many-tag contribution $c$ is at most $`(1-s_0)z+Q^{-0.35}p_a`$. Its complementary contribution is at most $`1-s_0`$, while $`1-z`$ is bounded below by a positive constant depending only on depth. For high tags interchange margins. By induction the unique-tag output retains at least half of each incoming margin at each step for large $Q$. In the many-tag case the winning record is returned unchanged. A protected pole remains that pole. These arguments also give an upper bound by $`z/s_0`$ and $`(1-z)/s_0`$ on the new margins. The depth is fixed throughout.

### Correcting ordinary positions

Let $`\mu`$ be the mean of $z$ in one ordinary record. Given a fixed ordinary slot, let $c_0$ be the expected contribution from displays with some other tag, including the probability. This quantity is independent of the ordinary record by construction. When all slots are ordinary output, before clipping,

```math
H_v=\frac{\mu-c_0}{s_0}
+\frac1{s_0}\sum_{i=1}^l(z_i-\mu). \qquad (3)
```

Conditional on one ordinary record, averaging over the others gives its input probability once the tag cases are included. The central task is to check that clipping (3) costs negligibly little. We give the estimates in detail below.

## Bounds for ordinary interpolation

All estimates here refer to the unplanted law. Write $f_v$ for the current trial reference at $`p_v`$ on active groups. There is one local modification. At the correcting local scale of an ordinary terminal group include the deterministic correction for stops in $f_v$, so that ordinary leaf inputs differ from $f_v$ just by $`(b_x-p_v)/\alpha_w`$. This modification occurs only when no group steps remain in that trial and involves a reference with both margins bounded below. Put $`d_v=\min(f_v,1-f_v)`$. It is at least a constant times $`\bar p_v`$.

At an active group of depth $i$, clip (3) to

```math
[f_v-d_v Q^{-\gamma_i}, f_v+d_v Q^{-\gamma_i}],\qquad
\gamma_i=0.01+0.01 i/D .
```

Such a display is ordinary. The clipping interval gives both margins for a child later tagged by its incoming edge. We now prove that actual clipping has negligible probability, uniformly over all groups and tests. In particular the proof does not assume exact interpolation below the group when bounding the clipping probability.

### Edge budgets

From an active group $v$, consider descendant paths with no edge exceeding the relative threshold $`\theta`$ so far. On such a path both input margins stay within factors $`(1\pm\theta)^{D+1}`$ of the initial ones. The same comparability, with constants depending on $D$, holds for the reference margins. A first exceptional edge at group distance $k$ has energy at least

```math
c_D\theta^2 \bar p_v L_{i+k}
\max(1,p_u/p_v,(1-p_u)/(1-p_v))
```

when using the minority set at $v$ in (1). Indeed the preceding density of that set is comparable to $`\bar p_v`$. A jump of at least a constant times $`\theta\bar p_v`$ costs the displayed order for bounded ratios. A jump to more than twice the preceding density costs at least a quarter of the new density times the child size. Thus (1) bounds the sum of those maximum ratios over first exceptional edges at this distance by $`Q^{k+0.1+o(1)}`$. This works since even $`hL_D`$ exceeds the truncation threshold by a power. Without the ratio it also bounds their count.

Multiply each edge by its expected number of sampled positions, $`(M/B)^k`$. In a sparse trial the resulting sum, even with the displayed ratios, is at most $`Q^{-0.4+o(1)}`$ summed over all distances. In a main trial one may include a further factor $`Q^{3k}`$ using $`M/B=Q^{-199}`$. This accommodates the output margin ratios, since containment bounds each input ratio by $`Q^k`$.

At a first exceptional leaf edge the same count with the maximum ratios is at most $`Q^{0.1+o(1)}L_i/r`$ by the identical argument. Here $`hr=Q^{100}`$ ensures truncation. Multiply by $`(M/B)^{D-i}m/n_*`$. In dyadic trials one may include a further $`C/w`$ for the leaf prescription because $`m/w\le r`$. In the sparse trial use its unmodified prescription at active terminal groups. The resulting cost is at most $`r^{-0.9}`$ since $`L_i/n_*\le r^{-1}Q^{201D}`$.

Finally charge each ordinary edge the squared difference of the references at its endpoints divided by $`d_v^2`$, using prescribed leaf input at the last step. Count positions with the same exposure weights as above. The sum over these edges, restricted as before to ordinary paths, is at most $`Q^{-0.39}`$. Here are details. For a group edge the charge is bounded by $`C_D Z_u/(\bar p_v L_{i+k})`$ by relative Lipschitz continuity, using the minority at $v$. The large energies from (1) cost at most $`Q^{o(1)}(M Q/B)^k`$ at distance $k$. The small energies cost at most $`Q^{o(1)} M^k/(\bar p_v L_{i+k})`$, negligible on this scale since $`M^D\le Q^{200D}`$ and $`\bar p_v\ge h`$. Ordinary leaf inputs change only at their correcting scale. There $`w`$ is comparable to $`\bar p_v`$, both reference margins are bounded below and the charge is at most $`C_D Z_x/(r\bar p_v)`$. The large energies cost at most $`Q^{o(1)}(M/B)^{D-i}(m/n_*)L_i/r`$. The small energies cost at most $`Q^{o(1)} M^{D-i}m/(r\bar p_v)\le Q^{-40+o(1)}`$. The list size estimate follows from the table in the main and local cases. There is no ordinary leaf variation in a sparse trial.

### Tagged contributions

For an active group define $`\xi_v`$ as the sum over first exceptional edges of their exposure weights times the larger of one and the two output margin ratios relative to $f_v$. For a group edge use the reference margins there, or the two margins of $`p_u`$ at a dormant stop, and for a leaf use its prescription. In a dormant dyadic case it suffices to count the actual pole instead of $`p_u`$ (the nonzero pole margin is at most twice the corresponding input margin). In a dormant sparse case (2) and the unplanted estimate there bound the actual expected margins by a fixed multiple of those of $`p_u`$. Thus $`\xi_v\le Q^{-0.39}`$ by the edge budgets. In particular $`l\rho\le\xi_v`$, by union within each slot. This probability bound needed in the collision argument is independent of how tagged outputs are calibrated.

Inductively the two expected margins of any active subtree are bounded by $`C_D`$ times its reference margins. Indeed an ordinary display satisfies this by clipping. A tagged display propagates an output from a first exceptional subtree, increased in either margin by a factor at most two per level. Bounding by a sum over all possible first exceptional positions and using the induction hypothesis below them proves that the tagged part contributes at most $`C_D\xi_v`$ times either margin. The same argument counts the sum over **slots** of their incoming tagged margins. It follows that $`c_0`$ and its complementary contribution $`1-s_0-c_0`$ are at most $`C_D\xi_v`$ times the respective reference margins. For this last assertion, with one ordinary slot fixed, charge only the other tagged slots, which are still independent unplanted draws.

### Means and fluctuations

We detail the accumulation of errors since there can be many small child contributions. For a subtree rooted at $v$, weight each descendant reached by ordinary edges by its expected position count, writing $`e_{vu}`$ for this number and $`e_{vv}=1`$. Use only paths with ordinary edges in the following sums, regardless of tags in sibling positions. Then

```math
\sum_{u\ {\rm active}}e_{vu}\xi_u\le C_D\xi_v .
```

In fact each first exceptional edge from $v$ is counted once per possible intermediate ancestor. Exposures multiply and the reference ratios on ordinary paths are bounded. In particular the same sum with $`\xi_u^2`$ costs at most $`C_D Q^{-0.78}`$.

Condition a subtree on being ordinary. This keeps slots independent, each drawn conditionally on being ordinary, and given its child identity the child subtree has its ordinary law. At each step conditional probabilities on ordinary edges are at most twice the original ones since $`\rho=o(1)`$. Define $E_u$ to be the conditional mean squared deviation of the clipped ordinary output from its reference divided by $`d_u^2`$. For an ordinary leaf take the conditional deviation within its terminal reference directly as an edge charge. Formula (3) and the bounds on $`c_0`$ yield

```math
E_u\le C_D\left(\xi_u^2+
\sum_{z\ {\rm ordinary\ child}} e_{uz}
\left[\frac{(f_z-f_u)^2}{d_u^2}+ E_z\right]\right). \qquad (4)
```

Here $z$ indexes child vertices, with $`f_z`$ the input probability and $`E_z=0`$ for leaf children. To verify (4), the squared shift of the intercept from $f_u$ is bounded by a constant times $`d_u^2\xi_u^2+(\mu-f_u)^2`$. Use $c_0$ or its complementary version according to the smaller margin of $f_u$. Jensen bounds the latter square by the single-slot mean squared deviation. The variance of the sum is $l$ times the single-slot variance by conditional independence. Bound this by $l$ times the same mean squared deviation, compare each child to its own reference first, and use the bounded reference ratios. Clipping toward $f_u$ only decreases squared deviations. The same upper bound holds **before** clipping.

Unroll (4) over at most $`D+1`$ edges. The squared edge and tagged budgets just proved give $`E_v\le Q^{-0.37}`$ for sufficiently large $Q$, also for the pre-clipping second moment. Hence the intercept shift is at most $`d_v Q^{-0.18}`$ and the normalized variance in (3) is at most $`Q^{-0.37}`$. For a group child each centered summand divided by $d_v$ has absolute value at most $`C_D(Q^{-\gamma_{i+1}}+\theta)`$ by the child clipping interval and ordinary edge condition. For a leaf child use $`C_D\theta`$ by the correcting-scale bound. These bounds are smaller than $`Q^{-\gamma_i}`$ by a fixed power of $Q$ at fixed $D$. Consequently exceeding the clipping interval has negligible probability. Explicitly a centered independent sum with term bound $b_0$ and variance $V$ has two-sided tail at distance $t$ at most $`2\exp(-\min(t^2/(4V),t/(2b_0)))`$ by the exponential series bound at tilt at most $`1/b_0`$, with deterministic cases immediate. Apply this at $`t=Q^{-\gamma_i}/2`$ in normalized units.

Since $l$ is polynomial in $Q$, the expected clipping change is negligible. At each node the unplanted law is the uniform mixture of the laws planted at each descendant leaf. Thus conditioning on any fixed planted leaf costs at most a factor $N$ for the expected absolute clipping change. For a fixed planting position the other slots are still independent fillers. The conditional interpolation identities therefore propagate the prescribed means with only negligible additive error over the whole path, except for the explicit dormant sparse excess (2). This argument uses no identification of the planted positions by the answer rule.

## Exact correction and conclusion

Specify the target before any question. For state $x$ use uniform on $`C_x`$ with weight $`1-2(D+1)/r`$ and uniform on each of its $`D+1`$ ancestral group sets with weight $`2/r`$. This is within $`2(D+1)/r`$ TV of the leaf law. Let $g_x$ be the mean answer probability in the non-reveal branch under the construction. Equations (2) and (3), together with the weighted prescription, show that

```math
g_x=b_x+e_x+e'_x,\qquad
|e_x|\le\frac1r\sum_{v\ {\rm ancestor}}\bar p_v+o(1/(Kr)).
```

The only additional error $`e'_x`$ is from dropping a distance at most $`Q^{200}/r`$ to a pole. A positive such error has $`b_x\ge1-Q^{200}/r`$ and a negative one has $`b_x\le Q^{200}/r`$. Hence

```math
0\le B_x(T)-(1-\Delta)g_x\le\Delta .
```

Indeed the lower bound has available slack $`(\Delta-2(D+1)/r)b_x+(2/r)\sum_v p_v`$, which absorbs positive errors. The root contributes at least $`1/K`$ to the sum. The complementary argument absorbs negative errors using $`1-b_x`$ and $`1-p_v`$. On reveal answer with probability equal to the middle difference divided by $`\Delta`$. This is a table lookup for an observed state and gives exact means. The two trivial events take constant answers.

All branching choices, target rows and answer functions are finite. One answer table per event works on all states. The single-rule overlap upper bound used only the support hit of arbitrary posterior decisions, not any symmetry restriction on their choice. The limit in the opening claim now follows.

## Status and comparisons

This is a handwritten construction. Its critical checks are the two-sided repair margins, the conditional response in mixed tagged lists, and the exposure-weighted sum in (4). The sparse branch uses larger branching precisely to make the exponent in (2) negative at every possible stopping depth. Sampling only after revealing the final group would multiply same-group spill by too much. The [fixed-depth symmetry test](i20-synth-exchange.md) is consistent with the order of limits here. A fixed span plus sparse residuals from the [factorization test](i20-synth-value.md) cannot be assumed on the typical full trees, which have many changing leaf coordinates. No claim of literature priority.

### Handback on program redirect

**Candidate, independent review pending.** The proof above is the current argument. No new size refinements are being pursued. Review should try to break the uniformity over all anchor subsets in (1), the dormant subtree accounting in (2), suppression of opposing extreme tags, and the conditioning and exposure factors in (4). If any of these fails, the unrestricted power saving is unestablished. None is formalized in full.

```sh
python3.13 -B metrics/information-dec20/i20-value-tree.py
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-value-tree.lean)
```

[Python](i20-value-tree.py) tests the single-level conditioning identity on 10,912 records across two tag orientations and three depth calculations. [Lean 4.19.0](i20-value-tree.lean) checks only the sparse exponent sign and tagged margin arithmetic after clearing denominators. Reported axioms are `propext`, `Quot.sound` and for margins `Classical.choice`. These controls are narrow author checks.
