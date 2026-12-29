# Disjoint costly pairs under a growing saving

**GUARD · reuse · candidate.** A coarse shift preserves the obstruction to the [interval test](../l3-guard/result.md#measuring-exceptions-by-costly-pairs) even for a hypothetical $`2^k=o(P)`$. After the shift, on **every** hard product the effective count from that test is at most $`2^{j+1}+4P/(5\ell)`$ at depth $j$. On products with $`\Omega(P/\ell)`$ blocks and $`2^j\le P/\ell`$, this forces a positive fraction of the label boundaries in **disjoint expensive intervals**, once the number of labels exceeds a constant. We prove a local version involving only pairs a bounded distance apart. The count optimizes over arbitrary monotone pair tests. No prefix of the redesign is assumed hard merely because an individual producer is hard.

This is a conditional transformation, with a literal cap case and a changed cap case. There is no assumption-free construction of a growing saving on the full promise here.

## Objects and prices

Use [the brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. At each sufficiently large order freeze the ordered split graph, its constants, socket and tree choices, matching, request order and singleton charge on the first core vertex. On $`P=16v`$ ports accept every superset of a coherent binary edge-address row and reject every subset of a word enabled by common two-entry edge tables satisfying the local parity tests. Require zero error. Count each physical binary AND or OR and unary NOT once including input complements. Inputs, constants, wires, fan-out and depth are free. All choices are nonuniform.

Take an arbitrary such source of size $`s=u+k\le P^8`$, with $u$ binary gates, $k$ NOTs in the chosen topological order and $`N=2^k=o(P)`$. Write $`\ell=\log_2 P`$ and $p$ for its actual NOT-input word as a high-bit-first integer. Let $b$ count distinct binary gates on paths from one NOT to a later one.

Use **one** of the following full redesigns before any product is chosen. Their construction details are in [the cost proof](cost.md). Width and budget comparisons below refer to these particular implementations.

* [CERT shift](../l3-cert/shift.md) at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c`. With singleton segments the actual word is $`T=p+\lfloor |x|/w\rfloor`$ where $`w=\lfloor P/(N+1)\rfloor+1`$. The new length is $`h=k+1`$ and $`Q=2^h=2N`$. This implementation preserves even the original gap answers.
* [SPREAD grid](../l3-spread/grid.md) at `f7c8aa470d11cd1dd699d990f23a11284ce563eb` with $`H=N`$. Its new word is the level on regular cells, with the highest levels clipped to a common last code. Here $`h\le k+1`$ and $`Q=2^h\le2N`$. This choice additionally rules out simultaneous constant deletion of any nonempty subset of the new NOTs.

In both cases the physical size is bounded by $`u+hb+O(P^2)`$. The [explicit inequalities](cost.md#size-of-the-redesign) suffice at the **literal** $`P^8`$ whenever they fit. In particular a source of size at most $`P^8/(2(k+2))`$ suffices eventually. With only $`s\le P^8`$ this gives $`O(P^8\ell)`$, hence $`P^{8+\epsilon}`$ eventually for any fixed $`\epsilon\gt0`$. The saving still grows on the original orders, including when they form only a subsequence. This latter size is a changed cap. It is the price of the implementation, separate from the block hardness needed below.

Choose **afterwards** any one substitution of constants and uncomplemented wires, repetitions allowed, from $m$ disjoint logical blocks. Each block has positive top, and requires more than $M$ binary gates for monotone separation of its two specified classes. Require all-positive choices to map into host positives, and one negative with all other blocks positive to map into host negatives. All these completions must work on that same substitution.

For $`0\le j\le h`$ let $`n=2^j`$, $`B=Q/n`$, and $`a(x)=\lfloor T(x)/B\rfloor`$ be the early label. For $`0\le i\lt l\lt n`$ a pair test accepts all product positives at $i$, rejects every required negative at $l$, and is otherwise unrestricted subject to monotonicity. Every circuit here may depend on the product. Let $`\tau(U;W)`$ denote the maximum number of pairs with **minimum** test price above $U$, with $`l-i\lt W`$ and pairwise disjoint sets of integer boundaries $`(i,l]`$. Use $`\tau(U)=\tau(U;n)`$ for all pairs.

For integers $`1\le W\le n`$ the following sufficient **single-block budget** charges just one old traversal even when the redesign is larger. Put $`d=\lfloor5\ell\rfloor+1`$ and

```math
 C(W)=s+P(P+1)+2(N-1)+4k+8NW+P^2 2^{d-1}+1 .
```

Assume

```math
 M\ \ge\ C(W)+\binom W2(U+1). \qquad (1)
```

For the shift one may replace $s$ here by just the number of binary ancestors of the old NOTs. For the grid the contribution $u$ suffices. Individual thresholds and the sum of pair costs in (1) are upper bounds, so a smaller joint implementation also works.

## The packing inequality

Under (1),

```math
 m+1\le\space
 \left(1+\tau(U;W)+\left\lfloor\frac{n-1}{W}\right\rfloor\right)
 \left(2+\frac{4P}{nd}\right). \qquad (2)
```

The proof first handles a partition into $r$ consecutive nonempty intervals. For each interval $I$ assume cheap flags $`F_i`$ for its labels $`i\in I`$, computed by a single positive DAG on the product. The flag at $i$ accepts the positive class at $i$ and rejects all negative classes higher **in the same interval**. The flags may be arbitrary on other classes. One fixed choice for that interval must serve across all slices. The budget is $`C(|I|)`$ plus the joint flag price. It suffices throughout that this fits $M$.

### The monotone test used at a step

Save positives one fresh block at a time, starting with all tops. Keep the rest at top. At an active slice let $z$ be its current top image and $I$ the interval containing $`a(z)`$. Every image $`x\le z`$ has $`a(x)\le a(z)`$. Actual producer words are nondecreasing since through the first different digit all previous NOT outputs coincide.

Use a monotone hit $H_z$ on the slice. It rejects all negatives and accepts positives missing fewer than $d$ physical ports of $z$. Here is the weight argument of [CERT](../l3-cert/shift.md#what-a-hard-step-costs-in-weight) with one power reserved for other costs. Give a port the binary vector of its local charge and the four addressed edge cells. A positive has a representation of the first unit vector by those ports, by summing a coherent row. On a negative the functional with first coordinate one and common table entries annihilates every enabled vector. The affine space of representations supported in $z$ is nonempty. Requiring a representation to stay in a positive $x$ as above adds at most $`d-1`$ equations and leaves at least a $`2^{1-d}`$ fraction. Among $`P2^{d-1}`$ independent uniform samples the probability of any miss is at most $`2^P e^{-P}\lt1`$. Hardwire a successful list. OR the conjunctions of each support at cost at most $`P^2 2^{d-1}\le P^7`$. This is deterministic at evaluation, including on repeated wires.

For the shift use the strict comparison

```math
 D_I(x)=\bigvee_{i\in I}\big(F_i(x)\land [a(x)\gt i]\big). \qquad (3)
```

For the grid also count as passing the test against the very last label $`n-1`$ if the positive has a clipped level. The [one-pass realization](cost.md#one-traversal-for-all-the-flags) computes this variant on required words and (3) exactly for the shift. Conceptually compare against the **least** flagged label, or give zero if none are flagged. No binary minimum is supplied to the circuit. All flags are charged and the continuation, if needed, is shared.

Every negative in $I$ is rejected by the flag promises. Below $I$ the strict comparison rejects irrespective of all flags. No image above $I$ occurs. The extra grid case never accepts a negative. Thus $`H_z\lor D_I`$ rejects every negative in the block. Its monotone size fits $M$, so there is a missed positive $x$. Save it. It loses at least $d$ ports. There are two possibilities.

* Its label is below $I$, so the descent leaves this interval.
* It stays in $I$. Then $`F_{a(x)}(x)=1`$ and all flags of lower labels are zero. Call this a match. A matched grid save must be regular, since the clipped positive would have been accepted by its own flag.

The rule needs no transcript minimum, comparison of individual producer prices or strict integer drop. A zero rounded drop is allowed.

### Why individual intervals cannot absorb many saves

Take an earlier and later matched save $x,y$ in the same interval. Since $`y\le x`$ on the logical product, the flag of $`a(y)`$ is also true at $x$. This forces $`a(y)\ge a(x)`$. Monotonicity of the actual word gives equality. Thus all matched saves there share one label, even if several decisions live at the same original split.

For the shift the weak decrease of $p$ gives

```math
 |x|-|y| \lt B w\le 4P/n
```

eventually, since $`Qw\le2P+2N`$. For the grid the regular levels on comparable positives decrease by at least the decrease of $`\lfloor N|x|/P\rfloor`$. This gives $`|x|-|y|\lt BP/N\le 2P/n`$. These estimates charge the initial remainder **once** over the entire run of matches. Charging it per step could lose the result when $`P/N`$ is comparable to $`\ell`$.

Allow one arbitrary entry word per interval, including the initial top. All subsequent words there are matches, each step loses at least $d$ ports, and once left the interval cannot recur. Thus $`m+1\le r(2+4P/(nd))`$. This proof uses a weight bound on the entire product path, regardless of whether the same split is costly on many blocks.

### From optimized tests to the partition

While any expensive pair of distance below $W$ remains, choose one with smallest right endpoint, cut there and discard all pairs spanning that boundary. The chosen boundary intervals are disjoint, because each subsequent left endpoint is at least the last cut. Hence at most $`\tau(U;W)`$ cuts suffice. Cut also after every $W$ labels. Each remaining range has length at most $W$ and no expensive pair inside. For each low label AND its tests against every higher label of the range, using constant one for an empty AND. The combined flag price is at most $`\binom W2(U+1)`$. This uses only existence of the individual optima. Even buying them all separately fits (1). The bound for $r$ now proves (2).

## Consequences at the two budgets

1. For the [original packing criterion](../l3-guard/result.md#measuring-exceptions-by-costly-pairs) take $`W=n`$, $`U=P^8`$ and $`M=4P^{10}`$. This covers (1) eventually since $`n\le2N=o(P)`$. For every product,

```math
 \frac{(m+1)2^j}{1+\tau(P^8)}
 \le 2^{j+1}+\frac{4P}{5\ell}. \qquad (4)
```

The criterion itself also gives $`2^h`$ as an upper bound on the left by the old guard argument under these budgets. Its use pays for the redesigned circuit $`O(P^8\ell)`$ and all pair tests, still fitting $M$. No improvement over $`P/\ell`$ follows from the **short** depths $`2^j=O(P/\ell)`$ on this implementation. At greater depths (4) retains its explicit first term.

2. For a local statement take $`m\ge\eta P/\ell`$, $`0\lt\eta\le1`$ constant, $`12/\eta\le n\le P/\ell`$, and any fixed integer $`12/\eta\le W\le n`$. The second factor in (2) is at most $`3P/(n\ell)`$. Thus

```math
 \tau(U;W)\ \ge\ \eta n/3-1-(n-1)/W\ \ge\ \eta n/6 . \qquad (5)
```

For $`U=P^8`$ it suffices to have $`M=(2+\binom W2)P^8`$. This keeps the same degree even if the circuit redesign uses an extra logarithmic factor. At the **literal** $`M=P^8`$, if $`s\le(1-\epsilon)P^8`$ for a fixed $`0\lt\epsilon\le1`$, take $`U=\epsilon P^8/W^2`$. The flag price then uses at most half the slack eventually up to a fixed additive constant. The cheap-cut cone variants of (1) permit the same conclusion if it is only that cone that has the slack. None of these statements silently spends $`P^8`$ on top of an already saturated single-block budget.

The [reviewed product](../l3-guard/bands.md#the-exact-host-input-and-scale) under the induced packing, fixed-alphabet rational Index lift and rational Tseitin degree premises provides $`m=\Theta(P/\ell)`$ even at $`M=4P^{10}`$, by its explicit logarithmic piece size. Those premises are needed here for availability, not for the transformation or (2) on any supplied product. A packing in (5) requires distinct low labels, high labels and first-difference splits. Each split boundary belongs to its pair's interval. No claim that gate costs add across these pairs is needed.

## Formal check

[Packing.lean](Packing.lean) checks extraction of a far escape or regular match under the cut and hit contracts, label equality, weight rounding on the shift and the region count given the run diameters. For the count use $`k'=\lfloor4P/(nd)\rfloor`$ as its parameter `k`. The axiom reports with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero are empty for `aligned` and contained in `propext`, `Classical.choice` and `Quot.sound` for the other three. The physical circuits, probabilistic existence argument and applications are hand proofs.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-guard-packing
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Packing.lean")
node graph/github_math.cjs "$d/packing.md"
```
