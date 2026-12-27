# A fixed local machine for interleaved references

**Claim.** Let $Y$ be any nonempty catalogue of binary words of the same positive length $N$. Set $`M=|Y|`$, $`h=\log_2 M`$ and $`s=1+h+\log_2 N`$. For every integer cap $`1\le r\le M`$, one deterministic finite transition table, independent of **all** these parameters, has a common preparation of $O(s)$ bits and runs in

```math
O(Ns^2 r^2)\quad\text{steps on}\quad O(s)\quad\text{work cells}.
```

Its positive histories are closed exactly under every finite iteration of timed assemblies with at most $r$ distinct references per batch. The same construction works under the control rule alone, the cell rule alone or both together. There is no cap on the number of donors, switches or cell transfers. All references may be chosen after seeing the entire assembly.

The common preparation includes the budget for the chosen cap. It can depend on $`N,Y,r`$, or just $`N,Y`$ for a specified law $`r=r(N,Y)`$. There is no free parameter input. Requiring **the same preparation** to achieve the stated times simultaneously for all caps would force the time for cap one even at cap $M$, since the runs are deterministic. The lower bound in this ticket excludes that interpretation in general.

## Precisely what can be assembled

Use the [prepared experiment](../tape-window-local/proof.md) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154`. Both heads start at zero in a fixed state. There is one semi-infinite binary work tape, initialized by a contiguous string from zero with zeros beyond. Its head writes only the scanned cell and moves by at most one. A separate input can pause or advance, with persistent end marker. Only state, scanned bit and exposed symbol determine the step. Charge every step after initialization, including all pauses and the single final answer. No randomness or lookup is available. Finding the initial string is outside the experiment.

Take one accepting path per supplied word, of common duration. A donor at each **absolute time** supplies an actual step with its observed symbols. Require legal replay on one input from the common start, including actual work contents. The two additional restrictions are as follows.

* **Control.** At every change of step donor, both public ports must agree with the active reference at that cut, including state, work position, input cursor and exposed symbol. Time is fixed.
* **Cell.** For consecutive visits in the replay to one physical work cell by different donors, the first write and next read must equal the reference bit there at some cut from just after the first visit through just before the second. Use the reference active at that witnessing cut.

Within a batch at most $r$ distinct supplied paths may be used as references, interleaved in any order. For both rules one may use the same active reference at each cut. In fact either rule alone suffices with witnesses drawn independently from a pool of at most $r$ paths for that batch. No common pool across batches or iterations is needed. The two rules together mean their conjunction. No assertion is made for a relaxation that can discard both tests on individual links.

## Bind an old prefix to a new block

Put $`d=\lceil h\rceil`$, $`p=\lceil\log_2(N+1)\rceil`$, $`b=16(1+d+p)`$. Thus $`b=\Theta(s)=O(N)`$. Collect consecutive blocks of $b$ bits, padding the last on tape only, with validity flags. Call a prefix live if it occurs on some supplied word. Use a common modulus $m$ separating all distinct live prefixes of any one length by their binary residues, simultaneously over lengths.

Here is the arithmetic fact used twice. For an integer $`1\le D\le 2^K`$ with positive integer $K$, some $`2\le q\le L=4(K+1)`$ does not divide $D$. Every binomial coefficient in row $L$ divides the least common multiple of the integers from one to $L$. Indeed for each prime, each of its powers up to $L$ contributes at most one to the factorial valuation difference and higher powers contribute zero. The largest coefficient is at least $`2^L/(L+1)\gt2^K`$. If all candidate moduli divided $D$ their least common multiple would too.

Apply this to the product of the positive differences of the binary values of unordered pairs of distinct live prefixes at equal lengths, with empty product one. There are at most $`NM^2`$ factors of at most $`2^N`$. Taking $`K=N^2M^2`$ gives the promised $`m\le4(K+1)`$, by the [earlier prefix argument](../tape-window-local/proof.md). Use $b$ bits for the old residue $a$ and $b$ for the padded incoming block $u$. At the start $`a=0`$. The pair is represented injectively by

```math
x=2^b a+\mathrm{val}(u),\qquad 0\le x\lt2^{2b}.
```

Keep this pair unchanged throughout the tests of this batch. Only then update $a$ by the real bits of $u$.

## Boolean tests separating a pair from a set

Now put $`L=4(2br+1)`$ and enumerate the following tests, in the indicated nested order, independently of the pair.

```math
f_{q,v}(x)=[x\bmod q=v],\qquad
2\le q\le L,\quad 0\le v\lt q.
```

For **each** candidate $x$ and **each** set $A$ of at most $r$ distinct other pairs, the positive integer

```math
D=\prod_{y\in A}|x-y|\le 2^{2br}
```

has a nondivisor $q$ on this list. This $q$ divides none of the differences. Taking $`v=x\bmod q`$ gives a test positive on $x$ and zero on all of $A$. The separating row can depend on both $x$ and $A$. The machine computes every row. It never sees $A$.

These are the supervisor's proposed residue tests, a cover-free family on the possible pairs. The prefix modulus serves a different purpose and remains fixed during the entire computation. Both $`2m`$ and $`2L+2`$ fit in $b$ bits by the choice of $b$, since $`r\le M\le2^d`$ and $`b\ge32`$.

## Use the same scans in two directions

For fixed $q$ group the successive values $v$ into lists of $b$, with a possibly short last list. Store one Boolean result per physical flag bit on a track of $b$ logical cells, using zero for unused positions. For the duration of that group keep the flags and both pair tracks immutable. Write $`F_i`$ for the flag and $`P_i,U_i`$ for the two pair digits at logical cell $i$.

For each position $i$ in order, a preparatory pass picks up the three bits $`(F_i,P_i,U_i)`$. Return with them. Make a measured left-to-right scan of **every** logical cell carrying this triple in disjoint control states throughout. Read all physical bits of the pair and flags, including the flag at $i$. Reset and advance an index mark on an independent track. There are $b$ measured scans in a group.

Fix a legal assembly. Determinism makes it the actual run on the assembled word. All inputs of this length have the same schedules of times, positions and scans, as justified below. If a reference already has its batch pair, that path witnesses the pair. Otherwise take the separating test against the pairs of **all** the references used in this batch, and let $j$ be its flag position in its group.

* Under the control rule, the measured scan for $j$ carries a one in the flag component. Every allowed reference carries a zero there at every internal cut. A switch inside this scan is impossible. Its single donor reads every bit of the assembled pair at the corresponding positions, so its pair is equal.
* Under the cell rule alone, consider the one physical flag bit at $j$ from its first measured read through its last measured read in the group. On the assembly it is always one, and on each allowed reference it is always zero. Every consecutive visit to it in this interval must keep the same donor. Include *all* visits during fetching, turns, returns and binary simulation. Hence a single donor supplies the reads there during all $b$ measured scans. The triple seen at each such read includes the corresponding pair digits. The donor has the entire assembled pair.

The first argument follows one scan across cells. The second follows one cell across scans. In the second argument the intervening control switches need no reference at all. No inference is made from a missing switch at the beginning or the end of a measured interval.

## Closure and boundaries

In either case every batch has one supplied witness for the old residue **and** incoming block. Induct from the empty prefix. The previous assembled prefix is live. It agrees in residue with the witness prefix at the same length, also live, so these prefixes are identical. The real part of the incoming block agrees as well. The extended prefix is live, and at the last block the assembled word is supplied. No single donor need persist across the batch boundary. The old residue carries the equality across it.

This proves exact equality of the whole history by determinism. It includes prefix agreement through the first arrival on a differing symbol before testing it, and all stalls and writes. A fresh assembly using earlier results as donors or references again uses only original histories. This gives the assertion for every finite iteration, including for an arbitrary nonempty subsupply of the prepared catalogue.

The batch runs from collection through its guard groups and update. Every switch or cell gap used in the proof is strictly inside a group, so a cell transfer spanning two batches may even be left unrestricted. Charging references at the witnessing cut, or at either endpoint of a link wholly inside the batch, gives the same proof. One may similarly ignore the control rule on seams. If external resets split the test list, the cap must still apply to some complete list for each unchanged pair. With at most $k$ such splits per batch, $`k+1`$ copies of the list suffice since one copy has no internal split. This costs the repetition factor and a counter. Allowing arbitrary new budgets at every cut would remove the bound on distinct references, even with one reference per cut.

## Fixed table and cost

Use $b$ logical cells of constant track count. Include delimiters, $m$, $L$, and initialized tracks in the contiguous preparation. There is no dependence of the transition table on the widths. The following sweeps suffice.

1. Read once from left to right, advancing on one real bit per logical cell, setting validity flags and padding after the marker. Test exhaustion after the last cell to handle an exact multiple. From then through all tests and the update the exposed input stays fixed. For this length the exhaustion decisions are the same on every word.
2. For each $q$ compute $`x\bmod q`$ by feeding the $`2b`$ digits from high to low. Use a moving one-hot index, reversing the traversal order for the little-endian old residue. Fetching a digit and updating a remainder take a constant number of sweeps. For digit $e$ and remainder $c$ form $`w=2c+e`$ and a trial $`w-q`$ modulo $`2^b`$ in parallel, low digit first. Retain the last borrow. Choose $w$ on borrow and the difference otherwise on a return sweep. This works since $`w\lt 2q`$. The same routine with $m$ updates the prefix after all guards, retaining the old remainder for invalid digits. Each computation costs $`O(b^2)`$.
3. A $b$-bit counter enumerates $v$ from zero. For the next flag slot, compare the remainder and counter, write the comparison at the marked slot, and increment with a full carry sweep. At $q$ stop incrementing and fill any unused slots with zeros. Use only the public counters for loop branches. Each group costs $`O(b^2)`$ for generation, and $`O(b^2)`$ for all measured scans and the surrounding traversals. The outer $q$ counter also uses full sweeps. Positions are selected by track flags, never by an address supplied to the head.
4. After the update, restart at the left for the next batch or give one acceptance on the marker. This machine accepts unsupplied words as well.

One fixed binary block per logical cell realizes these operations. Load the block into finite control, rewrite in place and move to the required block start. Pad the finitely many cases to a fixed duration and postpone input advance to the last microstep. Keep the measured triple in the control throughout that scan, including moves between blocks. On the pair and flag tracks write each original bit back directly, with **no temporary change** during a group. Endpoint flags prevent any left overrun. Traversals, counter loops, head positions and input motion are independent of the data. Conditional digit choices and comparisons have the same moves and duration on both outcomes.

In each batch the number of groups is $`\sum_{q=2}^L\lceil q/b\rceil`$. Including all remainder work and the final update, time is bounded by

```math
O\left(\left\lceil\frac{N}{b}\right\rceil
 \sum_{q=2}^L (b^2+bq)\right)
 =O(NL^2)=O(Ns^2r^2).
```

Here $`L\ge b`$ and $`b=O(N)`$ even for short final blocks. The tape uses $O(s)$ physical cells. No multiplier depending on $r$ is hidden in the fixed finite control.
