# A single transcript range across many local experiments

**ESCAPE · circuit · candidate.** Suppose we can predict the actual NOT inputs from counts on many disjoint classes of port locations. The classes may all be sublinear. Even a list bound **one class at a time**, conditional on the remaining port values, suffices. We can use all the classes together with a single charge for the transcript range. This gives a growing-window implication when the product of the number of classes and the list length is at most $`O(v^{1-\epsilon})`$. The estimate behind this implication applies to unrestricted producers. I do not know how to get the predictive hypothesis for every separator.

Keep the [exact host and price](spread.md#exact-scope), with one choice before budgets, one separator, $`P=16v`$, size $`s\le P^8`$, $k$ NOTs, $`M=2^k`$ and integer $p$ formed by their actual input bits in topological order, first bit most significant. Keep the three [checked lower premises](spread.md#other-choices-and-the-remaining-gap). They are not needed for this forward implication. Use [the window convention](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/pair.md) for $`H(n,d)`$, with $`n\ge2`$.

## One program and several local scores

Let $f$ be a nonconstant binary span predicate, with a window $`[u,h]`$ of at most $d$ weights containing both answers. Use $G$ disjoint groups of switches, in any order, in **one** face of the host. Each group $j$ uses $`R\ge2`$ copies of $f$, with one bypass each for the first $`K=R-1`$ copies and a mandatory last copy. It has $`L_j`$ free pads. The answer is the AND of the $G$ group answers, each as in [the pooled experiment](spread.md#exact-scope). Every word on the face has that promised answer. The $`L_j`$ may vary.

Use a fixed bank of $`N\ge c_0v`$ switches. Given disjoint locations for these copies and flags within the bank, use [the ordered routing](routing.md#random-placement-on-a-fixed-bank) with $`GR`$ copies, omitting one flag per group and taking a direct sum of the targets. In particular it suffices that the positions fit and
```math
 GR\left(\frac{n^2}{\log_2(2n)}+n\log_2(2GRn)\right)
 \le \frac{cv}{\log_2^2 v}.
```
Unused switches may be fixed. Choose the remaining port constants for that wiring and fix them for the entire experiment. No resetting a program between the groups is allowed. One may use the [simultaneous observation projection](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/anywhere.md#why-the-same-projection-still-works) to make the old aggregate observations functions of total switch weight as well. Select the interchangeable bank after thinning and before routing data. The correction of the flow order uses only the later data routing. The constants may depend on the fixed observation bounds.

Fix laws on true and false inputs in the window. Let $`\delta`$ bound the true-minus-false acceptance probability of every monotone test of size at most $s$. In group $j$ at stage $`0\le i\le K`$ draw independent blocks, the first $i$ false and bypassed, the others true with no enabled flags. Fill a fixed prefix of this group's pads to give that group total score $w$. Write
```math
 a=Rh+K,\qquad c_j=Ru+L_j,\qquad
 I_j=[a+Kd,c_j-Kd]\cap\mathbb Z,\qquad W=\sum_{j=1}^G |I_j|.
```
Assume each $`I_j`$ nonempty. All scores in $`[a,c_j]`$ are feasible. Call stage zero at $a$ the start and stage $K$ at $`c_j`$ the end of the group. Both always have answer one.

Choose $`(j,w)`$ uniformly from the $W$ pairs, then choose a uniform stage in that group. Independently put each earlier group at its end and each later group at its start, with independent draws there. The predictor may see $`j,w`$ and the **entire exterior** of group $j$, including all other groups' samples. Let $`\Pi`$ denote its probability of success with at most $b$ guesses for $p$. It can change lists at every score. It cannot see the chosen local stage. Equivalently this averages ordinary pooled experiments with outside constants fixed. This variation of the experiment is useful even when each $`I_j`$ separately is very short. It does not assert a long score interval for one chosen group.

## Bound for arbitrary producers

Put $`g=1-M\delta`$. Then
```math
 0\le M-1-GK g,\qquad
 \Pi\le \frac bR+\frac KR
 \left(b\delta+\frac{d}{W}\left(M-1-GK g\right)\right).
 \qquad (1)
```
In particular, when $`g\ge0`$ there is just one $`M-1`$ in the bound even if $G$ grows. A separate application of the one-group estimate would pay $`G(M-1)`$.

Fix $j$ and an exterior $y$. Write $`F_i(w,t)`$ for the upper tail at $t$ of the local transcript in this context, and $`m_i(w)`$ for its mean. These are nondecreasing in $w$ by adding padding and using the first differing NOT input. The supervisor's [single-step inequality](https://github.com/amcnamara/research-complexity/blob/598f7b1fdf216aa9998e4e83838e3c3e425174c7/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-184842-hour-four.md#how-much-probability-can-a-short-transcript-list-carry) gives, for $`i\lt K`$ and $`w,w+d\in[a,c_j]`$,
```math
 F_i(w,t)\le F_{i+1}(w+d,t+1)+\delta
 \qquad (0\le t\lt M).
 \qquad (2)
```
Indeed, condition on all other blocks of this group. Use a monotone test comparing the pair of transcript and answer with $`(t,1)`$, costing at most $s$ by [the cut comparison](routing.md#proof-by-tests-with-a-common-threshold). For this test only, use the fixed prefix length $`w-S-u`$ with $S$ the local weight of the other blocks and enabled flags. This dominates the actual pad length on true words. On false words acceptance needs transcript at least $`t+1`$. Raising the current flag and filling to $`w+d`$ gives the next true stage with at least that value. The exterior has answer one in every other group. This last fact is essential in the comparison. The padding length inside the test never depends on an input bit.

Summing (2) over $t$ yields
```math
 m_{i+1}(w+d)\ge m_i(w)+g .
```
Define $`B_j(y)=m_K(c_j)-m_0(a)`$. Iterating forward from the start and backward from the end shows
```math
 m_0(a)+i g\le m_i(z)\le m_K(c_j)-(K-i)g
 \quad\text{if}\quad a+i d\le z\le c_j-(K-i)d .
 \qquad (3)
```
Thus $`B_j(y)\ge K g`$. For each $`1\le i\le K`$, the range in (3) includes **both** $w$ and $`w+d`$ for every $`w\in I_j`$. Cancel the horizontal differences in each residue modulo $d$ to get
```math
 \sum_{w\in I_j}(m_i(w+d)-m_i(w))\le d\,(B_j(y)-K g).
 \qquad (4)
```

For clarity, sum (2) over $i$ at one $t$ and subtract the tails at $`t+1`$ at score $w$. This bounds the sum over the $R$ stages of the point probabilities at $t$ by
```math
 1+K\delta+\sum_{i=1}^K (F_i(w+d,t+1)-F_i(w,t+1)).
```
The unmatched endpoint tails differ by at most one. All differences inside the sum are nonnegative, so on summing over the list they cost at most the sum over **all** $t$, the corresponding mean increases. This is the supervisor's list calculation. By (4), if $`\pi_j(y)`$ is conditional success on the uniform local score and stage, we obtain
```math
 R |I_j|\pi_j(y)\le b |I_j|(1+K\delta)+Kd(B_j(y)-K g).
 \qquad (5)
```

Now let $`E_j`$ be the mean of $p$ on the product law with groups $`1,\ldots,j`$ at their ends and all others at their starts. The exterior in (5) has exactly the common marginal of the two adjacent product laws, independently of this group's sample. Hence
```math
 \mathbb E_y B_j(y)=E_j-E_{j-1},\qquad
 \sum_j\mathbb E_y(B_j(y)-K g)=E_G-E_0-GK g\le M-1-GK g .
```
This cancellation proves (1) by averaging (5). It needs no pointwise ordering of words at two different groups and no independence between the circuit's responses. The mandatory last copies let adjacent experiments share the same positive endpoint law without a new transition or any change to the wiring.

## A growing number of classes

Partition the bank before the final wiring into at most $J$ classes. For example, color the physical ports arbitrarily and use their induced classes on the bank. Suppose that after fixing everything outside any one class, on promised words of a fixed weight in that class the transcript has at most $b$ values. This can be required just on the resulting faces and local scores. One can also fix all the old aggregate observations in this hypothesis when using the projection above. In particular, any $J$ disjoint counts and $b$ possible responses per full count vector suffice. Membership patterns of nested or overlapping **intervals** in one ordering of ports give at most twice the number of intervals plus one classes, by splitting at endpoints. Arbitrary overlapping subsets could have many more classes.

Suppose $`Jb=O(v^{1-\epsilon})`$ for fixed $`0\lt\epsilon\le1`$ and $`M=o(v)`$ on all sufficiently large orders. Take $`R=4b`$ and
```math
 v=\left\lceil C(n^2\log_2(2n))^{1/\epsilon}\right\rceil
```
for a sufficiently large constant $C$. Even $`G=J`$ fits the routing price. Indeed $`JRn^2/\log_2(2n)=O(v^{1-\epsilon}n^2/\log_2(2n))`$ and the term with $`n\log_2(2JRn)`$ is lower order. Discard classes with fewer than $`10R(n+1)`$ positions, losing $`o(v)`$ positions. Use each retained class as one group, with every remaining position there a pad. The margin cost and the switches used for data and flags sum to $`O(JR(n+1))=o(v)`$, so $`W\ge c_1v`$ and every $`I_j`$ is nonempty. These assertions hold uniformly for $`d\le n+1`$.

Set
```math
 d=\min\left(n+1,1+\left\lfloor\frac{c_1v}{16M}\right\rfloor\right),
 \quad D=4\max(M,R),\quad \delta=1/D,\quad T=2n(4D^2-2).
```
The width grows and $`dM/W\le1/8`$ eventually. If a question costs more than $`Ts+T(T+1)`$, the [integer update argument](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/fibers.md#convert-the-gap-into-a-deterministic-decision) gives laws with the assumed test gap. By (1), $`\Pi\le1/4+1/16+1/8=7/16`$. Yet the local lists cover with certainty, a contradiction. In fact any coverage strictly larger than $`7/16`$ for each such pair of laws suffices, even if the lists and valid wiring can then depend on those laws. A smaller fixed positive target can be used by increasing $`R/b`$, $`D/\max(M,R)`$ and the constant 16.

Consequently we get
```math
 H(n,d)\le Ts+T(T+1)=O(nv^{10})
   =O\left(n^{1+20/\epsilon}\log_2^{10/\epsilon}(2n)\right).
```
At fixed $`P^a`$, $`a\gt0`$, the general price is $`O(nv^{a+2}+n^2v^4)`$. On just a host subsequence use $n$ a sufficiently small multiple of $`\sqrt{v^\epsilon/\log_2 v}`$ rounded down and claim only those lengths. The [reverse](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/host.md#reverse-at-a-fixed-exponent) at some fixed exponent uses just the singleton aggregate rank. There is no claim of returning at eight from the displayed forward exponent.

### One possible value

For $`b=1`$ there is a direct sharper price $`s-k`$. Use one mandatory copy per retained class, with no flags. Use the same starts and ends with $`R=1`$ and scores from $h$ to $`u+L_j`$, fixing a true representative in each exterior group at its prescribed endpoint. Within the active group $p$ is a nondecreasing function of score, using the representative and increasing padding. It is well defined on the whole window by the one-value assumption. These functions meet at their adjacent endpoints, so together they have at most $`M-1`$ strict increases. Each increase spoils at most $`d-1`$ possible starts of a constant run of length $`h-u+1\le d`$. There are $`\Omega(v)`$ possible starts across the groups and $`M(d-1)\le c_1v/16`$ with $`c_1`$ reduced if necessary. Hence some run is constant. If it starts at score $t$, fix $`t-u`$ pads high in this group. Every input in the window now has the identical transcript. Cutting every NOT to its output leaves the desired monotone circuit of size at most $`s-k`$. This gives $`O(n^{16/\epsilon}\log_2^{8/\epsilon}(2n))`$ at eight.

For $`b\gt1`$, successive classes may have completely different lists and incompatible branch choices. There need not be just $b$ answers at any **global** total score. Even for $`b=1`$, a vector of class weights can distinguish many words at that score. The new condition is local. It does not give a predictor on the original single law with a linear amount of padding in one class. Neither final wiring information nor the exterior values are free extra circuit gates. They are available only to the mathematical prediction test.

## Checks

[Stages.lean](Stages.lean) checks (3) for the shifted rows $`m_i(a+i d+t)`$ after scaling, the cancellation in (4) and the endpoint aggregation given the averaged local inequalities. Restrict shifted rows to their common range and extend constantly at the ends for the formal monotonicity premise. The last lemma is for the [mask calculation](masks.md). [The replay](stages.py) tests the pooling with two and three groups, two and three stages, unequally many pads, and laws on one and two weights. It takes five statistics with the required tail order, allows nonlinear interactions between groups and computes optimal lists separately for each exterior and score. There were 40 examples, 2,640 exterior choices and 60 pooled bounds, with equality in 18 using the actual endpoint difference. These are finite checks of the calculation. The laws are easy, and the replay does not test a window hardness assumption or prove the routing lemma.
