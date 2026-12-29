# A full-field test separates recovery from deciding the bit

Use the [same layout and charge](pack.md), with $M$ data pins in $B$ fields and $`D=2^r`$. In particular $`M=N-o(N)`$ and $`D/(\log M)^2\to\infty`$. Take the union of all [original joint signed triples and projections](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/triples.md) and the following new settings. This union is a subdomain of the full unique promise and hence also of the common-colour promise.

For **any** collection of at most $D$ fields from either map, require one exactly when every low digit in every selected field is one. All $M$ digits are independently variable under each setting. In particular a collection may contain both fields in the same row, fields on the two maps at one row and many fields in different rows. The new settings can have arbitrarily many more selected digits than the earlier triples.

## Two steps and a bank of guards

Number the aligned blocks from zero through ten as in [the layout](pack.md). All data records OR their two names. Unselected slots use the two all-zero blocks zero and ten, respectively. Selected first and second slots of $S$ use blocks one and two. Selected first and second slots of $P$ use blocks three and four. Use the same blocks again in as many rows as required. Only the high name bits prescribe the block. The low digits in every slot supply its offset. The order of the names is strict.

Write primes for head coordinates. Use the first bit $c$ and two clock coordinates in the fixed reserve with

```math
t'_1=1,\quad t'_2=t_1,\quad t_1=t'_2,\quad t_2=0,\qquad c'=t_1,\quad c=0 .
```

Thus only steps from zero to one initial clock one, and from one to two initial ones, are possible. At the all-ones offset give both rules in the four test blocks value zero. At every other offset, for the vertex coordinate $w$ there, prescribe

```math
\begin{aligned}
\text{blocks one and two}\colon\quad & w'=1,\quad &w&=t'_2,\\[0pt]
\text{blocks three and four}\colon\quad &w'=t_1,\quad &w&=0.
\end{aligned}
```

On the first step each data proposal is zero. On the second, a proposal is one exactly when a selected name in that record fails the all-ones test.

For each tested map and data row give one guard in block eight. At most $D$ positions are needed. If the data coordinate is $v$, set

```math
\begin{aligned}
S\text{ tested}\colon\quad & g'=g,\quad &g&=v'\land\neg g',\\[0pt]
P\text{ tested}\colon\quad & g'=v\land\neg g,\quad &g&=g'.
\end{aligned}
```

There is just the zero solution when the proposal passes, and no solution when it fails. The two maps at the same data row can use separate guards. All otherwise unused coordinates have zero rules. Each row has at most two arguments, sorted with its truth table, and no data name points to the guards.

At zero all predecessor outputs vanish. On any mutual edge the clock fixes the colour and the four test blocks, then both data proposals are determined, then the guards. When the step is possible every guard and every data bit at both ends is zero. The first step always starts at zero and has a nonzero head of colour zero. Its head is exactly the tail of the second step when that step exists. The second step exists just on the required product and ends with colour one. These are all mutual edges, so there is exactly one nonzero endpoint, with all other vertices isolated.

## Why a small affine readout is expensive

A proposed conversion computes $s$ intermediate bits $`Y_c(x)`$ on the data $x$ and control word $c$, and obtains the answer from those bits and $c$ alone. The decoder can vary with $c$ and gets unlimited work. Require $`s=o(M)`$. For the moment suppose $`Y_c`$ is affine over the binary field on the whole data cube for each product setting. Its linear part may depend on $c$. The circuit realizing it may have **arbitrary nonlinear gates**, arbitrary sharing and a different design at every width.

For any set of at most $D$ data pins choose the product of all fields containing them. Let $I$ include every digit in these fields. Any kernel vector of the linear part of $`Y_c`$ must vanish on $I$. Otherwise translating the all-ones input by that vector changes the required answer without changing the readout. Equivalently, $`Y_c`$ recovers all digits on $I$ even when the remaining digits are unknown. This uses all assignments under one and the same control word. [Incidence.lean](Incidence.lean) proves the corresponding single-target injectivity when the other digits are fixed.

Thus [the recovery bound](cut.md) applies. Counting only gates up to the readout, the cost is at least

```math
3M-4s+u-o(M),
```

where $u$ counts gate inputs supplied directly by control-only producers in the reachable graph. In particular, if each data pin enters only through its own binary gate with a control-only other operand, all those gates must be retained by singleton recovery. Hence $`u\ge M`$ and this version costs at least $`(4-o(1))N`$. A positive constant fraction of such ports suffices for a strict gain over three. This statement allows any amount of subsequent reuse within the readout.

