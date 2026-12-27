# How much information the exterior can hide

We use the [weight-message model](balanced.md) with $`s=n^2`$. These controls distinguish three questions. Is the layer loss real? Does an arbitrary exterior bit preserve the image argument? Must an exact decision circuit expose the required signals?

## A prescribed face can lose a logarithmic number of bits per block

Fix a set $I$ **in advance** with $`a_p\le t`$ positions in each block. This is a test of the information bound [in (4)](balanced.md#fixing-the-other-rows-once), independent of the topology used by the gate argument. Use all $L$ blocks. In each, call the word outside the local free positions $v_p$. Index its possible values among tables in $Y$, with one extra failure index for an absent value. Order the local free positions once. For each possible free weight $r$, give the words of that weight consecutive ranks starting at zero, with the initial segment of $r$ ones ranked first.

The block message consists of

* the total table weight $`W=|x|+|y|`$,
* the index of $`v_p`$ or failure, and
* the rank of the free part among words of its own weight.

This is a function of $x$ and the exterior count. The repeated weight field is counted in each list. Each list uses at most $`n+1+\lceil\log_2(|Y|+1)\rceil+t`$ bits, so total width is $`o(N)`$. At fixed $y$, a failure of the projection implies rejection. Otherwise the index recovers $`v_p`$, the total determines $`r=W-|y|-|v_p|`$, and the rank recovers the remaining positions. Thus (1) holds. These finite maps can be realized by ordinary DAGs with no upper bound asserted on their size.

For **every** fixing outside $I$, all the projection indices are fixed. The rank in block $p$ ranges over at most the largest layer size. The entire vector has at most $`|I|+1`$ possible shared weight values. Consequently

```math
|C(\{0,1\}^I,v)|\le (|I|+1)
\prod_p\binom{a_p}{\lfloor a_p/2\rfloor}.
\qquad (10)
```

At a single prescribed total weight omit the first factor. In particular on the balanced product of (4) the product bound is attained. With $`a_p=t`$ for all $p$, the loss from the full cube is at least $`Lc(t)-\log_2(Lt+1)`$, where $`c(t)=\Theta(\log t)`$. For the lower estimate, square $`\binom{2k}k/4^k=\prod_{i=1}^k(2i-1)/(2i)`$ and compare each squared factor with $`(2i-1)/(2i+1)`$. The product telescopes to an upper bound $`1/(2k+1)`$ for the square. For odd $a$, the central layer fraction equals the one at $`a+1`$. The upper estimate on $c$ follows from (4). This example fixes the face before choosing the messages. It does not preclude extracting a better face from the resulting DAG.

**The vector need not decide.** Take the same even number $`g=2\lfloor t/2\rfloor`$ of free positions per block, half on each side of the suffix literal $b$. Order the ones of $b$ first in each block. At the literal table every rank is zero. Pair the blocks and, within each pair, replace their free parts by initial segments of lengths $r$ and $`g-r`$ for any $`0\le r\le g`$. Every rank, projection index and total stays the same. Of the $`(g+1)^{L/2}\gt |Y|`$ resulting tables one is the accepted literal and some are rejected. Sufficiency for a fixed exterior is strictly weaker than decision by the whole vector.

## One unrestricted exterior bit can defeat every large capped face

Drop invariance under changes of the exterior at fixed weight. For each prefix define a single exterior bit

```math
z_p(y)=1\quad\Longleftrightarrow\quad \exists x,\ (x,y)\in Y .
```

At zero send a reserved constant. At one send the local pattern's index among projections of $Y$, or a distinct failure word. This uses $`O(L(H+1))=o(N)`$ bits over all prefixes and meets the fixed-exterior implication. If any block sends the reserved constant or failure, reject. Otherwise every block is recovered, so even a joint decision decoder exists. We do not price computing these bits cheaply.

This selector is nonlinear. Zero and every exterior unit vector extend by the all-zero local pattern, using at most one full address equality. An affine function equal to one at all those inputs must be constant one. But even among exteriors with **every block balanced**, the number of possibilities is $`\binom B{B/2}^{L-1}\gt |Y|`$ eventually. The literal exterior extends, while some others do not.

On any face of dimension $P$ with cap $t$ and **any** fixing of the rest, having selector one at $p$ permits at most $`|Y|2^{a_p}`$ face points. There are at most $`|Y|`$ possible exteriors and each leaves at most $`a_p`$ free local positions. The remaining points with no enabled selector produce one constant vector. Hence

```math
|C(\{0,1\}^I,v)|\le 1+L|Y|2^t,\qquad
\log_2|C(\{0,1\}^I,v)|\le 1+\log_2 L+H+t.
\qquad (11)
```

The right side is polynomial in $n$. For example take $t$ free positions in every block, for which (4) would force $`Lt-O(L\log t)`$ bits. In fact on **any** face with $`P\ge K`$ for [the choice in (7)](cost.md#extracting-one-cut), the logarithm of the product in (4) is at least $`(P-L)/2`$. Pair the free positions within each block and choose one of each pair, leaving a possible unmatched bit zero. This already gives $`2^{\sum_p\lfloor a_p/2\rfloor}`$ assignments. Since $`K/L\to\infty`$, (11) rules out that product for every such face and every filling. The same construction has small range on the full table, at most $`1+L|Y|2^B`$. This refutes the image step for arbitrary exterior bits. Its exterior test may itself be expensive, so (11) supplies no small gate upper bound. A global OR of the exterior, which defeats a **zero-branch** test in [the supervisor's affine comparison](../../reports/2026-12-27-052444-hour-02.md) at `3c3260fe06387f49de0f6ae22f7dce9b87dd99a2`, is still symmetric and satisfies our balanced-table argument.

## An exact redesign forcing almost all raw observations

Here is a separate reason that (5) cannot automatically be applied to every decision DAG. Adapt [SYNTH's fixed-wire guard](../mag-synth/recovery.md#a-decision-redesign-defeating-every-fixed-observation) at `9561db577c33ede7dcb5e2eb922c16ba67c7a0c2` and the [parity specialization](../mag-charge-semantic/decision.md#two-redesigns) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19`. We use a balanced reference and place groups in **every** prefix so exceptions can be chosen after seeing the redesigned circuit.

In each block choose $j$ disjoint groups of size $`g=2\lfloor t/2\rfloor`$, each half on zeros of $b$ and half on ones. Leave at least one position on each side ungrouped per block. Put $`r=Lj`$, $`M=rg`$. A group is active when any of its entries differs from $b$. Compute its flag by OR of all zero-side bits combined with the negation of the AND of all one-side bits. Use binary trees with disjoint leaf sets at every sibling pair. The cost in paid De Morgan gates is exactly $g$. Compute the analogous flag for the whole ungrouped region at cost $`N-M`$.

Let $G$ be true when there is an ungrouped deviation or at least two groups are active. To detect the latter, put the group flags at the leaves of a binary tree. At every internal node take the AND of its children's activity flags. Propagate the OR of the two activities to the parent except at the root. Two active leaves make the AND at their lowest common ancestor true. Combine all the ANDs with the ungrouped flag by one OR tree.

Feed an arbitrary old exact decider the grouped inputs masked to their literal values when $G$ is false. Use $`G\land x_i`$ for a zero-side input and $`\neg G\lor x_i`$ for a one-side input, with one shared negation. Keep ungrouped inputs unchanged. For $`G=1`$ this preserves the input. For $`G=0`$ the old decider sees the literal and the actual table differs from it only in one group. Both tables are accepted. For the latter, implement the suffix changes by the [chunk construction](balanced.md#separation-on-the-balanced-tables), conjoin the change indicator with equality to the group's prefix at an extra $`O(n)`$ cost, and XOR with the literal. This fits the square budget. The added outer size is

```math
M+(N-M)+(r-1)+(r-2)+(r-1)+M+1
=N+M+3r-3 .
\qquad (12)
```

**Per group in every retained block, at least $`g-1`$ raw inputs must be listed.** Fix all other rows at $b$. Flip every entry of the group relative to $b$, with the option of leaving exactly one zero-side and one one-side entry unchanged. These patterns all have weight $`B/2`$ inside the block, with distance at most $g$ from $b$. They all give the same non-input wire values. Indeed every internal OR on the zero side is one and every internal AND on the one side is zero, as each has at least two distinct leaves and at most one has been left unchanged. The activity tree sees the same index, the mask outputs are the literal, and the old computation is constant.

Suppose two group positions were unobserved. If on opposite sides, compare flipping everything with leaving just those two unchanged. If on the same side, leave one or the other unchanged and use the same unchanged partner on the opposite side. The two tables agree on all observed wires but differ on the block, contrary to (3). This argument already applies to the list for that block alone. Therefore, after any omission of $u$ rows as in (2),

```math
d\ge (L-u/B)j(g-1).
\qquad (13)
```

* For any prescribed budget $`d_0=o(N)`$, set $`\eta=\sqrt{d_0/N+g/B}`$ and $`j=\lceil \eta B/g\rceil`$. Eventually $`jg\le B-2`$, $`M=o(N)`$ and $`d_0=o(M)`$. Equations (12) and (13) give avoidance of every such list at additive cost $`N+o(N)`$.
* For one design covering all sublinear budgets, use $`j=\lfloor(B-2)/g\rfloor`$. The added cost is $`2N+o(N)`$ and (13) forces $`d\ge(1-o(1))N`$ for any exceptional set of $`o(N)`$ rows.

This is a claim about existing fixed wires and permits redundant circuits. The [adaptive identification comparison](../mag-synth-adaptive/redesign.md) at `329f7b6c46732de6523a107f4344d905458e4bc1` requires recovering all accepted inputs along decision trees of observations. Here a collision on balanced local patterns suffices because of the transported decision argument. A normalization theorem at low additive cost for minimum decision circuits remains open.
