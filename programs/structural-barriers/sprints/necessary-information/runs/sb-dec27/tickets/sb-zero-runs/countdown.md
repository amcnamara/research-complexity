# A variable stopping point inside the row scan

**Strict extension on the given source and layout.** There are linear sources for which both tests from [the preceding ticket](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/transfer.md) fail and the [gap equations](groups.md#five-equations-for-preserving-the-source-word) hold. A new reader can use the actual source transitions, writes and states throughout a long run of zeros. Its real and virtual input consumption can be separated by a linear distance in slots. It never needs to reproduce the old sequence of insertion decisions.

## First control

In the [quadratic example](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/cost.md#linear-implementations), selection of the first unchanged row in group zero makes all remaining row bits zero on an accepting word. The source checks $`8N`$ of them, where $`N=m/2-1`$. There are $`4N`$ live row bits left. The permutations of the later groups do not change either number.

At entry to the countdown take a single out-and-back walk on a prepared strip of $`4N`$ marks, consuming one required real zero per mark. Its departure is at the fixed countdown base on this branch. An end flag immediately after the marks suffices. The outward and return trips cost $`8N+2`$ moves, with the source paused and its track intact. Then present **only virtual zeros** until the source exits its countdown. In particular one does not have to count to $`8N`$ in the wrapper. Continue taking the signed column pairs and supply the saved parity at the synthetic payload pivot and zero elsewhere. Ordinary input errors reject. Other source branches have the original group labels on the scanning cells and can use the literal feed.

An even cheaper choice for this particular order checks a real zero every second virtual countdown request, using one bit of phase. Either choice changes the correspondence inside a single gap. The number of checked zeros between the row and column hits remains correct. A malformed run with a one there fails the check. The old lower bound required the actual retain-or-insert bit at each original request. Neither choice makes those decisions.

## Endpoints that depend on the hit

The next version drops the constant ratio between the two residual lengths. Use exactly the [two tables](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/cost.md#two-tables-and-the-order) and parameters of that example. On the first half of rows the first data bit switches between parity of the remaining digits and its opposite. The other data vanish there. On the second half the first data bit vanishes, a second data bit stores an arbitrary fixed string on the quarter starting with $`10`$ plus two ones in the last quarter, and the padding columns are distinct singleton indicators elsewhere in the last quarter. Include the named digits and zero. The other-column supports have the required distinctness eventually. Fixing a pattern involving the first data bit through order $`a-1`$ leaves a parity digit free on the first half. Thus the tables match at the requested order, including flipped versions, and satisfy the other observations by the same hidden-toggle, signed-balance and recovery arguments. The first half is $C$, the second $U$.

Order the rows starting with $`m/2`$ and zero. On the remaining $`2N`$ positions let $H$ be **any** string with $N$ ones and $N$ zeros. A one means the next unused row of $U$ and a zero the next unused row of $C$, in increasing order within each class. Write $`h_q`$ for this class bit over the full row order including the two initial rows, indexed by $`0\le q\lt m`$. A row is represented by its four slots in order, each signed front bit immediately followed by its matching mirror, sign zero first. After all rows put the column slots in the same paired convention, then the payload.

### A single fixed source control

Use one strip cell per physical row, marked with its class bit and stored second data bit. The following procedures implement a linear source.

1. Scan the row cells, taking four slots at each, until the first hit. Require copy equality and at most one active sign. Reject if there is no hit. Finish that row, retaining the sign, class and second data bit. Mark the cell of the hit. Call its index $q$ in the analysis.
2. While the input is paused obtain the physical index and the number of previous rows of its class. Use $G$ regions, with $G$ the first power of two at least $a$, each of length $`b=m/G`$ in row cells. Print in each header the high digits of the physical indices and the two previous class totals, excluding that region. In the hit region count all preceding cells and, separately, preceding cells of the selected class. In each case keep every second mark and record the old parity on each of $`\log_2 b`$ rounds. The two counts are less than $b$. Add the printed totals to recover the two global numbers. The selected class rank, starting at zero, gives the last $`a-1`$ address digits. The class bit supplies the first digit.
3. In a local directory compute and store the binary count
```math
D(q)=4(m-1-q).
```
Use the marked highest one and the low-end return convention of the [original counter](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/cost.md#linear-implementations). Represent zero by a mark at the base. Read one required zero per decrement until empty. The resulting state and tape, including the chosen row's saved data, determine the continuation.
4. Read the column pairs in the local directory, checking exact copies and one hit. Use the recovered digits, the parity rule, the second bit and the singleton list to get the source entry. On a full sweep use one payload slot per row cell. Check parity, both signs and the final marker. Reject premature or extra input.

All endpoint tests use flags. Binary arithmetic and lookups within a directory take $`\mathrm{poly}(a)`$ movement, and all directories together occupy $`G\,\mathrm{poly}(a)=o(m)`$ cells. Regional halving takes $`O(b\log b)=O(m)`$. The total movement of decrements is $`O(D(q))`$ because the sum of trailing zero counts through a positive integer $d$ is $`\sum_{j\ge1}\lfloor d/2^j\rfloor\le d`$. These are upper bounds through halt even on a bad word.

### Feeding that source

Use the parent layout for the target. On the unchanged branch simulate the scan up to the first hit by taking the slots of $U$ and inserting zero for $C$. Grouping starts just after the last slot of the selected row. The head can still be at that cell by arranging the fourth request to finish on a stay. All remaining source row slots must be zero. The number of **real** row slots left is
```math
R(q)=4\sum_{i=q+1}^{m-1}h_i . \qquad (3)
```

Mark the departure cell on an extra track and move right to the row-strip end, skipping directories. At each subsequent row cell of $U$ check four real zeros. Return to the mark, with no input advances on the return. The class bits are in the preparation. This walk costs at most twice the full prepared strip length including headers and directories, and uses each directional edge at most once. There is no numerical $q$ or $`R(q)`$ in the feeding control. If the last row is selected, even the first stop test works with zero following row cells.

Resume the source's own address recovery and countdown. During the countdown supply zero at each request without touching the real suffix. The phase of the source control gives its exit. No transfer of the stored binary index over a long distance is needed. The next real bit, which may already be visible but has not been used, is the first column slot. Handle columns, synthetic payload and marker as in the first control. Any cached bit is kept through the source's pauses. Terminal-marker supply is a live take.

For a compatible positive, (3) checks exactly the zeros after the two row hits and the rest of the selected pair of signs, before the first column hit. Earlier takes and later takes are literal. All five gap counts agree. For incompatible sparse positives a changed-row hit is impossible since its slots are inserted zeros, as is an incorrect payload since every payload bit is prescribed. Thus the exclusion test holds. In particular a real mirror fault cannot be removed by the change of timing. The finite input and stationary guards of [the criterion](groups.md#how-the-source-is-fed) apply. One fixed control works for all $H$.

**Using motion that is already present.** If the source passes over those cells and back while the virtual input is paused after the hit, check the four zeros on its outward transitions instead. For instance the source may clear the remaining scratch area by a sweep to the strip end and back before computing the two ranks. That source variant has the same linear bound. No wrapper moves are needed for (3) in this variant. Having only the original source's narrow countdown is also sufficient, using the paid excursion above.

**Replacing the countdown.** On this specific source its only effects on success are the cleared value, base mark, final phase and position. One can set the local counter to its empty configuration and continue after the check of (3). This saves the decrements. The transfer argument above deliberately follows all of them and so preserves intermediate writes too. Such a shortcut for a different source needs a proof of its exit configuration.

## Why the old conditions fail on this implementation

Put $`s=\lfloor N/2\rfloor`$. Use strings $H$ starting with $s$ ones followed by $s$ zeros. For the rest choose $`N-s`$ successive pairs independently as $`10`$ or $`01`$. The old half-rate trick now fails. When the last row of the initial block of $s$ ones is selected, the remaining physical rows number $`2N-s`$, of which $`N-s`$ are live. Thus $`D(q)/2-R(q)=2s`$. An error of that many real positions can cross a selector hit. The marked walk still realizes (3).

The layout starts with a live row and places all payload slots last. It cannot start with a deleted prefix containing a payload slot followed by repetitions of a fixed pattern.

For the other test, take row $`m/2`$, zero column, zero signs and zero payload. This positive has four ones. During the $`8N`$ virtual row requests following the first two rows the source remains at its small counter in a work interval of $`O(a)`$ cells. If a local label were available for every one of those requests, recording one bit for take versus insert on each would emit four copies of each bit of $H$ there. One may even give the recorder the actual sparse source word as input.

Apply the [two-boundary count](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/cost.md#counting-what-can-be-emitted-locally) with the same $N$. It bounds **action strings** obtainable in such a small interval. Nothing in the count uses the order of the four-slot rows in a group. For $Q$ states, $`g\ge2`$ work symbols and binary logs, set
```math
b_0=\left\lfloor\frac{N}{128\log g}\right\rfloor,\qquad
r=\left\lfloor\frac{N}{256\log(2Q)}\right\rfloor .
```
Fewer than $`b_0r`$ moves give two enclosing cuts with fewer than $r$ crossings in total. At most $`4b_0+1`$ interior cells and $`(r+1)(2Q)^r\binom{n+r}r`$ possible return lists suffice along with the boundaries, initial state, sparse input and its cursor. Return positions in the input are nondecreasing. These data determine the emitted string by interior simulation. Including all controls with $`Q,g\le a`$ gives fewer than $`2^{N/8}`$ possibilities eventually as in the cited estimate. Initial work contents at the first emission are arbitrary.

Here $`2^{N-s}`$ distinct strings of actions are needed across the family. Choose $H$ outside the counted set at each sufficiently large size. Every fixed control eventually belongs to the union, so recovering the labels at the old requests takes $`\Omega(m^2)`$ moves for that sequence. In particular the previous local test cannot hold for this source, even with finite auxiliary tracks. The grouped reader keeps linear movement for **all** the strings, including the selected ones.

This separation concerns a property of the supplied source and layout. It gives no lower bound on a different converter or on the best implementation for these tables. Both have linear optima by the constructions and the usual wrong-length argument.
