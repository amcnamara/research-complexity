# Equivalence allowing variable target names

This strengthens [the fixed-name criterion](criterion.md). Variable target names can all be confined to reads in separate arrays where only the **query addresses** determine the wiring. The array being queried can be live vertex data. This removes an obstacle to a converse, since a literal of the old print cannot directly be a literal of the current vertex.

Use zero-based fixed-length binary names, two-bit unsigned arity, and four truth positions per row. Use a canonical all-ones null of the same width for each absent slot, reserving that code in the name space. All row positions, including those for padding, are fixed. A real name counts even on an ignored argument. Each target bit is a constant or a possibly complemented literal. The notation below assumes this [ordinary format](../bit-linear-uses/names.md) with the null choice made explicit. The same construction works for fixed target arities with no change of activity. It does not presume literal interconvertibility of arbitrary encodings.

## The two assertions

Write $`s(n)=n\log_2(n+1)`$. Throughout, uniformity means polynomial time to print the template at each length.

1. A projection on the entire ordered print gives width $O(s(m))$ at binary locality with three joint physical reads, zero fixed and exact correspondence of all answering labels, first bits and directions, on every source-valid pair. The old label is read at fixed positions. Components without endpoints are allowed.
2. At every power of two $n$, the known-source graph for $n$ data and $2n$ simultaneous queries in [the criterion](criterion.md) has word width and circuit size $O(s(n))$ with the following additional allowed operations. Use a constant number of **banks**. A bank is an array of previously computed bits, with a power of two capacity and unused positions allowed. A group of read gates has one binary index per gate. The index bits and a read enable are constants or literals of the query addresses alone. An enabled read takes the addressed bit, a disabled one returns zero. On every query list at most three enabled reads in that group name any one position. Give each bank its own group. A disabled read has an all-ones low index. An enabled read may use any index, including the last bank position. Charge the capacities, gates, flags, neighbours and all the ordinary binary circuits computing the data, inputs to the banks and decoded answers. Count each read gate once in this size, and charge its literal index separately in the print. The stages of computation have a fixed acyclic order, with the bank ready before its read group. Ordinary gates can share values freely. No bank selects by a vertex bit or by a bit of the supplied data array.

As before, for every setting of the external inputs the graph in 2 is a partial bijection on its word space with precisely one source, at zero, and one sink giving all answers in order. No path length bound is assumed.

**Claim.** Assertions 1 and 2 are equivalent. In producing 1 from 2, the only additional dependence on the print beyond one forward root per bit is through the static query literals in the special rows described below. In particular, if those rows use no address literals the earlier one-copy guarantee applies. The equivalence gives no construction of the graphs in 2 at this cost.

## Necessity by a path of four edges

For a requested power of two $n$ let $`N=4n=2^k`$. Use a source-valid family of old width $m=O(N)$ with a constant blue bit, four clock bits and four data blocks. The first three blocks have length $N$, the fourth has length $2n$. Place the first three at the aligned intervals starting at $N,2N,3N$, leaving room below and above for the other fields and zero padding. For small sizes any larger fixed multiple of $N$ suffices. Every indexed read thus has a constant prefix and $k$ freely assignable low bits.

The four networks from one block to the next are just the following unary rows. Write $`f_j`$ for the map writing block $j$.

* $`f_1`$ writes the fixed parity table on $k$ input bits as $N$ constant outputs. Its value at position zero is zero.
* $`f_2`$ reads from the first block at $N$ independent extraction addresses.
* $`f_3`$ reads the second block at $N$ further independent addresses. These will be fixed **after** selecting usable extraction rows.
* $`f_4`$ reads the third block at $2n$ independent addresses.

