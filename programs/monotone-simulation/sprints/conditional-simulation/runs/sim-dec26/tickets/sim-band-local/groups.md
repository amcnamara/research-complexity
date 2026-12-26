# When a signed profile already gives positive windows

**BAND · sim-band-local · [partition](../../../../../../OBLIGATIONS.md)**. Assume eventual ordinary size at most $`n^A`$ for the fixed K3 family with one $`A\ge1`$. Use the exact nonuniform [shared model](../../../../../../../negation-bounds.md). No positive-window hypothesis follows here from ordinary size alone.

## Decision

The following are equivalent. All upper bounds use one polynomial degree per assertion, at **every sufficiently large length**. All selected weights mean all inputs of those weights.

1. One positive circuit covers a diverging number of consecutive middle-third weights of K3.
2. K3 admits an unequal [signed profile](glue.md#exact-price-given-the-ordered-comparisons) with polynomial-size local circuits and a sublinear total number $`D+1`$ of runs in the ordered answer list. For some fixed $`0\lt\delta\lt1`$ and $`\rho\gt0`$, one can retain at least $`\rho n`$ middle-third weights such that **within each block**, the retained keys have at most $`n^{1-\delta}`$ runs. Empty blocks are ignored.
3. A polynomial-size signed circuit is correct on $d$ consecutive middle-third weights with $`d/2^q\to\infty`$ and $`2^q\le n^{1-\delta}`$ for some fixed $`\delta\gt0`$, where $q$ counts its NOTs.

Here a run is a maximal piece of the ordered answer list with no fall from one to zero. In point 2 the full list counts drops at **all** boundaries. Retaining weights recomputes distinct keys on the specified inputs, after fixing all circuit designs and NOT orders. No external choice among multiple answers at a single weight is used.

The unrestricted version of point 3, dropping the bound on $`2^q`$, is equivalent to a growing full-cube saving by [the tiling argument (13)](glue.md#a-signed-central-window-on-k3-gives-full-cube-savings). The argument below does not settle whether it implies point 1. The disjoint construction in [the extraction result](windows.md#what-grows-and-what-stays-open) loses the polynomial relation between lengths in the near-linear case. The distinction matters even for just one block.

**Which budget is fixed?** For a single local window the elementary full-cube upper bound from (13) is $`q+\lceil\log_2\lceil n/d\rceil\rceil`$ NOTs. The added term can diverge even for fixed $q$. [GLOBAL's whole-input test](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#model-and-statement) at budget $q$ instead charges the sum of maximum ranks on complete seed and graph cubes against $`2^q-1`$. The local promise gives no answer guarantee on all those faces. In the other direction, the positive-block selector charges one slot per block. Here a signed block may need several runs, and consecutive blocks can share a run. The exact price concerns the decoder with the specified comparisons.

## Finite grouping bound

Take any such profile with $D$ global drops. Suppose $W$ distinct central weights are retained and the run cap per nonempty block is an integer $`B\ge1`$. Deleting keys leaves a subsequence and never increases drops. Each new one-to-zero transition crosses at least one old such transition, and these crossed intervals are disjoint. No block changes order with another. A block's different weights must be considered together when reading its retained keys in transcript order.

Concatenate consecutive retained blocks greedily, stopping each group just before adding another would exceed $B$ runs. Write $G$ for the number of groups, $`k_j`$ for the runs and $`d_j`$ for the retained weight count of group $j$. Count each group's own list from its first row. Any group and the first block of its successor have at least $B$ drops together, including the intervening boundary. Appending the rest of the successor preserves them. Charge disjoint neighboring pairs of groups to obtain

```math
B\lfloor G/2\rfloor\le D,\qquad
\sum_j k_j\le D+G\le D+2\lfloor D/B\rfloor+1. \qquad (14)
```

Thus some group has $`d_j\ge \ell k_j`$ for

```math
\ell=\left\lfloor\frac{W}{D+2\lfloor D/B\rfloor+1}\right\rfloor. \qquad (15)
```

For any positive width at most (15) fitting the ballot arity and the [vertex inequality in (1)](windows.md) with $k=B$, any specified such window of a smaller increasing ballot has a positive circuit. To see this, give the selected group the rank equal to the number of drops before its row, as in [the decoder (9)](glue.md#exact-price-given-the-ordered-comparisons). On selected inputs both the even and odd cuts for that rank are individual positive suffixes of size at most

```math
H+n(n-1)+2,
```

where $H$ bounds all the block circuits. Indeed a suffix beginning inside a particular original block is exactly (8) for that block and threshold. This holds even if the last and first labels of successive blocks share a run. It gives one family of comparisons on all the selected weights, with arbitrary behavior elsewhere. In particular the rank is nondecreasing across comparable **selected** inputs by the even tests.

Apply [the enabled-ballot argument (4)–(6)](windows.md#a-single-fixed-padding-and-exact-extraction) with $`k=k_j`$. The proof uses only the range, monotonicity on the selected set and the positive odd tests there. A power of two and an actual NOT implementation are unnecessary. Route the first $`k_j\ell`$ selected weights in order by the positive padding rule, truncating $`\ell`$ first if needed. Both sides of every comparison remain in the retained set. The resulting bound for an $m$-bit ballot is

```math
T\big(H+n(n-1)+2+(k_j(m+1))^2\big)+T(T-1),
\qquad T=8(m+1)k_j^4. \qquad (16)
```

No retained weight needs a separate output in the resulting circuit.

## Scale and the first missing implication

Point 1 gives point 2 by [shifting the positive window](glue.md#a-signed-central-window-on-k3-gives-full-cube-savings) to tile the positive weights. Each of the $`o(n)`$ positive blocks has at most one run and all central weights can be kept. Point 1 immediately gives point 3. Point 3 gives point 1 by [extraction](windows.md#what-grows-and-what-stays-open), as does point 2 by the following calculation.

For point 2 use $`B=\lfloor n^{1-\delta}\rfloor`$. The denominator of (15) is $`o(n)`$, so its width diverges. To give every sufficiently large smaller length $m$ a certificate, take the larger K3 at $`n=m^E`$ for a fixed integer $`E\gt\max(2A,1/\delta)`$. Use K3 at $m$ as the ballot with its own fixed seeds and its own ordinary size at most $`m^A`$. In (1) we have $`4m^A+2(m+1)+2=o(\sqrt n)`$ and $`\sqrt{B(m+1)}=o(\sqrt n)`$. Take the smaller of (15) and $`\lfloor m/4\rfloor`$ weights starting at $`\lceil m/3\rceil`$. Formula (16) is polynomial in $m$ with a single fixed exponent. The same calculation works for any chosen smaller increasing ballot with the stated ordinary bound. Starting with only a subsequence would require a separate check of which smaller lengths it supplies.

Two consequences locate the possible escape from the test.

* A sufficient condition for the retained-weight requirement is that at least a fixed positive fraction of the central weights are in blocks with $`\min\{b_i-a_i+1,D_i+1\}\le B`$. Discard the short blocks whose internal count exceeds $B$. Each has at least $B$ drops and at most $B$ weights, so in total at most $`D=o(n)`$ weights are lost. This covers all profiles with a power bound on their block lengths, even if individual blocks use many NOTs.
* A large block can have nearly linear run count even **on every central weight**. In the raw-wire example after (10), take one block, $`q=\lfloor\log_2(n/\log_2 n)\rfloor`$ and the same redundant NOTs. All $`2^q`$ transcripts have both answers on each central weight. The global count is sublinear, but retaining even one central weight preserves $`2^q`$ runs. This tests an inference about the given list only. Redesign is trivial in that example. No such redesign is supplied for the actual K3 source.

Thus an argument separating signed profile savings from positive-window savings would need to confront long blocks with many unavoidable runs, even after allowing retained weights. Neither the small ordinary circuit hypothesis nor the calculation above proves such a separation or a new numerical saving. Sublinearity alone also leaves the distinct [degree-matched integer comparison](https://github.com/amcnamara/research-complexity/blob/2dd3882e2c2cb1bb9445ba48af6a63b011f073f8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/budgets.md) open.

## Replay and provenance

[Groups.lean](Groups.lean) checks the disjoint pair and ratio bounds given the cumulative drop inequalities, and the adjacent prefix arithmetic. Its Lean 4.19.0 trust-zero declarations use only subsets of `propext`, `Quot.sound` and `Classical.choice`. [groups.py](groups.py) imports [glue.py](glue.py). It checks 21,590 retained subsequences of label lists, 220,980 sparse weight placements and 253,730 groupings with boundary drops. In 87,140 groupings the last bound on the run sum in (14) was attained. These are finite controls. Selection of rows, graph embedding, exact amplification and the all-length argument are hand proofs.

The [extraction references](windows.md#comparison-and-verification) and [assembly references](glue.md) give the closest precedents. I used the Kardeş v1 and Sheshadri v2 preprints, the Fathi v1 working paper of 23 December 2026 and the cited published ticket proofs. Fathi's PDF matched the [ledger digest](https://github.com/amcnamara/research-complexity/blob/8f0fca45466c5466577b0726366cbe46143717f8/metrics/2026-12-25-circuits/documents.tsv). No independent audit or peer-review status is inferred from availability. Searches included the program index, historical search, paired laws, transcript cuts, inversion complexity and disjoint packing. Some historical semantic vectors were stale. The academic snapshot covers arXiv through 25 December 2026, S2AG CS through 10 November and Crossref links through July. Identifier searches left missing citation coverage for the December papers and a conflicting S2AG title on arXiv 2608.07611. I used the actual v2 PDF. Later editions, priority and independent verification remain open.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local
python3 -B "$dir/groups.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Groups.lean")
node graph/github_math.cjs "$dir/groups.md"
```
