# Choosing a scale after seeing a whole stretch

**COINS · cr-switch · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate.** This gives an exact upper bound for optional **full-rank** mixing with an unbounded number of long stretches, including a family that defeats every polynomial mixture of deterministic bottom-up scale estimates. The hypothesis concerns a coarse comparison of two products on individual intervals. All choices of the switches and all corrections are paid for on **one chronological tree**.

## Interval condition

Start with the assigned positive two-state diagonal data tables on $n$ bits, positive left and right boundary vectors, and one separate bit in each gap choosing $I$ or

```math
M=\begin{pmatrix}1&1\\[0pt]1&2\end{pmatrix}.
```

Fold the two boundary vectors into the first and last diagonal tables by coordinatewise multiplication, including both at the same site if $`n=1`$. Use all-ones boundaries afterward. On each nonempty contiguous data interval consider the two products of diagonal entries, denoted by $`U,V`$.

Set $`K=128n`$. Call an interval ordinary if supplied with the following layered graph of width at most $w$, $`w\ge1`$. Read its data bits once, left to right, from a single source. Edges carry bit labels, and final vertices can be marked accepting with a label. On every word there must be exactly **one accepting path**. The label gives an orientation $`(H,L)=(U,V)`$ or $`(V,U)`$ and a grid point $`a\in\{0,1/K,\ldots,2\}`$ satisfying

```math
\tau=L/H,\qquad \tau\le a\le \tau+1/K . \qquad (13)
```

In particular $`H\ge L/2`$. There is no need to break near ties correctly. A graph may be nondeterministic, and deciding which transitions belong to the accepting path can require the whole interval. Graphs for different intervals need not agree on overlaps.

Designate the remaining intervals exceptional. Let $`\nu`$ be the maximum number of pairwise disjoint exceptional intervals. The choice is made for the source before evaluating the targets. Thus at most $`\nu`$ exceptional stretches occur on any word, regardless of the switches.

**Claim.** There is an exact list of signed real amplitudes with total expanded edges at most

```math
O(2^\nu n^{41} w^4). \qquad (14)
```

In particular a polynomial $w$ and $`\nu=O(\log n)`$ suffice. No bound on bit lengths or on the number of diagonal ratios is imposed. The large exponent uses dense tables and separate compilation for every square. This is an existence bound. It does not claim efficient discovery of the graphs.

The basic issue is that a correct label for a whole stretch does not make its exact hidden weight ratio a local constant. Taking a square root of a **difference** of two products is also unavailable for free. The next step resolves the latter issue on a labeled path.

## Paying a difference of products

Fix one interval and one label. Keep just the paths to accepting vertices with that label, removing vertices on no such path. Empty labels can be dropped. Let $`E=\prod_i e_i`$ and $`F=\prod_i f_i`$ be the two positive products on a path of length $m$. Each factor is a table on an edge. Suppose $`\alpha E-\beta F\ge0`$ on every retained path, for fixed positive constants $`\alpha,\beta`$.

At a vertex $v$ let $`b(v)`$ be the maximum ratio of remaining $F$ factors to remaining $E$ factors over retained continuations. It is one at a terminal. Number vertices of a path $`v_0,\ldots,v_m`$. For edge $i$ we have $`b(v_{i-1}) e_i\ge f_i b(v_i)`$ by definition. Also $`\alpha\ge\beta b(v_0)`$. Telescoping gives

```math
\alpha E-\beta F=(\alpha-\beta b(v_0))E
+\beta\sum_{i=1}^m
\left(\prod_{j\lt i} f_j\right)
\left(e_i b(v_{i-1})-f_i b(v_i)\right)
\left(\prod_{j\gt i} e_j\right). \qquad (15)
```

Each summand is a product of nonnegative local tables. One may apply their square roots separately, placing one distinguished edge at the index of the chosen term. No maximization on the input word is needed. If both coefficients of a linear combination of $`U,V`$ are nonnegative, two products suffice. If they have opposite signs use (15) in the appropriate orientation. Nonpositivity of both with one strictly negative is impossible on a nonempty label. Hence any linear combination nonnegative on the class needs at most $`m+1`$ such terms.

