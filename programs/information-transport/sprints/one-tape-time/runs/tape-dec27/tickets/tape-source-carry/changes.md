# How many changes can a NO table avoid?

**SOURCE · one-tape-time · tape-dec27 · source.** Keep [the December address order, gate convention and catalogue](../tape-source-orbit/orbit.md) at `1d7b9ceaeadb3200f067cf95050aed8131ea33c1`. Write

```math
N=2^n,\quad n=2^p\ge8,\quad d=n-p,\quad M=2^d=N/n,
\qquad 2^{21}n^3\le S\le N/(64n).
```

The input is the table alone. Row $i$ occupies positions $`ni`$ through $`ni+n-1`$ in that order and has value $`y_i\in\mathbb F_2^n`$. All lanes are present. At a position the low $p$ address bits select the lane and the high $d$ bits form the row index, with bit zero least significant in each index. The YES catalogue $Y$ consists of **all** tables with circuits of at most $S$ binary AND or OR and unary NOT gates. Inputs, constants, fanout and choosing an output wire are free.

The completeness promise here is only on the identity polynomial after an undisclosed invertible binary linear change of row address. Its row is the low-bit-first vector $`Au_i`$ padded by high zeros, with $`u_i`$ the $d$ binary digits of $i$. This fixed family from [the orbit comparison](../tape-source-orbit/scope.md) lies in $Y$ even by just computing the matrix with XORs and selecting the lane. No orientation or matrix input is supplied.

## The statistic

At every index $j$ from one through $`M-1`$ place the increment $`y_{j-1}+y_j`$ in group $`h=\nu_2(j)`$, the number of trailing zero bits of $j$. In group $`0\le h\lt d`$ put $`D=2^h`$ and write

```math
j_k=(2k+1)D,\quad z_{h,k}=y_{j_k-1}+y_{j_k},
\quad 0\le k\lt M/(2D).
```

Let $`b(y)`$ be the total number of pairs of consecutive entries **within** these lists that differ. There are $`M-1-d`$ pairs in all. Every promised row family has $`b=0`$ because moving from $`j-1`$ to $j$ flips exactly bits zero through $h$. An arbitrary constant matrix, even with a translation, has the same property. The converse gives an affine row function, as seen below.

**Finite result.** Put $`f=\lfloor\log_2 S\rfloor`$ and $`H=(2f+6)S+f+2`$. Then

```math
\frac{Sf}{144n}\ \lt\ \min_{y\notin Y} b(y)
\ \le\ \lfloor H/n\rfloor+1.
\qquad (1)
```

Thus the minimum is $`\Theta(S\log S/n)`$ throughout the window. The result concerns structural certificates for membership. It does not require identifying any member of the complement.

## Exact contributions of the changes

For each group let $`c_{h,0}=z_{h,0}`$ and $`c_{h,k}=z_{h,k}+z_{h,k-1}`$ at later entries. Index bits above the row are zero. Write $`G_h(i)`$ for bit $h$ of the binary-reflected Gray code of $i$, namely the XOR of bits $h$ and $`h+1`$ of the ordinary row index. The table has the expansion

```math
y_i=y_0+\sum_{h,k} c_{h,k}\,[i\ge j_k]\,
\big(G_h(i)+(k\bmod 2)\big)
\quad\text{over }\mathbb F_2.
\qquad (2)
```

Indeed the increments telescope to $`y_i+y_0`$. In group $h$ their number through row $i$ is $`q=\lfloor(\lfloor i/D\rfloor+1)/2\rfloor`$. Its parity is $`G_h(i)`$ by the four residues of $`\lfloor i/D\rfloor`$ modulo four. Record $k$ contributes in each of the $`q-k`$ increments starting there when $`k\lt q`$, and otherwise makes no contribution. The condition $`k\lt q`$ is exactly $`i\ge j_k`$. This proves (2). The initial records give a common linear part because $`G_h`$ is zero before its first occurrence. Only $b$ additional nonzero records remain.

