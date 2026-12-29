# An additive price for a growing initial segment

**GUARD · reuse · literal cap test.** Suppose $`N=2^k=o(P)`$ for a full separator in the [fixed experiment](packing.md#objects-and-prices). The global shift charges some gates repeatedly. To obstruct small packings at a shorter but still growing set of depths one can keep **every old binary gate exactly once**. The useful feature is that the monotone block test can omit the old producer altogether, even when its cost is close to the entire cap.

Put $`l=\lceil\log_2 P\rceil`$, $`D_P=2^l l(l+1)/2`$. For any $`r\ge1`$ with $`R=2^r`$ and $`NR=o(P)`$, replace the first NOT by $r$ NOTs. Assume $`k\ge1`$, as follows eventually from the reviewed lower premises. This gives an exact circuit with

```math
 k'=k+r-1,\qquad 2^{k'}=NR/2=o(P),\qquad s'\le s+D_P+8R-8 . \qquad (11)
```

In particular $`r=1+\lfloor(\log_2(P/N))/2\rfloor`$ grows, with every depth $`j\le r`$ covered by the packing test below. The charge fits at **eight** if $`s\le P^8-D_P-8R+8`$, regardless of the between-NOT gates. Otherwise (11) gives at most $`P^8+O(P\ell^2)`$, which can exceed the literal cap. The first unmet premise for an unconditional same-cap transformation from a saturated source is a way to reclaim that additive cost. Unrestricted optimization might change either order.

## The physical gate replacement

Let $g$ be the original first producer. It is monotone. Use

```math
 w=\lfloor P/(R-1)\rfloor+1,\qquad q(x)=\lfloor |x|/w\rfloor,\qquad T(x)=q(x)+g(x).
```

Since $`q\le R-2`$, this fits $r$ bits. This choice extends [CERT's shift](../l3-cert/shift.md) at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c` by allowing more output digits than the one-extra-NOT case there.

Compute all population thresholds once by [Batcher's bitonic sorter, Figure 6 and Appendix B](https://www.cs.kent.edu/`batcher/sort.pdf#page=3). Pad to $`2^l`$ wires by zeros. A binary comparator uses one OR and one AND. To merge two sorted halves reverse the second half. The ones then occupy a cyclic interval. Compare opposite positions, placing larger bits in the first half. If at most half the bits are ones, the second half is zero and the first half has a cyclic interval of ones. Otherwise apply the same argument to zeros, so the first half is one and the second half has a cyclic interval of zeros. Recursing on the halves sorts at depth $l$ in a merge of length $`2^l`$. The full sort has $`l(l+1)/2`$ stages and at most $D_P$ gates.

For each $`1\le i\lt R`$ compute $`[q\ge i]\lor(g\land[q\ge i-1])`$ at two gates. This tests $`T\ge i`$. At a level of $b$ nodes take the OR of active flags AND their middle thresholds, negate that answer once, and AND the two rails with each parent to form its children. Exactly one parent is live. This uses $`b+(b-1)+1+2b=4b`$ gates and reads the next true digit of $T$. All $r$ digits are thus genuine NOT inputs. From the leaf flags $`F_i`$ form

```math
 z=\bigvee_{i=0}^{R-1}\big(F_i\land [q\ge i]\big)=[q\ge T]=1-g .
```

This costs $`2R-1`$ gates. Use $z$ at **every** old complement consumer. Every original binary gate remains in place, including uses of the original producer bypassing the NOT. Exactly one old NOT disappears. The increment is $`D_P+2(R-1)+4(R-1)+2R-1-1`$, proving (11). No gap answers change. Forgetting this implementation and returning to the given circuit remains possible.

## Why the comparison need not evaluate the producer

Use the definitions of $`n=2^j`$, $W$, $U$, $M$, $d$ and the product in [the packing argument](packing.md). Here $`0\le j\le r`$ and $`B=R/n`$. Replace (1) by the sufficient **block** budget

```math
 M\ \ge\ D_P+2W+P^2 2^{d-1}+1+\binom W2(U+1). \qquad (12)
```

This budget is independent of $g$ and the cost of any original gates. To test the current interval use its flags as before but replace the strict comparison by

```math
 \bigvee_{i\in I}\left(F_i\land[q\ge(i+1)B]\right).
```

A negative cannot pass. Any passing term would have a strictly smaller label than the actual negative label, since $`q\le T`$. As before, OR with the hit and save a missed positive. No negative-prefix agreement is used.

Internal missed positives might now **fail to match**. Still, take the first and last of them within a visited interval, $`x\ge y`$ on the logical product. The last one's label $a$ belongs to the interval. Its own flag is true at $y$, hence at $x$. Therefore

```math
 q(x)\le (a+1)B-1,\qquad q(y)\ge aB-1,\qquad
 |x|-|y|\lt (B+1)w .
```

Only one extra coarse unit is lost on the whole run, independent of the number of steps. For $`R\ge4,\ R=o(P)`$ we have $`Rw\le2P`$ eventually. Thus $`(B+1)w\le4P/n`$. This proves [the same (2), (4) and (5)](packing.md#consequences-at-the-two-budgets) through these depths, with (12) for (2) and (5). The case $`R=2`$ needs only the trivial two-label estimate and has no growing depth. For (4) use $`U=P^8,\ W=n,\ M=4P^{10}`$, also covering the price of applying the full guard to the new circuit. In particular (4) at these short depths gives $`O(P/\ell)`$ for **every** product covered by those hypotheses.

For $`m\ge\eta P/\ell`$ and a fixed integer $`12/\eta\le W\le n\le R`$, the near-pair conclusion $`\tau(U;W)\ge\eta n/6`$ holds at $`M=P^8,\ U=P^8/W^2`$, even if $`s=P^8`$. For testing the full $`U=P^8`$ pair price take $`M=(1+\binom W2)P^8`$. The former assertion concerns the price of the pair test. To assert that the *redesigned implementation* fits at eight also check (11). The [one product construction](../l3-guard/bands.md#the-exact-host-input-and-scale) at `d9f61cf0b99e5c0224f5c0ffd7f8e26e02f79fd3` supplies the block sizes under the three Lift2 lower premises.

## Extending the depth when some repeated gates fit

For $`1\le t\le k`$ the original [partial CERT traversal](../l3-cert/shift.md#building-the-digits-and-the-final-guard) also works for (2). Use singleton old $t$-bit segments, length $`r=t+1`$, $`R=2^r`$, $`w=\lfloor P/(2^t+1)\rfloor+1`$. In the specified order the new first $r$ inputs have integer value $`p_t+q`$ with $`p_t`$ the old prefix. The later NOTs need not enter the test. Through these depths use the unmodified strict cut (3), with just the binary ancestors of the old first $t$ NOTs in its traversal. Use (1) with $`k,N`$ replaced by $`t,2^t`$ and that ancestor charge replacing $s$. The proof uses only weak decrease of $`p_t`$ through the saves. In particular no bound on the suffix spacings is needed.

With $`b_t`$ binary gates between the first $t$ old NOTs, CERT (9) with population sorting in place of the quadratic recurrence gives a sufficient physical price

```math
 s+1+(t+1)b_t+D_P+(t+2)(6R(t+1)+4(2^t-1)+4t).
```

Taking $`t=\min(k,\lceil\log_2(P/\ell)\rceil)`$ protects every depth with $`2^j\le P/\ell`$ available on this implementation. This reduces the replication term when the costly work occurs late. It gives a different test for a sufficient margin at the literal cap. The repeated full-order result in [the extension](repeat.md) uses the full transformation.

## Finite checks

[first.py](first.py) constructs the population sorter, threshold and dual-rail tree and the final old complement from binary gates. It verifies the price and every input on one through ten weight bits, both readings of $g$ and one through four selector bits, 16,368 evaluations. It checks the possible endpoint loss for 69,453 feasible bins in a larger arithmetic control, with 56,121 tight in integer weight units. This tests the two inequalities with the one-unit allowance. The asymptotic claim and application to the host are hand deductions.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-guard-packing
python3 -B "$d/first.py"
node graph/github_math.cjs "$d/first.md"
```
