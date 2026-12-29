# Least occurrence bound and cost comparisons

Let $D$ bound the number of records **across both unary maps together** in which a particular vertex coordinate occurs. Count nonpadding names, including any names given to dummy arguments. The same bounds hold if one counts only essential dependencies. Deleting inessential arguments suffices for the structural arguments and [the hard inputs](wires.md) have no such arguments.

Use deterministic exact answers, free computation and the maximum total number of observations on a promised input. There are no coins. A batch can depend on everything seen earlier, with no dependence on replies inside the batch. The width, format, use bound and promise are known. Tables public means all ordered arities and truth tables are given before the first list. Input names remain hidden. When tables are hidden the lower bounds still allow free arities.

## Exactly one answer other than the source

**The least bound is one.** For any $`D\ge1`$ the following costs hold both for the first bit and for returning the unique vertex. Each column charges its own type of observation. One map-bit probe selects $S$ or $P$, an arbitrary vertex and one output bit. A whole observation gives both maps at one supplied vertex. Printed access reads individual bits of the description with no semantic oracle. Let $t$ be the positive batch count.

| Tables | Threshold $T$ | One map bit, $`t\lt T`$ | One map bit, $`t\ge T`$ | Whole, $`t\lt T`$ | Whole, $`t\ge T`$ | Printed, any $t$ |
|---|---:|---|---|---|---|---|
| Hidden | 3 | $`\Theta(m\log m)`$ | $`\Theta(m)`$ | $`\Theta(\log m)`$ | $`\Theta(1)`$ | $`\Theta(N)`$ |
| Public | 2 | $`\Theta(m\log m)`$ | $`\Theta(m)`$ | $`\Theta(\log m)`$ | $`\Theta(1)`$ | $`\Theta(N)`$ |

The upper regimes include unrestricted adaptation. A full answer gives the bit on this promise. In the other direction the upper bounds below happen to identify the full vertex. This does not convert an arbitrary bit procedure into a search procedure. See [the multiple-answer test](multiple.md) for a separation using the same wires.

At $`D=0`$ the maps are constant with $`P=0`$ and $`S=U\ne0`$. The only edge is $`0\to U`$. For $`m\ge2`$ the colour costs one hidden observation of any of the three types, and zero if the tables are public. For a full answer it takes $m$ hidden map bits or printed bits, or one whole observation. The $`2^m-1`$ possible answers force $m$ binary replies in the worst case. The first table entry of each successor record suffices, even if names of inessential arguments are permitted. With public tables all these costs vanish. There is no batch gap here.

## Why the first colour matters at one use

Write the maps using essential names only. Over the binary field they have the form

```math
S(x)=U\oplus Fx,\qquad P(x)=Gx,\qquad GU=0,\qquad U=S(0)\ne0.
```

Indeed every nonconstant unary Boolean function is a copy or complemented copy. The offset of $P$ vanishes by $`P(0)=0`$, and $`P(U)=0`$ gives the third identity. Each row of $F$ and $G$ is zero or copies one input. At joint use one no input is copied twice even between the matrices.

At any tail $x$ of a mutual edge, $`x=GFx`$. Writing $`|x|`$ for Hamming weight gives

```math
|x|=|GFx|\le |Fx|\le |x|.
```

Thus every set bit of $x$ is read by $F$, and every set bit of $`Fx`$ by $G$. Otherwise a contraction would be strict. Since $`GU=0`$, all coordinates read by $G$ vanish in $U$. The two summands of $`S(x)`$ have disjoint supports, so both sets of ones survive at the head. In particular a red first successor forces every head to be red.

If $`v=S(x)`$ is also a tail, every set bit contributed by $`Fx`$ must now be read by $F$ as well as by $G$. So $`Fx=0`$ and $`v=U`$. Every head is the successor of a tail. Thus $U$ is the only possible internal vertex. This argument includes loops.

The source path ends at $U$ if $`P(S(U))\ne U`$. Otherwise $`V=S(U)`$ has predecessor $U$, whereas $U$ has predecessor zero. Hence $`V\ne U`$ and $V$ is a sink. With a unique other endpoint, any further nonzero tail distinct from $U$ would be another source. The entire graph then consists of this one path and isolates. In particular, if $U$ is red, the answer is red. The construction starts with blue $U$ and gains a red bit precisely when the second edge exists. Preserving the red first step of the earlier example would have precluded opposite colours.

At two uses even a red first step can lead to a blue answer. On $`(c,a)`$ put $`S=(\neg c,c)`$ and $`P=(a,0)`$. The only tails are $`(0,0)`$ and $`(1,0)`$, and the sink is $`(0,1)`$. This is the obstruction to extending the support argument by merely allowing one more reader.

## Costs of the observations