Two small mistakes would change the certificate. At $`h=0`$ a first increment persists at row two even though ordinary bit zero is then zero. Also the second record in that group must turn on at row three, where $`G_0`$ is zero. The Gray bit and the fixed phase $`k\bmod 2`$ handle both cases.

## Paying for each correction

Put $`g=\lfloor f/2\rfloor`$ and $`L=\lceil n/g\rceil`$. Then $`1\le g\le n`$, $`f\le3g`$, $`2^{2g}\le S`$ and $`Lg\le2n`$. Use the [ordinary Boolean gates](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Circuit.lean#L58-L110). One XOR costs at most four. Divide the row address padded out to $n$ bits and, separately, the list of $n$ lanes into $L$ chunks of size at most $g$.

1. For every address chunk and every constant pattern compute equality and strict greater-than. A high-to-low scan of the chunk keeps equality-so-far and greater-so-far. Extend equality by the appropriate literal, and when the constant bit is zero also OR the old equality AND the input bit into greater-so-far. Even with negations this costs at most six gates per bit and pattern.
2. Precompute equality to each lane for at most $`2pn\le2n^2`$ gates. For every chunk of lanes and every subset of that chunk store the OR of its lane equalities, paying at most $g$ per subset. Selecting any fixed vector's addressed bit now costs at most $L$ gates, by wiring one such subset per chunk and ORing the results.
3. Precompute each Gray bit and its complement at cost at most $`5n`$. The two collections of chunk tables together cost at most $`7Lg2^g`$ gates, paid once.
4. For one correction compose its fixed chunk comparisons from high to low, maintaining greater and equal as above with at most $`3L+1`$ gates including the final OR. Choose the correct Gray phase by wiring. AND the two indicators and the selected lane value, then XOR into the answer. Including the lane selection this costs at most $`4L+7\le12L`$. The constant vector and each of the $d$ initial contributions fit the same price.

The total for $`b=b(y)`$ is bounded by

```math
7Lg2^g+2n^2+5n+12L(1+n+b).
\qquad (3)
```

The part independent of $b$ is at most $`14n\sqrt S+30n^2\le S/2`$ by the lower threshold. If $`144nb\le Sf`$, then $`24Lb\le S`$ using $`Lg\le2n`$ and $`f\le3g`$. Such a table belongs to $Y$. This gives the first inequality of (1).

## A matching volume bound

By [the gate description count](../tape-source-orbit/orbit.md#all-thresholds-in-the-window), $`|Y|\le2^H`$ and $`H\le3nS`$. Let $`b_0=\lfloor H/n\rfloor+1`$. We have $`2n(b_0+1)\le N`$ by the upper threshold, so group zero has at least $`b_0`$ noninitial records. Fix that many record positions. Allow each of those vectors to be arbitrary and set all others and $`y_0`$ to zero. The lists determine the increments by consecutive sums, which determine the table. Conversely the table recovers every record by differences, giving $`2^{nb_0}\gt 2^H`$ distinct words. At least one is a NO with $`b\le b_0`$. This needs no enumeration of circuits.

## Formal coverage

[GrayRows.lean](GrayRows.lean) proves the cumulative and alternating sums, the phase identity with the true index and `CarryRows.rowTerms` for one list in any additive commutative group of exponent two. [GateBudget.lean](GateBudget.lean) checks the numerical implications of (3) and the capacity for the volume argument. The partition of increments by trailing zeros, explicit gate wiring, catalogue application and word bijection are hand arguments.

Use Lean 4.19.0 and built mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with the scratch directory and libraries on `LEAN_PATH`. In scratch run

```sh
for module in GrayRows GateBudget
do
  lean -j2 -t0 -DwarningAsError=true -o "$module.olean" "$module.lean" || exit 1
done
```

All eight axiom queries returned only `propext`, `Classical.choice` and `Quot.sound`.
