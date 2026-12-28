# A centred square suffices with the row comparisons

Keep the [original preorder tests](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) and the sole isolate. Delete both the inventory requirements and the individual winner requirements apart from the isolate. Use [the local notation](reweight.md#recovering-the-two-counts-that-come-first). Write $L$ for termwise expectation in the named laws. The following inequality holds at an effective logarithmic level for this compiler, without any global vote constraint. We use it only at large scheduled sizes.

```math
 \begin{aligned}
 P &= L[(n-2B)(n+1-2B)] = L[D(D-1)],\\[0pt]
 Q &= 4L[(B-n/2)^2] = L[(D-1)^2],\\[0pt]
 &\hspace{12pt} 3Q\ \ge\ P\ \ge\ 0. \qquad (1)
 \end{aligned}
```

Thus the single scalar equality $`Q=0`$ implies the split test, even without separately imposing $`L[B]=n/2`$. The level in (1) buys a vote inequality. The extraction of an accepting history still costs the [larger level](result.md). The proof never uses positive semidefiniteness.

The first two identities follow by testing the signed incidence equality with a constant or an additional unary indicator. The lower bound on $P$ is the nonnegative expansion from [the split argument](https://github.com/amcnamara/research-complexity/blob/54727d893f05e7bbf031e208c3806b22afcdaa17/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/ball_moments.md#the-local-accounting-identity). Since $`P=Q+L[D-1]`$, our target becomes

```math
 L[(D-1)^2]\ \ge\ \tfrac12 L[D-1]. \qquad (2)
```

We will prove (2) conditionally on the leaves of one bounded experiment. It need not be a hypothesis on any conditional law.

## Conventions on the laws

All counts represent finite sums over potential names or paths. A path test follows the names given by the answers, retaining comparisons. A positive leaf specifies the tuple on the requested names. Use the joint law on the union for products, summing over unspecified cross-comparisons. The chain rule and restriction consistency imply that an adaptive test and a fixed observation have the same joint distribution in either query order, including repeated names. The same holds for several adaptive tests by running each with its own request rule. We use [the earlier convention](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#model-and-cost-convention) with the budget below.

In the proof $`V\doteq V'`$ means equality after applying $L$ under the retained observations, **also after any further indicated conditioning**. Thus we can multiply by an event of another permitted test before taking expectations. Inequalities of counts mean corresponding inequalities in conditional expectation. We never multiply two inequalities of expectations. For a sum of nonnegative test terms we may condition separately on the leaves contributing to each term. A formal product of two such sums has nonnegative expectation by joint probabilities.

## Charge failed steps explicitly

A checked root is good if some eligible tail position votes. Query all its tail positions to tell. Write $H$ for the count of bad checked roots. These have at least $`c-1\ge2`$ failed positions each. A good source certifies its local rule and checked cells at all neighbouring roots, by the [tail test](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test) and [reciprocal ports](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#disjointness-before-assuming-balance). This uses success at that source only. In particular both forward maps $h,v$ from good sources are injections into checked roots, with the unique possible source identifiable from a target by its reverse port. Claims of injectivity here and below mean that two simultaneous readings cannot collide, and the inverse test recovers the source of each used edge.

Let $`N_v,N_h`$ count checked roots with no incoming step from a good source in the indicated direction. Even a bad checked target supplies the reverse port, so this is a bounded test. The putative source may fail to be checked. If a target is good its predecessor is checked with the reciprocal join, so a missing incoming step witnesses a bad root, the target itself or its predecessor. Summing edge incidences in both directions gives

```math
 N_v\doteq N_h\doteq H .
```

Fix a retained checked root $b$. Let $T$ count all checked roots tied to $b$ with first-column flag $X$. Write $H_f$ for bad roots with $X$ strictly before $b$, and $N_g$ for targets counted by $N_v$ with $X$, at most $b$ and without the first-row flag $Y$. The [cut identity](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#cancel-up-to-an-observed-row) at a good source $x$ is

```math
 X_{vx}({\bf1}_{vx\preceq b}-Y_{vx})
   = X_x{\bf1}_{x\prec b}.
```

Indeed a nonwrap is immediate and increasing, and on a wrap both sides are zero. Sum over good sources and subtract the missing terms from the two full sums. With $A$ counting corners,

```math
 T\doteq A-H_f+N_g. \qquad (3)
```

In particular $`T\le A+H`$ in conditional mass. Omitting the $X$ factors gives a bound $`W_Y+H`$ on the mass of all checked roots tied to $b$, where $`W_Y,W_X`$ are the two flag counts.

We also have $`W_Y\le W_X+8H`$. For detail, restrict each forward map to good sources with good target. At most $`2H`$ source mass is omitted, since edges into bad targets are injective. The omitted target mass is the same. At a horizontal step use the [sign rule](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#the-two-transports) equating the positive-sign indicator plus $X$ at the target to the positive-sign plus zero-sign indicators at the source. At a vertical step use negative sign and $Y$ instead. Each sum of two bits costs at most two per omitted root on a given side. Hence both axis masses differ from the full zero-sign mass by at most $`4H`$. The calculation allows all further conditionings used below.

## Choose the row

Take

```math
 l=2\lceil\log_2(2^{15}n)\rceil,\qquad
 n-1\ \ge\ 3\big(2c((2l)^2+9(2l))+1\big). \qquad (4)
```

The inequality holds beyond an effective constant. Read name two. If uncovered, adjoin a neighbour. Either it too is an uncovered nonisolate, or a covered neighbour has a bad owner, since all joins of a good owner go to checked cells. Adjoin the owner and tail readings as necessary. If name two is covered, start from its owner. Stop on any bad root. On these exceptional leaves at least two units of $D$ are witnessed. Write $`D=2+D'`$ by deleting two of the witnessed units in the formal sum on this leaf. Then $`D'`$ is a sum of nonnegative terms, and $`(D-1)^2=1+2D'+(D')^2`$ gives (2).

From a good owner try $l$ successive forward vertical steps, stopping before the first wrap. If necessary try $l$ backward steps from the original owner, again stopping at the cut. Check goodness at all visited roots, including endpoints. On the backward trial stop on reaching a $Y$ root, including at the starting owner if it carries $Y$, without taking its predecessor across the cut. If either trial supplies $l$ uncut steps, retain that ascending strip including both endpoints. Otherwise the two trials supply a consecutive list from a $Y$ root to a source wrapping into $Y$, with $`r\le2l`$ classes. The bottom is least, the last is maximum, and no further root can fit strictly between consecutive entries. Thus summing (3) and its unweighted bound over the list gives

```math
 W_X\le r(A+H),\qquad M\le r(W_Y+H)\le (r^2+9r)D
```

in conditional mass, since $`A+H\le D`$ by ownership. The unsigned count $`n-1\doteq 2cM-A+U`$ now forces conditional $`L[D]\ge3`$ by (4), including after any single further reading. Multiply this bound by each nonnegative unary contribution to $D$ by conditioning on its reading and summing. Then $`L[D^2]\ge3L[D]`$, which proves (2) here. This handles short orders without assuming that a returned corner is unique.

## Count starts, even at a broken strip

Now the leaf contains good roots $`b=b_0,b_1,\ldots,b_l`$ along an increasing uncut strip. Work at the row tied to $b$. Call a checked root in this row intact if its forward strip through height $l$ consists entirely of good roots. Each step up to a first bad target is available from a good source. All positions reached tie the corresponding $`b_i`$, by the tied-successor tests. In particular no step can wrap. Different heights are distinguished by the retained strictly increasing list.

On intact roots keep the horizontal steps to intact targets **without** $X$. Count starts $S$ where no such incoming step remains, and ends where no such outgoing step remains. These are observable by checking a neighbouring strip or recognizing a missing good predecessor. When testing intactness of a predecessor, first test that it is good and tied to $b$. Horizontal steps from good sources have tied endpoints. No assertion of a common set of chains is needed.

There are three contributions to $S$.

1. All intact $X$ roots.
2. The count $`B_0`$ of intact targets lacking $X$ with no good horizontal predecessor. These occur among $N_h$.
3. The count $`B_1`$ of intact targets lacking $X$ with a good horizontal predecessor whose strip breaks.

There is a bounded inverse test for the third charge. Map the target to its predecessor and then up the latter strip to its first bad root. That bad root ties a **unique** $`b_i`$, with $`1\le i\le l`$. Conversely, starting at a bad root, read its comparison to the list, reverse exactly that many vertical steps checking for good predecessors, take the horizontal step, and check the defining conditions of $`B_1`$. Reject if the height is absent or zero. On a match the paths are mutually inverse by the reciprocal ports. Each bad root therefore pays at most once. Expanding the joint readings by their two endpoints gives $`H-B_1`$ as the mass of the bad roots failing this inverse test. This explains why one does not pay a factor $l$ per bad root.

Let $`I_X`$ count nonintact $X$ roots tied to $b$. Using (3), the start count and the missing-step identities gives

```math
 \begin{aligned}
 D-S &\doteq J,\\[0pt]
 J &= U+(2F-3H)+H_f+(N_v-N_g)+I_X+(N_h-B_0)+(H-B_1).
 \end{aligned} \qquad (5)
```

Every summand of $J$ has an expansion as nonnegative test terms. In $`2F-3H`$ regroup failures by owner, using the slot incidence equality. A bad owner pays at least four before subtracting three. A good owner pays twice its failures. Use set differences on the tested target for the two missing-step differences, and the preceding inverse test for the last term. A nonintact strip certifies a bad root. Thus **each contributing event** in $J$ gives conditional $`L[D]\ge2`$. For $U$ use the neighbour test, with all possible extensions giving that bound. This claim also holds under further conditioning with room for the tests. In particular $`L[D]\ge L[S]`$ there.

## Coverage on a large circle

Group intact strips by their word of the $l$ multiplier pairs at heights zero through $`l-1`$. Each kept horizontal step preserves this word. Indeed the diamonds based along the source strip commute, so its horizontal steps reach the corresponding target heights. All these steps avoid $X$ at the target by vertical invariance. Hence each uncut horizontal step passes the multiplier and the right carry to the next left carry. Use [the strip calculation](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/strip.md#the-phase-of-a-strip) separately on each word. Here are the required details.

Let $`P_0,Q_0`$ be the products of first and second factors, powers of two and three respectively. Write $`m=\max(P_0,Q_0)\ge2^{l/2}`$, since $`P_0Q_0\ge 2^l`$. For the left carry $`a_i`$ and pair $`(p_i,q_i)`$ put
```math
 K=\sum_{i=0}^{l-1} a_i
 \left(\prod_{u\lt i}q_u\right)
 \left(\prod_{u\gt i}p_u\right).
```
The carry equations telescope along a kept step to $`K(hx)-K(x)=P_0 d_0(x)-Q_0 d_l(x)`$ with endpoint digits between one and six. If $`m=Q_0`$, assign the interval beginning at $`P_0^{-1}K\bmod m`$ of length $`d_0`$. Otherwise use $`-Q_0^{-1}K\bmod m`$ and length $`d_l`$. These are consecutive residues including the initial one. Their starts advance by the interval length on every kept step.

Fix the word $w$ of $b$, hence the modulus $m$ and the beginning $p$ of its interval. Let $`C_z`$ count intervals of this word covering residue $z$, and let $`S_w(I),E_w(I)`$ count its starts and ends with marks in an arc $I$. A start is marked at the beginning of its interval. An end is marked **just after** its interval. Write $`S_{\ne w}`$ for starts of all other words. For a proper directed arc $`I=(r,p]`$ we have

```math
 C_p-C_r \doteq S_w(I)-E_w(I). \qquad (6)
```

Indeed the change of coverage at each residue is the count of beginnings minus the count of points just after intervals. Every kept join cancels one of each at the same residue. Expand by its two endpoints to verify the cancellation under conditioning. This proof works for every pair of endpoints. It uses neither the existence of one global order nor any assumption on the number of horizontal components.

## Average the cut

In the retained law, and after further conditioning, $`\sum_z L[C_z]\le6n`$. Choose a backward distance $t$ uniformly among integers in $`[m/3,m/2]`$, and set $`r=p-t`$ modulo $m$. The average over cuts below is just a deterministic linear combination. Define $Z$ as the average of $`C_r`$. Put $`R_*`$ equal to the average of

```math
 J+S_{\ne w}+S_w(I^{\mathrm c})+E_w(I)+(C_p-1).
```

In the last term delete the retained interval of $b$. Thus both $Z$ and $`R_*`$ are sums of nonnegative weighted test terms. By (5) and (6),

```math
 D-1 \doteq R_*-Z. \qquad (7)
```

Use $`\eta=1/4`$. The average coverage at any set of at least $`m/16`$ different residues is at most $`96n/m\le\eta`$ in conditional mass by (4). This proves $`L[Z]\le\eta`$ under every additional test needed below, even when it reveals the start of another interval.

**Every term contributing to $`R_*`$ forces $`L[D-1]\ge1-\eta`$ under its own observation.** For $J$ this was proved in (5). For the other terms use the following rearrangement for another arc $`I'=(p-t',p]`$,

```math
 S \doteq S_{\ne w}+S_w((I')^{\mathrm c})+E_w(I')+C_p-C_{p-t'} .
```

The retained interval contributes one to $`C_p`$. An observed start of another word or a second interval covering $p$ gives another unit. In these two cases average $`t'`$ over the original range. For a start marked outside $I$, average over $`[m/8,m/4]`$, so that the start stays outside. For an end marked in $I$, average over $`[5m/8,3m/4]`$, so that the end stays inside. In each case two units persist, even at the endpoints of the arcs. Each range contains at least $`m/16`$ integers. The subtracted average costs at most $`\eta`$. Use $`L[D]\ge L[S]`$ to conclude. This second choice of cut avoids having to bound coverage at a particular residue after conditioning on a start or end there.

Now multiply (7) first by $`D-1`$ and then by $Z$, expanding each multiplier into permitted tests. In the law of the retained leaf,

```math
 \begin{aligned}
 L[(D-1)^2]
   &=L[(D-1)R_*]-L[ZR_*]+L[Z^2]\\[0pt]
   &\ge (1-\eta)L[R_*]-\eta L[R_*]+L[Z^2]\\[0pt]
   &\ge \tfrac12 L[D-1].
 \end{aligned}
```

The two bounds in the middle line both condition on terms of $`R_*`$ and sum with their original nonnegative weights. The cut in $Z$ averages over its own entire range, even if the term being conditioned on specifies one cut used in $`R_*`$. The square $`Z^2`$ here is a sum of **nonnegative products** tested jointly, unlike the original square of a signed expression. The last line uses $`L[Z]\ge0`$ and (7). This proves (2) at long-strip leaves as well. Average over the initial experiment, whose joint laws with every pair of unary readings project to the original pair laws. Equation (1) follows.

## Budget and quantifiers

For example allow $`10^5(c+2)(l+2)`$ centres, capped at $n$. Here a check of a root with its tails costs at most $`c+1`$ centres. A path of length at most $`2l+2`$ costs at most $`(2l+3)(c+1)`$ with all these checks. The first experiment needs two trial paths, a slot, an owner and the neighbour test. Any term in (5) or (6) uses fewer than twenty more such paths. A start or end tests its strip and a neighbour strip, the charge inverse goes down once and tests the corresponding strips, and a missing-step test needs only the predecessor. Comparing the two readings can repeat those paths. Kept steps use the two strips and at most one horizontal neighbour per height, already covered by this allowance. The horizontal and vertical rule witnesses are certified by the tail readings. A multiplier can be a term of the same size. Even ten copies of the complete set of tests at once fit the displayed bound. The sums over residues, words, names and branches incur no simultaneous observations. Every argument using an extra conditioning above only needs the retained leaf plus one such multiplier, with the remaining space for the identity and its inverse checks. At full level (1) follows directly from nonnegative integer $D$ on every outcome.

The budget beyond (4) depends on the fixed compiler and the logarithm of the size. For the scheduled sizes we absorb it into the linear bound in $`j+1`$. The conclusion is specific to the carry fields, the checked-cell incidence costs and the observed row order.

## Why the graph argument matters

A bare zero centred square does not supply (2). For example take $N$ abstract possible unit defects and $`2\le k\le N/3`$. On $k$ positions choose zero, one or two defects with probabilities
```math
 q_2=\frac{k(k-1)}{4N(N-1)},\qquad
 q_1=\frac{3k}{2N}-2q_2,\qquad q_0=1-q_1-q_2.
```
These are nonnegative. Choose uniformly at each count and use exchangeable restrictions on all sets up to size $k$. For the formal sum $D$ this gives $`L[D]=3/2`$ and $`L[D(D-1)]=1/2`$. Thus $`L[(D-1)^2]=0`$, yet pairs of defects occur and $`L[(D-3/2)^2]=-1/4`$. These are abstract indicators only. [PRIOR's graph example](https://github.com/amcnamara/research-complexity/blob/088239cb8ff81f8b165a71eb0399d29b565dcec9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws/aggregate.md#a-balanced-extension-for-every-tuple-still-fails-to-propagate) also warns against assuming arbitrary conditioned moment identities. We used the structure of the compiler to prove a new sign at the empty observation. Only **afterwards** is it legitimate to exclude defects by the split certificate.
