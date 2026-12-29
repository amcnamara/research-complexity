# No pair has a witness on every restoration order

**Candidate for reuse.** Fix one direct installation on the original residual. One full decision on the host has the following properties for every sufficiently large order.

* It uses exactly $k=\lceil\log_2(1+\lfloor P/g\rfloor)\rceil$ NOTs at $g=\lfloor\ell/128\rfloor$, the count of the reviewed binary selector at that width, and $o(P^8)$ gates. Its physical DAG forces the order of all these NOTs.
* There are $O(k)$ permutations of the **same** tasks for which the intersection of the sets of witnessed pairs is **empty**. For each permutation take the union of witnesses over **all** allowed choices of successes before intersecting. Thus a common complete witnessed set requires $k-1$ exceptional vertices.
* In particular each of $k-5$ different NOTs is isolated in the witness graph throughout its own traversal. Its output can even be replaced on that chain by a constant or a wire from one other NOT. This is compatible with a dense common graph of physical paths.

Here a [witness](orders.md#setting-and-quantifiers) refers to any ordered comparison of points on one increasing chain, with a drop at the later digit and just the specified gain before it. This convention includes nonadjacent comparisons, and does not remove any producer from the list when measuring gains. We use the exact family, prices, closures and three lower inputs there.

## One placement, all choices

Use the [common core path](../../reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) at `570dc500ef509dfb9874f879449eeaba8e9ff428` with the [direct installation](../l3-product/product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. Apply the [hour-seven argument](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd`. Choose a fixed linear interior weight interval, task size $\lceil H\ell\rceil$ for sufficiently large **fixed** $H$, and $m=\Theta(P/\ell)$ disjoint tasks with $72m+7\le\lfloor P/g\rfloor$, thinning by a constant as needed. Each task uses $O(\ell)$ distinct physical permissions. Every completion is on the residual, with success of all tasks in $X$ and any failure in $Y$. Every task costs more than $P^8$ positive gates by the original packing, full Index and connected rational degree premises. The upper decision below needs none of the three.

Start all tasks at their all-one top settings. Vary a fresh task, leave it at a success, then go on to the next. Reverse the resulting points for the increasing chain. On a fresh task write $l$ for the minimum word on successes and $r$ for the maximum on failures. The [constant-guess guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-guard-for-all-later-branches) implies $l\lt r$. Otherwise clamping the NOTs at guess $l$ and folding their inputs into the output, one positive gate per NOT, solves that task within the cap. The first differing digit makes $p$ increasing, so $r$ is at most the current top word. By restriction any positive $P^8$ separator of $X_{p\ge l}$ from $Y_{p\le r}$ would also solve this task. Thus $(l,r]$ is hard. Saving a minimizing success each time gives $m$ disjoint nonempty hard intervals and $m+1$ distinct actual words. These are precisely the hard chains at issue.

Allow the analyst to see the entire circuit and family of orders and choose ties separately for each step of each order. In fact the pair obstruction holds on every chain with **any proper success** on the designated controls below, even permitting arbitrary successes elsewhere. A proper success is any success different from top. Every strict decrease, in particular every minimum, satisfies this condition. The disjoint hard-interval assertion uses minimizing choices. For the more permissive rule take a union of within-chain comparisons. For minima even pooling the points from all ties in one order adds no word, as proved below. Keeping a control at top on its own step would forgo its strict decrease.

## A rank with exact tie control

On an arbitrary raw word of weight $x$, let $E_i$ indicate that the weight on the designated permission positions of task $i$ exceeds the minimum successful weight of that task. These are positive thresholds at fixed nonuniform constants. The minima exist and are below top since the task has a proper success. Define

```math
 w=9g,\qquad q=\lfloor x/w\rfloor,\qquad e=\sum_{i=1}^m E_i,\qquad
 a=q+e,\qquad D=1+\lfloor P/w\rfloor+m\le2^{k-3}.
```

Indeed for $N=\lfloor P/g\rfloor$ one has $8(1+\lfloor N/9\rfloor+m)\le1+N$. Quadratic positive threshold tables give all thresholds of $a$ by counting the raw inputs with $w$ additional copies of each $E_i$. The list has length $O(P)$. Once $a$ is known exactly, the two positive tests $[x\ge wb]$ and $[e\ge a-b]$ together recover $b=q$ uniquely among $0\le b\le a$. All rank data are computed inside the circuit.

Choose $2(k-2)+1$ tasks as controls. There is one for each $s=(j,b)$ with $3\le j\le k$, $`b\in\{0,1\}`$, and an extra one denoted $c$. The other tasks are ordinary. Each control has a marker, the AND of its raw permission bits, true precisely at top. Let $C$ be the marker of $c$. The first two bits of the word are a tag depending on the number of true markers. Digits $3,\ldots,k$ will be called payload digits.

| True markers | Tag | Remaining digits |
|---|---|---|
| None | $00$ | Binary $a$ on $k-2$ digits |
| Only $s=(j,b)$ | $01$ | Binary $a$ on $k-3$ digits with bit $b$ inserted at position $j$ of the word |
| Only $c$ | $01$ | Use the insertion for $(3,0)$ |
| At least two | $11$ | Binary $h_C(a)$ on $k-2$ digits |

All integers here and below use leading zeros. At **fixed** markers the word is strictly increasing in $a$. In any fresh task all proper successes give the same marker pattern, whereas changing to top can only increase the word. Every higher successful weight than the minimum raises $e$ by one from its value at the minimum, without decreasing $q$. Thus the minimizing successes are exactly the minimum-weight successes. Induction fixes all ranks and marker patterns for each order regardless of ties. One can even use the very same minimum-weight settings in all orders.

## Keep different digits fixed near the top

Let $u$ be $a$ at joint top, $B$ the number of controls plus the ceiling of the total number of control ports divided by $w$, and $d=\max(0,u-B)$. When only controls have moved, $a\in[d,u]$. We have $B=O(k)$. Set

```math
 F=2^{k-5},\qquad b_0=2F\lceil d/(2F)\rceil .
```

Split positions $6,\ldots,k$ alternately into $I_0,I_1$, starting with $I_0$. For $`\nu\in\{0,1\}`$ and $d\le a\le u$ put ones outside $I_\nu$ in this suffix, and write $`2^{|I_\nu|}-1-(u-a)`$ on $I_\nu$ in order. Denote the resulting suffix integer by $z_\nu(a)$. Each group fits $B+1$ values eventually. Use

```math
 h_\nu(a)=\begin{cases}
 a & a\lt d,\\[0pt]
 b_0+\nu F+z_\nu(a)&d\le a\le u,\\[0pt]
 b_0+2F+(a-u-1)&a\gt u.
 \end{cases}
```

Since $a\lt D\le4F$ and $d\le b_0\lt d+2F$, this fits below $8F$. Each map is strictly increasing. The ranges on the distinguished interval are disjoint with $h_1\gt h_0$, and outside it the two maps coincide. Hence there is a single inverse to $a$ on their union. Within the interval digits $3,4$ are fixed, digit $5$ is $C$, and at $u$ all suffix bits are one for both variants.

## One physical circuit

For each threshold on the displayed word, OR the following positive tests. Each proposal is increasing in $a$, so its comparison uses just a precomputed threshold or a constant.

1. Allow the low proposal unconditionally.
2. Allow each middle proposal when its marker is true.
3. Allow the high proposal $h_0$ when any two markers are true, and $h_1$ when this also holds with $C=1$.

This computes the maximum live proposal. Tag dominance and $h_1\ge h_0$ give exactly the required word, without testing an absent marker. Build the full binary tree of these thresholds. At each depth OR all products of parent flags with their upper-half thresholds. Apply one NOT to this sum, then form both child flags by conjoining each parent with the corresponding sign. Induction gives one live flag and the **actual NOT input** at each depth is the displayed digit. Keep the gates for every parent even on unused branches. Every NOT output then has a path through positive gates to every later NOT input via descendant flags, so the topological order of the NOTs is forced.

Decode the low and high leaves directly to $a$. For middle leaves gate the inverse for each possible insertion by its marker, unique on this tag. OR the resulting flags by rank. Recover $q$ by the two tests above, gated by the live rank. These steps take $O(P^2+k2^k)$ positive gates including threshold tables. The selected $q$ enables exactly the first $P-wq$ identity columns by prefix ORs. Thus the padded weight is in $[P,P+w)$ and the raw permissions remain available.

Use the [reviewed joint repetitions](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5`, for the seven files at `adc74c64a55af2b82e0eced3c945867b1d66b938`. Replace only the selection of the identity permissions, using width $w$ throughout the positive part. The resulting mask is exactly the reviewed mask at that width. No further NOT occurs. Coherent rows still sum to the marked column by the singleton charge and the common table functionals still annihilate every allowed column on a negative. Both full closures are handled exactly. All thresholds, flags, shared gates, padding, branches and raw bypasses fit

```math
 O(P^2+k2^k)+P^5 2^{37w+O(\sqrt{\ell})}/w^2+O(P^3)
 \le P^{5+333/128+o(1)}=o(P^8).
```

At any other fixed degree $\alpha\gt5$ take $g=\lfloor\gamma\ell\rfloor$, $0\lt\gamma\le1/128$, $333\gamma\lt\alpha-5$. The very same argument gives $o(P^{\min(8,\alpha)})$ and $k=\ell-L+O_\alpha(1)$. To test both prices take the hard task exponent above $\max(8,\alpha)$ before fixing $m$. No power or hidden constant depends on the saving.

## The traversals

For each $s=(j,b)$ and $`\nu\in\{0,1\}`$, start at top and move all controls except $s$ first, in an arbitrary fixed order with $c$ **first** if $\nu=0$ and **last** if $\nu=1$. Move all ordinary tasks next. Move $s$ last. In increasing order of the recorded points the following hold.

1. There is only one low point.
2. All middle points use $s$, so digit $j$ is $b$.
3. All high points have $a\in[d,u]$. For $\nu=1$ they have $C=1$. For $\nu=0$ they have $C=0$ except for the final joint top with $C=1$ and all suffix digits one.

Choose $\nu$ so that $j\notin I_\nu$ if $j\ge6$. Digit $j$ cannot drop within high. It is either fixed, the increasing marker $C$, or a suffix one. It cannot drop within middle either. Every cross-tag comparison gains at an earlier tag digit. Consequently **no earlier payload digit** can be the sole gain witnessing a drop at $j$.

The tag digits never drop, ruling out the pair $(1,2)$. A sole earlier gain at digit one could witness a payload drop only from middle to high. Set $b=0$ to prevent that drop at $j$. A sole earlier gain at digit two could do so only from low to middle. Set $b=1$ to prevent it. Low to high gains both tag digits. These exclusions hold for the union over all allowed choices in the order fixed for each pair. This proves the empty intersection with at most $4(k-2)$ permutations.

For any $j\ge6$ use $b=1$ and the indicated $\nu$. Then $j$ is one throughout middle and high. On the increasing chain it never drops, and any gain at $j$ accompanies an earlier tag gain. There is no incident witness. The output of NOT $j$ is either constantly zero on the chain or agrees with the output of NOT two there, according to the single low point. Replacing it accordingly preserves every downstream value on this chain. No such substitution is proposed on other inputs.

## The first failed implication

One might object that the isolated digits are permanently unused. Take any **one** minimizing traversal. By [the stable comparison argument](orders.md#robust-witnesses-simultaneous-in-gate-order), all but $O(1)$ of those same $k-5$ physical gates form a witnessed complete ordered subset already on this traversal. In particular there is a matching of $\Omega(k)$ pairs with real essential dependencies between their producers on this one chain, each pair absent on its own other chain. Also, on any given traversal only boundedly many of the gates can be isolated. Thus linearly many different orders are necessary as well as sufficient for the stated isolation phenomenon.

The first invalid step is moving the bounded vertex deletion **outside** the quantifier over restoration orders while requiring activation on each order. This fails even with one installation, one circuit, one legal order, the same successful settings in each permutation if desired, and freedom to choose the best comparison for every pair. It still makes sense to charge physical paths, witnesses chosen from different chains, or witnesses on a bounded number of chains. A different method might also use off-chain comparisons, changes of successful settings during a step, or a hypothesis of global optimality under replacement. This example gives no lower price for such methods.

## Checks

[Selector.lean](Selector.lean) checks capacity, decoding the rank sum, room and order in the high map, and tag and isolation implications. [selector.py](selector.py) checks 81,824 rank and marker cases for threshold search and decoding, 2,744 rank splits, and 9,637,434 ordered comparisons across 2,112 small cases with selected orders. The comparison test allows arbitrary ranks across phases, every middle rank and every allowed high rank, with at most one low point. The widths are seven through nine for these coding checks. They do not model the hard task scale. The actual costs, installation, composition, split of the suffix, and the quantifier arguments are hand proofs.
