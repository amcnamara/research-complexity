# Extra uses cannot buy the missing half

**Strengthening of the length bound for lift.** The [three-copy proof](length.md) answers the assigned question. Here I allow **unlimited multiplicity** in exactly the same input and output formats. All the guarantees there suffice separately, including just promised colour on the [unique six-edge family](six.md). Let $`\mu_p`$ count the occurrences of source position $p$ across both maps, including both signs. For each fixed integer $`b\ge4`$,

```math
N\ \ge\ \sum_{p=1}^{L}\max\{7/2,\min(b,\mu_p)\}-o(L). \qquad (1)
```

In particular, if $H$ counts positions occurring at least four times, taking $b=4$ gives $`N\ge(7/2)L+H/2-o(L)`$. When all multiplicities are bounded by a fixed constant we can remove the truncation in (1). The error can depend on $b$. The proof gives no such removal at unbounded multiplicity.

This also quantifies the relation between width and use. On a linear-length subsequence $`m\ge(7/4+H/(4L)-o(1))s`$. If the leading factor $7/2$ is ever attained, then all but $o(L)$ positions must have exactly three uses, and these must generally be in different records. At bounded multiplicity, almost half a source length of **constant name slots** is then necessary. With unlimited use, a forced-zero high bit of an argument of the first gate can replace every zero constant, and its negation every one constant. The distinction between extra space and literal constants is essential.

## 1. Two scales for the circuit

