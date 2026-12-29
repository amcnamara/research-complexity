# Full tails for an exact prescribed word

**REDESIGN · compare · candidate deduction.** The [linked verdict](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` confirms the cited WINDOW bounds. This extension has no independent verdict. See [the dependency update](decision.md#one-word-at-a-time-over-the-whole-promise) for the precise use of CHECK.

Give the circuit just the raw ports. Let $R$ be any increasing integer on this cube with $`0\le R\le A=O(P)`$ and positive cuts of **joint** physical cost $`S_R=O(P^7)`$, taking $A$ to be the actual maximum. Set

```math
        p=|x|+R(x),\qquad N=P+A,\qquad Q_b=\lfloor p/b\rfloor .
```

Take $`g=\lfloor\ell/128\rfloor`$. One rule gives all the following for every integer $`1\le b\le g`$, at every sufficiently large order.

* For each $b$ there is **one** full decision whose physical NOT inputs, read in order as a binary integer, are exactly $`Q_b`$ everywhere, including off the promise. Its width is $`k_b=\lceil\log_2(1+\lfloor N/b\rfloor)\rceil`$. The strict word at $`b=1`$ uses the entire unscaled record. The order is fixed before any comparison.
* For that actual word, every hard interval on the full tails meets one common set of $`O(P/g)`$ integers. The same holds for arbitrary subsets of the two tails, including mixtures of uncovered residual signs in [the previous reduction](../l3-chosen-catalogue/packing.md#a-strictly-increasing-raw-record) at `59a40daddbacc95c88c98774e210015d4667035a`. A single grid in the $p$ coordinate generates all the hit sets.
* Even the **joint positive library** of short-interval guards, across all these widths and all starts, fits $`o(P^8)`$ with the physical computation. A theorem simultaneous in $b$ means compile once for any specified $b$. Different words are not concatenated as extra NOT inputs of a single decision. All estimates below would allow buying the binary gates for all the versions together.

## Fixed comparison and supplier used

Keep the [brief](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Use the ordered Lift2 split graph with all constants, split trees, requests and matching fixed, charge one on the first core vertex alone, $`P=16v`$, $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Accept every superset $U$ of a coherent binary edge row. Reject every subset $V$ of a word defined by common binary two-entry edge tables at the prescribed parities. Use deterministic nonuniform circuits with zero error on both closures. Each physical binary AND, OR or unary NOT including input complements costs one, even in the controls. Inputs, constants, wires, depth, fan-out and reuse are free. Retain induced packing, full-alphabet Index lifting at $`2^{32784}`$ and connected rational Tseitin degree for the [lower comparison](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). No property of the regional pair is required. Thus $`X=U\cap Z,Y=V\cap Z`$ may use the original $`Z=\{F_-=0,F_+=1\}`$ throughout.

Use [WINDOW's supplier](../l3-joined-weights/supplier.md) at `bef9da7ab8d39e91a80e31a690f671b8fd67a8e5`, the [mask reduction](../../reports/2026-12-29-044629-masks.md) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2` and the [transfer](../l3-joined-weights/transfer.md) and [price improvement](../l3-joined-weights/packing.md) at `adc74c64a55af2b82e0eced3c945867b1d66b938`. Here is the interface derived from those arguments.

For a fixed binary matrix $B$ on $N$ columns of height $O(N)$ and a fixed nonzero target $t$, use $`B_*=\mathrm{diag}(B,I_N)`$ with target $`(t,0)`$. There is a single **positive** circuit $C$ on the $2N$ column enables, correct for span membership whenever their total weight is in $`[N,N+g)`$. In particular there is no restriction on the nullity of this *input* mask. The identity part contributes only independent coordinates and cannot supply a missing target. It will serve just to move the weight.

To explain why the quoted interface suffices and is within the candidate's scope, denote by $r$ the enabled rank, $`r_0`$ the full rank of $B$, and $y$ the total enable count. The transfer uses the two dimensions $`y-r`$ and $`r_0+N-r`$, the latter for the full row space supported on the complement. Projection on the selected coordinates has rank $r$. This calculation allows dependent or **zero** columns in $B$. It uses no condition on where the identity ones are. The grid of rank guesses, complementary calls and target calls in [the transfer](../l3-joined-weights/transfer.md#two-sorts-of-positive-calls) use just these dimensions and $`N\le y\lt N+g`$. In particular the internal guesses still lie on the original grid of step $g$. An arbitrary external start will never be used as a grid guess. Complementary guards are dualized in the $2N$ enables **before** substituting any positive wires, by swapping gates and constants.

Take the same odd repetition number at least $`16N/g`$ per grid point as there. At a fixed middle input the composed trial error on each required answer is at most $`9\cdot2^{-g}`$ by [the single amplification argument](../l3-joined-weights/packing.md#one-amplification-after-composition), using fresh draws conditional on the first matrix. For $`g\ge16`$ the majority error is at most $`2^{-4N}`$. Union even over $`2^{2N}`$ enable words and $O(N)$ required indices leaves one fixed choice. No random bits, signs or validity flags are supplied. This enlargement of the union avoids requiring that an external start be a multiple of $g$ or that the new inputs are exactly those of a previously fixed wiring.

## Preserve the entire record

At vertex $i$ and address $z$ use the [port column](../l3-interfaces/columns.md#the-forced-vector)

```math
                 c_i e_*+\sum_{e\ni i}e_{e,z_e},\qquad t=e_* .
```

Summing a coherent assignment gives the target by edge cancellation and the singleton charge. On a negative, the functional taking one on the first coordinate and the edge table entries elsewhere kills each enabled column and takes one on the target. Thus the span decision $F$ has the required two signs on the full closures.

Extend the $P$ port columns by $A$ **zero columns** to get $B$. Enable these by $`[R\ge i]`$ for $`1\le i\le A`$. Write $u$ for the resulting $N$ bits, of weight exactly $p$. Neither $R$ nor a complementary threshold is given for free. Arbitrary overlap between its producers and the other inputs is harmless. The auxiliary columns are internal wires in the circuit and do not enlarge the physical graph.

For every candidate start $`0\le z\le N`$ put

```math
 C_z=C(u,1^{N-z}0^z).
 \qquad z\le p\lt z+g\quad\Longrightarrow\quad C_z=F(x).       \qquad (1)
```

Indeed the padded weight is $`p+N-z`$ and the zero and identity columns do not alter membership. This handles *both* signs on every sliding band of $p$ at once. Fixed values of the start give positive circuits even on arbitrary off-band inputs.

## Actual NOTs and the single output

Let $`q=Q_b`$, $`k=k_b`$, $`K=2^k-1`$ and use place values $`h=2^{k-1},\ldots,1`$ in that order. Write $`o_h`$ for physical NOT outputs. Count all raw ports and all record bits once by a triangular unary table, giving all cuts of $p$. The $`[q\ge i]`$ cuts are the entries at $bi$. Implement

```math
           d_h=\left[q+\sum_{j\gt h}j o_j\ge K+1-h\right],
           \qquad o_h=\neg d_h,                                  \qquad (2)
```

where the indices $j$ also run over place values. On the genuine prefix the sum is $`K+1-2h`$ minus the value of the already read high part of $q$. The test is precisely whether the remainder modulo $2h$ is at least $h$. Induction gives the exact actual NOT word $q$.

For $`O=\sum_h h o_h`$, write $`a=K-O`$ as mathematical notation for the decoded label. Enable identity wire $i$ in one copy of $C$ by the positive threshold

```math
             [O\ge K-\lfloor (N-i)/b\rfloor]\qquad (1\le i\le N).
```

This selects $`\max(0,N-ba)`$ identities, using only thresholds of $O$. With $W$ the resulting output of $C$, **return just**

```math
                          [\,q+W+O\ge K+1\,].                     \qquad (3)
```

On the true word $a=q$ and $`bq\le p\lt bq+b\le bq+g`$. By (1), $W=F(x)$ and (3) returns precisely $W$. Every NOT output enters the same numerical comparison with its own place value and supplies the identity count. Equation (3) computes comparison with a decision-dependent last unit. It can be built by adding $W$ to the unary $q$ before appending the weighted outputs, so no constant check of whether a bit and its own complement coincide is used. Every paid NOT lies in the decision cone. Omit unused binary gates. Logical removability for some prescribed words is a different question addressed by the replacement test.

For **any** replacement of NOT outputs, (3) necessarily accepts if $`a\lt q`$ and rejects if $`a\gt q`$, whatever the resulting $W$. The first wrong digit determines the direction. In particular, if at every digit there is a positive with digit zero and a negative with digit one, **any nonempty simultaneous constant replacement** fails. Take the earliest replaced NOT. For a replacement by zero use the positive, which makes $a$ too large. For a replacement by one use the negative, which makes $a$ too small. No later replacement can cancel it. This is a statement about these physical gates with all other logic left unchanged.

## Full tails and common cuts

For the [interval convention](../l3-certified-windows/plateaus.md#fixed-decision-and-quantifiers) at `4569bdde7ae25970862d40225bc4b9f29a3c50fb` take any $`0\le l\le r\lt 2^k`$. If $`bl\gt N`$ the positive tail is empty. Otherwise whenever $`b(r+1-l)\le g`$ use

```math
             [p\ge b(r+1)]\lor\big([p\ge bl]\land C_{bl}\big).     \qquad (4)
```

For $`l\le q\le r`$ the start $bl$ gives $`bl\le p\lt bl+g`$. Above this bin (4) accepts, below it (4) rejects. Thus it accepts all $`U_{q\ge l}`$ and rejects all $`V_{q\le r}`$. The tests on the smaller sets $X,Y$ follow by restriction, even if both tails vary over arbitrary mixtures of masks, locations and histories decided after seeing the DAG. There is no charge for a certificate supplied to the decision and no uncovered-set term.

Disjoint hard intervals $`(l,r]`$ therefore contain at least $`\lfloor g/b\rfloor`$ integers each. Equivalently the multiples of $`\lfloor g/b\rfloor`$ hit them. The padded capacity is $`O(N/b)`$ and $`\lfloor g/b\rfloor\ge g/(2b)`$, giving $`O(N/g)`$ common hits. For a **single underlying grid** for all $b$, take positive multiples $j$ of $g$ up to $`2(N+g)`$. A hard interval has a multiple in $`(bl,b(r+1)-1]`$ since its integer length is at least $g$. Of $`\lfloor j/b\rfloor`$ and $`\lceil j/b\rceil`$ at least one lies in $`(l,r]`$. This uses $`O(N/g)`$ hits for any prescribed $b$. We project the same grid to the actual label scale for each width.

## Joint physical price

For the positive middle core the transfer uses $`O((N/g)^2)`$ calls including their repetitions, with $`O((N/g)^3+N^2)`$ other gates, including outer votes and all complementary suffix guards. Here are three prices to distinguish the dependencies. All use a fixed polynomial exponent independent of the desired saving.

* With the original supplier and deterministic calls, [the transfer](../l3-joined-weights/transfer.md#amplify-dualize-and-select-once) gives $`N^7 2^{37g+O(\sqrt{\log_2 N})}/g^2+O(N^3)`$ per core. At $`g=\lfloor\ell/128\rfloor`$ this suffices for a full decision and for each comparison individually. Charging one such core for **every** start would lose a power of $N$.
* Apply only the single outer amplification above. The [supplier cost](../l3-joined-weights/supplier.md#gate-price) before its own whole-trial repetitions is $`N^4 2^{37g+O(\sqrt{\log_2 N})}`$. Thus one core costs at most $`N^6 2^{37g+O(\sqrt{\log_2 N})}/g^2+O(N^3)`$. This already suffices for the entire library at the stated width.
* With [the residue sharing](../l3-joined-weights/packing.md#physical-count) and that amplification the core costs at most
```math
                T=N^5 2^{37g+O(\sqrt{\log_2 N})}/g^2+O(N^3).
```
The internal votes over the maps in a prefix are retained in both improvements. Only the independent whole-trial repetition is shared with the outer vote.

Build one positive copy per *start* $z$, including zero and the last start. All comparisons at all $b$ reuse these $N+1$ copies and the raw thresholds. For fixed $b$ there are $`O((N/b+1)(1+g/b))`$ short bins, and over all $b$ this costs $`O(Ng)`$ additional gates. The decision for one $b$ uses just one variable-padding copy of $C$. Even separate selectors for all the widths cost $`O(g N^2\log N)`$ jointly by repeating wires for unary weights and using triangular counters for (2), padding and (3). There are at most $g$ variable-padding cores. The entire charge including all the positive comparison circuits is

```math
            S_R+O(NT+gN^2\log N+Ng).
```

This is $`o(P^8)`$ at the stated width. Thus the guards also qualify **individually** at the literal hard comparison price. More generally take $`g=\lfloor c\ell\rfloor`$ for any fixed $`0\lt c\le1`$. Using both improvements gives a cost apart from $`S_R`$ of $`P^{5+37c+o(1)}`$ for one physical decision and $`P^{6+37c+o(1)}`$ including the joint library. Any fixed degree $d$ strictly above the respective exponent works when $`S_R=o(P^d)`$. In particular $`c=1/32`$ fits eight even jointly. Without residue sharing subtract one from the available exponent margin. These are all-order statements including every subsequence. The choice of record can be adversarial with constants depending on its family and with no restriction on any particular slope of $R$.

For the NOT budget, $`k_b=\ell-\log_2 b+O(1)`$. At strict width the word grows on every raw edit. At $`b=\Theta(\sqrt\ell)`$ the count reaches $`\ell-L/2+O(1)`$, at $`b=\Theta(\ell)`$ it reaches $`\ell-L+O(1)`$, and every slower diverging $b$ gives its actual logarithmic saving. These implications use the cited WINDOW bounds. The split, comparator and tail deductions are independent of how the positive middle core is realized. See [Tails.lean](Tails.lean) and [tails.py](tails.py) for the arithmetic and finite interface checks.
