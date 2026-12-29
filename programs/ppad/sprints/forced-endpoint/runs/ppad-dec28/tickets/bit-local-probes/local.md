# Linear probes preserve every generated gate value

**Candidate for [circuit](../../../../../../OBLIGATIONS.md).** The quadratic lower bound on a common set of probe addresses does not hold per output. Write $`m=2^w\ge4`$ and $`N=2w+1+2m(2w+6)`$ for the coordinate count and printed length. A single uniform rule uses at most

```math
\max_{x\in D}|B_x|\le 18m+2 \qquad (1)
```

**other** rows per output, fixed before seeing either operand. One set works for both AND and OR and both operands. It exactly reproduces the [earlier gate law](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/law.md) on all generated traces. The saving comes from checking the entries requested by the current print and maintaining a representation invariant on reachable states.

## Domain and comparison

Use the full [forced-colour promise](../../../../../../CONTROL.md) at locality two. The ordered print has the fixed header of $w$ ones, a zero and the $w$ bits of $`m-1`$. List successor and then predecessor records for $`V=\{0,\ldots,m-1\}`$. Each record has two arity bits, two ordered $w$-bit name fields and four truth bits, with zero padding. A permutation fixing colour zero acts simultaneously on the two lists and on the values of all used names. Move each output record and re-encode its named coordinates. Do not permute truth-table slots. This simultaneously conjugates the two proposals, preserving the source, mutual edges, endpoints, both colours and mixed inputs.

Let $D$ be the promised prints. Use all Boolean columns on $D$. The gate law commutes with the induced action $`(\pi a)(x)=a(\pi^{-1}x)`$ on arbitrary columns, even though the list of raw bit columns need not be closed under transport. Constants and raw bits are exact, as is NOT. A local error means a gate's new column differs on a row from the ordinary operation on its approximate parents there. A hit means at least one local error.

Charge every physical AND, OR and NOT once with unrestricted sharing, free terminals, free fan-out and no answer obligation on mixed inputs. Let $`C_N`$ minimize ordinary exact separator cost over completions. For $`H_N`$, one rooted DAG must work on every promised row in every topological order. Freeze each gate in order to its approximate value, evaluating the other gates exactly. If the final root is wrong, some step must have changed the root from right to wrong.

With the rule below, every row admits a hit using at most $`18m+1=o(N)`$ gates. Every binary application errs somewhere. Any DAG of size $s$ hits at most

```math
4m^2+18m+3+\left\lfloor \frac{s}{m+1}\right\rfloor \qquad (2)
```

rows. Thus every sublinear circuit hits only polynomially many rows. At these same lengths,

```math
(2-o(1))N\le H_N\le C_N\le (10+o(1)) H_N.
\qquad (3)
```

Also $`C_{N_0}\le H_N`$ for the smaller length with $`m=8m_0`$ and sufficiently large powers of two $`m_0`$. These are transfers of the earlier estimates. The operation is label-independent, and its equality on generated columns will imply equality of the entire directed cost even for arbitrary relabellings of $D$.

## What is stored

