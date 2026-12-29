# Order only after matching some moving permission bits

**Decision obstruction.** In the [interleaved cut inequality](../l3-active-fraction/bypasses.md#interleaved-gates-and-actual-variations) at `94143a0ad0f82e54083bf673324c23503ee436b6` one could handle many signed side wires, but the other observations needed a common ordering rule. Here the observations can violate that order even at large distances. They can include a linear number of independently varying raw permissions, or read **all** of them at different positions of the same sweep. The relevant observations, permissions and even their placements on paths may change at every comparison. This is a condition on the actual circuit with a single required bit. It does not assume auxiliary reports.

Keep [the experiment](../l3-active-fraction/order.md#exact-cost-of-using-the-two-counts) and the [three lower premises](../l3-active-fraction/spread.md#a-hard-product-inside-the-controls). The proof works for residual correctness alone, hence for the two full closures at the literal cap $`P^8`$. Fix any other polynomial degree before choosing constants if desired. For $`1\le\lambda\le\ell`$ the bound is

```math
       \lambda\,2^k+\ell\sum_j(r_j+1)2^{u_j}=\Omega(P).              \qquad (4)
```

The condition below suffices even when it holds at only a fixed positive fraction of the tests on typical successful paths. The proof also gives a price in the number of needed permission bits if this condition is dropped.

## Physical accounting and the comparison

Fix a deterministic physical circuit, delete gates with no path to the answer and fix a topological order. The actual NOT inputs in this order form an integer $p$, first bit most significant. Let $G$ be the output and $k$ the number of NOTs. Increasing raw inputs cannot decrease $`2p+G`$ since a first different NOT input must increase when all earlier signs agree. Any constant comparison of this integer is a positive circuit of polynomial size. Substitute the complemented digits of a proposed constant for the NOT outputs and compare lexicographically with the proposal. At the first difference all preceding substitutions were correct. The final digit is used only on equality of the word. This applies also in ancestor cones.

Mark any polynomial collection of side wires in groups $j$, with $`r_j`$ ordinary marks and a set of $`u_j`$ physical NOTs closed under NOT ancestors including all NOTs in those marked cones. Permit their input and output taps as well. First keep these groups fixed for the grid test. The simultaneous version below also allows choosing them after the draws. Use the following vector $E$ of increasing integers.

* For each NOT in their union use its own NOT ancestor word followed by its actual input.
* For each ordinary mark $A$ use $`2p_A+A`$ for the actual word of **its** NOT ancestors, including the gate itself when it is a NOT.

Use one copy per distinct coordinate if desired. All comparisons needed are at fixed thresholds, one per coordinate. Writing $`S=\sum_j(r_j+1)2^{u_j}`$, the joint vector changes at most $2S$ times along any increasing or decreasing input line. In each group the NOTs in order contribute at most $`\sum_{d=1}^{u_j}(2^d-1)`$, and the marks at most $`r_j(2^{u_j+1}-1)`$. This counts possible changes. It never charges a shared gate twice in physical size.

For a directed link from one word to another call the following a sufficient cut test. Each raw-to-answer path must meet a side mark or tap as above, or a signal computed without NOT ancestors by positive gates (a raw input is allowed) which does not decrease on **this link**. One may use a different such signal on each path, in each direction and on each actual pair of words. One may use the fixed regional observations and filters of [the earlier installation](../l3-active-fraction/bypasses.md#hard-data-and-a-compensating-prefix) wherever their constancy is justified. Only actually available gates count.

When $E$ does not decrease componentwise this test implies $`2p+G`$ does not decrease. To see it, trace back from a falling first differing NOT input or, if all signs agree, a falling output. If the NOT belongs to a side group, its own integer rules out the fall immediately. Otherwise follow decreasing positive gates back to a raw source. An earlier NOT output cannot fall. Each ordinary mark encountered on the trace has its own signs fixed, so its integer forbids a fall. This applies also to an input tap of a later NOT, whose own earlier signs all precede the traced endpoint because the tapped input is already upstream. An output tap of an earlier NOT is fixed. If the trace ended at a NOT, continue forward on any path to the answer. A positive observation with no NOT ancestor cannot be downstream of this NOT. A downstream mark or NOT tap would put the traced NOT in the ancestor-closed union. Thus a raw-to-answer path would miss the required cut, a contradiction. This is the [interleaved argument](../l3-active-fraction/bypasses.md#interleaved-gates-and-actual-variations) applied separately to each link.

A second, sometimes simpler, sufficient test permits even **signed** intermediate observations. Trace raw paths through only AND and OR gates to the answer or to **any** NOT input, stopping before the NOT. Require a side mark, tap or signal nondecreasing on the link on each such path. The latter signal can have other incoming branches containing arbitrary signed ancestors. Only paths starting with a raw port need this test. A backward trace hitting the output of any earlier NOT was already impossible. The same proof works. One can also check only decreasing traces to a candidate first differing input or to the answer on a tie. This last semantic criterion by itself need not be easy to establish.

## The permitted moves

Use the [hard product and prefix](../l3-active-fraction/bypasses.md#hard-data-and-a-compensating-prefix). We recall the needed parameters to specify the quantifiers. On the fixed host choose $`h=\Theta(P/\ell)`$ small tasks on $`\lceil C\ell\rceil`$ owners each, with at most $`b_*=O(C\ell)`$ physical permission bits per task, one port per bit. Use the large controls and a coherent carrier with $`N=\Theta(P)`$ additional nested permissions. If using the one-sided filters, fix the controls by the cited hard laws after choosing those filters. Otherwise use the fixed passing left and failing right controls. Start at top on all small tasks. At step $t$ replace the fresh task at top by a successful coherent row $e$ drawn independently as below. Earlier tasks keep their successes, later tasks remain at top. For prefix $i$ write $`x(t,i)`$ for this post-step word. It is in $X$. Every failed substitute on that task at every prefix gives a word in $Y$. This uses the actual disagreement and actual closures, including when the substitute is obtained by deleting permission bits.

Write $`b=b_*+\lambda`$. At step $t$ test every center $`b\le i\le N-b-2\lambda`$. Use the two positives

```math
             x=x(t,i),\qquad z=x(t,i+2\lambda).
```

For each failing substitute $f$ take $y(f)$ at prefix $`i+\lambda+|e|-|f|`$ with the same other tasks. This is within $`[i-b,i+b]`$ and gives successive **total weight** increases exactly $`\lambda`$. The positives $x,z$ are comparable. The two links through $y(f)$ generally are not.

Here is the new allowance. Choose a set $B$ of fresh permission positions, **after** the whole circuit, all successful draws and the center are known. For every failure agreeing with $e$ on $B$ and satisfying $`E(y(f))=E(x)=E(z)`$, require the cut test on both links. The cuts themselves may depend on the failure. Let $`a(t,i)`$ be the minimum size of such a set. It is finite since the entire fresh word excludes all failures. This definition charges neither a gate named ahead of time nor the number of positions used across different centers. For (4) it suffices that with probability bounded away from zero a fixed positive fraction of the $`h(N-2b-2\lambda+1)`$ tests have

```math
                              a(t,i)\le q=\lfloor A\ell\rfloor        \qquad (5)
```

for fixed $`A\gt0`$ chosen before the hard piece constant $C$. No raw probe is given to the circuit for free. Condition (5) concerns how much agreement suffices to rule out a decrease of the observed signals on the comparisons, even if computing them required many raw probes. Below are criteria on the wiring which guarantee it.

## A failure retaining any chosen positions

For a fixed polynomial comparison price one can take the success law on each fresh task with the following property. Every positive test at this price rejecting every failure accepts probability at most $`2^{-\kappa C\ell}`$, for fixed $`\kappa\gt0`$ and all sufficiently large fixed $C$. Indeed [the direct price](../l3-product/product.md#the-map-and-constants) from induced packing, the full fixed-alphabet Index lift and connected rational Tseitin degree is at least $`2^{cC\ell}`$ for constant $`c\gt0`$ on coherent rows against the failing columns. If tests always removed a larger fraction of the remainder, the OR of $`O(P2^{\kappa C\ell})`$ of them would cover the at most $`2^P`$ coherent rows, still rejecting all failures. This contradicts the price by taking $`\kappa\lt c/2`$ and then $C$ sufficiently large. Use the uniform law on the nonempty remainder. Constants in the permission count are independent of $C$. The same reasoning applies on pruned tasks of at least half this size with smaller $c$.

Condition on the past and fix $t,i$. Put $`i_-=i-b`$. Conjoin the positive comparisons that every coordinate of $E$ at the left prefix is at least its **pre-step** value there. Denote this positive test of the fresh word by $H$. Its thresholds are fixed before seeing $e$. For each set $B$ of at most $q$ positions and each guess of its contents, let $`B_0,B_1`$ split these positions into guessed zeros and ones. Use the positive test

```math
         H(d\setminus B_0)\ \land\ \bigwedge_{r\in B_1} d_r .         \qquad (6)
```

The zero clamp is substitution by constants, not a test for absence. The number of tests per center is at most

```math
   \sum_{a=0}^q \binom{b_*}{a}2^a
     \le 2^{O(A\ell\log_2(2+C/A))}.
```

Use $C$ large relative to $A$ and the fixed permission constant, padding the permission bound before counting. The exponent grows sublinearly in $C$ times $`\ell`$ for fixed $A$. Choose $C$ so that even after multiplying by $`h(N+1)`$ the union bound against $`2^{-\kappa C\ell}`$ tends to zero. The comparison price for **one** test is polynomial with degree fixed independently of $C$. The tests are proof devices, not a physical enlargement of the supplied decision.

Except with probability $o(1)$ simultaneously, whenever $H(e)=1$, for **every** such $B$ use the correct guess. Test (6) accepts $e$, so it accepts some failure $d$. Then $`f=d\setminus B_0`$ still fails by downward closure, agrees with $e$ on every chosen position and satisfies $H(f)=1$. The conjunction on the unclamped ones is essential. Just testing a condition on a smaller input without preserving these ones would not fix the chosen bits. Different choices may give different failures.

## Counting all surviving centers

Call a center stable if $`E(x(t,i-b))=E(x(t-1,i+b))`$. The corners are comparable. By monotonicity $H(e)=1$, and $E$ agrees there with its value at every post-step prefix in that range. Use $`b_*\ge\ell`$ by padding the bound, so $`2\lambda\le b`$. Thus $z$ is included. The failure just obtained at the left prefix keeps the same value of $E$, by the top bound at that prefix. At its compensated prefix the top at the right corner is still an upper bound. Hence both links of the chosen triple have equal $E$.

At each stable center satisfying (5), take that failure. The cut tests give

```math
              2p(x)+1\le 2p(y(f))\le 2p(z)+1,\qquad p(z)\ge p(x)+1.
```

Along the positive line of one step, $p$ is nondecreasing and at most $`2^k-1`$. Summing the differences with offset $`2\lambda`$ telescopes to at most $`2\lambda(2^k-1)`$ per step, counting even overlapping centers.

Write $v$ for the average over prefixes of the number of vertical steps changing $E$, and $w$ for the average over pre-step words of the number of horizontal changes. At most $`(N+1)v+2bhw`$ centers are unstable. Test first the vertical edge at the left endpoint, then the horizontal interval of length $2b$ on the pre-step line. Each horizontal change can spoil at most $2b$ centers. Put $`n_0=N-2b-2\lambda+1`$. On the same high-probability event the number $Q$ satisfying (5) obeys

```math
 \frac{Q}{h}\ \le\ 2\lambda(2^k-1)+\frac{(N+1)v}{h}+2bw,\qquad v,w\le 2S.            \qquad (7)
```

This proves (4) under the stated fraction condition by intersecting the two events. If $`\lambda 2^k=o(P)`$ and $`S=o(P/\ell)`$, **all but a vanishing fraction** of center-step pairs require more than $`A\ell`$ positions. In particular the mean over centers of the sum of their minimum prices across steps is $`\Omega(P)`$. On average over steps the sum over centers is $`\Omega(P\ell)`$. These are prices of agreements, not a claim of that many distinct gates. The same conclusion up to fixed fractions applies when both terms have sufficiently small coefficients. One may replace the side bound in (4) by the actual changes in (7).

With no paid signed sides and a positive vector determining the answer, if its actual outputs increase on both links of certified triples, there is also an ordered conflict interpretation. Choose a line with a positive fraction of these centers. Keep centers greedily spaced at least $`2\lambda`$ apart, using the intervening comparable positives. For any consistent two-score representation increasing in that vector, $a$ cannot decrease on the links and $`b'`$ must rise strictly on each positive-to-negative link by the ordered implication. Thus $`\Omega(P/\lambda)`$ disjoint conflicts are necessary. This does not impose any named hit or subanswer.

## Choosing the side wires after the successful path

One can make the necessity test simultaneous over **all cheap groups in the physical DAG**, not just their cuts, histories or chosen positions. Fix the circuit and the installation including the hard task sizes and controls. For one fixed choice of side groups call a step exceptional if the conclusion from (6) fails at any center for any allowed pin set. Conditional on the whole preceding history this costs at most $`P^{-\delta}`$ for some fixed $`\delta\gt0`$, by the same union bound. For any specified $a$ steps the chance all are exceptional is at most $`P^{-\delta a}`$ by iterated conditioning. No independence across centers is needed.

With budget $`S\le s_*`$ the number of choices to protect is at most $`P^{c_1(s_*+1)}`$ for constant $`c_1`$. Encode the ordinary marks and the included NOTs by gate or wire names, with delimiters. Indeed $`\sum_j(1+r_j+u_j)\le 2S`$, the circuit has fixed polynomial size and every tapped NOT may already expose both incident signals. Alternatively record just the union of the marked wires and included NOTs. Their **own** ancestor integers, hence the whole test $E$, are determined. For $`a=\lceil\epsilon h\rceil`$ the probability that some such choice loses at least $a$ steps is bounded by

```math
                 P^{c_1(s_*+1)} 2^h P^{-\delta a}.
```

For each fixed $`\epsilon\gt0`$ this vanishes even exponentially in $P$ when $`s_*\le c_2 P/\ell`$ with sufficiently small $`c_2\gt0`$. Delete those exceptional steps separately for each selection. Now (7) holds simultaneously with the additional term $`\epsilon n_0`$ on its right, since fewer than $`\lceil\epsilon h\rceil`$ steps are lost. Take $`\epsilon`$ smaller than half the fraction required in (5). Larger side budgets already give (4). If $`s_*=o(P/\ell)`$ one may instead take $`\epsilon=o(1)`$ slowly enough for the probability to vanish.

Thus (4) still follows even if the most favorable side wires and groups are picked **after the path**, and the links are then certified using different observers and different pin sets. The statement needs a common side account, or a union with the stated budget. It does not grant a fresh budget at every link. If several groups are used at different links, equality of the union coordinates suffices for any subcollection. There is no union bound over all possible circuits or a change to controls made after inspecting the draws.

## Examples with no common order on every observed output

* In addition to the [previous lagged observations](../l3-active-fraction/ranks.md#a-class-of-permitted-observations) take any fixed subset of the small-task raw permissions, with at most $q$ of them per task. Pass all of them, or arbitrary shared positive circuits on them, to the signed decoder. All those raw permissions tie on the tested links by choosing just the pertinent ones in the fresh task. They can have $`\Theta(P)`$ total size and joint chain height. To see the latter take unused permissions starting from one coherent row per task and enable them one at a time, keeping the controls fixed. The tasks have linearly many such permissions in their own size. A raw permission can decrease on a compensated link to a failure while total weight rises. For example delete a used permission by setting the fresh task to bottom and compensate in the prefix. A common lag rule on all opposite residual signs would exclude this wire.
* For a moving set, partition the **weight** levels into consecutive intervals of any width, even $`\lfloor\ell^2\rfloor`$. In each interval permit any new list of at most $q$ fresh permissions **per task**. For a listed bit use the signal that is zero below the interval, equals that bit within, and is one above. For each link of the triple, only signals whose interval contains both weights can decrease. Since these intervals form a partition and the middle weight is common, at most one list is relevant. Match just its fresh positions. These signals can collectively use every permission, with linearly many simultaneous exceptions to ordering. They are ordinary positive gates using weight cuts, and they can be shared without any disjointness. They can themselves be replaced by arbitrary positive recombinations with the other signals passing the test.
* More generally, it suffices that the conditional ordering be certified by a common transcript of at most $q$ adaptive fresh-bit reads per triple. The transcript on $e$ determines the set to match. Every failure matching it follows the same adaptive choices when run with the same auxiliary conditions. If different queries use different auxiliary conditions include **all** positions needed for both links in (5). Per-output probe counts without a union bound on positions do not suffice.
* For the simultaneous affine ranks use the [independent padding directions](../l3-active-fraction/ranks.md#independent-padding-directions) in place of the single prefix. Good centers use the diagonal of that construction. For a failure with score increment $`\sum_v c_v v`$ the negative has prefix lengths $`i+\lambda-c_v`$ and score displacement $`\lambda\sum_v v`$, within the same two corners. The second link to $z$ has that same displacement. Clamp only fresh coordinates in (6), leaving all padding directions untouched. Thus the proof permits all the earlier joint rank observations along with these new exceptions. The weight-interval example continues to work since both total-weight changes are positive. No extra premise about the alphabet or graph is needed.

Only the number of relevant fresh permissions is limited in these examples. All physical gates, all actual NOTs, crossing bypasses in both directions and the shared decoder remain paid. The first failed unrestricted premise is a bound on (5) or on the variation of the wires one moves to the side account to achieve it. A circuit with every raw permission available can bypass the probe limit, even with no feedback at the positive inputs. The [controls and limits](decision.md) distinguish these cases.
