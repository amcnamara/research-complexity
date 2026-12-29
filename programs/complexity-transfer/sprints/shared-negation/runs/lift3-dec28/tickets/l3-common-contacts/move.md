# Moving one NOT changes the answer across traversals

**Candidate for reuse.** For the reviewed raw-weight word there **is** a common complete witnessed set after bounded deletions across all the hard chains on the installation. A different full decision has two legal gate orders. In the first it too has that property. In the second even a linear matching of physical pairs is missing from the common graph. The two experiments may use exactly the same successful points. Moving a NOT here means changing only where its input is read in a topological enumeration. Both constant replacements for its output fail on the original residual.

## A sufficient condition with sharp local density

Use [the original physical model and witness convention](orders.md#setting-and-quantifiers). Fix a gate order. Drop $b_0$ **last** bits temporarily to inspect the coarse words. In each increasing chain suppose an aligned block of coarse words fixes the first $a_0$ bits and leaves the next $n=k-a_0-b_0$ free. Allow the fixed prefix to depend on the chain. Suppose the chain occupies at least $(3/4+\eta)2^n$ distinct coarse words in this block, for some $\eta\gt0$.

For any two free digits $i\lt j$, pair each coarse word having $(0,1)$ there with the one changing those two bits alone to $(1,0)$. There are $2^{n-2}$ disjoint pairs. Each hole spoils at most one. Choose one raw representative for each present coarse word. Regardless of the omitted suffix values, every intact pair gives a witness in the **full** order. Thus **all** pairs among the $n$ fixed positions have at least $\eta 2^n$ disjoint witnesses per pair, simultaneously across the chains. At density exactly $3/4$ one may omit the entire $(0,1)$ quarter to prevent this pair altogether. The threshold assertion is local to an arbitrary block, with no assumption on any points outside it.

In particular, suppose the chain spans at least $\rho 2^k$ in integer word value and consecutive jumps are bounded by $G$, with constants $\rho\gt0,G\ge1$. Choose $2^{b_0}\ge G$ and $2^{-a_0}\lt\rho/4$, both with constant exponents. Every coarse bucket wholly between the two extremes is hit, since jumping over one would exceed $G$. The range contains an aligned interval of length $2^{k-a_0}$ for large $k$, by rounding the lower end up to a multiple of this length. Thus the complete block case above applies. For chains sharing their upper endpoint one may even use the same block for all of them.

Apply this to the [reviewed binary selector](../l3-review-middle/review.md#a-single-selector) at $g=\lfloor\ell/128\rfloor$. On the [joint installation](selector.md#one-placement-all-choices) every fresh step changes $O(\ell)$ raw permissions, hence $\lfloor x/g\rfloor$ at raw weight $x$ jumps by $O(1)$. Every hard chain has $m+1=\Omega(2^k)$ distinct words. The conclusion holds also for any bounded additive perturbation of this **integer** label in a fixed legal order on such chains. A mere multiplicative bound on the range would not control gaps.

If the block hypothesis holds in **every** legal order with uniform $a_0,b_0,\eta$, the conclusion can be made simultaneous in both order choices. Apply it in one gate order. The surviving positions have directed physical paths and hence occur in that same relative order in every enumeration. Remove the first $a_0$ and last $b_0$ of these survivors once more. The others must be free positions in every enumeration, since they have sufficiently many forced predecessors and successors. The actual comparisons may depend on both orders. A single fixed chain already admits [stable comparisons](orders.md#robust-witnesses-simultaneous-in-gate-order) without a gap hypothesis.

## An independently placeable digit

Keep $P=16v,\ell=\log_2 P,L=\log_2\ell$ and the reviewed count $k=\lceil\log_2(1+\lfloor P/g\rfloor)\rceil$. Write

```math
 b=2g,\qquad w=b+1,\qquad t=\lfloor(k-1)/2\rfloor,\qquad T=2^{k-1-t}.
```

Use the joint installation with $t$ controls and markers $M_i$, equal to one just at top of control $i$. Put $u=\lfloor x/(bT)\rfloor$, using $t$ bits. Indeed $\lfloor P/b\rfloor\lt 2^{k-1}$. Produce the bits of $u$ by positive raw thresholds and the binary selector with one NOT per depth. For a candidate prefix $s$ write $s_i$ for its $i$-th digit in order. Define

```math
 H_s=\bigvee_{i:s_i=1} M_i,\qquad
 H=H_u=\bigvee_{i=1}^t (u_i\land M_i),\qquad
 q=\max\big(uT,\lfloor (x-H)/b\rfloor\big).
```

Use a separate physical NOT with **input $H$**, fed by the prefix producer inputs and the markers. We next produce the $k-1-t$ suffix digits of $q$, its first $t$ bits already being $u$. These suffix gates have no connection to the separate NOT before the final receiver.

For every fixed $s$, all thresholds of $x-H_s$ are positive and cheap on the whole raw cube. In fact with $r_s=\sum_{i:s_i=1}M_i$,

```math
 x-H_s=\max(x-1,x-r_s).
```

To count $x-r_s$ replace the weight $z_i$ on each selected control by $\min(z_i,n_i-1)$ for $n_i$ permission bits. Feed the first $n_i-1$ positive thresholds of $z_i$ into the count in place of those raw bits. The groups are disjoint. The threshold at zero is constant one. This implements the identity even at $x=0$.

For the suffix search under parent prefix $s$ use these positive thresholds at the successive upper-half boundaries $b(sT+h)$, $1\le h\lt T$. Clipping at the bottom of this prefix requires no additional test. As $x\lt b(u+1)T$, the live leaf is exactly $q$. Keep these cones separate from the NOT at $H$ even where their arithmetic uses the same top tests. This permits two enumerations of the same physical gates,

```math
 \begin{aligned}
 \text{late}&\quad (q_1,\ldots,q_{k-1},H),\\[0pt]
 \text{early}&\quad (q_1,\ldots,q_t,H,q_{t+1},\ldots,q_{k-1}).
 \end{aligned}
```

Here $q_i$ is the actual input digit of the corresponding NOT. We always identify these gates by physical identity, irrespective of the shift in their displayed positions.

## Padding and essential use of the extra digit

Enable a prefix of $j$ identity columns. With $z=bq$, use

```math
 j=\begin{cases}
 P-z & q\bmod T=0,\\[0pt]
 P-z+1 & q\bmod T\ne0,\ H=0,\\[0pt]
 \max(0,P-z-1) & q\bmod T\ne0,\ H=1 .
 \end{cases}
```

At a nonboundary leaf take the shorter prefix and gate the two possible additional positions by the **output** of the NOT at $H$, within the available $P$ columns. At a boundary $z\le x\le z+b$. Away from the boundary we have $z+H\le x\lt z+b+H$ with $z\ge b$. In either case $P\le x+j\lt P+w$. In particular even the last partial group fits.

Use the [positive padded decision](../l3-essential-contacts/padding.md#a-positive-test-with-variable-extra-permissions) with this width. Its proof uses [joint repetitions](../l3-review-middle/review.md#paying-once-for-the-repetitions) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` for the seven files at `adc74c64a55af2b82e0eced3c945867b1d66b938`. In the reviewed grids the two weight ranges follow from $P\le x+j\lt P+w$ and the complementary weight, with all ranks taken on this same padded mask. There is still only one deterministic mask per raw input. The same joint fixing applies, or one can include all $2^{2P}$ masks by a constant increase of trials as in the padding proof. The identity block leaves the marked span answer unchanged. This gives a positive circuit $F$ on the mask, preserving both full closures with the original singleton charge.

Use its monotone extension by zero below and one above the supported weight interval, implemented as

```math
 [x+j\ge P+w]\ \lor\ \big([x+j\ge P]\land F\big).
```

These positive thresholds are computed on the actual padded permissions. This specifies the off-interval behavior used in the clamp test. With either enumeration the unchanged circuit has exactly $k$ NOTs. The positive tables per prefix, binary search, all identity gates, extension and single receiver together cost

```math
 O(2^t P^2+P^3)+P^5 2^{37w+O(\sqrt{\ell})}/w^2=o(P^8).
```

The same scale choices as [before](selector.md#one-physical-circuit) work at every fixed degree above five.

Choose the fixed padding of the installation to put its top weight $`x_*`$ between $P/3$ and $2P/3$ with remainder $\lfloor bT/2\rfloor$ modulo $bT$. This is possible by the [common core padding](../../reports/2026-12-29-003129-core.md#translate-the-whole-cube-and-count) since $bT=\Theta(\sqrt{P\ell})=o(P)$. Take small enough fixed installation constants. Only $O(k\ell)=o(bT)$ ports belong to the controls. Thus when they alone vary, $u$ is constant.

Here is why the output of the separate NOT matters to this implementation. Use the **same fixed padding** for both tests below.

* Put all controls at minimum successes, leaving $H=0$. Among the ordinary tasks start at top and delete one permission independently on any subset of them, preserving successes. Such a deletion exists in each task by a proper success and monotonicity. This realizes consecutive weights down from $`x_*-O(k\ell)`$ on $X$.
* Put all controls at top and one ordinary task at failure, keeping the others successful with the same freedom of single deletions. This realizes consecutive weights down from $`x_*-O(\ell)`$ on $Y$. On this range $u$ is nonzero and $H=1$.

The two ranges overlap on $\Theta(m)$ weights. Since $m=\Theta(P/\ell)\gg bT$, pick a whole aligned prefix block there with index $u'\ge1$. Choose $q=u'T+1$ with $T\ge4$. At $x=z=bq$ on the first range and $x=z+b$ on the second, the selected leaf in both cases really is $q$. Clamping the NOT output to zero in the first case gives padded weight $P-1$, forcing rejection. Clamping it to one in the second gives $P+w$, forcing acceptance. The suffix is independent of the clamp. These two failures use the specified positive extension. We claim no optimality against redesign.

## The same successful points in both orders

In the late order the integer is $2q+H$, differing from $\lfloor x/g\rfloor$ by at most one. Indeed $q=\lfloor x/b\rfloor$ except possibly at a multiple of $b$ with $H=1$, when it may be one smaller. Hence every hard chain from this installation has the bounded jumps and linear span required above. A common set of $k-O(1)$ gates has linearly many disjoint witnesses per pair on each chain.

For each $i\le t$ move the other controls first, then all ordinary tasks, then control $i$. Require a proper success on each control. On the increasing chain read in reverse, every gain at $q_i$ comes with a gain at $H$.

* The first point has all markers off and $H=0$. During the ordinary segment only $M_i$ holds and $H=q_i$.
* When just the other controls vary near joint top, $M_i$ holds and $H\ge q_i$. The whole prefix $u$ is fixed there, so a gain at $q_i$ cannot start within that segment.

Consequently in the early order there is **no** witness from gate $q_i$ to **any** suffix gate $q_j$, $t\lt j\le k-1$. The separate digit $H$ also gains before $q_j$. This applies to every comparison, even spanning all three segments, with arbitrary proper successful choices. The common missing graph contains the full rectangle of $t$ prefix positions by $k-1-t$ suffix positions, requiring at least $t$ exceptions.

One may take minimum-weight successes in every task of every permutation for both orders. For fixed markers the displayed labels in both orders increase weakly with weight. Within a prefix this follows by the formula for $q$ with $H$ fixed, and crossing a prefix boundary increases the leading bits. All proper successes on a fresh task have the same markers, and top dominates every setting. The minimum-weight choices therefore minimize the word in both orders. By the three lower premises and [the guard](selector.md#one-placement-all-choices) these are indeed hard chains of length $m$ in both experiments.

This tests a different quantifier from changing the enumeration on a **single** chain. It also shows that the obstruction is sensitive to which legal order one fixes for an unbounded family of chains, even with no gate change at all.

## Checks

[Move.lean](Move.lean) checks bucket crossing and alignment, the positive maximum, the extra gain implication, both padding ranges, an integer jump estimate and both clamp weights. [move.py](move.py) checks 202,648 rank and marker states, 574,360 increasing steps, 2,742 paired clamp tests, and 641,220 comparisons on small restoration chains. It confirms 67 physical pairs present late and lost early in their designated traversals. It also checks 393,216 four-bit families with designated pair for the density calculation. These tests concern the codes and padding arithmetic. The host, physical wiring, existence of the promised clamp inputs and growth estimates are hand proofs.