It suffices to consider $`N\le K sk`$ and $`m\le K s`$ for a fixed $K$, since the right side of (1) before the error is at most $bL$. Use two small fixed dyadic fractions $`\tau\le\gamma`$, set $`r=\gamma s`$ and $`t=\tau s`$. We choose $`\tau`$ much smaller than $`\gamma`$ as needed. Make the following changes to [the ordered circuits](records.md#realizing-the-test-in-ordered-pairs).

* Reserve the first $256r$ and last $16t$ wires. The pool is $[2r,130r)$ and the zero and one anchors are $r$ and $`r+2^j`$ for $`j\lt\ell=\log_2 t`$. They are earlier than the pool. Use the aligned table $[192r,192r+t)$, preparing the $5t$ wires just before it. The middle still uses $t$ selectors, with ordinary gates indexing the table by their low $`\ell`$ bits. The [promised variant](six.md#wiring) has the same costs.
* For controls, first choose a constant $P$ with $`P\gt K/\gamma`$. Restrict the $`128r\ell`$ candidate first-name positions to those of multiplicity at most $P$. At most $`Ksk/P\lt rk`$ are lost. To choose the $6t$ controls while avoiding $t$ forbidden fields, the greedy procedure excludes at most $`(t+6Pt)w+6t\ell`$ additional candidates. This fits for sufficiently small $`\tau`$ since $`\ell/k\to1`$ and $`w\le2k`$. Each name field thus carries at most one distinct control position and none of the forbidden fields carries any. At most $6Pt$ records touch controls.

Here $P$ is just a numerical cutoff for the pool. It can be much larger than the threshold for ordinary gates below. Keeping the pool large relative to the number of active queries avoids assuming that control positions have small multiplicity near the start of the source.

The [two-record test](records.md#two-record-test) and [its promised version](six.md#the-promised-version-of-the-two-record-test) need no multiplicity bound on the **other** positions. Their designations and common cut concern only reopened bits, with at most two retained records each. In the application every such bit still has at most three occurrences overall. After pinning the words meeting at most nine specified records, all other dependence of the certificate is tested by record outputs and joint tests. Control values are fixed when forming each rectangle. Record sizes and the number of target vertices are unchanged.

## 2. The exceptional positions of low multiplicity are scarce

Call a source argument position good if it occurs exactly three times in three different records, all in names. Call it bad if it has multiplicity at most three and is not good. Every other argument position has multiplicity at least four. There are $o(sk)$ bad positions.

Indeed at most $8m$ source positions touch target truth slots. If, after discarding those, a fixed positive fraction of argument positions were bad, each would touch at most two records. Repeat [the distinct-record proof](records.md#consequence-for-distinct-records) with the two scales above. Discarding the reserved ends and selectors costs $O((r+t)k)$ positions and protecting the control records costs $O(Ptk)$. The high bits discarded cost $`O((k-\ell)s)=O(s)`$ for fixed $`\tau`$. First choose $`\gamma`$ small, then $P$, then $`\tau`$ small enough to leave a fixed positive fraction. The selectors at the end of the middle interval are fixed in this test, so their own multiplicities are immaterial. Reopening the chosen bad positions in $t$ distinct ordinary gates gives the same contradiction. This proves the assertion and gives $w=k+O(1)$ with $`w\ge k`$ eventually.

## 3. Repeating the majority count with a fixed threshold

Let $`d\ge b`$ be any sufficiently large fixed integer. We count a slot of a target name field toward its density only when the copied source position is an **argument position of multiplicity at most $d$**. A field is weak when this count is less than $`2\theta k`$. Count good positions by majority map as before, so $`A_S+A_P`$ is exactly the total number of good positions. We claim that for each $`0\lt\delta\lt1`$ and arbitrarily small fixed $`\theta\gt0`$,

```math
A_R\le2kW_J+\delta sk \qquad (2)
```

eventually, with $J$ the other map. The threshold $d$ can be fixed as large as desired before choosing these parameters. Here are the changes to [Sections 2–5 of the proof](length.md#2-reserve-later-selectors-and-protect-the-controls).

**Late gates.** Under failure of (2), choose the late interval containing between $`\delta sk/16`$ and $`\delta sk/8`$ positions counted by $`A_R`$. The initial reservation now costs $O(rk)$, made small by choosing $`\gamma`$. Require any candidate selector to have at most $P'k$ total occurrences over both its argument names, where $`P'\gt 200K/\delta`$ is fixed. This discards at most $Ks/P'$ gates, accounting for at most $2Ksk/P'$ positions. Gates with neither argument supplying $`\delta k/100`$ majority positions still account for at most $`\delta sk/50`$. There are enough candidates to choose $t$ selectors. Each marked majority position occurs at most once in $J$, giving at most one dominant field per selector. Forbid exactly these fields when choosing controls.

**Restriction.** Among the ordinary low bits use only positions of multiplicity at most $d$ for the simultaneous restriction, fixing the rest to any legal table addresses by choosing their low bits. They are independent low positions in aligned names. A field of density at least $`2\theta k`$ can have fewer than $`\theta k`$ available slots only by using at least $`\theta k`$ counted slots from the reserved ends, selectors or high bits. Such slots number at most $`O(d(r+t)k+d(k-\ell)s)`$. High multiplicity positions outside this count can remain fixed, regardless of their total number of occurrences.

The [bias proof](bias.md) works at fixed multiplicity $d$. The conflict graph needs at most $(d-1)w+1$ colours and the mean owner count per designated field is at least $`\theta k/d`$. Its variance is still at most $w$. Conditional agreement variance is at most $2(d+1)w$ by counting dependent pairs, so all but $o(s)$ designated names simultaneously have at least $`w/2+\theta k/(4d)`$ agreements for some choice. Allow changes of up to $`\theta k/(8d)`$ slots, leaving a linear bias. The same binomial tail gives $`|Q|=o(s)`$.

Set $`\lambda=\theta/(100d)`$. The selectors and controls together touch at most $P'tk+6Pt$ slots that need to vary during their programming. Set aside fields with more than $`\lambda k`$ such slots. Including the previous exceptions, the number of fields set aside in addition to weak fields is at most

```math
O\left(\frac{d(r+t)}{\theta}+\frac{P't}{\lambda}\right)+o(s). \qquad (3)
```

The $`6Pt/(\lambda k)`$ contribution is $o(s)$ since all parameters are fixed. Thus the same $`\lambda k`$ budget for reopening low positions remains. The weak fields exclude at most $`2\theta k W_J`$ good positions since $`d\ge3`$.

**Common set and misses.** In (5) of [the length proof](length.md#positions-still-available-for-the-test), the costs besides the late interval and weak fields are now bounded by the count (3) times $w$, plus $O((r+Pt)k)+o(sk)$. For (7), fields independent of the selected argument cost one index each plus at most $6Pt$ control alternatives. There are at most $P'k$ dependent fields, each nondominant one still contributing at most $`2^{k-\delta k/200+1}`$ indices. Thus the common set has size at most $`W_J`$ plus (3), $6Pt$ and $o(s)$. The dominant field still contributes at most one further index per choice.

For clarity, choose $`\theta`$ small enough to make the weak-field loss small relative to $`\delta sk`$. Then choose $`\gamma`$ so terms in $r$ in the position losses and in the common set times $2w+4$ are also small at this scale. Fix $P$ as above and finally choose $`\tau`$ to make all terms in $t$ small enough and satisfy the pool constraints. Each loss can be made an arbitrarily small fixed fraction of $`\delta sk`$ in this order, besides the preassigned late loss at most $`\delta sk/8`$. In particular the [bounds (6) and (8)](length.md#4-allow-one-extra-read-to-follow-a-selector) hold. The sampled positions for reopening are good, hence have only three occurrences. Their thinning and the erased-record contradiction apply unchanged, proving (2).

## 4. Charge disjoint slots

Let $`W=W_S+W_P`$, $u=kW$, $`A=A_S+A_P`$, and let $V$ be the total number of occurrences of argument positions with $`\mu_p\le d`$. Count all of $V$, even occurrences in target truth tables. By (2) and the definition of weak fields,

```math
A\le 2u+2\delta sk,\qquad V+u\le N+2\theta k W. \qquad (4)
```

Indeed the slots in weak names outside the $V$ count number at least $`(w-2\theta k)W`$. Those slots may contain copies of very frequent argument positions. This is why their occurrences were excluded from $V$.

Let $E$ count bad argument positions and $X$ count argument positions of multiplicity greater than $d$. Bound twice the desired price over argument positions.

```math
\begin{aligned}
\sum_{p\ \mathrm{argument}}\max\{7,2\min(b,\mu_p)\}
&\le 2V+A+7E+2bX\\[0pt]
&\le 2N+4\theta kW+2\delta sk+7E+2bX .
\end{aligned}
```

A good position costs one more than its doubled use count. Each bad position needs at most seven extra units, and the intermediate multiplicities from four through $d$ are completely paid by $2V$. Beyond $d$ pay at most $2b$ per position as an error. Now $E=o(sk)$, $`X\le N/d`$, $W=O(s)$, and the omitted source truth positions add at most $8b(s-3)$ to the doubled price. For fixed $b$ take $d$ arbitrarily large and $`\delta,\theta`$ arbitrarily small, taking the limit in $k$ for each fixed choice. This proves (1).

If $N=(7/2+o(1))L$, then $H=o(L)$ by (1), giving $A=(2-o(1))sk$ by Section 2. For a fixed multiplicity cap, take $d$ at least that cap. At least $(1-o(1))sk$ name slots lie outside the $V$ count by (4) and the weak-field estimate as the tolerances tend to zero. Only $O(s)$ of them can carry copies of source truth entries. This proves the stated constant count in this regime. The bound for $m$ follows from $N/(sk)=4m/s+o(1)$.

## Verification and scope

With Lean 4.19.0 from `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-leading-length/Charge.lean`. [Charge.lean](Charge.lean) proves the price comparison per argument, sums it over arbitrary lists and applies the two finite hypotheses (4) with integer error budgets (round up if needed). For `Leading.Charge.charge`, `sumCharge` and `bound` the reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Identification of the counted sets and proof of the hypotheses are handwritten. The [earlier checks and literature comparison](length.md#author-checks-and-provenance) apply. I tested this extension after the capped proof, with concentration of high multiplicity positions in the control pool as the adverse case. This is a candidate structural lower bound on literal projections. The sharp leading constant and the unrestricted explicit separator question remain open here.
