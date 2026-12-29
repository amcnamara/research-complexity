# How much of the copy count can earlier bounds explain?

[Sharing obligation](../../../../../../OBLIGATIONS.md) · [Polynomial comparison](composition.md) · [Column identity](Columns.lean) · [Numerical checks](controls.py)

The short-symbol derivation gives polynomial size with a loose exponent. For the numerical question, compare the [claimed copy budget](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#domains-prices-and-the-width-change) to the following **conditional deduction**. Use the earlier power-vector guarantee on short identifiers, once for the whole set and once per bit position. The equations below show how to charge their joint label. They give, for $`m\ge2`$, $`1\le R\le C\lceil\log_2(m+1)\rceil`$ and fixed $`K\ge2`$,

```math
W_K(m,R)\ \le\ O_C(m^3R^4 16^R)\,F_2(M,R')
+\big(N_K(m)+N_2(M)+2^R\big)^{O_{K,C}(1)}
```

at $`M\ge c_{K,C}m`$ and $`R'\ge R`$. All quantities have the [printed meanings](composition.md#price-in-the-printed-graph). Compared with the candidate, this saves one factor of the cap in the coefficient of the separator size. The unspecified additive polynomial prevents inferring the same saving for the whole DAG. The composition and packing estimates below are deductions here. The source papers provide their stated ingredients. They give no lower bound, optimality or priority result.

## Four premises and their jobs

1. [Grishin and Zabokritskiy, v1, Lemma 3.1, p. 7](https://arxiv.org/pdf/2612.40947v1#page=7) gives an odd product with correlation at least $`\varepsilon=2^{1-R}`$ from arbitrary pointwise legal replies and nonnegative means of all even products.
2. [Their Lemmas 3.2 and 3.4, pp. 7–9](https://arxiv.org/pdf/2612.40947v1#page=9) give fields with bit width a power of two and a deterministic short-set guarantee for their power vectors.
3. [Guruswami and Sudan, conference Theorem 8](https://people.csail.mit.edu/madhu/papers/2000/concat-conf.pdf#page=5), [full manuscript Theorem 7, §5.2, p. 13](https://people.seas.harvard.edu/~madhusudan/papers/2000/concat-full.pdf#page=13) gives polynomial-size lists for the full binary concatenation with the distance slack computed below.
4. The [labelled graph compiler](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md) and [variable print bound](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/printing.md) transfer one small label to a source-valid graph, preserving every original answer bijectively. This step is an internal premise.

The role of the second premise is to keep a **common identifier** in the proposal lists. The proof needs membership in a small set of identifiers once for each coordinate. Knowing just one possible identifier separately per coordinate would be insufficient.

## Account for identifiers and coordinates together

Let $`\mu`$ be the least power of two with $`2^\mu\gt mR^2`$, and use a field of that order for identifiers. For each of

```math
H=1+(m-1)\binom R2\le mR^2
```

distinct field points $z$, assign $x$ the identifier $`c_z(x)=\sum_{i=0}^{m-1}x_i z^i`$. Any two words agree at at most $`m-1`$ points. Thus one of the $H$ maps is injective on the unknown $E$ with $`1\le |E|\le R`$. Include them all. This is the same root count as in the [earlier uniform evaluation family](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/advice.md#accounting-without-a-chosen-matrix-family). There is no multiplier or projection in this use.

Write $`v(c)`$ for the concatenated binary vector of powers $`c^0,\ldots,c^{2R-1}`$ in the identifier field, with $`c^0=1`$ even for zero. Its length is $`J=2R\mu`$. By premise 2, on the bitwise sum of the vectors of at most $R$ **distinct** identifiers, one has the entire set of those identifiers. Extend the empty case by assigning the empty set to zero. A nonempty subset of size $`j\le R`$ cannot sum to zero. The first $j$ powers would give a square Vandermonde matrix on distinct elements annihilating the all-ones vector.

For a second field of order $`q=2^h`$, use $`d=\lceil m/h\rceil`$ symbols for $x$ in a fixed binary basis, padding by zeros. Write $`P_x`$ for the polynomial with constant coefficient one and the following $d$ coefficients these symbols. In increasing coefficient order the message consists of $J$ blocks of length $`d+1`$. Block $j$ is the coefficient vector of $`P_x`$ multiplied by bit $`v(c_z(x))_j`$ in the second field. Its polynomial is

```math
B_{z,x}(X)=P_x(X)\sum_{j=0}^{J-1} v(c_z(x))_j X^{j(d+1)},\qquad k=J(d+1).
```

Consider the sum of these messages over any nonempty subset $U$ of $E$, for a point $z$ injective on $E$. The constant symbols of the blocks, read as binary scalars, give the vector sum for $`c_z(U)`$. The same binary coordinate of the data portion across all blocks gives the vector sum for

```math
\{c_z(x): x\in U,\ x_i=1\}.
```

Indeed multiplying by zero or one suppresses or preserves the whole binary expansion, and addition in the second field is XOR. The two field sizes need not match. By the same power-vector guarantee the identifier sets determine the bit of **each** member of $U$ at **every** position. One header identifier fixes the same member throughout. Reading an arbitrary listed message can give spurious proposals. Restrict it to the advertised sizes and formats and validate the resulting words on the original graph. There are at most $R$ proposals per message and $`m+1`$ uses of the short-set guarantee, all paid in the additive polynomial.

## Check the sign and the length

Take the least positive $h$ satisfying

```math
q=2^h\ge64k/\varepsilon^2,\qquad k=2R\mu(1+\lceil m/h\rceil).
```

Decreasing $h$ by one at most doubles $k$, so $`q\lt256 k/\varepsilon^2`$. Also $`h\ge\log_2 m`$, since at $`h\lt\log_2 m`$ one has $`\mu\gt h`$ and $`k\gt m`$. The crude bound $`k\le2R\mu(1+m)`$ first gives $`h=O_C(\log(m+1))`$. Now $`\mu=O_C(\log(m+1))=O_C(h)`$, hence $`k=O_C(mR)`$ and $`q=O_C(mR4^R)`$.

For each $z$, consider the binary labels given by every linear form on every evaluation of $`B_{z,x}`$ in the second field. There are $`q^2`$ such positions. A product of true signs is the sign for the sum of the corresponding messages. At a fixed evaluation point, its mean over all forms is zero or one. Therefore premise 1 guarantees an odd subset with correlation at least $`\varepsilon`$ to the replies for this $z$. This calculation holds even when different positions use different members of $E$.

The outer degree is below $k$. In premise 3 the alphabet parameter is **two**, the extension field has $q$ elements and the binary block length is $`n=q^2`$. With $`\delta=(k-1)/q`$ and no erasures the sufficient distance condition is $`2e\le n(1-\sqrt{\delta})-O(1)`$. Here $`\sqrt{\delta}\le\varepsilon/8`$ and the guaranteed word has $`2e\le n(1-\varepsilon)`$. The slack grows without bound with $m$. Finitely many exceptions can be covered by constant tables. At the injective point the guaranteed list therefore contains a message with the preceding column interpretation. The total copy count is

```math
Hq^2=O_C\big(mR^2(mR4^R)^2\big)=O_C(m^3 R^4 16^R).
```

This uses a polynomial list computation per point. For example after filtering at correlation $`\varepsilon`$, pairwise sign inner products at most $`\delta`$ give at most $`(1-\delta)/(\varepsilon^2-\delta)\le2/\varepsilon^2`$ messages by Cauchy–Schwarz, as in the [candidate's list calculation](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#standard-list-theorem-and-its-cost). Thus at most $`2HR/\varepsilon^2`$ whole words need the final check. The bound under discussion allows this many checks. It does not require polynomial dependence on $`m,R`$ alone for that count.

For this nonuniform assertion it even suffices to have a polynomially clocked list theorem with constant success probability for the **whole required list** on each received string. Repeat with independent tapes until the failure probability is below $`2^{-n}`$, take the union of the proposals and filter by actual distance. A union bound fixes one polynomial-length tape collection good for all received strings of that length. Count those bits and the repetitions. Such a tape would be too long to assume for the logarithmic advice deduction. The [deterministic two-stage comparison](composition.md) requires no tape.

## Physical price of a label

For a fixed $z$, evaluation point $a$ and binary form, the two values $`c_z(x)`$ and $`P_x(a)`$ are affine over the bits, with $`O_C(\log(m+1))`$ outputs in all. The [grouped column estimate](composition.md#price-in-the-printed-graph) charges $`O_C(m)`$ binary gates. The remaining expression has $`J=O_C(\log^2(m+1))`$ terms. The key powers use arithmetic on $`\mu`$ bits. The fixed scalars $`a^{j(d+1)}`$ require only $Jh$ bits. The short arithmetic, scalar masks, final multiplication and form use $`\mathrm{polylog}(m+1)`$ more gates. In particular no label separately computes a weighted copy of every bit of $x$ for every block. The displayed product identity prices each label at $`O_C(m)`$ gates.

By premise 4 each call therefore fits a common linear vertex width, with exactly $`|E|`$ other endpoints, even on a point with collisions. There is no count multiplication by $H$, $q$, $R$ or $m$. The proof pays for all printed names, separator copies, original checks and a single common proposal index as in the [first comparison](composition.md#price-in-the-printed-graph). The identifiers and evaluation points are fixed by length. Auxiliary data, simulation and circuit wiring are polynomial in the two printed lengths and $`2^R`$. This inference concerns structural gate estimates only.

## Checks

[Columns.lean](Columns.lean) proves the incidence and common-member steps assuming a small-set identity, additive sums and injectivity on the contributors. It leaves that identity, the field projections, list bounds, uniformity and compiler as hand or imported steps. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. [controls.py](controls.py) checks 1,344 finite column cases, 1,004 sign patterns with legal replies and 428 parameter pairs. It implements none of the imported list routines. Use the [pinned mathlib](composition.md#verification-boundary).

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-choice-attribution
python3 -B -Werror "$d/controls.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Columns.lean")
```
