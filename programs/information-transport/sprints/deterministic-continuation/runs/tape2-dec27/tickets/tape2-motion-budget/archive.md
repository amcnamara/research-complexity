# Keeping a field suffix while leaving each batch behind

**MOTION · local lemma for [update](../../../../../../OBLIGATIONS.md).** The [timing construction](https://github.com/amcnamara/research-complexity/blob/8430f286abcce52d07dc53e799b6b7fc7bf006c8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-timing/direction.md#fitting-this-into-the-same-joint-law) changes a few intervals. One can keep every bit of the resulting suffix in a record of order $Z$ cells, updating from left to right. For arbitrary changes in $33Z$ positions the construction uses order $Zn$ cells. It needs neither the planting nor an error list. The cost includes recovering the suffix in order.

## Statement

Use the timing parameters for fixed rational $`0\lt\mu\lt1/8`$, with binary logs.

```math
N=2^n,\quad B=N/2,\quad S=\lfloor N^\mu\rfloor,\quad
Z=S\lceil\log S\rceil,\quad Q=2^{\lfloor(\log Z)/2\rfloor-8},\quad q=\log Q .
```

The first half is zero. In the second half a chunk has length $Q$. A model $f$ assigns each position with low $q$ bits $x$ and high chunk index $u$ to a coordinate
```math
c_f(u,x)=(x,p_{f,u}(x))\in[Q]^2 .
```
A planting assigns an arbitrary bit to every coordinate. Here $`[Q]=\{0,\ldots,Q-1\}`$. Use the [field rule](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes) with fixed padded grouping of the high address bits. The upper bit can be fixed to the selector value if present. Include both coefficient orders and all monic binary moduli of degree $q$ in the polynomial basis, a list of size $`O(Q)`$. The actual irreducible modulus need not be supplied or even chosen uniformly across lengths. Fixed binary digit conventions are part of the rule. Arbitrary advice permutations of the source positions are outside this model.

For fixed $x$ the map in $u$ is binary affine, by adding multiples of the coefficients with a fixed reduction. Its matrix and offset can be computed in $`\mathrm{poly}_\mu(n)`$ time and space, for instance by evaluating at zero and the unit vectors. Irreducibility is unnecessary for this fact. Every exact fit to **any** model on the list is YES. The same convolution and fixed linear reduction give $`O_\mu(n^2)`$ gates. The seed lookup still costs at most $`S/4096+o(S)`$ by the linked calculation, and one AND imposes the zero first half. Use binary AND and OR, unary NOT, free inputs, fan-out and output, either price for constants. Work at sufficiently large lengths. The enlargement is only in the set a machine can safely recognize. The law still uses the original field.

Use either row of the table. A block is one of the successive aligned groups of $g$ letters. A bad block may contain any letters. Require that at most $r$ blocks need be removed to fit some planting. Write $`l=2^{\lceil\log n\rceil}`$.

| Inputs covered | $g$ | $r$ | Batch size $K$ |
|---|---|---|---|
| Changes in at most $33Z$ arbitrary letters | $1$ | $33Z$ | $`Q^2 l=\Theta(Zn)`$ |
| Changes inside at most $`\lceil33Z/Q\rceil`$ chunks | $Q$ | $`\lceil33Z/Q\rceil`$ | $`Q^2=\Theta(Z)`$ |

Both rows have $`K\mid B`$ for large $n$, $`r(g+n)=O(K)`$ and $`K^7\mathrm{poly}_\mu(n)=o(B)`$. Indeed $`K=O_\mu(2^{\mu n}n^2)`$ and $`7\mu\lt1`$. The second row covers every mixture on a good timing seed, since each changed interval consists of whole chunks and their union has length at most $33Z$. The exceptional-seed rule varying the first $33Z$ letters also fits. The second row should not be inferred merely from the distance in the first.

There is a deterministic procedure with finite control and alphabet on a **single** work tape. Each time it has the old record and the next $K$ actual letters locally. It uses $`O(K)`$ cells, including workspace, and leaves only a new record for the next batch. The following costs are in steps including stays.

* On covered inputs it finishes all batches without failure and keeps the entire prefix exactly. On other inputs it may signal failure with the previous prefix still recoverable and the current batch intact.
* After the last batch it can test whether the suffix fits any listed planting exactly. It can also regenerate successive batches of the original letters.
* All local updates together, the exact-fit test and one such regeneration cost $`O(BK)`$. Carrying a record across a physical batch is priced separately.

The exact-fit test is a sufficient positive test for MCSP. A failure of that test does not decide MCSP.

## A record using disjoint conflicts

For one candidate keep a partial bit table on its $`Q^2`$ coordinates. Store a sorted list of disjoint **pairs of blocks**, including both block indices and their literal contents. Disjoint means every block belongs to at most one pair. Allow also a single block paired with itself, stored only once. In each pair some positions at the same coordinate have different bits. On the prefix excluding all stored blocks, called the remaining positions, the table gives exactly the observed bit wherever a coordinate occurs and is marked unknown elsewhere. Thus the prefix is recoverable. There are at most $r$ pairs, since the next pair eliminates the candidate.

Indeed any removal set making the candidate consistent meets every pair. A self-pair forces removal of its only block. Hence $`r+1`$ disjoint pairs rule out the candidate permanently on every extension. On a new conflict, add the witnessing pair and exclude its blocks. Old pairs are never dropped for this candidate. A greedy choice need not minimize the number of excluded blocks. If the true candidate can be fixed by removing at most $r$ blocks, it can never be eliminated. The entire record including full literal blocks uses
```math
O(Q^2+r(g+n)+\mathrm{poly}_\mu(n))=O(K)
```
cells. Pair identifiers and the candidate number fit in $`O(n)`$ bits each. Storing only the earlier value without accounting for its block could lose a corrupted first occurrence.

At each batch first try to extend the partial table through the new letters with no new exclusions. Keep the previous record untouched. If this succeeds, commit the extension. If it fails, use the slower procedure below on the old record and raw batch. Try to finish the **same** candidate with its old pairs retained. Add pairs until consistent or eliminated. On elimination try the next candidate on the entire observed prefix starting with no pairs for that new candidate. Use the same old record and batch as the source throughout these trials. A candidate with no conflict yields the new partial table, and the source copy can then be dropped. If all candidates have been eliminated, signal failure. Every position used in a trial really belongs to the observed prefix.

## Rebuilding a candidate without reading old batches

For a new or continuing candidate, fix the trial exclusions and a coordinate $c$. Ask separately whether bits zero and one occur at $c$ outside those exclusions, returning witness positions. Use the following three steps.

1. Old excluded blocks are literal, as is the new batch. Enumerate those positions directly, skipping trial exclusions.
2. On the preceding prefix outside both sets of exclusions the old table is exact. Decompose this part into $`O(1+r)`$ ordinary position intervals. For each old table entry with the desired bit and each interval, ask whether some position in the interval has that old coordinate and the required trial coordinate.
3. For this last query the low argument $x$ must agree. Fixing $x$ gives an interval of chunk indices by division and rounding. Split it into $`O(n)`$ aligned dyadic intervals. For each of these the high bits of $u$ are fixed. The remaining constraints from both coordinates are two simultaneous binary affine equations on the remaining bits, possibly vector valued. Elimination gives a witness or excludes the dyadic interval. No scan proportional to the prefix length is needed.

Both answers positive exhibit a conflict, with one or two blocks. After adding them, repeat the search. Once no coordinate has both bits, the answers specify the complete new partial table, including all unknown flags. The same procedure without trial exclusions tests exact fit at the end, ignoring the pairs used to obtain the source representation when deciding **which** positions to test. All old excluded blocks are then checked literally.

One full search takes at most $`O(K^5\mathrm{poly}_\mu(n))`$ steps on one tape. For example, iterate over $`O(K)`$ trial entries and at most $`O(K)`$ old entries, then $`O(K)`$ ordinary intervals per pair. A merged sorted list of the two sets of holes can be built in $`O(K^3\mathrm{poly}(n))`$ steps by repeated selection and local copying. Reading an indexed item or moving short loop data through the record takes at most $`O(K^2\mathrm{poly}(n))`$ per combination, even with repeated sweeps. Solve each dyadic test on nearby polynomial-size registers and generate dyadic intervals one at a time. The literal part uses at most $`O(K)`$ letters per trial coordinate. Retain just a constant number of records, the current pair of witnesses and the loop data.

Every slow entry on the current candidate forces a new conflict. Across the whole input each candidate adds at most $`r+1`$ pairs and is introduced at most once. Each successful slow completion either follows such an addition or starts a new candidate. Including the final exact-fit tests this gives $`O(Q(r+1))=O(K^2)`$ full searches. Their combined charge is $`O(K^7\mathrm{poly}_\mu(n))=o(B)`$. Rebuilding from scratch on every mismatch **without retaining old pairs** would not give this count.

## The ordinary batch in quadratic time on its own width

The budget on a batch with no conflict is $`O(K^2)`$, including all indexing. In particular a long binary counter is not carried one step at a time for every letter of every sweep. Use fixed tracks and a row buffer for $Q$ entries. The raw batch consists of $`K/Q`$ consecutive chunks. Give each a cursor at its first letter. Chunk ends and empty buffer slots can be tagged in advance. A single pass with an $`O(n)`$-cell moving counter suffices for initial tags in $`O(K\mathrm{poly}(n))`$ time if needed. Process $Q$ chunks at a time.

* For a fixed $x$, gather its one letter in each of these $Q$ chunks into the row buffer by round trips. Use the cursor and mark each served chunk, then advance the cursors and reset service flags by a sweep. Copy the row of the provisional table for $x$ next to this buffer and return the updated row afterwards. A fixed number of walks of length $`O(K)`$ per carried letter suffices. A marker on the current table row and a pointer to the next free destination avoid long counters on these walks. Each row costs $`O(QK)`$ for transfers.
* Inside the $`O(Q)`$-cell buffer evaluate the affine lookup on each of the $Q$ high addresses. Keep the high address, model data and registers local. Even a full row scan with moving binary registers per lookup takes $`O(Q^2\mathrm{poly}_\mu(n))`$ steps for the row. Compare to the provisional table, filling unknown entries. A mismatch invokes the slow rule. Include setup of the high counter from the batch descriptor in these bounds or in $`O(K\mathrm{poly}(n))`$ per row.
* There are $`K/Q`$ rows processed across the batch. The total is $`O(K^2+KQ\mathrm{poly}_\mu(n)+K^2\mathrm{poly}_\mu(n)/Q)=O(K^2)`$. Both the row size and its separation from $K$ dominate every fixed polynomial in $n$.

To regenerate, reverse the transfers from a prediction buffer to the raw slots. An unknown value may be replaced provisionally by zero. Then overwrite the literal blocks of that batch. Use the sorted exception list and a current pointer. Testing the next index once per batch takes $`O(K\mathrm{poly}(n))`$ steps. Even $`O(K^2\mathrm{poly}(n))`$ extra per literal block over all batches is absorbed by the rare-event bound. Each remaining position has a known table entry by construction. Repeating over $`B/K`$ batches proves the cost and exactness claims.

The [earlier LAYOUT test](https://github.com/amcnamara/research-complexity/blob/648257313f76e2c995a4ccec645a713a9b1e6581/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/defer.md) uses linearity of paired projections and a special sample. [The tag test](https://github.com/amcnamara/research-complexity/blob/08994c15f8b1b38bd3c442e80165803f933e709b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/tags.md) uses prediction mistakes and changing models. Here an eliminated model remains a lossless description of the old prefix during the replacement, including arbitrary bits in the stored blocks. The purpose is to regenerate a word **after** leaving the original work sites inaccessible. There is no need to identify a unique planting.
