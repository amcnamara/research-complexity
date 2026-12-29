# A joint product inside a block of consecutive image updates

**Candidate, structural.** The [product tests](product.md#contract-tested) occur at live count and rank indices for **one** matrix with all the global promises and **one** choice of admissible trial maps. The incoming and outgoing lists that cover every name must differ. A grouped circuit that consumes the two factor marginals specified there and has to pass even one particular output label pays the school product order. This probes a restriction on the information **used** by a block. Keeping the individual input labels changes the test.

Use the [prefix image invariant](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#invariant-before-compression) directly on enabled columns. With prefix span $W$, rank $`\rho`$ and count $a$, the live indices $(w,v)$ obey

```math
 w\le a\le w+g-1,\qquad \rho\le v+a-w,\qquad v\le\rho+d .
```

At named row vector $R$ (zero or any unit), list $j$ and label map $H$, positive flags record presence and the two signs of each coordinate in a fiber

```math
     u\in W,\qquad (Cu+E_j z)_{[v]}=R_{[v]},\qquad H(u,z)=h.       \qquad (1)
```

They must lie below the true occurrence flags. At $`(a,\rho)`$ equality is required for every table. A nonempty active state has at least one list covering every name. We use this interface guarantee, with $z$ a $d$-bit auxiliary vector. In particular the tested block need only compute the specified correct bits **given** legal inputs. A specific upstream circuit may have a stronger guarantee.

Take $n=2M=32P$, $m=M+2g$, $`16\le g\le\log_2 P`$, and set

```math
 \begin{aligned}
 U&=\lceil\log_2(n+2)\rceil,\qquad f=\lceil\sqrt{40U}\rceil,\qquad d=f+6,\\[0pt]
 q&=g+d+f+6,\qquad N=16U+1,\\[0pt]
 b&=\lfloor n^\delta\rfloor,\qquad B=b+2,\qquad 0\lt \delta\lt 1,\\[0pt]
 k&=4ce,\qquad k\lt g,\qquad 2k+1\le f,\qquad
 r=s=\lfloor P/(1000k)\rfloor .
 \end{aligned}
```

Here $c,e$ are positive color counts and $B$ is the inner dimension, with the fixed ambient matrix denoted by $`\mathcal B`$. There are $N$ lists and $N$ label maps, each label of length $q$. Work over the binary field. Suppress $K$ initial unit directions throughout the local description. The full count and rank include these directions, and later on the count includes $g$ always enabled bottom zeros. In this notation a unit in a coordinate is written by its coordinate name in sums of columns.

## Realizing the two factors

Use primary coordinates $`\alpha`$ of length $B$ and $`\beta`$ of length $s$. The outputs $Z$ of length $r$ and $A$ of length $B$ will record $`X\alpha`$ and $`Y\beta`$ on a specified section. Use $k$ channels, half per factor. Each has one outside type and one color pair as in the product tests. A channel $h$ supplies a rank-one term $`a_h b_h^{\mathsf T}`$ in its factor. Thus $`b_h`$ looks at the primaries of that factor and $`a_h`$ writes to its output. At upper tests choose the disjoint rectangles of the maximal patterns, including the last two positions. At singleton tests just use one term per factor for the singleton and make the other terms zero. Allow the zero chart as well.

All choices of the vectors come from a **fixed** ordered system of permissions. The following logical slots are in the displayed order. Alternative columns of a slot are consecutive. Enable one per slot except where both are expressly allowed.

1. For every primary coordinate $i$ introduce one slot $`Q_{i,h}`$ for each channel of its factor in fixed order. Use first all primary columns $`i+Q_{i,1}`$, indexing that factor's channels locally from one. Then in chain order use $`Q_{i,h}+Q_{i,h+1}+b_{h,i}J_h`$, omitting the successor at the end. Both choices of the bit $`b_{h,i}`$ are provided.
2. For each $h$ the slot with pivot $`J_h`$ has ON and OFF columns $`J_h+P_{h,1}`$ and $`J_h+\eta_h`$. Enable ON alone on the singleton and zero charts. In the upper tests enable both. We will also use masks choosing just one of each pair.
3. For each $h$ use slots with pivots $`P_{h,l}`$ in increasing order through the output length, and column $`P_{h,l}+P_{h,l+1}+a_{h,l}O_l`$, omitting the successor at the end. Here $O$ is $Z$ or $A$ as appropriate. Provide both bit choices.
4. If the number of logical slots so far is $p$, add one more enabled column in a new direction $`\tau`$, invisible to $C$. This ends the old prefix.

Read primary, $Q,J,P$ rows in order by $C$, replacing the $P$ rows along each chain by their cumulative sums from the beginning of that chain. This invertible lower triangular change gives each chain column a single observed pivot among the $P$ rows. Follow these rows by a new row $F$, then $A$ in order, then a fresh $`\Lambda`$. Extend $C$ as specified below. The old low rank is $`\nu=p+1`$ in local notation. It reads through $F$, which is zero on every old column.

With right side supported on primary rows and $z=0$, each chain of $Q$ copies its primary coefficient. Zero $`J_h`$ forces the sum of the ON and OFF coefficients to equal $`b_h^{\mathsf T}`$ times the primary vector. The OFF coefficient is precisely $`\eta_h`$. Zero $P$ rows force its chain coefficients to equal the ON coefficient. Thus with just one switch choice per channel, ON supplies its whole term and OFF suppresses it. With both choices, setting $`\eta=0`$ recovers all the ON terms uniquely.

## The block and the two different lists

Use $B+1$ consecutive enabled columns

```math
                      F,\qquad \alpha_i+A_i\quad(1\le i\le B).
```

At each step increase both indices by one. The low output rank $`\sigma=p+B+2`$ now reads through $`\Lambda`$, still zero. A list that is onto at $`\nu`$ needs a nonzero $F$ row of $`E_j`$, and one that is onto at $`\sigma`$ needs a nonzero $`\Lambda`$ row. Below every list has at most one of these. This is a transition where requiring a common onto list loses the true state.

Use one special $`H_*`$ giving $`(z,\tau,\eta)`$ with zero padding. At output label zero of this map and name $`\beta_j`$ (a unit in the observed rows), all old auxiliary conditions are zero. The primary $`\beta`$ coefficients are that unit, the coefficient on $F$ is zero and the old $`\alpha`$ coefficients equal the corresponding block coefficients. Zero total $A$ forces the latter to be $`Y\beta`$. Hence on singleton charts and on the upper tests **every** member of this labeled fiber has

```math
                           Z=XY\beta .                              \qquad (2)
```

There is one such member. We ask only for the one flags of these $Z$ coordinates at one fixed outgoing covering list. Equation (2) gives the singleton requirement and the distinguished zeros of [the product reduction](product.md#interpolation-at-the-gate-inputs). The zero at the upper test is mandatory even if the circuit drops the entire output state there. Erasing the output label would lose this argument.

At the old index $`\nu`$ take for the singleton and zero charts all the full tables of (1). For the upper tests take the **union of tables over the single-switch choices** at the same vector permissions, one choice per channel, with all names, lists and maps retained. Each submask has the low count and rank. This union satisfies the upper guarantee by inclusion of spans and the coverage guard by the old covering list. It is incomplete. At zero name and $`z=\tau=0`$ only $`\eta=0`$ is present under $`H_*`$ on these submasks. With both switches enabled, all $`\eta`$ are possible by taking equal ON and OFF coefficients and propagating the ON value through the chain.

Use the $`H_*`$ slice $`z=\tau=0`$ at the old list. On the primary units, OR the signs over switch labels for the $Z$ coordinates of $`\alpha`$ names and the $A$ coordinates of $`\beta`$ names. These are precisely the individual signs of the two factors over the required alternatives. For the stronger pattern test even grant the existential pattern bits for a **common** submask on the specified cells. They need not be inferred from the single-cell flags. The receiver under test uses only these observations, block columns and permissions, common indices and fixed data, or the additional signals charged by interpolation in [the product lemma](product.md#interpolation-at-the-gate-inputs). This includes sharing across every step, choice of internal list, correction, name and output. It does not constrain an implementation that passes other old coordinates, labels or raw selectors around this interface.

All low masks have weight $M$ and nullity $g$ as verified below. An upper mask adds exactly $k$ independent permissions to a low one, giving weight $M+k$ and the same nullity. At the old index and during the block, the respective differences $a-w$ and $`\rho-v`$ are both $k$ on the upper test and both zero on a low test. The suffix after every such prefix completes a low count to $M$. Thus the [live guards](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/slots.md#live-counts) pass. On low charts the chosen path stays true, and the covering list condition holds also on a union over low charts along this path. These are legal tests of the invariant. We do not assume a particular earlier recurrence emits exactly this union on the upper masks.
## Size and embedding

After the block, enable a suffix consisting of $`\Lambda`$, then $g$ fresh units, then the $r$ units of $Z$. Its length is $`a_*=1+g+r`$. Let $C$ read these directions in this order beginning at the previously specified row $`\Lambda`$, then use zero rows through the full length $n$. It ignores $`\eta,\tau`$. To test many blocks in one matrix, provide $`\lfloor P/(B+1)\rfloor`$ consecutive copies of the whole block before that suffix. Enable **just one** copy on each tested mask, with arbitrary choice of position. All other copies have no effect on the spans. The entire active part is identical for each choice after contraction.

Choose

```math
 \begin{aligned}
 p&=B+s+(k/2)(B+s)+k+(k/2)(r+B),\\[0pt]
 K&=M-g-(p+B+2+a_*).
 \end{aligned}
```

Start with $K$ enabled ordinary unit columns on the first $K$ coordinates and then $g$ enabled columns zero on the remaining rows. Read the first $K$ coordinates first by $C$. After those units the span splits off the whole top space even when later columns have arbitrary top bits. The ordinary logical pivots, switch extras, $`\tau`$, block and suffix are independent on the bottom. Indeed the switch extras have independent $`\eta`$ components after subtracting ON, and after earlier pivots the block has fresh $F,A$ pivots. The suffix has the remaining $`\Lambda`$, buffer and $Z$ pivots. This proves the stated weights and nullities.

The available $`m-K=p+B+2+a_*+3g`$ bottom rows accommodate all coordinates including $`\tau`$ and $k$ tags, with spare rows. Choose a mark on a spare direction. One may realize either sign without changing the prefix by offering a second version of the **last** buffer unit with its bottom replaced by the mark and enabling just one version. For that variant let $C$ read the spare direction in the same row as that buffer unit. The unused version is disabled. Everything through the block is common to both signs.

The inequalities $`K\ge2M/3`$ and $`m-K\le P+3g`$ hold eventually since $kB=o(P)$ and $`k(r+s)\le P/500`$. The number of ordinary non-top positions used so far, counting disabled alternatives, is at most $`g+2p+1+P+a_*+1`$. This leaves $`F_0`$ unused ordinary positions with $`m-K-F_0\le-M/2`$. Give each non-top column including the mark independent uniform top bits, and use independent uniform full columns in the $`F_0`$ remaining positions, disabled at the end. Apply the [simultaneous embedding estimates](https://github.com/amcnamara/research-complexity/blob/cb93c1fc03eb26e267d7410b0ead264c0819664a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nullity-guards/strips.md#one-matrix-both-signs) with $`F_0`$ in place of the filler count. A single fixing gives full row rank of $`[\mathcal B\mid t]`$, every nonzero row combination and every nonzero dependence of weight above $M/32$, and rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$ on **every** column subset $J$, including those with the mark. The chosen masks on this matrix satisfy exactly [the assigned promise](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement).

## Simultaneous trial conditions

Here are the three [goodness events](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#good-choices-for-one-mask) checked on **every prefix** of these tests, including the single-switch choices. We require existence of one admissible choice. There is no assertion that typical random trials have this special form.

**Projected rank.** At a prefix the completed logical slots project onto their initial rows in order. During a switch with a single permission already present, that slot counts as completed. Choose either available pivot column when there are two. The first part is triangular even with OFF choices and the cumulative rows. After $F$, reduce each new block column against the preceding old pivots. The remainder has its $`A_i`$ pivot and possibly $Z$ and tag components. Indeed its $`\beta`$ coefficients are zero, so no $Y$ term occurs. The suffix retains consecutive pivots. Let $l$ count these ordinary pivots including any top units. Deficient directions beyond them consist of at most $k$ extra switch dimensions and one $`\tau`$. Thus $`l\le\rho\le l+k+1`$ and

```math
       \mathop{\mathrm{rank}}\nolimits(C_{[v]}|_W)
              \ge \min(v,l)\ge \min(v,\rho)-f
```

for every $v$. These statements also hold before completion of the top units and on idle positions.

**Covering lists.** Use the following $`E_j`$ with zero rows outside the stated supports. A periodic part cycles through the $d$ unit rows in order, so each interval of at most $d$ consecutive rows there has full row rank. The lists fill the next $`\rho-l`$ rows after the pivot prefix, modulo the projected columns. Only that number of rows needs to be filled at true rank.

* Until the switches there is no deficit. During the switches use separate unit rows on the $k$ switch rows and the first $k$ chain rows, all distinct. There is no deficit past these rows in this phase.
* While processing the chains, if the needed rows end within the chains, use a periodic list on the chain rows only. Eliminating already covered chain pivots changes no later chain row, by the cumulative coordinate choice. When the needed rows pass the last chain row, or at the old prefix through $`\tau`$, use a list of distinct units on the last $k$ chain rows, $F$ and the first $k$ rows of $A$. The interval to fill lies there, and each of those rows is supplied individually. This is the old list.
* Beginning with the enabled $F$, while $A$ is incomplete use a periodic list on $`A,\Lambda`$ and the buffer. The deficit has length at most $`k+1\le g`$. The covered $A$ pivots can have later tails in $Z$, beyond this interval. After all $A$ pivots, including at the block exit, use a periodic list beginning at $`\Lambda`$ and extending to the end including the padded zero rows. From $`\Lambda`$ onward the pivot columns are units on these rows. This is the outgoing list.

Pad the collection to $N$ lists by repetitions. No list meets both $F$ and $`\Lambda`$. This proves simultaneous coverage, including when the deficit straddles a change of row type.

**Injective labels.** Use the special map and $N-1$ maps containing the same $d+1+k$ bits together with independent random linear rows up to length $q$. In testing injectivity it suffices to consider differences with $`z=\tau=\eta=0`$. These are independent of the particular $`E_j`$. For $`v\ge\rho-g+1`$, consider the remaining space of such differences with first $v$ observed rows zero.

Enlarge the normalized space by allowing ON at every completed switch, even at OFF-only slots. Indeed zero tags force all OFF coefficients to be zero. After the old prefix reduce active block columns against this enlarged set of old pivots. In the bottom space their new columns are precisely

```math
                         A_i + (X_{\rm on})_{\cdot i}
                      \quad\text{with the second term in }Z ,
```

where $`X_{\rm on}`$ uses all the selected channel vectors with every switch ON. Remove arbitrary tops using the top units. We have an ordered basis for the enlargement with consecutive observed pivots $`1,\ldots,l`$ and only later tails. Hence the remaining differences lie in the span of the last $`\max(0,l-v)\le g-1`$ of these basis vectors. Early coefficients are forced to zero one at a time.

The number of relevant spans is small even when the distinguished support ranges over all subsets. For a fixed exceptional outside row $i$ of $X$, each reduced $A$ column has at most four possible $Z$ tails, namely zero, all ones, the $i$-th unit and its complement. This covers singletons and the zero chart too. Every other pivot has at most two possible columns for its slot, including the alternative buffer. There are at most $`O(n^3 4^g)`$ spaces by choosing $l,v$, the exceptional row and the last columns. Idle copies have identical bottom columns. No union over all earlier input vector settings is necessary.

A single extended map fails on any fixed such space with probability at most $`2^{g-1-(q-d-1-k)}\le 2^{-7}`$. Even if the special map always fails, a failure of strict majority needs at least $(N-1)/2$ extended failures. Its probability is at most $`2^{N-1}2^{-7(N-1)/2}=2^{-40U}`$. Since $`4^g\le n^2`$, a simultaneous fixing exists. This proves the third event for all the tested masks, all lists and all eligible ranks.

The trial satisfies the prefix hypotheses as a deterministic choice in the support of the original experiment. A circuit that only has to succeed on average over trial choices could use another argument.

## What this charges and what escapes

At least $rsb$ AND gates per tested position are necessary under the stated restriction, by [interpolation](product.md#interpolation-at-the-gate-inputs). The copies in this one matrix give total charge $`\Omega(n^3/k^2)`$ for disjoint grouped modules, permitting full sharing within each. If a common circuit is required to serve **independently supplied** such jobs, the [concatenation argument](product.md#sharing-across-blocks-and-its-limit) gives the same AND bound with arbitrary cross-job reuse. In the actual one-mask problem our different positions need not have independently supplied data. For example the enabled position can vary with the same old chart. A computation cached across positions could then serve several of our tests together.

There is also a sharp local control on the information restriction. At the old label zero of $`H_*`$, both signs when present across a coordinate belong to a unique pair in each of the indicated fibers, even on an upper mask. Here one sees $`X_{\rm on},Y_{\rm on}`$ exactly on the full low ON tests. On an upper test they are also visible in the prescribed union. Require completeness of these old rows, using positive gates, then use signed binary-field multiplication. Otherwise suppress all requested flags. Uniqueness at label zero makes this safe for subsets on the upper tests as well. On the specified ON and upper tests it gives exactly the requested $Z$ readout of (2). With the [signed arithmetic control](https://github.com/amcnamara/research-complexity/blob/85a712e1a61b8b08fe5f50ecf54fa9c29a05ca20/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-distinguishing-span/compression.md#a-signed-quotient-with-a-fixed-circuit), square tiles of side $B$ padded to powers of two cost $`O(rsB^{\log_2 7-2})`$ gates including the signs and completeness tests, since $B=o(r),o(s)$ and the ambient dimension is $O(n)$. In detail, the completeness tests cost $O(n(B+s))$, absorbed for each fixed $`\delta\gt 0`$ and $`k=O(\sqrt{\log n})`$. This comparison only produces a subset of the required readouts on a test family. A general good trial can lack any such distinguished common section. The complete transition, all other labels and the amplification question remain separate.
## Small witness check

[events.py](events.py) uses $b=r=s=2$, $k=4$, $g=5$, $d=9$ after contraction. These toy parameters test the interval geometry, outside the asymptotic promise. The check uses the displayed pivots and explicitly cancels the prescribed periodic list components. It includes every switch choice on the small upper patterns, both switches enabled and all matched singletons. It counted 13,504 enabled-prefix checks including all five list regimes, 64 strict omissions and 160 exit bits. It omits disabled repeats, the random top, the alternative buffer, the probabilistic label argument and asymptotic bounds.