In $S$ write every indicated block, applying $`f_j`$ to the preceding **input** block. Advance the clock by shifting in one on the left. For $P$ write clock bit $i$ as $`c_i\land c_{i+1}`$ with $`c_5=0`$, and write data block $i$ as its input bits AND $`c_{i+1}`$. Set unused coordinates to zero. The full independent cube of all three sets of names is legal. Zero satisfies $P(0)=0$ and $S(0)$ is distinct and points back. In $P(S(u))=u$ the clock must be an initial segment of ones of length $l$ from zero through three. Every block through $l$ must be its prescribed value given earlier blocks and every later block must be zero. Conversely these words have exactly their intended successors since each variable read sends an all-zero block to zero. There are precisely four edges, a single source and a single answering sink, with the full fourth block readable there.

Apply the hypothesized projection and [the field restriction](restriction.md) on **all three sets of addresses together**. Choose a constant threshold to mark at most $Nk/16$ variables. This is possible because the target has $O(Nk)$ bits. Every possible argument including its header has constantly many unmarked variables. A permanently absent argument can be dropped. This selection precedes every choice of values for marked bits.

### Selecting live data

Make a graph on the unmarked bits of the extraction addresses. Join two distinct bits if they occur together in the remaining support of one target argument, including its enable. This graph has $O(Nk)$ edges because there are $O(Nk)$ supports of bounded size. Choose $n$ bits in distinct extraction rows, no two adjacent. Indeed after fewer than $n$ choices, deleting their entire rows has removed at most $Nk/4$ bits. While at least $Nk/2$ bits survive, minimum degree is bounded by a constant independent of $k$. Always choose a minimum-degree bit and delete also its neighbours. These extra deletions amount to $O(N)$ bits, so the process succeeds for large $k$.

All choices can be made uniformly. Use the least threshold passing the mark budget, the greedy support procedure, and the indicated degree rule with fixed tie breaking. A permanently inactive slot is recognizable from the header literals. If selection fails at a small length use ordinary multiplexers for that length in 2. The finitely many such lengths have a common size constant.

Put one live data bit in each chosen extraction position and set all other extraction bits to zero. By parity, the chosen rows now contain the supplied bits, in some known order. Set the third block's addresses at the first $n$ positions to read those chosen rows in data order, and fix any remaining ones arbitrarily. Set the fourth block's addresses to the external queries with leading zeros. This implements arbitrary collisions. Every target argument depends on at most one live data bit in addition to the query list. A marked query bit may still vary here. This is legitimate because only the number of **live extraction variables** in each field is being bounded. The third-block wiring is fixed by length alone, so it creates no new dependence.

### Two settings of every bank

Supply the entire current word of the projected graph to two banks. For the first set all live data bits to zero in every target name and enable. For the other set them all to one. Use the actual external query list in both. Each complete setting is a legal old instance, so the three-reader bound holds separately on both banks, across both proposals. For each argument select one of its two read results by its sole possible live data bit. With no such bit choose the first result. This is exact even if activation changes with the live bit. Evaluate the constant-size row decoder with its actual truth and arity bits, each obtainable in constant size from the data and queries. A disabled argument is ignored.

On the independent cube the enable of each argument is a constant or literal. In fact a legal two-bit arity cannot attain $11$. If both bits can be one separately, they must be opposite literals of a single variable, since otherwise they can simultaneously be one. Then the first slot is always enabled. In the remaining cases one arity bit is constantly zero. The second slot is enabled precisely by the high bit. This proves the asserted form after either uniform setting.

Use fresh copies for each evaluation in both orders of composition. There are constantly many banks and $O(Nk)$ gates in all. Test the two equalities with linear gate counts. The projected graph has a fixed zero source and exactly one answering sink whose old fourth block supplies the required result bits. This proves 2. In particular no address literal needs to depend on a dynamic input when this graph is invoked inside a larger graph.

## Sufficiency with all the physical reads charged

Given a width $m$ old print, pad the live array with zeros to the next power of two strictly larger than $m$. Use all old index codes literally, including unused slots whose outputs will be ignored. Pad extra queries by fixed valid addresses. The raw names now all fit the external lookup input and the live data array includes zeros up to that capacity. In particular the content of an unused slot need not be computed by the printer.

