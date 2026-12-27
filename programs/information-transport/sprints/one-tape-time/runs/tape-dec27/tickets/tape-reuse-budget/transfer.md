# Which accepted words matter for the guess budget?

Use the [machine, grid and notation](prediction.md). At a fixed header let $`A_b`$ consist of the accepted $`6m`$-bit data before selector vector $`b`$, with $`D(u)`$ in every $`A_b`$. The first test below only uses projected intersections. The second tests an actual circuit catalogue with $`k`$ genuine final entries. Both are structural calculations.

## Two distant selectors

Fix $`0\lt\epsilon\lt1`$ and $`0\lt\delta\lt1/2`$ with $`H_2(\delta)\le\epsilon/2`$. For $`b,b'`$ let $`I`$ be the blocks on which they differ. Let $`Q_I`$ retain **every** $`y`$ array and all five bundle ports on the blocks in $`I`$. Suppose that whenever $`|I|\ge\delta k`$,

```math
\big|Q_I(A_b\cap A_{b'})\big|\le 2^{m+\delta m/4096} . \qquad (8)
```

Then for $`B\le(1-\epsilon)k`$ the mass having an accepting path of at most $`a kp^2`$ moves is at most $`2^{-\epsilon k/2}+2^{-\Omega_\delta(m)}`$ for a sufficiently small machine-dependent $`a\gt0`$ depending also on $`\delta`$. In the exact language the left side of (8) is exactly $`2^m`$. The unprojected intersection has size $`2^{m+2p(k-|I|)}`$. Dropping the untouched $`y`$ arrays from a projection calculation while still taking credit for all $`m`$ seed bits would cost the proof its full cover.

### One offset for the two runs