There is a common variant with free bypasses. Suppose the linear mixing matrix after the per-pin masks is **fixed**, and control-dependent offsets at its outputs are free. Permit a raw signed wire for any unmasked position. The columns of the unmasked positions must be independent. A nonzero dependence there would be a kernel vector under every control, and a product testing any affected position rules it out. Thus at most $s$ positions can bypass masking. The same leading coefficient four holds if the other masks are actual binary gates in the input convention above. If the mixer itself can choose different columns with no such input gates, this last bypass argument does not apply. Merely writing down a factorization provides no right to charge for intermediate gates a redesign need never build.

## One physical circuit defeats that conversion

Here is a separator for **the same union** with at most $`3M+o(N)`$ gates. It even uses one gate per input to mask the digit and presents $`o(M)`$ bits to a decoder. Some of those bits are nonlinear.

Injectively assign the $r$ digit positions to distinct cells of a square of side $`q=\lceil\sqrt r\rceil`$. Use the same assignment at every field. Detect $J$ by comparing actual paired records, at the [cost already counted](pack.md#pay-for-the-whole-readout). For large widths, on the original tests $`|J|\le3`$. On the products, already block one depends on every digit because of its exceptional all-ones offset. This is true even when none of its names is chosen. So the controls distinguish the two cases. Select digit positions $J$ on the original tests and all positions on the products.

For each field and digit send **one** bit into both the OR of its row and the XOR of its column,

```math
w_{fj}=[j\text{ selected}]\land\neg x_{fj}.
```

The physical budget for that field is at most $r$ mask gates and $r$ gates for each of the two collections of sums. Each bit is computed once and used twice. Keep the $`2q`$ line results per field, at most $`2Bq=o(M)`$ bits in total.

* On a product, a field word is all ones exactly when all its row ORs vanish. Select the required fields from their high block prefixes and combine. All decoding costs $`O(B(q+\ell-r))=o(N)`$ gates.
* On a triple or a projection, the values in the selected cells are uniquely determined by the line results and $J$. Suppose two assignments differ. Column parity requires an even number of changes in each column. With at most three selected cells there must be exactly two changes, both in one column and in different rows. To keep the two row ORs unchanged each affected row must have an additional unchanged one. One remaining selected cell cannot supply both rows. This contradiction proves injectivity on the selected coordinates.

For the latter decoder, list the row and column indices of the at most three selected positions by the shared mask table. For each field multiplex their line values for $`O(q)`$ gates. Shared flags indicate coincidence of rows or columns. A constant-size Boolean table can check the at most eight assignments against those line values and flags. Recover the selected digits by negating the decoded bits. Then use the [same representative evaluation](pack.md#pay-for-the-whole-readout) for the original path tests. Compute both decoders and select on the control case. Costs after the interface are $`o(N)`$, including case selection, and all data access is via those line results.

With four selected cells this particular decoding argument can already fail. In a two by three rectangle take the two cells of the first column, one additional cell in the first row and one in the second in different columns. Fix both additional cells to one. Changing the first column from both zeros to both ones preserves every line result. For the full products there is no need to distinguish these two assignments. Both fail the product. The [longer-list implementation](pack.md) is separate and uses XOR at both ends.

Consequently the proposed transfer from any separator on this union to an affine masked interface of sublinear width at additive cost $`o(N)`$ fails by a linear amount. So does requiring actual recovery of the selected digits at that interface with the same input gates. The failure persists with complete redesign within the proposed target class. The upper and lower implementations are allowed different gates. No disjoint-label or nonsharing premise has been added to the lower count.

For the **full** unique or common-colour promise the conditional lower bound still applies to implementations satisfying its hypotheses, by restriction. The cheaper nonlinear circuit covers only the displayed union. It supplies no small circuit for all promised inputs. The missing implication would have to force recovery and enough control-only ports in an arbitrary circuit, or count an extra cost even when only a nonlinear yes or no answer survives.

## Finite checks

[products.py](products.py) verifies the actual printed offsets and guard and clock equations after the deterministic substitutions. It checks every subset of up to two fields and the entire eight-digit cube at width 104, giving 6,400 zero and 3,072 one cases. At width 271 with four digits per name it checks 64 all-passing assignments and 544 individual flips in collections of up to sixteen fields. On a four by four array it checks 4,993 assignments to at most three selected cells and a four-cell collision. [Recovery.lean](Recovery.lean) verifies the two-change parity inference, the column and row contradictions, the collision, a product example and the guard identity. The readout, all-width print and cost comparison are mathematical deductions from the stated assumptions.
