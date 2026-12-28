# Two fixed tables at the specified deadline

DECIDE · [Promise and total statements](selection.md#quantifiers) · [Timing arithmetic](Budget.lean)

Use $`N(r)=2^{\lceil\log_2(r+1)\rceil}`$ and $`H(r)=16N(r)`$. The constructions below concern which populations a fixed CLOCK table can describe. All transition counts are for one legal path. No deterministic selection or search for such a path is part of these constructions.

## A dense control

For $`r\ge1`$ write $`r=2^s+m`$, $`0\le m\lt2^s`$. There is a fixed deterministic CLOCK table $D$ accepting exactly when the first $s$ bits of the word interpreted **least significant bit first** have value less than $m$. Hence

```math
 p_D(2^s+m)=m/2^s. \qquad (1)
```

The remaining bits are arbitrary. Reject the empty word. The following ledger fits even after an initial pass costing up to $`3(r+1)`$ that restores the input and heads.

1. Use one setup transition to mark the origin of the input and the origin of a binary counter tape. Marked versions keep the underlying symbols. Count the input bits from left to right, starting with an empty counter, low digit at zero. An increment past $a$ trailing ones takes at most $`2a+2`$ transitions. Flip the ones to zeros moving right, write one at the first zero or blank, return left to the origin and advance the input on finishing. Keep all digits through the highest one explicit. Summed over $r$ increments the number of carries is $`\sum_{i\ge1}\lfloor r/2^i\rfloor\le r`$, giving at most $`4r`$ ticks.
2. Detect the first blank and rewind the input to its tagged origin in at most $`r+2`$ ticks. On a simultaneous scan of counter digits and input bits, retain the comparison after each successive digit and the preceding comparison. A more significant unequal pair overrides earlier digits. At the counter blank use the **preceding** comparison, discarding exactly the top digit of $r$ and its paired input bit. This costs $`s+2\le r+1`$ ticks including the final decision. For $s=0$ the retained empty comparison is equality.

This totals at most $`6r+4`$ ticks, and $`3(r+1)+6r+4\le H(r)`$. For every open subinterval of the unit interval, every sufficiently fine grid in (1) hits it even using **only odd** $m$. Thus all of $`[0,1]`$ consists of subsequential limits, also along odd lengths. This example itself has a cheap unary separator by binary length arithmetic.

## Two ways to include the original table

Fix a valid source $e$. Use one of the following constructions. Write $`R=r+1`$, $`N=N(r)`$, $`r\ge1`$, with new input length

```math
 L=64R+M . \qquad (2)
```

* **Embedding.** Set $M=0$. On these lengths use the first $r$ bits for a copy of $e$ with its original deadline $`H(r)`$. On other lengths run $D$ on the full word. The new table $`E_e`$ has $`p_{E_e}(64(r+1))=p_e(r)`$. Its behavior at odd lengths is exactly (1).
* **Threshold.** Fix $`M\ge1`$ and $`1\le h\le M`$. Reject off (2). At (2) take the first $`r+M-1`$ bits as $y$, the next $r$ as $x$ and ignore the remaining bits. Form the $M$ words
```math
 w_j[a]=x[a]\mathbin{\oplus}y[j+a],\qquad 0\le j\lt M,\quad 0\le a\lt r .
 \qquad (3)
```
Accept when at least $h$ **indices** have a legal accepting source path within $`H(r)`$. Different indices may carry equal words. This gives the same fraction at (2) as the [original window test](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit) at length $`2r+M-1`$ for the corresponding threshold. The coordinate order is immaterial under the uniform distribution. Every seed has the same number of completions by unused bits.

The extra space in (2) permits a direct timing proof with an absolute slope, independent of the source, number of samples and threshold. The size of the **fixed** table is unrestricted. This suffices for separate procedures. No claim about efficiently compiling a moving table is needed.

### Joint transition costs

**Read the length.** In one pass with a finite counter skip $`64+M`$ bits and issue one tally mark per subsequent complete block of 64. Detect an incomplete initial part, a nonzero remainder or no full subsequent block. Restore the original input and return the input and tally heads to their tagged origins. The first scan, reading the blank, returning and entering the selected phase cost at most $`3(L+1)`$ ticks. A flag can be put on the first bit on the first tick, or the empty case rejected directly. The other heads move in parallel. A nonmatching length now rejects or runs the dense control with its own initially blank counter. A matching length has an explicit tally of $r$.

**Prepare the words.** In the embedding copy the first $r$ letters onto a fresh first tape for the source. In the threshold case buffer the first $`M-1`$ letters in finite control, then use $r$ ticks, one further letter per tick, to write the successive $M$-bit windows of $y$ as single symbols on a fresh tape. Shift the buffer on each tick. The input is now at the first bit of $x$. Return the window head and tally head together, leaving the input stationary. In $r$ ticks write all bits in (3), one simultaneous column per tick, onto separate first tapes for the $M$ copies. Return these heads together. Use the tally to control the return distances, so no tag needs to remain on a source tape. All remaining source tapes are blank. Append a tally mark to make $R$ and restore the tally head. The initial buffer, up to six traversals of $r$ positions and their endpoint ticks fit $`M+12R`$. In detail the traversals write windows, return, write words, return, extend the tally and return, with at most two boundary ticks each. A choice of $h$ indices can be made on entering the next phase.

**Prepare the deadline.** Use unary candidates $`d=1,2,4,\ldots,N`$. Compare each from the origins against the $R$ marks until either tally ends, resetting both heads. This takes at most $`2(d+1)+1`$ ticks. If $d$ is smaller, write twice as many marks on a spare tape at two ticks per old mark, erasing each old mark on its second tick, and return both heads. This costs at most $`4(d+1)+2`$ ticks. Alternate the two tapes. Marked origins may retain their flags on erasure. Including the initial one-mark setup and phase changes, $`10(d+1)`$ ticks per candidate suffice. The sum is at most $`40N`$.

**Count the source steps.** The $N$ marks now allow sixteen ticks per mark with a finite residue and a simultaneous right move after every sixteenth tick. Use one legal source row per active copy per tick. In the threshold case only the $h$ chosen copies are required. Hold a successful copy fixed. Test initial success when leaving preparation and success on a row when taking that row. Enter the accepting halt immediately when all required copies have succeeded. If a required copy blocks before success, the corresponding joint choice cannot accept. At the first blank of the deadline tape there are no further simulation rows. Thus the last permitted source row is included and no later row is allowed. Existence of these joint choices is equivalent to existence of the specified paths, since copies use disjoint tapes and may choose independently.

Combining these charges gives

```math
 3(L+1)+M+12R+40N+16N
 \le 6(L+1)\le H(L).
 \qquad (4)
```

Here $`N\le 2R`$. The constants deliberately allow idle capacity at the outer deadline. The inner cutoff is enforced by the tally.

All buffers, products of control states, subsets of a fixed index set and simultaneous literal scanned tuples range over finite sets. List the corresponding rows explicitly with the original input and blank indices, fresh symbols for tags and tuples, initial state zero and one final accepting state without exits. No simultaneous move can take a head left of zero. For a source row the original boundary rule is inherited. The sizes of these tables may grow very quickly with the fixed parameters. Equation (4) uses the stated joint transition convention throughout.