## The two directions at full-rank switches

Fix a count $h$ of stretches, where each chosen $M$ ends a stretch. Require $`h-1`$ such switches. In chronological column-vector order set

```math
B=\begin{pmatrix}2&1\\[0pt]1&3\end{pmatrix},\qquad B^2=5M .
```

Use $B$ on each side of each full link, restoring the factor $`5^{-(h-1)}`$ in the scalar at the end. This makes each stretch a single matrix, column, row or scalar. Explicitly put $B$ on the input side except at the start, where it is the ones column, and on the output side except at the end, where it is the ones row. All coefficients in each of the two branches are between one and nine.

At an exceptional stretch, explicitly choose one of its two branches. Use a fixed string of $`\nu`$ choice bits for this purpose in order along the word. Require every unused choice bit to be zero, guaranteeing one extension. Sum the resulting scalar values over these strings. By linearity in each stretch this exactly restores all exceptional choices, including when their locations depend on the switches.

Suppress $h$ and this choice string for the moment. In stretch $t$ with an ordinary label write

```math
T_t=H_t A_t+L_t C_t,\qquad \widehat T_t=A_t+a_t C_t .
```

The two constant matrices are the outer products of the corresponding columns and rows of the two bounding factors of the stretch. Their entries lie in $`[1,9]`$. At an exceptional stretch use the chosen branch as $`H_t A_t`$ with $`C_t=0`$ and $`a_t=0`$. Let $`P'=T_h\cdots T_1`$. For all cases,

```math
T_t/H_t\le\widehat T_t\le (1+9/K)T_t/H_t
```

entrywise by (13). On any positive input vector the smallest coordinate of the output of $`\widehat T_t`$ is at least a ninth of the largest, since the entries all lie between $`1+a_t`$ and $`9(1+a_t)`$. The transpose has the same property.

Starting at $`p_0=q_h=1`$, choose $`u_t=\max(\widehat T_t p_{t-1})`$ and round the normalized vector $`\widehat T_t p_{t-1}/u_t`$ **up** to the grid of mesh $`1/K`$ coordinatewise to get $`p_t`$. In reverse choose $`v_t=\max(\widehat T_t^\top q_t)`$ and use the same rule for $`q_{t-1}`$. The maximum coordinate remains one, so there are $`O(K)`$ labels for either vector. Each upward rounding costs at most another factor of $`1+9/K`$. Define

```math
F_t=\prod_{j\le t} H_j u_j,\quad
B_t=\prod_{j\gt t} H_j v_j,\quad
f_t=F_t p_t,\quad b_t=B_t q_t .
```

Here $`B_t`$ is a scalar, distinct from the constant matrix $B$. We have

```math
T_t f_{t-1}\le f_t\le(1+1/(2h))T_t f_{t-1},\qquad
T_t^\top b_t\le b_{t-1}\le(1+1/(2h))T_t^\top b_t
```

since $`(1+9/K)^2\le 1+1/(2n)\le 1+1/(2h)`$. The exact vector in the construction is $`g_t=T_t g_{t-1}`$ with $`g_0=1`$. Use $`z_{ti}=g_{ti}/f_{ti}`$. All denominators are positive.

## Exact corrections with the same paths