Fix a seed and one padded binary choice word. Two accepting paths using it on different selectors have the same history through the data. Suppose both cost at most $`a kp^2`$. For a constant $`\rho\le\delta/4096`$ chosen small enough, there is an offset with at most $`\rho m`$ crossings in total. Indeed the mean is at most $`2akp^2/W\le64ga m`$. Use the [records](prediction.md#a-record-for-one-whole-accepting-path) at this common offset for both paths. Put heavy cuts only on blocks in $`I`$ and save a snapshot only once per heavy block. Visits and labels through the data are common. Record the symbols exposed after steps separately for each selector. In particular the exposure after the last data advance can differ.

Count a seed coordinate in a differing block if any of its port labels differs from the label of its $`y`$ copy. Let $`t`$ count all such coordinates. As in (5), in a light differing block each target receives at most four offending shear edges, so the count there is at least $`p/448-r_i`$. In a heavy block it exceeds $`p/2`$. Thus

```math
t\ge |I|p/448-\rho m\ge\delta m/512 .
```

### Mixing both paths

Let $`E`$ be the seeds realizing a fixed joint record. Assign one seed in $`E`$ to every label, including those active only after the common history. Take **the same assignment** on both paths. The [visit induction](prediction.md#what-exact-soundness-forces) works separately for each, using each donor's corresponding completed run. Cumulative guess counts and padded bits give valid choices even after the paths diverge. Their mixed data agree at every position. Hence the Cartesian product of the label restrictions on the retained positions injects into $`Q_I(A_b\cap A_{b'})`$. Complete any hidden positions from the same donors. Distinct projected tuples differ at a retained physical position. Untouched arrays can be correlated with all other labels and with the chosen record.

These restrictions observe each seed coordinate at least once, and $`t`$ of them at least twice. The [double cover bound](../tape-reuse-joint/joint.md#count-coordinates-once-per-label) at `ea0caaf1ab7d77ea19caa073eac872b9ab2ddfa3` gives a product at least $`|E|^2 2^{t-m}`$, by adding the observation of the remaining $`m-t`$ coordinates. Consequently (8) bounds the fraction of all seeds in the record by

```math
|E|/2^m \le 2^{\delta m/8192-t/2} .
```

Snapshots take at most $`t/8`$ bits. For a fixed $`t`$, all other record fields and parameters together cost at most $`2L_M m F(\rho)+O_M(k\log(k+1))`$ bits by the [monotone count](prediction.md#a-simultaneous-seed-bound), including all pairs of selectors, offsets and branch bits. Choose $`\rho`$ so that $`2L_M F(\rho)\lt\delta/8192`$. Union over records and $`t`$ costs at most $`2^{-\Omega_\delta(m)}`$ in seed mass because $`3t/8\ge 3\delta m/4096`$.

Outside this event each padded choice word has cheap selector set of diameter less than $`\delta k`$. Center a ball at any member of each nonempty set and apply the volume bound from (2). This proves the assertion. It is the two-path version of the argument. For the exact language (1) also predicts a center directly from the history without choosing a cheap continuation.

### Two controls on the premise

1. Start with the exact languages. At each $`b`$ add every word whose first $`k`$ bits of the concatenated $`y`$ arrays equal $`b`$ and whose first zeroth port disagrees with its $`y`$ copy. These added sets are disjoint and fail every original selector test. All intersections of distinct selectors stay unchanged. Yet each individual set gains $`2^{6m-k-1}`$ words, large even after projecting to its own checked positions.
2. Retain the exact tests at $`0^k`$ and $`1^k`$, allowing every data word at every other selector. The intersection of **all** selectors is still exactly the original $`2^m`$ common words. A deterministic machine can copy the data sequentially and accept at mixed selectors, falling back to exact checking only at the two extremes. With ordinary counters and format checks this costs $`O(m\,\mathrm{poly}(\log(k+2)))`$ steps on a fraction $`1-2^{1-k}`$ of selectors. A small total intersection alone fails.

## An actual circuit table

Take $`N=2^n`$, $`S\ge n^2`$ integral and $`8S\log_2 S\le N`$. Use increasing binary addresses, free inputs, output choice and fan-out, binary AND and OR and unary NOT. Constants may be charged. Put

```math
\begin{aligned}
L&=\lfloor\log_2 S\rfloor,\quad H=\lceil\log_2 L\rceil,\quad w=2^{3H},\\[0pt]
D_*&=w\left\lfloor S(L-10H)/w\right\rfloor,\quad
k=2^{\lfloor(\log_2 D_*)/3\rfloor},\quad
p=k^2,\quad m=k^3,\quad f=D_*-m .
\end{aligned}
```

Write the full table as $`P_X D b`$ with $`P_X=X0^{N-f-6m-k}`$ for $`f`$-bit $`X`$. No unary header is part of this table. The $`k`$ selector bits are the actual last $`k`$ entries. All words $`P_X D(u)b`$ have circuits of size at most $`S`$ eventually, for every $`X,u,b`$.

Indeed $`D_*/8\lt m\le D_*`$ and $`w`$ divides $`m`$ and $`f`$ eventually. The length condition suffices even when $`m=D_*`$. Use the [slot packing](../tape-reuse-many/base.md#model-and-shared-packing) at `b9d2fe5f28c69d5d9e1bf7d4231366f5570d1cd8` for one virtual word $`Xu`$. Decode fixed ranges and subtract the suffix start in $`O(n)`$ gates. In the data range determine the block by dropping the low $`\log_2 p`$ bits and dividing by six. Subtract the block start, route the final array directly, and divide the bundle offset by five with remainder to get the vertex and port. Shifts, masks and modular additions give the target seed position. These calculations need only $`\mathrm{poly}(L)`$ gates. Hardwire the final $`k`$ values separately with $`O(k)`$ gates by low-bit indicators. The combined routing is $`o(SH/L)`$.

For clarity, decoding the low $`\log_2 w`$ bits of a virtual address gives $`w`$ indicators. Form all subset ORs for groups of up to $`l=L-6H`$ of these indicators. Each row of $`w`$ lookup bits costs at most $`\lceil w/l\rceil-1`$ more ORs. Masks by decoded row number and the final combination cost $`O(w+D_*/w)`$ gates including indicator trees. This gives

```math
D_*/l+2\lceil w/l\rceil 2^l+O(w+D_*/w)+o(SH/L)\le S
```

since $`S-D_*/l\ge4SH/l`$, $`w=\Theta(L^3)`$ and $`2^l\le S/L^6`$. No size shift is needed to pay for the selectors.

### Why this transfer loses the budget distinction

The full log catalogue is at most $`SL+O(S)=D_*+o(m)`$, by listing the reachable cone depth first. For $`j`$ gates, at least $`j-1`$ of at most $`2j`$ predecessor slots discover new gates. At most $`j+1`$ references cost $`\lceil\log_2(S+n+2)\rceil`$ bits each, with $`O(S)`$ more bits for the rest. Sum over disjoint prefixes. Except on $`2^{-\Omega(m)}`$ of uniform $`X`$, the **union** over selectors of data $`D`$ making $`P_XDb`$ a YES table has size at most $`2^{m+m/4096}`$. Indeed each data word contributes at least one distinct full table, and $`f+m=D_*`$.

For any such fixed prefix grant one common prepared configuration. From there require sound acceptance on all suffixes. Even for a **single** selector, charge every split coordinate across all blocks, using all five ports and $`y`$ in the projection. The machine need never check those equalities explicitly. A cheap accepting path alone supplies an offset with $`C\le\rho m`$ and $`t\ge m/512`$ by the same calculation with all blocks included. Apply the product estimate above to that path and the one-selector catalogue, with $`m/4096`$ slack. Choose $`\rho`$ as above with the numerical value one in place of $`\delta`$. The union over all selectors still costs just $`k`$ bits. Therefore outside $`2^{-\Omega(m)}`$ of uniform fresh seeds **all** selectors and all sound accepting paths from this configuration require $`\Omega_M(kp^2)`$ suffix motion. This works even with unrestricted local nondeterminism when every accepting path is sound. Drop the padded bits and branch counts then, using each donor's own choices. A menu of $`2^{o(m)}`$ fixed sound prepared starts can also be union-bounded.

Consequently a verifier that merely checks the selected orientation on a block need not certify a YES table. That test would admit $`2^{3m}`$ data at a single selector. On the raw tables the lower bound already holds with the selector fixed, so it gives no separation by guess budget. A path from blank may choose a witness-dependent configuration before reaching the suffix, outside the common-start premise. Finally $`kp^2=m^{5/3}=\Theta((S\log S)^{5/3})`$ remains polynomial in the threshold. This does not deliver the [uniform gain](../../../../../../STATE.md#sufficient-lower-bound).

Run `python3 -B transfer.py`. Independent block enumeration checks all 16 selector pairs at side two and 256 seed tags for the added sets. The two group colorings through side 64 give 178,878 vertex and orientation cases with no selected split and every coordinate split among all ports. Symbolic routing covers 4,793,472 actual addresses on scaled prefixes at sides two through 64. The test does not estimate minimal circuit sizes.
