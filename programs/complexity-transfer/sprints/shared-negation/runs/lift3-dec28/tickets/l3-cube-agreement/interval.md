# Spreading the record while reusing permanent gates

CERT · circuit · candidate

Keep the [host, full closures and accounting](chains.md) unchanged, $`P=16v`$, $`\ell=\log_2 P`$. Start with any correct separator of size $s$ with $k$ NOTs in any one topological order. Let $`1\le t\le k`$, $`N=2^t=O(P)`$. There is a separator with $`k+1`$ NOTs and a single decision. In the indicated order it replaces the first $t$ NOTs by $`h=t+1`$ NOTs with the following properties.

* On **every** socket cube in [the installation](../l3-formula-front/proof.md#one-installation-and-its-price), with any coherent rows and at most $`\delta P`$ pins for sufficiently small fixed $`\delta\gt0`$, **any** $`d'`$ positions in those $h$ inputs have $`\Omega(2^{d'})`$ patterns. The implicit constant is uniform in $`d'`$. There is no goodness condition here.
* Simultaneously fixing any nonempty subset of the new NOT outputs to constants at all uses breaks a required answer. For $`t=k`$ the first property covers arbitrary permutations of the entire word. The early-prefix test also survives the [specified pruning with a new decision](chains.md#pruning-and-arbitrary-new-output-gates) on good rows, with the comparison circuitry here kept as specified below.
* A binary gate between two of the first $t$ NOTs costs at most $`2\lceil\log_2(16t)\rceil`$ **extra** copies. No other old gate needs copying. The remaining overhead is $`O(P^2)`$. See (10) for the literal cap.

For $`J=\lceil\log_2\ell\rceil`$ already $`t=J-1`$ works for the first $J$ in the indicated order. In this partial version an unrelated suffix may move forward in another order. Taking $`t=k`$ handles scattered choices and the [interleaving test](chains.md#what-this-says-about-interleaved-selection). The procedure does not require computing a row or identifying a face. It maps a hypothetical growing saver to another under a stated cost test, without giving the initial saver.

The weighted integer, truncated comparisons and dependency accounting adapt MERGE's [interval argument](../l3-residual-cost/interval.md) and [price](../l3-residual-cost/price.md) at `62290ffd3f8260f650550fa122e46995b6976dba`. That result couples two tasks with three extra digits. Here we require one extra digit, spread on every candidate face and both extreme records on inputs with opposite required decisions. We use a restricted weight range and a different interval update. Thresholds for permanent recovery use the **history itself**, including what happens with damaged paths. A comparison using just a numerical lower endpoint would require a separate proof in those cases.

## Calibrate both extremes

Write $p$ for the integer given by the first $t$ old NOT inputs, most significant first. It is nondecreasing along comparable inputs by the first unequal bit. Let $u$ be its minimum over all positives, $B$ its maximum over all negatives. Put

```math
 A_0=\min(u,B),\qquad z=\min(B,\max(A_0,p)).
```

All required inputs with $`p\lt A_0`$ are negative. Those with $`p\gt B`$ are positive. This covers $`u\gt B`$, when the clamped interval is a singleton. Choosing the endpoints is nonuniform.

A coherent row at weight $v$ attains $u$, by going down from a minimizer. A negative of weight at least $`4v`$ attains $B$. To see the latter go up to a covering full column. Write the common two-entry tables as affine functions of the address bit. The slopes give the same edge coefficient at both ends. The local right sides, obtained from the singleton charge and offsets, have odd sum. A vertex incident with a nonzero coefficient permits eight tuples. A zero form permits sixteen or none. At vertices with none, change an even number of the right sides to zero, leaving at most one empty vertex. These changes are realizable by modifying edge offsets along a spanning tree since the change vector is even. This enlarges the column and gives weight at least $`8(v-1)\ge4v`$.

Every switch point has weight in $`[v,4v]`$. It contains a coherent row. In the [physical installation](../l3-product/product.md#the-map-and-constants) at `40cdfd0e51d172679391ac8538b1ddabe8a2018e` a tuple vertex permits at most two ports, a [trivalent tree interior](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) at most four by parity, and a fixed vertex at most one. Further positive restrictions as in the socket proof retain these bounds.

## A one-sided approximation with exact final value

Set $`d=\lceil\log_2(16t)\rceil`$, $`D=2^d`$, $`R=2^h=2N`$. For a word $x$ in $`[0,N)`$ define

```math
 \begin{aligned}
 A(x)&=x+\sum_{i=1}^t \left\lfloor\frac{2^{t-i}}D\right\rfloor
                   \left\lfloor\frac{x}{2^{t-i}}\right\rfloor,\\[0pt]
 W_0&=3N/2,\qquad Q=W_0-A(B)+A(A_0),\\[0pt]
 q(w)&=\left\lfloor Q\,\frac{\max(0,\min(3v,w-v))}{3v}\right\rfloor,\qquad w=\lvert\text{input}\rvert ,\\[0pt]
 Y&=A(z)-A(A_0)+q(w).
 \end{aligned}\qquad (7)
```

The sum beyond $x$ costs at most $`tx/D`$ in range. Thus $`Q\gt7N/16`$ and $`0\le Y\le W_0`$. Crossing any boundary between siblings at digit $i$ raises $A$ by at least $`1+\lfloor 2^{t-i}/D\rfloor`$. For the truncation $`z^{(a)}`$ keeping $a$ high bits and zeroing the rest, set

```math
 Y_a=\max(0,A(z^{(a)})-A(A_0))+q(w).
```

Then $`0\le Y-Y_a\lt 2^{t-a+1}`$. The first $a$ summands are unchanged. Each later one loses at most the discarded integer divided by $D$ since the truncation is a multiple of its denominator inside the second floor.

Start $`L=0`$. At rounds $`0\le j\lt h`$ use

```math
 \begin{aligned}
 a_j&=\min(t,j+d),\qquad b_j=\max(0,j-d-1),\qquad b_h=t,\\[0pt]
 e_j&=\begin{cases}2^{t-a_j+1}-1 & a_j\lt t,\\[0pt]0 & a_j=t,\end{cases}\\[0pt]
 W_{j+1}&=\lfloor W_j/2\rfloor+e_j,\qquad m_j=W_j-W_{j+1},\\[0pt]
 c&=[Y_{a_j}\ge L+m_j],\qquad L\gets L+c\,m_j .
 \end{aligned}\qquad (8)
```

For $`0\le j\le t`$ we have $`W_j\ge2^{t-j}`$ by induction. Also for $`0\le j\le h`$,

```math
 2^j W_j\le 3N/2+\sum_{r\lt j}2^{r+1}e_r\lt 2N ,
```

since at most $t$ nonzero terms contribute less than $`4N/D`$ each. Thus $`W_h=0`$ and all increments are positive, using $`W_{j+1}\lt N/2^j\le W_j`$. The invariant before each comparison is $`L\le Y\le L+W_j`$. A yes raises the lower endpoint by exactly the loss in width. A no gives $`Y\le L+m_j-1+e_j\le L+W_{j+1}`$. Hence final $`L=Y`$. The two extremizers above attain $0$ and $`W_0`$, forcing the all-zero history on a positive and all ones on a negative.

Let $`G_j(x,q)`$ be the integer given by the first $j$ answers starting with word $x$, clamping it as for $p$, and using offset $q$. Each history is nondecreasing in both arguments, by the first differing answer with a common past. Also $`G_{j+1}`$ uses only the first $`a_j`$ bits of $x$, because truncating after clamping depends just on the truncated arguments and $`a_j`$ is nondecreasing. These histories can skip integers. Equal complete histories imply equal $Y$, which suffices.

## Physical realization

Only raw ports, constants, gates and wires are available. All tests of the form $`[G_j(x,q)\ge r]`$ for **fixed** $`x,r`$ are individual monotone thresholds of weight or constants. Build one positive table of all weight thresholds by inserting each port into the previous table with the usual OR of the previous entry and the AND of the port with the preceding entry. Use constants for out-of-range thresholds. For variable word prefixes and histories, AND the two corresponding flags with the precomputed threshold and OR over all pairs. Use no equality test on an unsigned variable.

For a list of pairs $`(r_i,s_i)`$ and a tail $F$ use the backwards fold

```math
 F\gets(r_i\land s_i)\lor((r_i\lor s_i)\land F).
 \qquad (9)
```

The earliest equal pair forces its common bit. Opposite pairs transmit the tail. This is the [cut comparison](../l3-cert/shift.md) used also by [SPREAD](../l3-spread/grid.md). All circuits described below are positive in the supplies that replace cut NOT outputs. In particular they remain positive in those supplies when the flags cease to describe unique histories.

### Clamped digits and the required output

At digit $i$, let $`r_i`$ be the raw old producer with earlier NOT outputs replaced by supplies $`s_l`$. With true earlier **virtual** supplies $`s_l=1-z_l`$, obtain the clamped digit $`z_i`$ as follows. The current virtual prefix selects the last word $x$ below the split, meaning that prefix followed by a zero and then ones. Return one for $`x\lt A_0`$, zero for $`x\ge B`$, and otherwise fold the earlier raw pairs $`(r_l,s_l)`$ into tail $`r_i`$. Call the resulting producer $`C_i`$. Prefix flags start at one, then extend to the right by AND with $`C_i`$ and to the left by AND with $`s_i`$. Select the indicated rule by OR over flagged prefixes.

For $`A_0\le x\lt B`$ the fold tests $`p\gt x`$, equivalently $`z\gt x`$. Until the first old bit differing from the virtual prefix all raw producers are correct. A larger old bit then gives two ones and a smaller bit two zeros. If there was no earlier difference, $`r_i`$ itself tests the split. This proves the producer rule by induction, even outside the clamped interval.

With all virtual supplies available, run the cut suffix once including its original NOTs, then fold the $t$ raw pairs into that decision. Denote the result by $F$. It gives the original decision at $`p=z`$, zero below $z$ and one above $z$. These are all the required answers. No wire produced by a suffix NOT is needed to control any earlier step.

### Permanent recovery

Start with a live history flag at the root. At depth $j$, before the next comparison, settle through $`b_j`$ in order. Finish all remaining digits at depth $h$. Thus digit $i$ is settled at $`j_i=\min(h,i+d+1)`$. For its virtual prefix with last lower word $x$ as above and history $r$ at this depth, the permanent supply $`s_i`$ uses

```math
 \begin{cases}
 0 & x\lt A_0,\\[0pt]
 1 & x\ge B,\\[0pt]
 [G_{j_i}(x,q)\ge r] & A_0\le x\lt B .
 \end{cases}
```

Gate every case by both flags. Use the producer rule above and keep both rails, flags, raw wires and their positive consequences for later rounds.

For the true history and prefix the result is $`[z\le x]`$. This follows directly by monotonicity if $`z\le x`$ within range. When $`z\gt x`$ within range, the jump of $A$ at the boundary exceeds $`W_{j_i}`$. Indeed for $`j_i\lt h`$ one has $`2^{t-i}/D=2N/2^{j_i}\gt W_{j_i}`$, and at $h$ strict increase suffices. Equal histories would give the same lower endpoint and a width too small for both integers. This proves the strict reverse comparison. The constant cases are immediate.

### Temporary comparison

At depth $j$ let the positive table test on a hypothetical virtual word $x$ be

```math
 \Phi(x)=\bigvee_{\text{live histories }r}[G_{j+1}(x,q)\ge2r+1].
```

Use a flag for each live history in this OR. For a unique true history, $`\Phi(z)`$ gives exactly the next bit in (8). We implement $`\Phi(z)`$ without first recovering $z$.

Walk the first $`a_j`$ digits with a new set of tentative prefix flags. At digit $i$ take $`C_i`$ and a temporary supply $`\Phi(x)`$ selected by these flags, where $x$ is again the last lower word. Extend the tentative flags by this pair. Through $`b_j`$ read permanent producers while still using the temporary supplies for this comparison and its flags. For higher digits use fresh producers, with permanent raw wires and supplies through $`b_j`$ and the tentative ones thereafter. For a later virtual producer use the tentative prefix flags in its clamp rule. At the end take the flagged $`\Phi`$ of the tentative prefix padded by zeros, and fold **all** the comparison pairs backwards into that tail.

For genuine permanent values this computes $`\Phi(z)`$ for **any** set of live histories at this depth. Up to the first equal pair the tentative prefix is correct and each producer reads the true virtual bit. Two ones certify $`z\gt x`$ and $`\Phi(x)=1`$, two zeros certify $`z\le x`$ and $`\Phi(x)=0`$. Both force the correct answer by monotonicity. Otherwise the terminal is correct by dependence on just the high bits. The clamp rule inside each temporary producer uses the raw fold (9) separately from this comparison fold.

A single NOT on this answer supplies the opposite branch. Extend every history flag by AND with the answer on the right and with its complement on the left. This proves correctness inductively from the root. After final settlement use the OR over flagged pairs of virtual word $x$ and history $r$ of

```math
 [G_h(x,q)\gt r]\lor\big([G_h(x,q)\ge r]\land F\big).
```

On the unique genuine pair the result is $F$.

## What a first fault does

Change left supplies, leaving their parent gates and all the specified positive logic intact. They can be different at different parents. Up to a first wrong live supply the evaluation is genuine. If it happens on a zero answer, all flags die. Later temporary supplies and terminals are zero and their folds give zero even with arbitrary producers. The final decision is zero.

On a one answer a strictly smaller history becomes live. At every subsequent depth some smaller history remains live and every permanent wire constructed so far dominates its genuine value on this same input. To see the induction, the genuine virtual prefix remains flagged by positivity. For any permanent supply that was one, the smaller history and this prefix still pass its lookup. This uses monotonicity in the history threshold, including the constant cases. All permanent producers, flags and cut positive gates then dominate their genuine values. To test the next comparison, keep just the smaller history flag at this depth and lower the permanent wires to their genuine values. That comparison gives one, since the next genuine history exceeds twice the smaller parent. The actual comparison is positive in all the enlarged wires and flags, so it gives one too. Its right child remains strictly smaller irrespective of later left supplies. At completion the lower history and the genuine virtual prefix force the final decision to one, independent of the suffix.

Thus if the first constant replacement is zero, use the all-zero positive. If it is one, use the all-one negative. Even concurrent changes to the old suffix cannot fix this with the final comparison unchanged. This shows necessity under constant substitution. It does not show necessity under arbitrary reimplementation.

## Gate price

For each original binary gate $g$ let $`i(g)`$ be the largest index of an ancestor among the first $t$ NOTs or zero, and $`f(g)`$ the first descendant index among them or $`t+1`$. Build one permanent copy of each needed gate after its dependencies settle, retaining the suffix once. A temporary copy is needed only in the rounds counted by

```math
 n_g=\#\{0\le j\lt h:b_j\lt i(g),\ f(g)\le a_j\}
 \le\max(0,2d+1+i(g)-f(g))\le 2d .
```

Indeed $`f(g)-d\le j\lt i(g)+d+1`$ is necessary. A binary predecessor has no larger last dependency and no later first use, so it is already permanent or is present in this traversal. Every raw NOT predecessor has its specified substitute. This counts actual shared gates, including long bypasses, once per traversal, irrespective of fan-out. Consecutive NOTs need no intermediate gate.

Define $`V(a)=6\cdot 2^a+2a(a+1)`$. A sufficient gate test is

```math
 \begin{aligned}
 s-t+h+\sum_g n_g
 &+P(P+1)+2(R-1)+V(t)
   +3\sum_{i=1}^t 2^{j_i+i-1}+4t+6RN\\[0pt]
 &+\sum_{j=0}^{h-1}\big(V(a_j)+6\cdot2^{j+a_j}+4a_j\big)
 \ \le\ P^8 .
 \end{aligned}\qquad (10)
```

The weight table costs at most $`P(P+1)`$ and the history flags use two ANDs per internal node. Each virtual prefix tree through $a$ costs at most $`V(a)`$, including two branch gates per node, at most two gates per prefix for clamp case selection by flags, and at most $`4(i-1)`$ gates per raw fold at position $i$. A lookup on history depth $j$ and virtual prefix length $l$ costs at most $`3\cdot 2^{j+l}`$ by the threshold construction. Use this for each permanent supply and sum over $`0\le l\le a_j`$ for a comparison including its terminal. Each outer fold costs four gates per position. The final lookup with $F$ costs at most six per pair. All these terms apart from original gates and copies total $`O(P^2)`$, by geometric summation and $`N=O(P)`$.

At $`t=k`$ the price fits eventually for $`s=o(P^8/\log\ell)`$. At $`t=J-1`$ it suffices that $`s=o(P^8/\log J)`$. The individual test can be much cheaper. From $`s\le P^8`$ alone the full price is $`O(P^8\log\ell)`$, enough at every fixed larger degree. Even a correct circuit with a growing saving at exactly eight need not have the demonstrated slack.

## What the new word does on a cube

On a fine chain, equality of histories at depth $h$ forces equal $Y$ and hence equal $q$ since both summands vary in the same direction. In the calibrated range a bin contains at most $`\lceil 3v/Q\rceil=O(P/R)`$ distinct weights. The full [visit bound (1)](chains.md#count-visits-rather-than-the-endpoints-of-a-range) follows, allowing every permutation, pattern and choice of row. For a common prefix at depth $r$, $Y$ changes by at most $`W_r\lt 2N/2^r`$. Thus weights in one such prefix differ by at most $`3v(W_r+1)/Q=O(P/2^r)`$.

For the full version retain the physical comparison schedule just given, allowing the [pruning changes](chains.md#pruning-and-arbitrary-new-output-gates) to left supplies and arbitrary replacement of the decision with the indicated budget of extra NOTs. The first-fault proof gives exactly the constant retained suffix used there. A point without a fault uses the genuine history up to that time. Therefore (5) holds with no clip charge. On comparable clean points the omitted-level monotonicity argument applies to these same history bits, and the width estimate here gives (6). These statements about pruning require good rows for the **modified** separator and its cap. The unpruned face assertion needs only the physical switch chains.

[interval.py](interval.py) checks 13,336 ordinary passes and 6,328 simultaneous endpoint edits for one to three digits, then 2,208 widths, 28,596 settlement inequalities and 12,183 ordered inputs. At 11 to 13 digits it runs 21 ordinary passes and 273 first faults, of which 143 kill the path and 130 create a lower sibling. These longer tests combine truncation, permanent recovery before completion and shared controls. The replay models the logical passes and active sets. It does not enumerate the physical gates or test the asymptotic host.
