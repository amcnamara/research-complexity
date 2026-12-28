# Spreading a prefix of an arbitrary separator

CERT · circuit · candidate construction and obstruction

[Exact fixing cost](fixing.md) · [Rank example](rank.md) · [Counting test](../../../../CONTROL.md)

**Result.** Start with **any** separator in the [ordered split experiment](rank.md#which-products-and-which-circuit), with $`s\le P^8`$ gates and $`1\le k\le\lceil\ell\rceil`$ NOTs, $`\ell=\log_2 P`$. One can redesign it to defeat the common-prefix test simultaneously on **all** eligible hard products with **one extra NOT**, or with none extra given enough unused capacity as specified below. With the full transcript transformed, the same holds for short-prefix scores on every minimizing sequence. This is an existence result among redesigns. The size allowance matters.

* For the full transformation with one extra NOT the price is at most $`s+1+(k+1)u+O(P^2)`$, where $u$ counts distinct binary gates lying on paths from one NOT to a later NOT. There is an exact sufficient test (9) below. In particular $`s\le P^8/(2(k+2))`$ suffices at the literal cap for large orders. Even a very large producer independent of earlier NOTs costs **no** copies.
* Without slack assume only the resulting $`O(P^8\ell)`$ size, hence at most $`P^{8+\epsilon}`$ for every fixed $`\epsilon\gt0`$ eventually. A hypothetical growing saving survives one extra NOT, including on just a subsequence. Thus even a restriction to growing-saving implementations cannot guarantee a useful common prefix **over all fixed polynomial degrees**, unless such implementations are already impossible. No growing saving is supplied here.
* If only the first $t$ old NOTs are transformed, every later gate is paid once. The common-prefix conclusion holds through the transformed portion in the indicated order. There is no claim about partial agreement in this version with a remaining suffix.

## The ordered segments and the price

Take $`1\le t\le k`$, $`N=2^t`$. Use the first $t$ NOT inputs in a chosen topological order as the high-to-low digits of $`p\in[0,N-1]`$. Mark each attained value by every sign required there, using both complete closures. Partition the integers into $B$ consecutive nonempty segments in which every negative label is at most every positive label. For example, singleton segments always work. To minimize $B$, read the signs in order, negative first at a tie, and split just before each fall from positive to negative. Fill the gaps without extra splits. Each fall forces a boundary and no segment then contains a fall. In each segment $i$, indexed from zero, choose a pivot $`v_i`$ at its first positive label or its last integer if none. Thus within the segment the inequalities $`p\ge v_i`$ on positives and $`p\le v_i`$ on negatives both hold. Write $`I(p)`$ for its index. This is the [supervisor's ordered signs](https://github.com/amcnamara/research-complexity/blob/d040a7b5cfc0b7d33665d81a8adef5eccad821ce/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-ordered-signs.md) applied to a prefix with a potentially nonmonotone continuation on a tie.

Choose $`0\le r\le t+1`$ with $`R=2^r\ge B`$. Set

```math
 H=R-B+1,\qquad w=\lfloor P/H\rfloor+1,\qquad
 q(x)=\lfloor |x|/w\rfloor,\qquad T(x)=I(p(x))+q(x).
```

Here $`|x|`$ counts the original enabled ports. Since $`q\lt H`$, $`T\lt R`$. The **actual** first $r$ NOT inputs of the new circuit will be the binary digits of $T$, including any leading zeros. Put $`u_t`$ equal to the number of distinct binary gates on directed paths from one of the first $t$ NOT gates to another of the first $t$. The new circuit has $`k-t+r`$ NOT gates. A sufficient total budget is

```math
 s-t+r+r u_t+2P^2
 +(r+1)\big(6Rr+4(N-1)+4t\big).
 \qquad (9)
```

Taking $`r=t+1`$ always gives $`H\ge R/2`$. If $`B\le(1-\delta)N`$ for a fixed $`\delta\gt0`$, $`r=t`$ gives $`H\ge\delta R`$ with **the same NOT count**. Alternatively take $`r=\lceil\log_2 B\rceil+1`$ to exploit small $B$ and still have half the capacity for the weight count. With singleton segments the construction preserves even the original answer outside the promise. The other choices may change those free answers.

## Building the digits and the final guard

We adapt [Lift2's asymmetric comparison](https://github.com/amcnamara/research-complexity/blob/0a5e4ff0dd7c4018c5fad66c04dbe988647444ed/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/merge.md#add-a-joint-rank-to-a-serial-transcript). Use the same shifted table twice with different lookups, first to search the **segment** index plus the count and finally to replay at the appropriate **pivot**. No report of either original value is required.

Given both rails (bit and complement) of an $r$-bit integer $a$, obtain $`X_i=[q\ge a-i]`$ for $`0\le i\lt B`$. First compute positive population thresholds once by the usual table on input prefixes, ORing the old threshold with the AND of the new bit and the old threshold one lower. This costs at most $`2P^2`$ gates and supplies all thresholds of $q$ by wires and constants. For indices $`1-R,\ldots,R-1`$ initialize a table at $e$ by $`[q\ge e]`$. At bit position $l$ counting from zero, replace each entry by itself for a zero bit of $a$, or the entry $`2^l`$ places higher for a one. Each choice costs two ANDs and one OR on the rails. Use zero beyond the top. Entry $`-i`$ ends at $`X_i`$ since its needed indices only increase up to $`a-i\le R-1`$. This costs at most $`6Rr`$ gates per pass, also valid for $`r=0`$.

For a digit query use the increasing bit $`\Phi(d)=X_{I(d)}`$ at integer $`0\le d\lt N`$. The desired answer is $`\Phi(p)=[T\ge a]`$. For a given input let $f$ be the first passing integer, or $N$ if none passes. Only the proof uses $f$.

Cut the first $t$ NOTs in one traversal. Start with an active empty prefix. At position $l$ from one through $t$ compute the current producer $`c_l`$ and supply at **all** uses of its NOT output

```math
 b_l=\bigvee_{z=0}^{2^{l-1}-1}
 \left(E_z\land\Phi\left((2z+1)2^{t-l}-1\right)\right).
```

From each parent flag $`E_z`$ make its left child by AND with $`b_l`$, right child by AND with $`c_l`$. The argument of $`\Phi`$ is the last integer in the left half. While all earlier pairs have opposite bits, if $`f\lt N`$ the unique live prefix is shared by $p$ and $f$. Indeed the supply is the complement of the next digit of $f$, and the producer is the true digit of $p$ since all its earlier supplies were exact. Opposite bits therefore extend the shared prefix. At the first equal pair, two ones mean $`p\gt f`$, two zeros mean $`p\lt f`$. Fold backwards with

```math
 (c_l\land b_l)\lor((c_l\lor b_l)\land\text{tail}).
```

Start the fold at $`\Phi(N-1)`$. A first equal pair erases all later errors, opposite pairs pass the tail, and equality $`p=f`$ accepts. When $`f=N`$ all supplies are zero and the initial tail is zero, so rejection is certain. This proves the query, even if the flags later duplicate or disappear.

For each of the $r$ digits choose $a$ to be the previously obtained high digits, a one, then zeros. The query gives the next bit of $T$. Negate once to obtain the second rail. In the final pass take $`a=T`$. **Change the lookup** to

```math
 \Phi(d)=\bigvee_{i:\ v_i\le d} X_i .
```

This is a wire to the last eligible $`X_i`$, or zero. Now $`X_i=[i\ge I(p)]`$, so the first passing integer is exactly $`v_{I(p)}`$. Use the cut continuation, including all later NOT gates with their ordinary wiring, as the initial tail. On a tie its supplies are correct throughout. On a strict comparison the fold gives the promised sign by the pivot inequalities, regardless of the corrupted continuation. Use this fold as the sole output. All supplies are acyclic since the current lookup needs only earlier flags, ports and previously available rails. Schedule the untouched suffix after the new digits.

There are $`r+1`$ passes. Flags and supplies cost at most $`4(N-1)`$ binary gates per pass by summing parents. Each fold costs $`4t`$. The binary ancestors of the first $t$ NOTs with no NOT ancestor themselves are shared across all passes. Of their other binary ancestors exactly the distinct $`u_t`$ need be budgeted for replication, including reentry and bypass paths. Use their final versions for the continuation. Every binary gate outside those producer cones and every suffix NOT occurs only once. This proves (9) without multiplying the whole circuit by the number of query outcomes.

## What a hard step costs in weight

For $`h=\lfloor6\ell\rfloor`$ and **any** positive top $z$, we can cover all positives below it missing at most $h$ of its ports by a monotone separator against every host negative at cost $`\le P^8`$. Here is the exact budget. Give each port a binary vector with first coordinate its vertex charge and one incidence at each addressed edge cell, as in the [span test](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget). A coherent row sums to the first unit. The functional with leading one and the common table bits kills all columns of a covered word.

Take the nonempty affine space of representations of the first unit supported in $z$. Requiring the support to lie in a smaller positive adds at most one equation per missing port and keeps some solution. As in [the fibre argument](rank.md#a-monotone-cover-below-one-positive), every such system has relative size at least $`2^{-h}`$. Among $`P2^h`$ independent uniform samples the probability of some miss is at most $`2^P e^{-P}\lt1`$. Hardwire a successful list. OR the ANDs of enabled ports on the sample supports, using at most $`P^2 2^h-1\le P^8-1`$ binary gates. This is a separate hypothetical monotone circuit, never installed in (9). On any one eligible wire product with factors hard at $`P^8`$, any fresh block at top with the others positive must therefore have **some** positive replacement losing at least $`h+1`$ weight. Otherwise that same wire map with the exterior fixed would give a forbidden separator.

## The certificate and the weighted test

Suppose $`H\ge\delta R`$ with fixed $`\delta\gt0`$. Then $`Rw\le P/\delta+R=O_\delta(P)`$. Choose any valid hard product after the redesign.

**All positives agree through depth $`j\le r`$.** Starting at top, change each of the $m$ factors once to a far positive as above. Total weight loss is at least $`m(h+1)`$. Both $`I(p)`$ and $q$ decrease weakly along these comparable steps. Since $T$ stays in one bin of $`R/2^j`$ integers, the decrease of $q$ is at most $`R/2^j-1`$. Even accounting for the initial remainder modulo $w$ gives

```math
 m(h+1)\le wR/2^j-1.
 \qquad (10)
```

This part needs no minimization or property of the old suffix. It bounds every simultaneous fixing method leaving a hard product. No assumption is made that the factor realizing the decrease of weight minimizes any transcript.

**Full transformation $`t=k`$.** Consider the actual minimizing sequence for $T$. At any step let $z$ be the current exterior with the fresh block at ones. Some positive $y$ has old transcript strictly below that of some negative. Otherwise the old guard at the least positive transcript would separate the block at cost at most $`s\le P^8`$. This negative is below $z$ coordinatewise. Its segment must be strictly above that of $y$ by the segment rule. Thus $`I(p(y))\lt I(p(z))`$, and $`q(y)\le q(z)`$. Independently some positive loses at least $`h+1`$ weight and hence at least $`\lfloor(h+1)/w\rfloor`$ in $q$, without increasing the other summand. The minimum of $T$ does at least as well as **both** trials. At every step and with arbitrary ties the integer drop is at least

```math
 b=\max\{1,\lfloor(h+1)/w\rfloor\},\qquad
 \frac{\alpha(m+1)}{W}\le 2^j+\frac{R-2^j}{b}
 \le 2^j+\frac{2Rw}{h+1}.
 \qquad (11)
```

The score bound follows by [prefix occupancy](rank.md#why-the-actual-sequence-has-gaps) for every nonnegative score through depth $`j\le r`$ with positive uniform mean $W$ and selected mean at least $`\alpha`$. Thus no unbounded gain is possible for $`2^j=O(P/\ell)`$. The original guard suffices even when (9) exceeds the original cap. A requirement of hardness against the larger implementation as well only restricts the eligible products further.

**Boundary.** The construction adapts the separator before anyone chooses a projection. The projection is fixed through each sequence. A proof allowed to choose a favorable equivalent implementation first, to require size saturating a specific exponent, or to choose [different certified positives](https://github.com/amcnamara/research-complexity/blob/86776e03576e6c0ac760925189493f018671a5f0/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prefix/switch.md) need not be caught by (11). In particular, one extra NOT need not be available at an exact optimum. Existence of a growing saving remains open.

## Checks

Run from the repository root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-cert
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shift.lean")
python3 -B "$d/shift.py"
node graph/github_math.cjs "$d/shift.md"
```

[Shift.lean](Shift.lean), on Lean 4.19.0 with Std, checks the pivot lookup, strict and tie answers, segment crossing, two-witness drop, total weight bound within a bin and cleared spacing estimate. Its printed axioms are contained in `propext` and `Quot.sound`. The actual DAG, traversal invariant, costs and asymptotic applications are hand proofs. [shift.py](shift.py) tests every nonempty marking of up to four labels and every marking of at most three occupied labels out of eight, allowing both signs at a label. It tests selected low, middle and high counts, altered suffixes and two corrupted producer patterns. It checks 254,016 digit probes, 114,128 signed outputs including 37,448 pivot mismatches, and 4,415,838 coarse weight drops. The original separator and host are not simulated by those finite checks.
