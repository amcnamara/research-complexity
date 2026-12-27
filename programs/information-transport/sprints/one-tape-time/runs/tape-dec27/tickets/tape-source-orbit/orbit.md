# Every transformed donor fits the same gate budget

**SOURCE · one-tape-time · tape-dec27 · source.** Use [Khanukov v1.0.1, the December row source](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Distribution.lean#L15-L42). Retain its gate convention and power basis. Restrict to $n$ itself a power of two. Write

```math
N=2^n,\quad n\ge8,\quad 2^{21}n^3\le S,\quad 64nS\le N,\qquad
p=\log_2 n,\quad d=n-p,\quad M=2^d=N/n,
```

```math
r=\lfloor S/(64n^2)\rfloor,\qquad g=\lfloor\log_2 r\rfloor,\qquad K=gr.
```

There are $M$ consecutive rows of $n$ bits each. A position $`in+j`$ has row index $i$ and lane $`0\le j\lt n`$. Write $`u_i`$ for the low-bit-first binary vector of $i$ of length $d$, and $`\iota`$ for appending high zeros to reach $n$ coordinates and identifying them with the fixed power basis of $`F=\mathbb F_{2^n}`$. For $`A\in\mathrm{GL}(d,2)`$ and $`P\in F[X]`$ of degree below $K$, the transformed word has bit

```math
x_{P,A}(in+j)=[P(\iota(Au_i))]_j.
```

Taking inverses as the convention for permuting rows gives the same family. There is no change to the lane or to the physical order. The family includes $`P(X)=X`$ since $`K\ge2`$ by [the row parameters](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Strong.lean#L11-L19). On that donor the row equals the padded vector $`Au_i`$ itself.

## All thresholds in the window

Let $Y$ be the tables with at most $S$ binary AND or OR and unary NOT gates. The inputs, constants, fanout and choice of an existing output are free. This is the [ordinary increasing address order](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/WordSource.lean#L10-L52).

* The ordinary row wires are the high $d$ address bits and zeros. Extend $A$ to an $n$ by $n$ matrix by padding with zeros. Each output is a fixed subset sum of at most $n$ bits. In the [upstream model](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Circuit.lean#L72-L110), each XOR costs at most four gates, so the matrix costs at most $`4n^2`$.
* The [packed polynomial lemma](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Packed.lean) works with any available argument wires. It charges $`38n^2r`$ for all output coordinates since $`g\le n`$ and $`2^g\le r`$. The unchanged [lane selection](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Selector.lean#L62-L94) costs $`7n^2`$.
* Thus $`4n^2+38n^2r+7n^2\le49n^2r\le64n^2r\le S`$, using $`r\ge1`$. The slack is already in the December proof. The sharper asymptotic circuit estimate of the predecessor is unnecessary.

This verifies membership for each word separately, even for singular matrices. The matrix is fixed **in that word's circuit**. The machine in the question receives only the table bits and must meet its completeness promise for every $`P,A`$ under one law for each $`n,S`$. A machine receiving $A$ would face a different quantifier.

For later counting set $`f=\lfloor\log_2 S\rfloor`$ and $`H=(2f+6)S+f+2`$. Then $`|Y|\le2^H`$. Indeed [the description count](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Circuit.lean#L135-L148) is at most $`(1+3U^2)^S U`$ for $`U=n+S+2\le2S\le2^{f+2}`$. This counts all YES words, including those outside the orbit. See also [the checked bound](../tape-source-mass/Specialize.lean) in `Transport.catSize`.

## Verification

[OrbitRows.lean](OrbitRows.lean) proves `matrixCost`, `rowsCost` and `orbitYES`, with an arbitrary binary matrix on the padded coordinates, the given power basis and the original window. Reading the first $d$ coordinates and padding the matrix gives the displayed action directly. The three axiom queries returned only `propext`, `Classical.choice` and `Quot.sound`.

Use Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and [the upstream chain through Distribution](../tape-source/source.md#replay) at `0e8c140844593eb0e6e868521a9842d5d59e494f`. With those built libraries and the scratch directory on `LEAN_PATH`, copy this module there and run

```sh
lean -j2 -t0 -DwarningAsError=true -o OrbitRows.olean OrbitRows.lean
```
