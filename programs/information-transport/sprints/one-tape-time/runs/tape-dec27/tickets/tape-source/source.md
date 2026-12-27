# How often can a machine accept a donor table quickly?

**SOURCE · one-tape-time · tape-dec27 · source.** For the polynomial row construction, uniform sampling of distinct outputs preserves the entire seed law. With a shorter deadline the same construction excludes fast acceptance on all but an exponentially small fraction in a parameter that grows as the deadline shrinks. [SourceTail.lean](SourceTail.lean) checks this statement using the original splicing lemma. This changes which machines can be covered simultaneously. It leaves the time exponent of the splicing argument unchanged.

## Source theorem

Use [Khanukov, v1.0.1, 14 December 2026](https://doi.org/10.5281/zenodo.25208675), [source revision](https://github.com/khanukov/mcsp-adaptive-splicing/tree/0e8c140844593eb0e6e868521a9842d5d59e494f), as an external preprint. All logarithms below are binary. Fix integers

```math
N=2^n,\qquad n\ge8,\qquad 2^{21} n^3\le S,\qquad 64nS\le N .
```

The input is just the table in increasing binary order, with address wire zero the least significant bit. The set $Y$ contains the tables with at most $S$ gates. Binary AND and OR and unary NOT each cost one. Input and constant wires, reuse and selecting an existing output wire are free. The threshold is fixed at this length. Neither a threshold field nor a separate length field is read.

[Machine.lean, lines 22–57](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Machine.lean#L22-L57) uses a local relation on control state, current input symbol and work bit. Both heads start at zero. The input may pause or advance one and saturates at a permanent end marker. The initially zero semi-infinite binary tape is written at the old head, then its head moves at most one, with a left move at zero staying there. A step costs one. A finite visit to a final state suffices, with no extra output, return or exhaustion cost. Put $`F_M(L)`$ equal to the words admitting **some** accepting run of at most $L$ steps. All-time acceptance is the union over finite deadlines.

[Adaptive.universalSource](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Distribution.lean#L15-L42) supplies one map $X$ into $Y$ per admissible pair, before the machine. For every machine with at most $N$ states accepting **only** words in $Y$ at this length, it proves

```math
L_0=\left\lfloor\frac{NS\lfloor\log S\rfloor}{2^{28}n^2}\right\rfloor,\qquad
\Pr_{a\ \mathrm{uniform}}\big[X(a)\in F_M(L_0)\big]\le 1/N .
```

Equality in the time comparison counts as fast. No completeness or bound on rejecting paths is needed. Outside the machine's exceptional set there may be no accepting run. Completeness on the support makes the shortest accepting time finite and strictly greater than $`L_0`$ there. [Adaptive.uniformBound](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Uniform.lean) uses exact recognition for its accepted witness.

## Which outputs are uniform?

Use the [row map](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/WordSource.lean#L20-L70) and [parameters](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Strong.lean#L11-L53)

```math
P=2^{\lfloor\log n\rfloor},\quad r=\left\lfloor S/(64n^2)\right\rfloor,\quad
g=\lfloor\log r\rfloor,\quad K=gr,\quad b=\lfloor KP/32\rfloor .
```

Choose any power basis of $`\mathbb F_{2^n}`$ over $`\mathbb F_2`$. Use $K$ uniform independent field coefficients. At row $j$ evaluate the polynomial of degree less than $K$ at the field element with binary coordinates of $j$. Emit the first $P$ coordinates of the result in order. The circuit bound [smallRows](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Selector.lean) holds separately for each fixed vector. The circuit designer can select the wires using that vector.

Write $I$ for the image. Evaluation at a fixed point and taking a basis coordinate are additive in the coefficients. Converting output bits to field bits is injective. Translation by $`a'-a`$ bijects the fiber of $`X(a)`$ with that of $`X(a')`$. Thus **each table event has exactly the same probability under uniform seeds and uniform distinct image tables**. This uses the witness in the proof. The bare existential seed inequality would permit skew fibers.

For example, take $`N-1`$ seeds for one table and one seed for another. The second table has mass $`1/N`$ under seeds and $`1/2`$ under distinct outputs. The actual map can have collisions too. If $`P\lt n`$, perturbing the constant coefficient in any of the last $`n-P`$ lanes leaves every emitted bit fixed. If $`P=n`$, interpolation at $K$ rows recovers the coefficients. In general

```math
2^{KP}\le |I| \le 2^{nK-(n-P)} .
```

Indeed $`KP\le n^2r\le S/64\le N`$, so there are $K$ full rows and all patterns there occur by interpolation. The unused constant lanes give the upper bound. No uniformity over the full YES catalogue follows. In fact the image is a proper subset. A table with one bit set is in $Y$ by a conjunction of literals. If all such tables were in the binary linear image it would contain all words, whereas $`nK\le S/64\lt N`$.

## A time and exception tradeoff

**Derived statement.** Keep that same $X$ and $I$. For every pair of integers $`D,L`$ satisfying

```math
n\le D,\qquad 4096D\le b,\qquad 0\le L,\qquad 4096DL\le Nb
\qquad (1)
```

and every local machine with at most $`N^3`$ states whose accepted set at length $N$ lies in a set $A$ of size at most $`2^{\lfloor N/2\rfloor}`$, we have

```math
\Pr_a[X(a)\in F_M(L)]
=\frac{|I\cap F_M(L)|}{|I|}
\le 2^{-128D} .
\qquad (2)
```

In particular $`A=Y`$ works by [yesSize and description_bound](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Main.lean#L48-L65), since $`n+S+2\le N`$ and $`6nS\le 6N/64`$. The choice $`D=n`$ covers the entire deadline $`L_0`$. Indeed $`b\ge4096n`$, $`Sg\lt16384nb`$ and $`\lfloor\log S\rfloor\le4g`$ by `rowParams` and `logBudget`, so $`4096nL_0\le Nb`$. Thus the exceptional fraction at that deadline is at most $`N^{-128}`$. For $`N\le L\le\lfloor Nb/(4096n)\rfloor`$ take $`D=\lfloor Nb/(4096L)\rfloor`$. At linear time the negative log of the bound is of order $`KP`$, potentially much larger than $n$.

**Why the exponent can vary.** The preprint states the free loss parameter in its general tail theorem. The [formal row lemma](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/RowTail.lean#L33-L52) also retains it. We use that lemma directly, before the specialization to $`d=n`$. Its padded time is $`T=L+N`$, its word width $`W=3n`$, its consumption cap $`k=16b`$ and its loss parameter here $`d=128D`$. Since $`L\le N^2`$, the width covers $`T+1`$, $`N+1`$, $b$, the three input symbols and all $`N^3`$ state labels.

The [splicing proof, sections 2–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L57-L127) chooses one fast run per fast seed. Draining after acceptance makes every position consumed exactly once. A port records time and the next state, work head, cursor **and input symbol**. This carries the current symbol across a switch even on repeated stalls. A region changing color contributes a snapshot of its $b$ work bits and time. Equal records for a color force the same consumed set $J$. Each color can take a separate matching donor against one reference tuple. Distinct choices of projections on the disjoint consumed sets give distinct accepted words, which need not themselves lie in the source.

For a record of price $`m=3W+5Wu+(W+b)v`$ with $u$ ports and $v$ marks, only $`m\lt |J|`$ needs a marginal. In that case the rows meeting $J$ number at most $`|J|/P+u+1\le 2k/P\le K`$. Uniformity on that fixed set follows from interpolation. The probability of fast seeds carrying that record is bounded by the number of their distinct projections times $`2^{-|J|}`$ under the original law. Conditioning the source first on speed or on a record would lose this argument. The charge adds $`3W+d`$ to each nonempty record for the union over colors and prices. This leaves total exceptional mass at most $`2^{-d}`$ when $`|A|2^{B}\lt2^N`$, with

```math
U=\lfloor T/b\rfloor,\quad V=\lfloor N/(16b)\rfloor,\quad
B=6W+d+2(11W+d)(U+V)+2(W+b)V .
```

From (1), $`4096DU\le2N`$, $`4096DV\le N`$, $`16bV\le N`$ and $`4096D\le N`$. Therefore

```math
B\le146D+322D(U+V)+6DV+2bV
\le\frac{146+966+6+512}{4096}N\lt N/2 .
```

This is sufficient for (2). The variable exponent, the larger state allowance and transfer to the image are deductions from that lemma. The underlying splicing method and the free parameter are Khanukov's.

## Replay

[SourceTail.lean](SourceTail.lean) imports `Distribution`. `Transport.imageTail` and `distinctRows` prove the transfer for any event, `lossBudget` proves the strict loss inequality, `sparseTail` applies `rowTail`, and `distinctSource` combines them for the actual power-basis image. Its statement takes the basis as input. `Adaptive.fieldBasis` supplies existence. The equality of laws, image size discussion and the substitutions in (1) are also given above by hand.

Use Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. With `proof` the absolute path of this ticket and `upstream` a clean unpacking of the pinned release with its dependencies built, run from that unpacking

```sh
cd "$upstream"
lake env lean -t0 -DwarningAsError=true "$proof/SourceTail.lean"
```

For the local check we compared the release files with its SHA256SUMS and Git tag, placed the release and the pinned packages' built library directories on `LEAN_PATH` and compiled the following dependency chain in order using `lean -t0 -j2 -o "$module.olean" "$module.lean"`.

```text
Machine Counting Partition Encoding Finite Circuit Arithmetic Source Main
Asymptotic Transfer Grid RowTail WordSource Packed Selector Strong
Consequences Uniform Distribution
```

The source theorem `Adaptive.universalSource` and all five local declarations report only `propext`, `Classical.choice` and `Quot.sound` with `#print axioms`. This is a replay of the relevant Lean dependencies and a check of the extension. Independent mathematical review and priority remain open.