Use exactly the [probe prints and field order](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/law.md#a-set-of-probes-closed-under-all-renamings) of the earlier rule. All probes are genuine one-edge prints with nullary zero predecessors. Their address set $T$ has $`4m^2+18m+3`$ elements. They are additional **rows** of the existing domain. There are no reserved input positions.

* Three fixed probes read $010$ for a positive state. No terminal or its complement has this pattern, since the first change of probe alters only the colour successor and the second alters only the remaining successor records. A fourth fixed probe is always flipped at binary gates.
* The $`m-1`$ token probes $`t_i`$ have constant successor $`e_i`$ for $`i\ne0`$. An operand selects $i$ if just that probe reads one, and selects zero otherwise. The raw first truth entry of successor record $i$ selects $i$.
* At every coordinate there are five status bits and twelve data bits for the arities and truth tables of the two records. Four binary relations $`R_h(i,j)`$, each with one probe per pair, hold the four named slots. A written name has exactly one selected entry $j$ in its row of the relation, including when writing a padded zero. An unwritten field has all zeros.

Each coordinate has sixteen fields in successor then predecessor order. Each record consists of two individual arity bits, two whole names and four individual table bits. Status zero means untouched, $`1,\ldots,16`$ specify the next field to fill, $17$ means fully written and $18$ means marked. At most one coordinate may be pending. Until all are full there are no marks. Only the coordinate token, operation and statuses affect the next instruction.

## Which addresses are read

Let $`A`$ be the three recognition and $`m-1`$ token probes. For $`x\notin T`$ write $`a_h(i,x)`$ for the requested name in field $h$ at coordinate $i$, including zero for any unused slot. Let $`D_1`$ be the $`12m`$ data probes. Let $`U`$ be all $`5m`$ status probes and $`U_2`$ the single bit of weight two at each coordinate.

| Output $x$ | Other probes allowed on each operand |
|---|---|
| Recognition, flip or token probe | None |
| Status, data or relation probe | $`(A\cup U)\setminus\{x\}`$ |
| Outside $T$ | $`A\cup U_2\cup D_1\cup\{R_h(i,a_h(i,x)): i\in V,\ 1\le h\le4\}`$ |

In the last line a relation symbol denotes its probe address. These sets have size at most zero, $`6m+2`$ and $`18m+2`$, respectively. In addition the local row $x$ is always available. The sets are fixed independently of the gate history and transform by $`B_{\pi x}=\pi B_x`$. One can prefetch every indicated bit on both operands. Reading the requested print and constructing the addresses are work for the gate law. Even generating and comparing the complete dictionary to identify $x$ costs only $`O(m^2 N)`$ elementary bit work, including constructing all the names of those **potential** probes. This requires no access to columns. Printing the selected addresses costs $`O(mN)`$ and at most $`2(18m+3)`$ operand-bit lookups suffice by printed address. No circuit is supplied an address-selection oracle.

## A total operation using those addresses

For the two binary operations apply the following symmetric rule. The recognition output is always $010$, the token outputs are zero, and the fourth fixed probe complements the ordinary operation. Call an operand positive if the three recognition bits are $010$. When there is exactly one positive input, take the token from the other operand.

**Within the status, data and relation layers.** If there is no unique positive input or if its statuses violate the stated phase conditions or range, reset to the empty state. Otherwise use the earlier status transition. Advance the pending coordinate by writing its next field, using the token for names and the operation bit for data, zero for AND and one for OR. With no pending coordinate, start the selected coordinate if untouched. Once all coordinates are full, mark the selected one if unmarked. Reset on disallowed steps. Reset sets every layer bit to zero. For a legal step, write status bits according to the transition. Copy every unchanged data or relation bit from the positive input at the current row. For a relation write at $`(h,i)`$, the output cell indexed by $j$ is one exactly when $j$ is the selected token. No other cell of that relation is needed.

**Outside the dictionary.** Start with the ordinary binary operation at $x$. Flip only when there is a unique positive input and the following tests of that input all pass, for selected coordinate $i$.

1. Its bit of weight two in the status is zero at $i$ and one at every other coordinate.
2. Its twelve data bits per coordinate match $x$.
3. Every requested relation cell in the last line of the table reads one.

These instructions define an operation on arbitrary operands, with no validation of entire relations. A column with several ones in a written name can pass a test that the earlier law would reject. The test on these columns also commutes with renaming. The operation uses only unary and binary relations moved with the coordinates, pointwise updates, equality, counts of set bits and selection of a unique token with fixed default zero. Even the requested padded zero remains fixed. No numerical ordering is used to break ties.

## Why the ordinary and directed costs transfer

Induct in any topological order on the original DAG. Every terminal and either sign of it fail positive recognition. Every earlier binary gate has written a well-formed positive state with each written name represented by a unique one. A chain of NOTs either restores the original state or complements the recognition bits to $101$. Thus a recognized operand at the next binary gate is a genuine state. Its local updates, including resets, write the same well-formed state as the earlier law. This proves the invariant without charging or trusting redundant witnesses. Neither free fan-out nor repeated parents introduce a second state.

A final mark in the earlier law is possible exactly when the selected coordinate has status $17$ and all others have status $18$. In a filling state at most one coordinate can have its weight-two bit set, since untouched and complete unmarked statuses have that bit zero. The new test requires $`m-1\ge 2`$ set bits. In the marking phase each status is $17$ or $18$, so the single bit distinguishes them. A final mark never changes data. With a unique one in every written relation row, reading the indicated cell is equivalent to equality of the whole name. This proves equality also on every outside row. Exact NOT completes the induction.

Consequently every gate has the **same** local error set as in the earlier rule. All root sequences agree at every cut since they freeze identical gate values. The [individual generators and physical count](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/law.md#individual-versus-simultaneous-errors) prove (2). In particular an outside hit requires the complete word to be carried with every mark count from zero through $m$. Each physical gate carries at most one such pair of word and count. The [same-length correction and lower bound](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/cost.md) give (3), and the [hardwired projections](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/law.md#transfer-to-a-smaller-print) give the smaller-length inequality. None of these comparisons supplies a superpolynomial lower bound on the forced labels.

## Nearly exact price for reproducing these traces

For an equivariant operation that agrees at every gate of every generated circuit with the earlier rule, even if using other probe prints, the maximum number of other addresses is at least $`18m-1`$ per operand in the fixed-set convention of (1). This sharper constant requires trace equality.

Use the fully symmetric blue print $x$ with nullary zero predecessor and constant successor zero on colour and one everywhere else. It is outside $T$. Consider a final AND, with the prepared state on the left. Any record data can be prepared, including syntactically invalid data. Start with $`0\land0`$. Use AND with the raw token for each nonzero coordinate choice or name, AND with zero for zero and for data zeros, and OR with zero for data ones. The ordinary value stays zero everywhere outside $T$ throughout filling and any subsequent marks made by AND. To prepare any specified nonempty proper subset of marks containing a noncolour $k$, mark $k$ last with OR using its raw token. Use AND for all the preceding marks. At the end of this preparation the outside column is just that raw token and the fourth fixed probe is zero, because every noncolour raw token equals one at that probe. This normalizes all bits other than the status and data layers when comparing preparations using the same $k$.

* Choose a noncolour $i$ as final token and prepare all marks except $i$ with record data exactly $x$. Changing just one data bit in the preparation reverses the final flip test at $x$ without changing the ordinary inputs there. This forces all $`12m`$ data probes. Changing one written name, including a padded name, changes only cells in that relation row. Thus at least one probe in each of $`4m`$ disjoint relation rows is forced.
* For each coordinate $j$, choose distinct noncolour $i,k$ avoiding $j$. Prepare all marks except $i$, or all marks except $i,j$, with $k$ marked last in both. With $i$ the final token, the two outputs differ at $x$, forcing at least one of the status bits at $j$. This adds $m$ disjoint requirements.
* All the probes counted so far see the same value across the raw noncolour tokens, since their noncolour successor truth entries at zero are uniform. To distinguish two distinct noncolour tokens as the right operand, use the same left state missing just the first of their two marks. The ordinary local inputs are identical, and only that first token triggers a flip. The local row $x$ cannot distinguish the tokens either. Thus at least one essential probe must have a nonconstant pattern of first noncolour truth entries. The essential addresses at $x$ are invariant under all noncolour permutations, by equivariance on arbitrary columns. Indeed changing an operand at a single essential address and transporting the example proves essentiality of every translate. If no such address were essential one could change the differing bits one by one without changing the output. The orbit of a nonconstant pattern has at least $`m-1`$ members by the binomial coefficient bound. These are additional addresses. By commutativity, or by exchanging the two operands in the test circuits, the same requirements hold with the inputs reversed.

Adding gives $`12m+4m+m+(m-1)=18m-1`$. This proof charges the union of possible reads at the fixed output, even if the law sometimes skips an address. It assumes agreement on real generated gates only. It does not require reproducing the earlier operation on malformed operands.

## Formal check

[LastWrite.lean](LastWrite.lean) proves the single-bit status criterion and its conjunction with the projected relation test under the phase and single-value hypotheses. Run from the repository root.

```sh
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-probes
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/LastWrite.lean"
```

Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for `mark` and `lastWrite`. The construction, reachability invariant, induction over circuits, address counts and comparison with earlier costs are hand arguments.
