# How often old printed positions must occur

For $`n=O(m)`$ let the [literal layout](width.md#conditions-and-proof-idea) cover the larger family of acyclic old graphs with the same source edge and any number of detached blue–red–blue paths. Keep the cap of eight, essential tables and prescribed crossing totals. For one fixed vector of tables at each width, all but $`O(L/\log\log m)`$ of the $L$ old printed positions must occur in **each** target map. The [width bound](width.md) needs only one or three old edges. This additional use bound has a different domain.

## Batches with bounded loads

Adapt [the paired test](../bit-essential-inputs/uses.md) at `547f1e8f361a90463962eb286f2c8baf793c7a76`. Reserve a further constant number of auxiliary blocks in [the bounded template](controls.md). Leave the following tests disabled in all previous settings. Take $`p=s/4`$ different ordinary indices in one interior layer, pair them, and select one map and one column throughout that batch. Put $`q=p/2`$. For the batch place $`s=2^k`$ witness bits at aligned indices $j$. Give each the record $`S_j=\hat t\land j`$ and let $`P_j`$ copy itself through XOR with zero. Here $j$ in a formula denotes the bit read. Disable by replacing the successor's self input with a zero. At tag zero or when disabled these bits vanish. At tag one when enabled they agree across the edge and give a free string $x$ before the flag test.

In each selected record read a witness bit $`x_{a_i}`$ through the chosen name with low address $`a_i`$. For the positive column give it a later zero companion. For the negative column give it an earlier tag companion. At the opposite record of the same index use its own index positively and a later zero negatively. Redirect both usual positive reads of each selected index in the next layer to unused ordinary positions in the selected layer. There are at least $2p$ unselected positions for these redirections. At tag one the selected values on both ends are the chosen bits for the positive column and their complements for the negative column. They are zero at tag zero. Every other ordinary output vanishes by induction in the direction of the positive reads.

In the successor compare each pair of selected values by XOR and combine the results by binary OR gates. Use one new coordinate per gate with a predecessor copy of itself via XOR with zero. Feed the last value to the flag through XOR with zero. Disable the tree by giving every successor gate two zero inputs and using the previous flag setting. Use $`u=z`$ when enabled. Now every passing $x$ gives precisely one detached path. Indeed both ends have the same selected values, the tree agrees at both incidences of the red word, and the [source equations](controls.md#source-flags-and-distribution) force the rest. The tag-zero edge is unchanged. A string passes exactly when some pair of chosen bits differs. There exists such a string if and only if some pair of addresses differs.

All these operations preserve each truth table under sorting. Put the fixed tag supplies for witness activation below both the witness bank and the disabling zeros. All other asymmetric varying gates are ordinary records with positive name first. There are $s$ witness positions, $`p-1`$ tree positions and $`O(s)`$ supplies using the same copy and anchor budget. Use distinct supplies as needed.

- Give the first member of each pair its address from one **injection** of $q$ pairs into $s$ names and the second from another injection. Each bank cell has two self references and at most two incoming selections across the whole batch.
- A selected ordinary position retains at most two negative references. It acquires one self read and one XOR input use. A redirection destination costs at most five total references. Every tree coordinate has one self read and one further read by the tree or the flag.
- The auxiliary area is fixed across widths up to its prescribed block counts and across all settings at a width. All $4m$ old slots are charged, including those in the disabled rules. These additional blocks cost $`o(m)`$ positions with the scale in the width proof.

## A bound from the last label

By [the omission argument](width.md#1-how-many-fields-can-be-fixed), only $`O(\sqrt m\log m)`$ low digits are missing from $F$. None are absent from both full prints, since changing a selected bit of the two-digit comparison alone changes whether a detached path must be accommodated. Omit from our counts any digits used in headers, at most $`O(\log m)`$.

For this batch consider digits absent from $G$ with nonempty support in at most $d$ records of $F$. Colour those successor records left or right and orient each pair of indices in advance. Select the digit levels of pairs whose first support lies entirely on the left and second entirely on the right, with both digits under consideration. Write $g$ for the total number of selected pair levels.

Give both members of each pair the **same** address from one injection. Record the terminal label of the path from zero, together with all $`kq-g`$ unselected bits of that injection. These data determine the injection. Otherwise two settings with these data identical have the same $G$, since all varying digits are absent there. Trace backwards from the common terminal. Through the shorter path the two successors both return the right words, including all $T$ crossings back to zero. Any mixture of whole successor records preserves this segment. Taking the left records of one setting and the right records of the other takes one **whole injection** on each side of the old pairs. Indeed the orientation is the same for every selected digit of that pair and all remaining bits agree. Thus the mixed print is legal with the stated loads. At least one pair of addresses differs. The segment from zero leaves no room for the required extra crossings, a contradiction. It need not end at a terminal in the mixture.

We obtain

```math
             2^{(k-1)q}\le s(s-1)\cdots(s-q+1)
                         \le 2^{n+kq-g},\qquad g\le n+q .
```

Saving the unselected digits avoids assuming that all settings of a large coordinate cube respect the load cap. Fixing a common orientation prevents mixtures from producing many partial names equal to the same code.

## Summing over pairings

For a fixed pairing a uniform independent record colouring selects a pair level with disjoint supports of sizes at most $d$ with probability at least $`4^{-d}`$. There are therefore at most $`4^d(n+q)`$ such levels. Use all $`p-1`$ nonzero XOR shifts of the indices in the batch. Every two different indices are paired once. If $A$ counts the digits under consideration, let $`a_j`$ count them by level and $`l_v`$ by successor record. With record length $`C=2w+O(1)`$ we get

```math
 \begin{aligned}
 A^2 &\le k\sum_j a_j^2
       \le k\left(\sum_v l_v^2+2(p-1)4^d(n+q)\right)\\[0pt]
     &\le k\left(CdA+2(p-1)4^d(n+q)\right),\\[0pt]
 A &\le kCd+2^d\sqrt{2kp(n+q)} .
 \end{aligned}
```

The square counts ordered pairs. The first term inside the parentheses covers overlapping supports, including the diagonal. The factor two in the other term covers both orders. We used $`\sum_v l_v\le dA`$.

Cover each interior layer by batches, filling the last batch with other distinct indices of the same layer. For the four map and column choices the total number of batches is $`O(m/s)=O(\ell^{1/4})`$. Take $`d=\lfloor(\log_2 k)/4\rfloor`$. The batch estimate sums to $`O(\ell^{9/4}\log\ell+m\ell^{7/8})`$. Charge higher multiplicities just once globally, at most $`nC/(d+1)`$ different positions. The remaining old positions outside the counted low digits cost $`O(m\ell^{3/4}+m\log\ell)`$ including reserved blocks, outer layers, helpers, wiring overhead and truth bits. This proves the use bound since $`L=4m\log_2m+O(m)`$.

In particular the number of actual copied positions in the target is at least $`2L-O(L/\log\log m)`$ before charging any constants. The [two-copy construction](../bit-two-map-copies/result.md) at `4d2e694bf4e6138bec5ed0b127c59a4cf38a30c5` remains an author upper comparison at linear width. It prints the name digits once per direction. Thus the cap on the **old** maps leaves the minimum maximum multiplicity at linear width equal to two in this model on the full domain.

For a separate single-use estimate choose $s$ a power of two of order $m$ with a sufficiently small constant so that all supplies and several layers fit. Then $`k=\log_2m-O(1)`$ and $`p=\Theta(m)`$. On this scale alone the same paired test requires $`n=\Omega(m\log m)`$ if no old position can be copied twice. Indeed we may assume $`n\le m\log_2m`$. In one batch the two-digit test leaves at most $`O(\sqrt n\log n+k)`$ omitted successor digits by the same ordered-pair count. Every remaining digit outside headers is absent from $G$ and has successor support one. Hence $`A=(1-o(1))pk`$ with $`d=1`$. The displayed square inequality gives $`n+q=\Omega(pk)`$, as claimed. This last comparison uses its own constant block fraction.

## Why the larger family matters

Here is a limitation of this particular transfer. Suppose a family of $a$ diagonal choices has independent left and right mixtures, with each whole old record depending on just one side. Suppose every diagonal has no blue-to-red edge and every off-diagonal has **exactly one**. Each possible old blue-to-red pair of words is present on a rectangle of choices, by testing each record of mutuality. Thus the all-ones matrix minus the identity is the sum of at most $`2^{2m-2}`$ rectangle indicators. Subtract it from the all-ones matrix. The identity has rank $a$, giving

```math
                         a\le1+2^{2m-2}.
```

This is the elementary rectangle rank argument, as in [Lee and Shraibman, Theorem 2.3](https://www.cs.toronto.edu/~toni/Courses/CommComplexity/Papers/adi-book.pdf#page=20). At the width already forced here this cap is smaller than the number of possible terminal labels. In particular a whole-record mixture family with exactly one detached path cannot overwhelm the terminal alphabet by this injection argument alone. The main width proof instead confines effects in successor rows and uses two switches at a time.

## Verification

[Names.lean](Names.lean) proves the injection quota given an injective encoding and the sparse rank obstruction given the rectangle factorisation. Both axiom reports use `propext`, `Classical.choice` and `Quot.sound`. The [incidence count](../bit-linear-subdivision/Mass.lean) at `dd920eac518286780f7b67a218f8b4541a422786` supplies the ordered-pair estimates. The word and print interpretations, path argument and asymptotics are by hand.

[batches.py](batches.py) adds four witness rows, three tree rows and one zero to the [fixture](controls.py), replacing four spare anchor pairs. It tests disabled and enabled versions with one fixed truth vector. Across $192$ diagonal and mixed prints it finds $24$ with no detached component and $`3{,}552`$ mutual edges in total. It checks the passing witness sets and all selected values, as well as source equations, table dependence, sorted names and total loads. The small layer permits two redirections to the same spare position, costing six references there.