Use the [variance identity](../cr-words/words.md#a-local-exact-decomposition) and [local shares](../cr-words/ratios.md#local-shares) at `8b6d0ca50bb5abd4022065a69bf398527d230ee3`. We give the calculation to specify precisely which coefficients require implementation. Write $`m_{ti}=f_{ti}b_{ti}`$, $`M_t=\sum_i m_{ti}`$, $`\alpha_t=t/h`$. At stretch $t$ define

```math
\begin{aligned}
w_{ij}&=b_{ti} T_t(i,j) f_{t-1,j},\qquad J=\sum_{i,j} w_{ij},\\[0pt]
d_i&=m_{ti}-\sum_j w_{ij},\qquad c_j=m_{t-1,j}-\sum_i w_{ij},\\[0pt]
D&=\sum_i d_i,\qquad C=\sum_j c_j,\\[0pt]
s_t&=\alpha_t M_t-\alpha_{t-1} M_{t-1}-D .
\end{aligned}
```

The two enclosures imply nonnegative $`d_i,c_j`$ and $`D,C\le J/(2h)`$. Substitution gives $`s_t=J/h-(1-\alpha_t)D-\alpha_{t-1}C\ge0`$. Write $`x_j=z_{t-1,j}`$, $`y_i=z_{ti}`$ locally. Then $`\sum_j w_{ij}x_j=m_{ti}y_i`$. Define $`E_t=\sum_i m_{ti}(1-z_{ti})^2`$. Expanding squares using the last weighted identity gives

```math
\begin{aligned}
R_t&=s_t+\sum_i d_i y_i^2+\sum_{i,j}w_{ij}(x_j-y_i)^2+
\sum_j c_j(1-x_j)^2\\[0pt]
&=(\alpha_t M_t-E_t)-(\alpha_{t-1}M_{t-1}-E_{t-1}).
\end{aligned}
```

Indeed the two sums involving $`y_i`$ together give $`D+\sum_{i,j} w_{ij}(1-x_j)^2-E_t`$. Since $`E_0=0`$, $`M_h=F_h`$ and $`F_h z_h=P'`$, this telescopes to

```math
2P'=F_h z_h^2+\sum_{t=1}^h R_t . \qquad (16)
```

There are two implementation points that do not follow from the scalar identity.

**Coefficients.** On a fixed interval with its fixed label and adjacent direction labels, take out $`F_{t-1} B_t`$ from every weight in $`R_t`$. The remaining transports, new and old masses are respectively

```math
q_{ti}(H_t A_t(i,j)+L_t C_t(i,j))p_{t-1,j},\qquad
H_t u_t p_{ti}q_{ti},\qquad H_t v_t p_{t-1,j}q_{t-1,j}.
```

Consequently the reduced $`w_{ij},d_i,c_j,s_t`$ are linear combinations of $`H_t,L_t`$. They are nonnegative on **all** paths of that label if the adjacent direction transitions are consistent. This follows directly from (13) and the two enclosures for those given incoming labels, independent of what came before or follows the stretch. Disallow inconsistent transitions. Apply (15), or use the two positive terms directly. Every local amplitude takes the square root of just one resulting product, splitting it into singleton factors along the path.

**Linear factors.** Until a designated readout stretch carry a constant and the vector $`g_j/F_j`$. Its update from the preceding vector is

```math
\frac{A_j+(L_j/H_j) C_j}{u_j}.
```

Compute this linearly. Keep one copy unchanged through the stretch and multiply a second copy by the successive local ratios of the two products. At the end combine them with the two fixed matrices divided by $`u_j`$. Only the scalar reciprocal of the known direction multiplier and reciprocals of positive singleton entries occur. For the readout itself both old and new vectors are available in this calculation. Divide coordinates by their positive fixed direction labels and take the specified affine form from (16). The constant coordinate permits the offset one. Apply the local product from the coefficient calculation to the **whole** register in this stretch, so multiplication by the linear factor uses no extra copy of the variables in the circuit.

In all earlier stretches multiply transitions by the local factors of $`\sqrt{H_j u_j}`$, including on the constant coordinate. In later stretches carry just a scalar and apply the factors of $`\sqrt{H_j v_j}`$. These restore precisely $`\sqrt{F_{t-1} B_t}`$. For the terminal square use the forward factors throughout and the terminal coordinate $`z_h`$. Give every amplitude the final multiplier $`1/\sqrt{2\cdot5^{h-1}}`$. This restores the actual contribution for the given branch string by (16).

## One explicit common tree

For each fixed $h$, branch string and square position, take a chronological linear train with singleton tables on the interleaved bits. A finite path in this train records the following choices.

* Keep the current stretch number and the number of used exceptional choices. Guess the data endpoints of the current interval and verify the intervening switch bits. A switch inside the stretch must be identity. At a nonterminal end require full mixing, then start the next interval at the next data position. Require exactly $h$ stretches and the specified padding of the choice string.
* Record the current interval label and its layered graph vertex. Read its data symbols on that graph and verify its accepting label at the end. For the exceptional case use the next prescribed branch instead.
* Record both directions at both ends of the current interval. Check their updates from the fixed matrices of the interval label, and match both directions between consecutive intervals. Require the prescribed endpoint values.

On a word with the correct $h$ and padding there is exactly one such **discrete** path. The switches uniquely specify the segmentation. The graph has one accepting path, independently within each stretch. All forward labels are fixed starting from the left, and all backward labels from the right. The remaining linear arithmetic need not be deterministic. Implement it with a constant number of real coordinates on each discrete state by the preceding formulas. A path carries only scalar or constant-size matrix multipliers on a given bit. At an interval boundary the old last update and new first update can be placed on adjacent sites, using the intervening switch to join the states. Parallel entries are added in the singleton tables. There is no uncharged evaluation of a function of a whole interval.

There are at most $`1+9h(n+1)`$ real outputs per $h$ and string. The nine positions per stretch are one slack, two new deficits, four transports and two old deficits. Each uses at most $`n+1`$ pieces, indexed by the same slots with zero padding across interval choices. Summing over $h$ and strings uses $`O(2^\nu n^3)`$ outputs. There are $`O(n^2)`$ possibilities for the two counters, $`O(n^2)`$ for the endpoints, $`O(K)`$ labels from (13), at most $w$ graph vertices per layer and $`O(K^4)`$ choices of the four directions. Thus train width $`W=O(n^9w)`$ suffices.

Each train on the common prefix tree takes $`O(nW^2)`$ edges. Explicit self-products of ordered pairs of gates, including the signed singleton products, take at most $`O(n^2 W^4)`$ edges per amplitude even using the loose quadratic bound. Add a root link per square. This gives (14), with all masks, copies, readouts and final scalings charged even when no sharing is used across outputs. The count is independent of the weight magnitudes and of the number of possible segmentations.

**Unconditional tradeoff.** One may retain every interval of length at most $b$ using its complete binary decision tree and split every longer one. This gives $`w\le2^b`$ and $`\nu\le n/(b+1)`$. With $`b=\lceil\sqrt n\rceil`$, (14) gives $`2^{O(\sqrt n)}`$ edges. This corollary can also be obtained directly by grouping short stretches as superletters. The more useful case here is when very long intervals have small comparison graphs.

## Exact tests

[Scale.lean](Scale.lean) checks (15) after taking out $E$ and writing the local ratio $`f_i/e_i`$, the coefficient enclosure, the combined rounding estimate and the nonnegative slack. With [the pinned Lean command](cuts.md#verification-and-a-finite-failure-of-extension) and `Scale.lean` the four reports at trust zero list only `propext`, `Classical.choice` and `Quot.sound`. The [earlier variance algebra](../cr-words/Variance.lean) and [local allocation](../cr-words/Local.lean) are pinned with the proofs cited above. The interval factorization, graph realization, use of the identities and circuit size are hand deductions.

Run `python3 -B scale.py` here. The [rational replay](scale.py) computes a suffix maximum on a whole label class, tests path uniqueness after merging graph vertices, checks every nonnegative piece in (15), propagates the scaled exact vector, and compares the weighted squares in (16) with direct multiplication on the original chain. It evaluates squared contributions with rational arithmetic, without building real square-root tables or a circuit DAG. Three tests each covered all 512 words on five data bits and four switches.

* Varying rational diagonal tables and unequal positive boundaries used exact word trees, with 512 branch evaluations.
* The same inputs with every stretch of length at least two designated exceptional gave 1,312 branch evaluations across the 512 words.
* With position-dependent powers and a shared count graph there were 512 evaluations. Total positive count and the final bit suffice for the label in this instance. The matching asymptotic family and its limitations are given separately.

All three passed. These checks do not decide whether the interval hypothesis can be removed. No independent review or priority finding is assumed.