For any unary maps under uniqueness the same three observations $`U=S(0)`$, $`V=S(U)`$ and $`P(V)`$ still suffice. To see this for larger $D$, use [the affine argument](../bit-partition/wires.md#why-three-successor-values-suffice-for-affine-maps) at `6579feed7ae7e5db0e347673b9cee6129c5e1043`. Tails and heads are separately closed under threefold XOR because the two compositions are affine. If $U$ and $V$ were both internal, then $`U\oplus V`$ would be a nonzero tail by closure with zero. It cannot be a head, since closure with $U$ and $V$ would make zero a head. This additional source and the sink at the end of the known source path contradict uniqueness. Thus a successful continuation test selects $V$, a failure selects $U$. The first observation costs nothing with public tables.

In one parallel list one may recover every unary function from its values at the zero and all-ones strings and $`\lceil\log_2 m\rceil`$ masks giving the binary digits of the coordinate indices. Two equal extreme values mean a constant. Otherwise the extreme values tell whether to complement the mask replies before decoding the name. This costs $`O(m\log m)`$ map bits or $`O(\log m)`$ whole observations.

The [two-batch lower bound](batches.md) already holds at $`D=1`$. To simulate one public list there, an initial hidden list of $`Hn`$ probes reads every varying table bit $`S_{r_z}(0)`$. All arities are fixed. Thus the public list must cost more than $`Q-Hn=\Omega(m\log m)`$ in the worst case for sufficiently large widths. This simulation grants the public list full use of the live labels. With any number of batches, take one intact input with a spare address. Every $`P_{r_{z_i}}`$ output must be tested at least once on that input. Missing one would allow the corresponding [one-record change](wires.md#the-change-of-one-record) throughout the transcript. This gives $`\Omega(n)=\Omega(m)`$ probes even with public tables.

Expanding each whole observation into $`2m`$ map-bit tests in the same batch gives the two whole-observation lower bounds. Reading just one full map per observation changes the costs by a factor of at most two in the same number of batches.

## Printed names

Use the [fixed-width format](../bit-partition/partition.md#partition-and-costs) at `6579feed7ae7e5db0e347673b9cee6129c5e1043` with locality one. Give each of the $`2m`$ records an arity bit, a one-based name of $`\lceil\log_2(m+1)\rceil`$ bits and two truth-table slots. Unused fields are zero. Thus

```math
N=2m(3+\lceil\log_2(m+1)\rceil).
```

Take $n$ a power of two at least two, $`H=2`$, $`|B|=2n`$ and initially $`m=6n`$. Use offsets from zero to $`2n-1`$. Put $`w_0`$ at the colour position one. Give $`w_b`$ name $`2n+b`$ for each **nonzero** offset $b$. The $r$ and $d$ coordinates fill the remaining positions. Fix zero signs. Send the core bijectively to the even Hamming weight offsets under $`\gamma`$. Map those offsets to live labels under $`\beta`$ so that $h$ is a single cycle. Map the odd offsets bijectively to the dead labels.

For each of the $`n-1`$ nonzero even offsets, change one of the $`\log_2(2n)`$ low bits of its active name in the predecessor record. This addresses an odd offset within the aligned block. It never hits offset zero. Each change is legal, keeps both injections, leaves every table unchanged and gives the opposite unique endpoint colour. Each affects one distinct printed position. All $`(n-1)\log_2(2n)`$ positions therefore have to be read on the intact input, even with arbitrary adaptation and public tables. Use the largest power of two $`n\le m/6`$ for a general large width and pad with zero outputs. The name prefixes may widen without affecting the changes. Reading all $N$ bits in one batch suffices.

This last argument charges each printed position separately. A single semantic probe can place the parity of each offset at the corresponding $w$ position. For a specified row that test detects every one of its low-bit changes. The semantic lower bound needs the two-list argument, while a reader of the entire explicit input can simply inspect all records.

## A limit of the exact claim

The same weight calculation explains why allowing error requires separate analysis. At joint use one, call a row of $G$ active when it copies some coordinate. Then

```math
P(V)=U
\quad\Longleftrightarrow\quad
\bigl(\text{every set position of }U\text{ is an active row of }G\bigr)
\ \land\ F U=G^{\mathsf T}U.
```

Indeed $`P(V)=GFU`$. On equality the support argument shows that every set position of $`FU`$ is read by $G$. Thus $`G^{\mathsf T}GFU=FU`$, since $`G^{\mathsf T}G`$ is the coordinate projection onto those inputs read by $G$. Every set bit output by $G$ needs an active row. Conversely $`GG^{\mathsf T}`$ is the projection onto the active rows, proving sufficiency. The activity requirement is necessary even for constant maps, where both vectors in the last equality are zero.

Suppose the cost is the worst over inputs and coins, with free uniform random bits and error at most $`1/4`$ on each promised input. A uniform $m$-bit mask $r$ compares the two vectors through the binary parities

```math
\langle FU,r\rangle,\qquad \langle U,P(r)\rangle=\langle G^{\mathsf T}U,r\rangle .
```

Unequal vectors disagree on exactly half the masks, by flipping any coordinate of disagreement. Two independent masks suffice. The data needed are $`U=S(0)`$, $`P(\mathbf 1)`$ for activity, and the two $`P(r)`$ values in one list, then $`V=S(U)`$ in the next, since $`FU=V\oplus U`$. With public tables $U$ is known and all observations fit one list. The equality test selects between the same two possible sinks. This gives linear map-bit cost, or constant whole observations, with one fewer batch than the deterministic threshold.

For a matching linear map-bit lower bound even with adaptation, couple the coins on an intact input and on each single-row change in turn. Success on both occurs with probability at least $`1/2`$, forcing a probe of that changed row on the intact path with at least that probability. Sum over the distinct rows. The same argument on the printed changes forces $`\Omega(N)`$ printed reads. These are bounds on the unique family. This argument leaves **one hidden batch with error** undecided.

The identity and error comparison are hand arguments. Run `python3 -B parity.py` here for [a finite check](parity.py) over all essential one-use unary maps with valid source through width four, including mixed and nonunique cases. At width four, 540 cases continue, 13,748 have different vectors and 2,039 fail only the activity condition. Every mask is tested.