Use the two-copy construction of [the criterion](criterion.md). In every call the queries come from a **fixed** proposal of the old print. In particular, even where a circuit must select between moves, evaluate the calls in separate branches and select the results by ordinary gates. The word, lookup data and component contexts can vary, but the static indices and enables are all constants or literals of old name bits. This remains true for tests of stored certificates, joins, bad contexts and both compositions in the physical compiler. There are only constantly many invocations of the graph circuits in the descriptions of the moves, since only four stages are joined and their validity checks use completed answers. The fixed first step at zero makes entry-zero recovery independent of the input.

Here are the necessary changes to [the physical compiler](upper.md) and its [slot table](../bit-linear-uses/compiler.md). The purpose of the changes is to leave each entire dynamic read group in place, without sorting its readers by the selected name.

### Traces and offsets

In the first, possibly deep, trace record the operations of these circuits as usual. For every bank insert a separate array containing each bank input AND the original enable $`N=[x\ne0]`$ of that trace. Here $x$ denotes its input word and is unrelated to the external data array of the criterion. Use only these dedicated bits as sources for the read gates. Each read outputs its selected bit if enabled by the static literal and zero otherwise. The read rows are kept as read operations, without compiling an ordinary multiplexer for the address. Put the entire group strictly above all the bank entries in the level order. All other uses of gates and inputs, including the uses that supply the bank arrays, are split by the ordinary binary buffering. Variable reads need no such assignment.

At nonzero roots the arrays are unchanged. At zero, every dedicated entry and every read output is zero, irrespective of the static indices. All offsets are therefore constant. In the local validation and move circuits a read is needed for checking or growing the corresponding wire. Give each such operation group and register its own bank of copies of **input register** bits, feeding no other gates. In the translated left register and the empty right register, those input bits have offset zero at the zero hub. At any raw all-zero local input a read again vanishes, regardless of its index. Its name cannot affect an offset elsewhere. The local checks of the trace, the zero test using the OR tree, and the robust test in the presence of independently incorrect delayed parameters remain valid. The static read operations themselves always have their true wiring.

In the outer constant-depth trace $h$, write $`R_i`$ for one of these dedicated bank copies and $`z_i`$ for its new private parent. Use two successive buffers, so $`R_i=z_i`$, with $`z_i`$ a non-root gate whose only internal use is $`R_i`$. The earlier fixed buffering provides its input. Use uniform levels for these two buffers across a bank, with every reader later. All the $`R_i`$ and $`z_i`$ have zero offset. No $`R_i`$ is an external terminal or a seed. The constant-depth requirement is preserved because each group in the local circuit reads input roots after fixed buffering and each original register bit supplies only constantly many groups. A rule for a static read, when refreshed, is a unary identity or a nullary zero. In particular it consumes no activity coordinate.

### Regenerating rather than transporting a shared bank bit

On a refresh, write $`R_i`$ from the sending $`z_i`$ whenever $`R_i`$ is present at the destination. There is one change to reverse copies. At a register that sends gates in **one** direction, write the opposite copy of $`R_i`$ from that same sending $`z_i`$. At a register sending **only** copies, keep direct copies of $`R_i`$. The roles here are fixed by the slot and register, independently of the values and of whether a particular gate is present. In the [slot table](../bit-linear-uses/compiler.md) no register supplies gate inputs in two directions. Do not change the ordinary copies of $`z_i`$.

On a reciprocal link with $`R_i`$ shared, its parent is shared and equal by ordinary copying. The refreshed $`R_i`$ has the value of that common parent. Its opposite transport supplies either the refreshed value or the equal parent. Thus both sides agree exactly as in the original induction. When only the longer prefix has $`R_i`$, the shorter contains its parent and the refresh writes the correct value. These observations work in either orientation and in an inactive register. They prove trace exactness including the values used in the static reads. Conversely the canonical pairs satisfy all the modified transports. At the backward proposal of the central zero all these sites are zero. Thus the proof of incidence and the source translation are unchanged.

The two private coordinates have the following maximum charges, including the reverse data.

| Sending register | $`z_i`$ | $`R_i`$ |
|---|---|---|
| One refresh and one copy | Two writes of the bank copy and one transport of the parent | At most three static reads, no transport |
| Two copies | Two transports | Two transports |

