# Matching delayed time on the same source

**PREFIX · sharpness control for [the full-seed lower bound](windows.md).** With a linear prefix, $`\Theta(NH)`$ is the sharp order of subsequent time forced on this source, $`H=tq`$. The lower bound is the candidate on typical seeds. The construction here works on **every** seed, with either final bit. It leaves all inputs outside the tested family to an exact fallback, with no speed claim there. The algorithm uses no support signal. It gives a ceiling on what this fixed law alone can force.

## Parameters and cost of preparing them

Use the same coefficient order, $N,n,S,a,q,t,f,j$ and increasing binary input as in [the aligned windows](windows.md#why-alignment-matters). The control is fixed and has only a separate forward pausable input and one local work head. A constant number of tracks denotes a single fixed product alphabet. Copy all bits in order to successive work cells between delimiter flags. Advance simultaneously, so the work through the penultimate advance is linear. Leave the copied word intact on its track. Charge all computation below **after** the cut through one final verdict, including the last copy step, any scans, all arithmetic and all returns.

* In the common-preparation version, the only extra data needed are $n,S$ and the two binary field moduli, a self-delimited $`O(n)`$-bit header adjacent to the initial head on another track. The model gives this information for free. Reading and using it are charged. No seed, permutation, clock or end position is supplied.
* From blank, count $n$ after the copy by repeated sweeps retaining every other live position until one remains. Keep a unary sweep count by the starting delimiter. This uses $`O(Nn)`$ steps, including returns and checking the length. For example, $`S=n^2`$ or $`S=\lfloor N^\mu\rfloor`$ for a fixed rational $`0\lt\mu\lt1`$ can be computed in polynomial time in $n$ by ordinary integer arithmetic, using an integer root for the latter. Likewise compute the integer cube-root floor and the two rounded powers of two in the source. For a uniform instance of the fixed source take the first monic irreducible at each width in a fixed order, in a polynomial basis. Trial division at width $d$ through degree $`\lfloor d/2\rfloor`$ over all candidates costs $`2^{3d/2}`$ times a polynomial in $n$ even on the work tape. For both $`d=f,j`$ we have $`d\le n/3+O(\log n)`$ from the formulas and $`S\le N`$. This setup is $o(N)$. Arbitrary unsupplied nonuniform choices of moduli or threshold are outside this blank-start guarantee. Any finitely many exceptional small lengths can go to the fallback.

Both cases fit $`O(NH)`$ since $`H\ge n`$ eventually. The primary upper bound for any fixed choice of moduli uses the first convention. The uniform version fixes its convention before choosing a decider, just as in the lower bound.

## A check that skips exactly one comparison

An aligned window $v$ consists of $q$ complete rows, one chunk per row, with $t$ columns indexed by $`c=(x,y)`$. Write $s$ for the $j$ low bits of the high address, so the high address is $`vq+s`$. Index windows from zero to $`R-1`$, where $`R=N/H`$. The fixed-column map from high addresses to output labels is binary linear. Write it as $`L_c`$. Since the row bits are added to the inner constant, define

```math
d_v(c)=L_c(vq),\qquad
B_v(s,c)=U_{c,s\oplus d_v(c)} .
```

Here $U$ denotes a seed array and $B$ a generated word. The same seed is used throughout. For a candidate array of input bits, check equality of each right row with the corresponding left row between adjacent windows according to

```math
B_{v+1}(s,c)=B_v(s\oplus\Delta_v(c),c),\qquad
\Delta_v(c)=L_c((v\oplus(v+1))q).
\qquad (9)
```

Omit only the comparison whose **right bit is the very last position**. Each column in each window is bijectively labelled by the seed indices for that column. Assign a seed using the first window. Induction over windows using (9) then determines every later position except the last. The omitted bit has no outgoing comparison. Conversely any generated word with that last bit arbitrarily set passes. Thus this test characterizes exactly the source and its last-bit flips. Both are MCSP YES by the [gate and kernel calculation](result.md#source-continuations-and-timing-of-the-signal) and the [threshold check](windows.md#threshold-check-with-the-same-formulas). On a failure retain the original word for a total exact decision, which exists since the gate catalogue is finite. No other acceptance rule is used.

## Single-head schedule

Mark window boundaries on one sweep with a moving $`O(\log H)`$-bit register. Process overlapping pairs in order, walking back one window between pairs. Each time copy just those $`2H`$ cells to a scratch track on the same sites, carrying a flag with the final bit. Preserve the initial copy for the next pair and for fallback. The following three charges include the head repositioning.

1. **Parameters.** Keep the window number in a binary register of at most $n$ digits. It and the header can be shifted one site by a full local sweep of $`O(n)`$ cells. Move them only $`O(H)`$ sites per pair and park them during the sorting sweeps. Before incrementing, count low trailing ones of $v$ and set $`\rho_v`$ to one plus that count. These tasks and preparing the small local registers fit $`O(nH+n^2)`$ per pair. All moves have a literal one-site implementation by carrying a symbol in the finite control to shift a register on its own track.
2. **Transpose the scratch pair.** Treat it as $`2q`$ rows of $t$ columns. Recursively separate columns by their most significant remaining bit. A segment of length $`m=2qr`$ at a level has $`2q`$ rows of $r$ remaining columns. Mark a bit on the latter half of each row with a moving register counting modulo $r$. Stably partition the segment by that bit. Repeatedly sweep swapping adjacent inverted bit pairs, taking the payload and final flag along and returning after each sweep. Each comparison takes bounded steps. A pass with no exchange ends this segment. At most $m$ passes suffice, since each pass places the largest remaining entry of the unsorted prefix at its end. This costs $`O(m^2)`$ including returns. Neither the register nor a column number travels on the individual swaps.

   Split at the resulting bit boundary. Each child has $`2q`$ rows of $`r/2`$ columns, still in row order. Process a whole level by scanning its segments in order, using distinct old and new boundary tracks, so no recursive stack is required. Generating tags and delimiters and moving the small parameters during the scans costs $`O(H\,\mathrm{poly}(\log H))`$ over all levels. The sums of squared lengths are bounded by $`\sum_{i\ge0}(2H)^2/2^i=8H^2`$. At the end each column holds the two adjacent lists of $q$ rows in order.
3. **Compare the columns.** The integer $`v\oplus(v+1)=2^{\rho_v}-1`$. Computing the shift in (9) uses a high-to-low string of $`\rho_v`$ ones followed by $j$ zeros, with high zero coefficients skipped. The field moduli, current column and row counters have width $`O(\log H)`$. Binary polynomial arithmetic by direct products and reduction and both Horner evaluations take a fixed polynomial in $`\rho_v+\log H`$ steps. Keep the necessary small registers on scratch tracks near the active column. For each right bit make a walk from the column start to its left mate and to the right bit and back, counting off the two offsets locally. The logical distance is $`O(q)`$ data sites per bit. Updating and shifting the registers one site at a time costs a fixed polynomial in $`\rho_v+\log H`$ per data site. The left-to-right column scan and these comparisons therefore cost at most $`O(tq^2(\rho_v+\log H)^p)`$ per pair for some fixed integer $p$.

For the last charge the fraction of indices with $`\rho_v=r`$ among all $R$ window numbers is at most $`2^{-r}`$ for $`0\le v\lt R-1`$. In fact there are $`R/2^r`$ at every $`1\le r\le\log R`$. Thus each fixed moment of $`\rho_v`$ contributes $`O(R)`$ in total. Also $`t\ge q^2`$ eventually since $`f\ge j`$, so $`t\ge H^{2/3}`$. Consequently the total comparison cost is

```math
O\left(Rtq^2(1+\log H)^p\right)
 = O(RH^2)=O(NH).
```

This also covers all parameter and transpose work. The scratch registers have at most polynomial in $n$ extent, even for the longest carry. On this family the entire work span is $`O(N)`$, so there are only $`O(N)`$ distinct edited sites through halt. Repeated changes and movements are included in the time bound. No bound of order $N$ on the number of edit events is needed.

## Tests and decision

[Pairs.lean](Pairs.lean) proves `PrefixPairs.exactTest` for arbitrary column bijections with a specified set of entries retained in the last window. It reports only `propext` and `Quot.sound`. Run `python3 -B formal.py` with the [pinned dependencies](checks.md#formal-coverage). The field maps, time and physical implementation are hand arguments.

Run `python3 -B pairs.py`. On the two-window binary-field control, the exact membership comparison agrees on all 65,536 words, of which 512 pass. Omitting the wrong last-window edge gives 256 false positives and 256 false negatives relative to this **test family**. Two larger checks compare 261,888 and 28,672 edges independently against direct field labels, including carries of length ten. The adjacent partitions are performed explicitly with order tags for validation. These experiments cover the combinatorial schedule and index formulas, without simulating every machine transition.

The [earlier transposed scratch schedule](../../../../../one-tape-time/runs/tape-dec27/tickets/tape-online-guess/certificate.md#fewer-guesses-by-reusing-a-window) at `9f814dc3f063a1f6458d956d43d600802e3c95fe` uses ordered guesses tied by an equality query. Here adjacent exchanges on the actual copy pay the quadratic cost per pair. This decides the post-copy scale for this law. It does not price all YES words, bound the fallback, require a NO answer on either sampled continuation or give a fast deterministic verifier for general MCSP.
