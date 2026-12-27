# Leave whole blocks out of the XOR matching

**MERGE · Decision upper bound.** Let $`N=2^n`$, $`s=n^2`$, $`H=s\log_2 s`$, $`B=2^m=\Theta(n^4\log n)`$ and $`L=N/B`$. Write $Y$ for the truth tables of circuits of size at most $s$ on their $n$ address inputs. Every AND and OR is binary, NOT is unary, and each gate and constant costs one, with free input references, fan-out and output designation. In fact the upper bound works for any nonempty catalogue with $`\log_2|Y|\le h=\lceil2H\rceil`$, which includes this slice by [the gate count](https://github.com/amcnamara/research-complexity/blob/584f270cc5aa0108cfe9d90b2cfc9d8d01c32570/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing/lower.md#a-shared-word-on-any-large-set-of-suffixes).

The saving can be **superlinear in the number of blocks**. Leave $`\lfloor L/H\rfloor`$ whole blocks unmatched. Each of them can report a live restriction or failure using $`H+O(s)`$ bits. This gives an upper bound of $`S=N/2-\Theta(Ls)`$ ordinary gates at $`Q\le(6+o(1))L`$ queries for the stated circuit catalogue.

More generally leave **any** $u$ positions unpaired, with $`P=N-u`$ even. Let $`U_i`$ be the unpaired positions in block $i$, and $`Y_i`$ the restrictions of $Y$ to $`U_i`$. Put
```math
 c_i=\min\{|U_i|,\lceil\log_2(|Y_i|+1)\rceil\},\qquad C=\sum_i c_i.
```
Assume $`C=O(L)`$ and $`u=o(N)`$. There is a fixed exact decision circuit on all tables with the following charges.
```math
 S=(N-u)/2,\qquad Q\le C+(5+o(1))L,\qquad
 W_{\rm query}\le BC+(5+o(1))N,\qquad J=O(n/\log n). \qquad (1)
```
The preliminary gates are disjoint two-input XORs, one ordinary binary gate each, with $`2S`$ pins. The $Q$ subsequent gates each output one arbitrary bit. Count all their pins, including repeated ones, in $`W_{\rm query}`$. Their maximum arity is $`B+o(B)`$, each reads raw positions from at most one block and $J$ counts query gates on the longest path. The constants in (1) are upper estimates. For the whole-block choice above we have $`C\le(1+o(1))L`$ by the sharper catalogue bound $`\log_2|Y|\le H+O(s)`$. Thus $`W_{\rm query}\le(6+o(1))N`$. For $`u=O(L)`$ arbitrary positions we may simply spend $u$ identity queries with $u$ pins and save $`u/2`$ ordinary gates. The assumptions also allow any fixed multiple of $`L/H`$ whole blocks.

The [supervisor's hour-six proof](https://github.com/amcnamara/research-complexity/blob/2a224a40333880d2879fd1bed8b967cb8b20640e/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-092444-hour-06.md#a-matching-that-can-be-read-from-one-block-at-a-time) uses ordinary NOTs on unpaired positions and two reference checks. The changes here are to pass the unpaired bits through paid queries instead, to bound distances on the paired set alone, and to choose the orientation from fixed endpoints before collecting a single list. No projection tuple is returned.

## Two simultaneous matching properties

Set $`k=\lceil16H/n\rceil`$. Match the $P$ positions uniformly. Denote by $`R(x)`$ the $`P/2`$ XORs followed by the $C$ code bits for unpaired positions. For each block use the shorter of the raw word on $`U_i`$ and an injective index on $`Y_i`$ with a further symbol for all absent words. Each output bit is a single query confined to that block. For **any** $x$ and $`y\in Y`$, equality of compressed words implies exact equality on all unpaired positions. An absent word cannot have the live index of the representative's restriction. Write $v$ for the indicator of the paired set. There exists one matching with both properties below.

1. If $`x,y\in Y`$ and $`R(x)=R(y)`$, then one of $y$ and $`y\oplus v`$ is within Hamming distance $k$ of $x$.
2. Every set of $a$ blocks with $`1\le a\le k`$ induces fewer than $`2a`$ matching edges. Edges within one block count once, and different edges between the same blocks count separately.

For the first claim fix two positives that agree on the unpaired bits. If the parities agree, both the difference set among the paired positions and its relative complement are unions of whole edges. For the smaller side, of size $`j\le P/2`$, odd size is impossible. For positive even size the probability is
```math
 \prod_{i=0}^{j/2-1}\frac{j-2i-1}{P-2i-1}
 \le (j/P)^{j/2}.
```
For $`k\le j\le P/2`$, concavity bounds $`(j/2)\log_2(P/j)`$ below by the minimum of its endpoint values, at least $`(8-o(1))H`$. A union bound over at most $`2^{2h}`$ pairs suffices. Considering only the difference itself would fail for complements. In the perfect matching the two constant tables are an immediate example.

For the second claim use the crude bound $`(aB)^{4a}`$ on ways to specify $`2a`$ disjoint edges. Any specification occurs with probability at most $`(2/P)^{2a}`$ by exposing partners successively, since $`4k=o(P)`$. Including block choices the failure probability is at most
```math
 \sum_{a=1}^k L^a(aB)^{4a}(2/P)^{2a}
 \le\sum_{a=1}^k (16k^4B^2/L)^a=o(1).
```
Fix both properties. For each possible list of at most $k$ blocks, assign **all** induced edges to endpoints, at most two per block. Any edge subset has size at most twice its number of incident blocks by property 2. Hall's theorem with two slots per incident block gives the assignment. A loop can use either fixed endpoint in its own block.

## Verify the compressed input first

Use [SYNTH's sparse membership transfer](https://github.com/amcnamara/research-complexity/blob/ec67df9554aec0a443ba4244e83cde6ae84cb0be/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-sparse/transfer.md) on $`R(Y)`$. Here the detector reads only preliminary answers and unpaired code outputs. We require both an identifier separating the positive images and **exact membership** in the image. A negative may share an identifier with a positive image.

For clarity the following count adapts that transfer to $`M=P/2+C=(1/2+o(1))N`$ inputs. Let $`F=2^{\lfloor n/10\rfloor}`$ and $`D=\lfloor N^{1/5}\rfloor`$. Pad the compressed input by fewer than $F$ fixed zeros to the next multiple of $F$, of length $`M'`$. Use three independent uniform partitions into sets of size $F$, taking one parity per set. For any nonempty difference of size $`j\le D`$ missed by one partition, the positions pair off inside its sets. Odd $j$ cannot be missed. A given pairing fits with probability at most $`(2F/M')^{j/2}`$. At most $`j^{j/2}`$ pairings are possible. The probability of any simultaneous miss is bounded by
```math
 \sum_{j=2}^D\binom{M'}j(2jF/M')^{3j/2}
 \le \sum_{j=2}^D (C\sqrt{DF^3/M'})^j=o(1)
```
for an absolute constant $C$. Fix successful partitions. For more distant distinct positive images, also sample $`\lceil(2h+2)M'/D\rceil`$ fixed positions with replacement. The probability of missing a given such difference is at most $`e^{-2h-2}`$, so these samples can separate all the remaining pairs. Compress the resulting $`O(N^{9/10})`$ bits to $`2h+2`$ by a binary linear map injective on the positive images. Independent uniform rows suffice by the union bound.

One query per chunk of at most $B$ compressed positions checks whether any positive image has both the identifier and the observed chunk. AND the results. All witnesses must be identical by injectivity, so all checks pass exactly on $`R(Y)`$. This is the [common witness test of Chen, Jin and Williams, Theorem III.4 and Algorithms 1–2](https://conferences.computer.org/focs/2019/pdfs/FOCS2019-7pBwCpNH4Mz2L4MJWVl6Xp/5ScL7GgiEnHPjewpfISl0N/B38JapkkBgqolhJJCWLrC.pdf#page=8), at these chunk sizes. For the parity detector attribution see [SYNTH's comparison](https://github.com/amcnamara/research-complexity/blob/ec67df9554aec0a443ba4244e83cde6ae84cb0be/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-sparse/transfer.md#the-two-sources-and-a-direct-derivation).

With fan-in $B$ on data, a parity on $z$ bits needs at most $`z/(B-1)+1`$ calls and depth $`O(1+\log_B z)`$ by expanding shallowest leaves in a full tree, shortening the final expansion to give the desired number of leaves. The partitions cost $`3M'/(B-1)+O(M'/F)`$ queries with $`3M'+o(N)`$ pins. The linear map takes $`o(L)`$ queries and $`o(N)`$ pins since $`hN^{9/10}=o(L)`$. The covering checks and their AND use $`M/B+o(L)`$ queries and $`M+o(N)`$ pins. Together these are $`(2+o(1))L`$ queries and $`(2+o(1))N`$ pins, excluding the $C$ code queries. All these trees have depth $`O(n/\log n)`$.

## One orientation, including on negatives

For each valid identifier fix one representative $`y\in Y`$ of its positive compressed word. Take any $`2k+1`$ distinct paired positions. Obtain their bits by that many identity queries. A single further query compares them with the corresponding bits of $y$ given the identifier. If more than $k$ disagree, use $`z=y\oplus v`$ as reference. Otherwise use $`z=y`$. Invalid identifiers may use dummy data. For a positive input one candidate is within $k$ errors by property 1, so the majority always chooses it. The other candidate need not be positive. For **every** input passing compressed membership, $`R(x)=R(z)`$ holds regardless of the majority.

Use one query at each block, reading the whole block, orientation and identifier, to flag any difference from $z$. List up to $k$ flagged block addresses, rejecting on overflow. Use [the supervisor's address list](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md#pick-a-reference). Group $B$ flags first. Each node reports $`w=O(kn)=O(H)=o(B)`$ digits including length and overflow, with one query per digit. Higher nodes combine $`\lfloor B/w\rfloor=\Omega(n^2)`$ lists at a time. The cost is $`O((L/B+1)w)=o(L)`$ calls and $`o(N)`$ pins. No positive overflows.

By equality of compressed words, the difference is a union of whole edges internal to the list. Use two queries per block on that block, identifier, orientation and list. Each reports whether the endpoint in its assigned slot differs, or returns zero for an unused slot. These are fixed pins and truth tables, including the choice of the assignment as a function of the list. For each list rank and slot separately, use groups of $B$ replies plus the list to select that rank's reply, then OR up a tree. This takes $`O(k(L/B+1))=o(L)`$ calls and $`o(N)`$ pins.

A final query sees the guards, list, identifier, orientation and $`2k`$ packed replies. It rejects a failed guard or overflow. Otherwise it tests the table specified by toggling the reported edges of the reference. This is the **actual** input, since every possible difference edge has an assigned endpoint and equal XORs force equal changes at its ends. Thus all negatives are handled, including those with a valid compressed word and no overflow. The query is one arbitrary Boolean function, with no ordinary implementation asserted.

The flags and endpoint replies use $`3L`$ calls and $`3N+o(N)`$ pins. The orientation costs $`o(L)`$ calls and $`o(N)`$ pins. All fixed gates can use a single language tagged by size and number, with two auxiliary constant queries at reserved lengths on a single block and $`O(n)`$ pins per tag. This adds $`o(N)`$ pins. The total satisfies (1). No routing choice creates a new input wire.

**Two-pass control.** Alternatively run the flags, list, endpoints and final check twice, once against $y$ and once against $`y\oplus v`$, then OR the answers. This costs at most $`C+(8+o(1))L`$ queries and $`BC+(8+o(1))N`$ query pins. Property 1 guarantees at least one nonoverflowing pass on each positive. Every nonoverflowing pass after the image check replays the input, even on a negative. For partial matchings both passes leave the unpaired positions as they are. Only the first pass would reject the all-ones table with a perfect matching and the all-zero representative once $`L\gt k`$.

## Verification

[Pairs.lean](Pairs.lean) checks the orientation rule from the two distance bounds and exact reconstruction from equality of unpaired bits and parities, agreement outside the list and the stated endpoint cover. Lean 4.19.0 reports `propext` and `Quot.sound` for `complementary` and `orientation`, `propext` for `edge` and those two axioms with `Classical.choice` for `replay`. Existence, Hall's condition, circuit realization and costs remain hand proofs.

[pairs.py](pairs.py) checks 1,364 matching events exactly, then 32 partial or perfect matchings on four blocks with an explicit 16-element positive set per case. The checks include 352 lists, 18 cases with loops, 131,072 inputs, 256 positive flips and 1,592 successful reconstructions. Omitting the image guard causes 458 false acceptances. Eight additional trials with a whole unmatched block, three live words and an absence symbol checked 32,768 inputs and 344 successful replays. Their guard-free control has 110 false acceptances. The [supervisor's separate two-pass checks](https://github.com/amcnamara/research-complexity/blob/2a224a40333880d2879fd1bed8b967cb8b20640e/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-092444-mixing.py) were replayed as well.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-preprocess
python3 -B "$P/pairs.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/Pairs.lean")
```