Missing prefixes only reduce charges. Every other use of an input to a private parent is fixed and charged in the original buffering. [Banks.lean](Banks.lean) checks the shared and first-level equalities, the arithmetic of this table under the direction and load bounds, the two-setting selector and the final arity case split under the literal cube condition.

### Literal output fields and explicit counts

Allocate the bank positions of each sending register in a separate aligned block whose size is the power of two used for the bank. Move only dedicated copies, keeping the first $m$ labels fixed. After the ordinary coordinates, alignment and end padding add less than twice the total full bank capacities over all slots. A partially absent bank can have its absent positions padded with constant-zero rows. No other transport refers to a padding coordinate. This arrangement costs $O(s(m))$ bits. Increasing the final word width if necessary leaves room for the all-ones null. One may pad to one less than the next sufficiently large power of two, accounting for any added zero bits in the traces' **external** word only. Padding uses both constant-zero proposals, giving the original graph on zero padding and isolates elsewhere.

For a variable reader let $a$ be its enable literal and $j$ its low index string. The active name is its bank's constant prefix followed by $j$. A disabled index already has all-ones low bits by the bank convention. Write constant one at every prefix one, and the literal $1-a$ at every prefix zero. The result is the required name when enabled and the all-ones null otherwise. The second name is null. Use arity bits $(0,a)$ and table entries $(0,a,0,0)$ with canonical zero padding. Every printed bit is a literal or constant, even after the final translation since the shifted bank and reader values have zero offset.

Let $L$ be the old print length, $M$ the final width, $`h=\lceil\log_2(M+1)\rceil`$ and $`r_F,r_G`$ the numbers of refreshed static reads in each list. Each is at most $M$. The single forward root per old print bit is retained. The following are worst-case bounds allowing repeated address literals within an index.

| Count | Forward | Backward |
|---|---|---|
| Copies of one old bit outside names | $1$ | $0$ |
| Copies of one old name bit | $`1+(h+2)r_F`$ | $`(h+2)r_G`$ |
| Total variable print positions | $`L+(h+2)r_F`$ | $`(h+2)r_G`$ |

The joint bound for a particular name bit is $`1+(h+2)(r_F+r_G)`$, and the total for all bits together is at most $`L+(h+2)(r_F+r_G)`$. For a particular template the exact counts are obtained by adding the number of appearances of that literal or its complement in every enabled-or-disabled read template to the root count. This is a count of template positions, independent of whether the instance activates them. There is no constant multiplicity assertion for old names. At most $3M$ real arguments occur on each instance across both proposals. The full print reserves $4Mh+12M$ bits plus logarithmic framing, hence $`O(m\log^2(m+1))`$ bits.

## Remaining issue

The four-edge path is a necessary test for **any** labelled redesign in the stated format. The result reduces the general width question to 2 in both directions. It does not make the banks ordinary linear-size Boolean circuits. Even when each possible query list obeys the physical cap, the active readers of a given vertex position can change with that list. The read positions in the old print can be arbitrary. Compiling the bank by independent full multiplexers would lose the claimed resource. No bound on path length, in either direction, removes this issue.

## Checks and limits

Run `python3 -B bank_tests.py` in this directory. The first test takes the four-entry parity table, two live data bits in different extraction rows and columns, a constant permutation with repeats and two requests. Across the sixteen data and address choices the $4,194,304$ clock and block words had exactly the four indicated incidences per setting. This finite example uses fewer spare rows than the asymptotic selection argument needs. A separate template with three uses per live location exercises both uniform settings, varying enables, repeated reads and null padding in 5,376 index and prefix trials. The 32 Boolean assignments to the shared parent and terminal test check for disagreement on either side of a link. These checks concern the displayed components. The full physical output is too large for this enumeration.

The abstract graph and fixed-wiring parts are in [the criterion](criterion.md), [the program trees](upper.md) and [the controls](comparisons.md). No independent verification of this equivalence is claimed.
