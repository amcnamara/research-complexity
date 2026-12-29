# One deterministic printer and all trial costs

Use the [canonical normalization](../bit-canonical-padding/canonical.md#interface-and-clocks) at `30a50e324c906eee8ae9973c49c3a146d8511704` and the [exact input and product conventions](../bit-fixed-arity-names/clock.md#domain-and-premise) at `62cb4d100fced7d15f63f8a51d2d73ed7563e3a0`. These are inherited candidate inputs. For the fixed padded End-of-Line relation $`\mathcal R`$ the sides are

```math
A_i=\{(x,C_0):\ \forall y,\ \mathcal R(x,y)\Rightarrow C_0(y)=i\}\qquad(i=0,1).
```

Count the entire explicit instance and supplied Boolean circuit with its wires in $N$. Normalize once including the supplied readout. The inherited construction with its invalid-input conventions has cost $`O((N+1)^4)`$ and linear width. Pad with zero functions to the least power of two $n$ at least $`\max\{c(N+1),n_0\}`$, with the normalization constant $c$ and a single fixed sufficiently late onset $`n_0`$. The threshold is existential when the hypotheses have no specified onset. The one schedule $`m=n^d=2^\ell,\ k=m-n`$ is computed from full length. All choices below are in fixed binary or lexicographic order.

## Number of copies

Enumerate all $`m^{h+a+5}`$ shared seeds, and for each all three [short seed pairs](short.md#enumeration). With the parameters there and $`Q/(2t)\le I_t\le Q/t`$ monic irreducible binary polynomials of degree $t$, this gives exactly

```math
J=m^{h+a+5}\big((Q-1)I_t\big)^3
 \le m^{h+a+5}Q^6\le m^{h+a+5+6(E_0+2)} .
```

Here $`Q\le128N'm^{E_0}\le m^{E_0+2}`$ eventually and $`E_0=10^4(a+10)(1+2^{w+2}w)`$ is independent of $h$. No index is rejected. All copies are distinct by truth translation. The three roles of the short generators are the level, ownership and color codes, the slopes, and the truth and indices. The number of demanded local bits in the analysis grows with the arity. The bit length of each local field falls proportionally to $`1/\tau`$ in units of $`\log m`$, keeping all three seed lengths within the displayed degree.

At every core print its entire product for each index. With the original arity padding and ordered one-based names the length is

```math
N_m=m+1+2m(2+3(\ell+1)+8).
```

Thus $`J N_m`$ bits are printed. This includes the unary header, both maps, both arity bits per row, all widened core rows including the localized circuit, all $`6k`$ background names and $`16k`$ background truth entries. No deduction is taken for reuse.

## Trials and generation

The following loose bit clock suffices on sequential tapes at fixed parameters. Constants may depend on $`a,w,d,h`$.

1. Generate the field of size $z$ and all [palette fields](palette.md#polynomial-condenser-used-twice) by the indicated trial procedure. For a monic degree-$`n'`$ modulus over a field of size $`2^u`$, there are at most $`2^{un'}`$ candidates and at most $`2\cdot2^{un'/2}`$ monic divisors to try per candidate. Use the same rule for the underlying binary fields. For the two condensers the padded input lengths satisfy $`un'\le(h+a+6)\ell`$ eventually, and the other binary field degrees here are at most $`\ell`$. The number of these field constructions is bounded at each arity. All polynomial arithmetic per test, rational-power rounding by integer comparisons, and description handling use $`\ell^{O_{a,w,d,h}(1)}`$ bit time. Thus $`O(m^{2(h+a+7)})`$ covers these trials, including unsuccessful ones. Enumerate and store the entire inner modulus list once, with $`O(Q^{3/2}t^2)`$ bit time for binary long division through half degree. It can be replayed in nested loops over the three layers with separate tapes. A rewind costs at most the length just scanned, within the loop cost.
2. For each shared seed and all arities one through $h$, enumerate **every** condenser and projection index in [the shared-seed construction](palette.md#reading-a-successful-choice-from-one-shared-seed). There are $`m^{o(1)}`$ colors in total. Evaluation uses polynomial arithmetic, repeated squaring, binary elimination on basis images and inversion for good seeds, including the prescribed replacement for bad ones. A color and its evaluation at a position require only $`\ell^{O_{a,w,d,h}(1)}`$ bits of work. This includes long but fixed exponents in the slot lines. No search over measures, certificates, packing orders or successful tuples is performed.
3. A bound of $`O(m^8+N't^2)`$ per print covers even recomputing these color data, producing all three binary recurrences, enumerating anchor ranges, block identifiers, levels and the full ordered list of records. For instance use at most $m$ colors, store their actions on $m$ positions, and scan the tables for each query. For each center check at most $z$ slopes on at most $z$ indices to find a legal replacement, using its block formula. One may enumerate all words to identify main blocks, sort by repeated scans and attach levels, and scan again for every ownership query. Tables of at most $`O(m^2)`$ short entries and $`O(m^3)`$ such scans suffice, with polynomial factors in $`\ell`$. Truth translation, counters and core copying fit this bound plus the output length. Field and seed choices are deterministic, with all seeds printed.

Including calls to a proposed local bit computation on every product, a single all-input bound is therefore

```math
O_{a,w,d,h}\big((N+1)^4 +m^{2(h+a+7)}+Q^{3/2}t^2
       +J(m^8+N't^2+N_m+T_0(N_m))\big).
```

Omit $`T_0`$ for printing alone. The displayed trial bound is deliberately loose. The additive exponent result concerns **copies**. Time is polynomial for the fixed arity and any single polynomial bit clock $`T_0`$, including inputs of mixed label. The proof needs neither a uniform onset known from the error rate alone nor any length-dependent advice.

## Conditional use

A mutual edge requires both proposals. The normalization preserves every legal label, with mutual first step at the distinguished zero. Since the only [background edge](records.md#decisions-at-each-slot) is its zero loop, the product has exactly the core edges on suffix zero and only isolated vertices elsewhere. This preserves the label set on all components. For every side input the answer is the same on the full list. If one deterministic computation with the indicated clock has the required promised error fraction on the schedule and the positive certificates at all normalized side cores, the [clean fraction](transfer.md) makes the majority of those calls a uniform separator of the canonical pair. Conversely the [inherited comparison](../bit-canonical-padding/canonical.md#quantifiers-and-converse) from exact canonical separation gives empty errors. The clock alone does not establish the two error hypotheses.
