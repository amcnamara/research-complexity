# Uniform sublinear height through the entire critical range

Keep the [fixed family, physical cost and laws](laws.md). Write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. **One** monotone observation of size $`O(P^7)`$, sufficient on the two full closures, changes at most $`O(P/\ell)`$ times on every chain described below. It sees no reference, choice of parameter, direction matrix, prefix order or other internal wire. The decoder can be implemented within the same order of physical size. Its NOT count is separate.

* Hold the monotone data $B$ fixed. Let $Q$ be the resulting affine projection on the omitted vertices $T$. Allow $Q$ empty. At the last tested word let $r$ count the omitted lists with two choices.
* For nonempty $Q$ assume at most $`P^{1/4}`$ **nonzero directions** of $Q$ are supported on at most $r$ vertices, counting whole address tuples. No assumptions on the number of large factors, their dimension or local checks are needed.

In particular if at each nonempty set through size $d_0$ some parameter makes **all** its switches necessary, this works simultaneously for every initial chain through $d_0$. By [the necessity criterion](laws.md#dependence-and-the-two-endpoints) there are then zero such directions at any tested word. Every placement of the installed template, every common translation, every choice of the two fixed laws and even an initially negative chain ending before a positive full set are allowed. The vector is independent of $d_0$. The conclusion is uniform over the range, including the last prefix. The [large connected example inside the disagreement set](connected.md) witnesses nonvacuity.

Thus **neither** $`\Omega(P/\sqrt\ell)`$ nor $`\Omega(P)`$ changes can be forced on this entire class, even with the joint budget at the eighth power and sufficiency on both closures. This is a counterexample to a proof obligation on observations. See [the signed implication](selection.md) for which residual circuits it supplies.

## Stop at large unions

Use the [reviewed rank recursion](../l3-review-windows/review.md#why-arbitrary-wrong-answers-cannot-change-the-decision) at `2c23d94f3a833c4a7a95e687c65ae2d1b9a9d047`, reviewing [the original window calculation](../l3-window/proof.md#a-monotone-test-on-one-window) through `eeb35dde75116c6810c5b5b0054146a5b5e6c319`. We change the stopping rule, compute exterior data directly and allow two answers at a terminal. The growing-width bound below requires its own price.

Work at a matched data weight, so both signs of $B$ are available by [clipping](laws.md#implementation-and-scope). Index all $v$ physical vertices, giving positions outside $T$ a fixed dummy singleton and padding $Q$ by those tuples. Write $L_j$ for the resulting lists, raw on $T$. At an omitted vertex two distinct enabled tuples must be neighbors on the Boolean cube, so every list has at most two entries. Put

```math
 N=\bigwedge_j[|L_j|\ge1],\qquad
 r(U)=\sum_{j\in U}[|L_j|\ge2],\qquad r=r([v]).
```

All counts are increasing on this slice. With $`N=0`$ reject, as a positive is impossible. Otherwise each list is affine. Let $F$ mean that some point of $Q$ meets all lists. A positive has such a point and a negative cannot, by the [summed affine equations](laws.md#no-height-from-the-original-extreme-laws-at-a-common-baseline).

Partition the possible integers $`0\le r\le v`$ into consecutive windows. For $`r\le v/\ell`$ use singleton windows. Above this range, group ranks according to $`i=\lceil\log_2(v/r)\rceil`$, with $`0\le i\le\lceil L\rceil`$. Within each such group use consecutive windows of length $`g+1`$ with a possibly shorter last one, where

```math
 g=\left\lfloor\frac{\ell}{8(i+12)}\right\rfloor,\qquad
 b=2^{i+7}g.
```

Eventually $`1\le g\lt b\lt v`$ in every group because $`b=O(\ell^2)`$. The number of windows is

```math
 O\left(1+\frac v\ell+\sum_{i=0}^{\lceil L\rceil}
        \left(1+\frac{v(i+12)}{2^i\ell}\right)\right)=O(P/\ell).
```

For a nonsmall group start with a balanced partition of all vertices into $g$ bins. Split a largest bin into two nearly equal parts until there are **only $b$ bins**. Keep all unions of $g$ bins at each stage. A union containing the split bin becomes a union of $`g+1`$ new bins. Its children drop one of them. Unaffected unions persist. Each child is in the next collection. Use every union just once, with the same children at all incoming edges. At the end a largest bin has size at most $`3v/b`$, since the largest stays at most twice the smallest plus one. Thus every terminal union $U$ satisfies

```math
 |U|\le 3gv/b\le 3r/128\le r/32.
```

The second inequality uses $`r\ge v/2^i`$. The number of unions used in one group is at most

```math
 b\binom bg \le b(e2^{i+7})^g\le bP^{1/8}=O(P^{1/4}).
```

No stage has singleton bins as a requirement. Large active sets also avoid the small-mask hypothesis of the [terminal obstruction](../l3-coupled-windows/coupled.md#interface-and-claim) at the same review snapshot.

## What is supplied at one terminal

For a window with endpoints $l,h$ try every anchor $`a\in[l,h]`$. A node $U$ has indices $`0\le t\le|U|`$. At a terminal use only the exterior index $`e=a-t`$. Trust the result only at $`r(\bar U)=e`$. Use constant zeroes for impossible matches. Assume $`N=1`$.

At a match the number of raw or dummy flags in the exterior is exactly $`|\bar U|+e`$. Obtain the opposite sign of each such flag by testing whether all the other exterior flags together reach that count. This uses only positive gates. From these signs and the data form

```math
 Q_U=\{z|_U:z\in Q,\ z_j\in L_j\text{ for every }j\notin U\}.
```

Exterior singleton and pair constraints are affine, so row reduction gives consistency, a point and an independent basis for the projected directions. Pay for this computation at every terminal. If empty emit two zeroes. If its size is at most $`\sqrt P`$, enumerate its points, testing by OR of ANDs whether some point uses only enabled tuples in $U$. Emit that value twice. To implement this, use the dimension to check the cutoff, order the independent basis, and try binary patterns on at most $`\lfloor\ell/2\rfloor`$ padded directions. For a selected tuple test the matching raw port positively, by OR over all addresses gated by the computed signed address. If too large, emit zero below and one above.

On a match, the lower terminal bit always rejects when $`F=0`$, the upper always accepts when $`F=1`$, and both are exact unless the size cutoff was exceeded. The computed gates stay positive even if both signs are wrong off a match. For singleton windows in the small-rank range read the two signs of the entire padded list by the same count at $`v+r`$ with the window rank hardwired. Test $F$ by affine equations and emit it twice. This case needs no size hypothesis.

### Why there is no overflow on the stated chains

Take one representative in $Q$ of each member of a nonempty $Q_U$, satisfying the exterior. Any two representatives can differ only within $U$ and at the exterior pairs. This is at most $`33r/32`$ positions. In the list of representatives join distinct points at distance at most $r$. Each has at most $`P^{1/4}`$ neighbors, since their differences are distinct nonzero directions of that weight or less. The assumption at the last word suffices at every earlier word by monotonicity of $r$ with $B$ fixed.

Greedily keep a point and delete it and all its neighbors until none remain. Suppose $M$ points were kept. Their ordered pair distances sum to at least $`M(M-1)r`$. At a varying position the sixteen multiplicities $n_j$ sum to $M$, so the number of unequal ordered pairs there is $`M^2-\sum n_j^2\le15M^2/16`$. This is the elementary Plotkin count, applied only on the varying positions. Consequently

```math
 M(M-1)r\le \frac{33r}{32}\frac{15}{16}M^2
 =\frac{495}{512}rM^2.
```

Here $`r\gt0`$, so $`M\le512/17\lt31`$. The entire list has size at most $`31(1+P^{1/4})\le\sqrt P`$ eventually. Without any short direction the greedy deletion is unnecessary. **The last rank need not leave any linear slack below the distance.** Requiring uniqueness instead would lose this endpoint.

## Passing both answers upward

For either bit let $`T_U(t)`$ be its value. At a split with $`g+1`$ constituent bins use

```math
 \begin{aligned}
 p_C&=\max\left(\{0\}\cup
 \{j+1:0\le j\le\min(t,|C|),\ r(C)\ge j,\ T_{U\setminus C}(t-j)=1\}\right),\\[0pt]
 T_U(t)&=\left[\sum_C p_C\ge t+g+1\right].
 \end{aligned}
```

Ignore out-of-range indices. Trust a node at $`r(\bar U)+t=a`$. When $`r=a`$ and $`F=1`$, every matched upper child accepts by induction at $`j=r(C)`$, giving total at least $`t+g+1`$. When $`a\le r\le a+g`$ and $`F=0`$, every lower contribution is at most $`r(C)`$. Indeed for $`r(C)\gt t`$ this is immediate, and otherwise the only guess capable of exceeding $`r(C)`$ is its exact value. This calls a matched child with the same surplus $`r-a`$ and fails. The sum is at most $`t+g`$. The argument covers zero ranks and arbitrary off-match answers. When all matched terminals used at this input fit the cutoff, both inductions apply to both bits.

At the root use $`t=a`$. For each bit OR the root answers gated by $`[r\ge a]`$ over anchors of the window and AND with $N$. Denote the resulting two signals by $D,H$. At the active window on any promised input a negative forces $`D=0`$ and a positive forces $`H=1`$. With no overflow they agree on the answer. The upper signal dominates the lower since all combining operations are monotone in the terminal bits, and the two terminal outputs can be wired as the enumerated acceptance below and its OR with overflow above. They coincide on the small-rank case.

## The physical observation

For each data weight and each window $`[l,h]`$ report

```math
 D,\quad H,\quad D\lor(H\land x_j)\quad (1\le j\le P)
```

clipped first to the window by replacing each bit $Y$ by $`[r\ge h+1]\lor([r\ge l]\land Y)`$, then clipped to the matching data weight in the same way. Include the clipped lower window thresholds to locate the active window, and include $B$. Every report is globally monotone. On the active slice with the correct window the agreeing bits give the answer. In the only remaining case the decoder has the raw ports and can use signed affine-hull consistency on the whole graph. This proves global sufficiency, with unrestricted flags and without a distance promise for decoding.

On a tested chain only the matching data slice can vary. Windows away from the current rank saturate to zero or one. Within a window with agreement, the entire extra report there is just repetitions of the answer. Thus on fixed sign there can be changes only on crossing window boundaries. Even on a promised chain of varying sign the answer from $F$ can rise only once. The resulting height bound follows from the window count.

There are $`O(P)`$ data weights, $`O(P)`$ anchors **total per weight**, $`O(P^{1/4})`$ unions per anchor and $`O(P)`$ indices per union. For each terminal index, omitted-flag counts and row operations on $`O(P)`$ coordinates take $`O(P^3)`$ gates, including projection and basis reduction. Enumeration takes at most $`O(\sqrt P\,P^2)`$ more. At a split per index, use suffix ORs for each maximum and count their $`O(P+g)`$ unary flags by a quadratic table. Bin counts can even be repeated within the cubic allowance. All guards, reports, data and selectors fit $`O(P^7)`$, including the $`O(P^{25/4})`$ main product. For a signed decoder locate the data slice and the window by binary searches on their positive thresholds, then search the weight of the selected masked raw record to obtain both signs and test all hulls. This costs at most $`3\ell+O(1)`$ NOTs and fits the same physical size. This decoder is for sufficiency alone. The [separate signed upper](selection.md) avoids the last search on the covered restriction.
