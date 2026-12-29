# Reading a cut of contest bits with little storage overhead

[Mean identification cost](partition.md) · [Earlier cut model](contests.md) · [Finite tests](check_records.py) · [Verification lemmas](Records.lean)

The aim is to make an entire chosen cut cheap on **every** word, while short adaptive observations of a uniform word typically leave choices for many of the other edges. These are different requirements. The number of probes will be compared with the total bit length, including all lookup storage.

## Scan sets

Take $H$ fixed vertices, a nonempty edge set $E$ of a simple graph, and an integer $D$ tending to infinity. The graph may depend on $D$. Write $z$ for any binary colouring of the vertices and $`C_z`$ for its cut. We will use $m$ bins. Choose a set $`A_z\subseteq[m]`$ of $`t=\lceil m/\sqrt{D}\rceil`$ bins for each colouring, with
```math
|U|\le m/2\quad\Longrightarrow\quad
\#\{z:A_z\subseteq U\}\le D .\qquad (1)
```
This is possible for all large $D$ by taking $`m\ge 10(D+1)(H+1)`$ and choosing independent uniform $t$-subsets. The probability of failure is at most $`2^{m+H(D+1)-t(D+1)}`$ by a union bound over sets and distinct colourings. Repeated cut patterns across different colourings cause no problem.

Make records of the form $`(e,P,j)`$, with $e\in E$, $`P\subseteq[m]`$, $`|P|\gt m/2`$, and $`P\cap A_z\ne\varnothing`$ whenever $`e\in C_z`$. The copy number $j$ will have $`2^s`$ possibilities. Choose the [partition](partition.md#claim) on $L$ bits with width $s$, normalized mean cost at least $`1-\eta`$ and $`s/L\le\eta`$, where $`0\lt\eta\le m^{-3}`$. Take $L$ large enough that $`s\ge\log_2 L`$ and $`s\ge m+\lceil\log_2(|E|+1)\rceil+2`$. This leaves room to index all records and an unused symbol by $2s$ bits. Each bin will be empty or contain exactly one record.

A record holds when every bin in its own $P$ contains it. Distinct records cannot both hold, since any two required majorities intersect. The block output is the binary vector on $E$ recording which edges have a holding record. It is zero or a unit vector. At cut $z$ we can read the contents of $`A_z`$, check **only the records encountered** against their requirements and return all bits in $`C_z`$. Every holding record for such an edge has been encountered.

The construction is inspired by [Drucker, v3, sections 3.1–3.3](https://arxiv.org/pdf/0808.2662v3#page=5), especially the two directions of lookup on pages 16–18. That construction realizes simultaneous worst-case costs using an adversarial input. Here we need uniform conditional ambiguity, high density of the occupied input length, and many copies of each record that can be realized in common across bins. We build these properties below.

## Two implicit lookups per bin

A bin has length $3L$. Its three independent words on uniform input are a partition input $x$, forward storage $v$ and reverse storage $u$, each of length $L$. Each lookup reads $`b=2048s`$ specified positions in the appropriate storage. These positions may be reused across entries. Assume $b\le L$, as we may.

Here is a fixed realization for a table with at most $`2^{2s}`$ entries and answer length $s$ or $2s$. It has the following guarantee on **any** assignment of at most $L/5$ storage positions. Fewer than $`J=\lceil L/(64s)\rceil`$ entries are exceptional. For any one nonexceptional entry, any one desired answer is still realizable. No simultaneous guarantee for two entries of one table is needed.

* Pick a uniform $b$-subset independently per entry. For a fixed observed set of size at most $L/5$ the probability that at least half of one subset lies inside is at most $`2^b5^{-b/2}\le 2^{-b/8}`$. Union bounding over observed sets and lists of $J$ distinct entries costs at most $`2^{L+2sJ-bJ/8}\lt1`$. Fix successful subsets and mark an entry exceptional when at least half its sites are observed.
* On the selected sites in fixed order use one map from $b$ bits to $2s$ bits whose image remains full after fixing any at most $b/2$ bits. A random map fails with probability at most $`3^b 2^{2s}\exp(-2^{b/2-2s})\lt1`$ for large $s$ by testing all restrictions and answers. Truncate for $s$-bit outputs. These fixed maps are data independent. There is no implicit extra input for their descriptions.

For the piece index $i$ of $x$ look up $`V_i(v)`$ in the forward table. If it is a record index $j'$ and $`U_{j'}(u)=i`$ in the reverse table, store that record. Otherwise the bin is empty. A full read costs at most $3L$. To test membership of **a specified record** $j'$ read the reverse entry, check the indicated piece by its $s$ fixed bits, then read the forward entry at that piece. Cost is at most $2b+s$. This works on every unrestricted input because the piece is unique.

Thus with block length $`M=3Lm`$ every cut costs at most
```math
Q=3Lt+tm(2b+s),\qquad
Q/M\le t/m+4097ts/(3L)=o(1).\qquad (2)
```
Here $m$ grows with $D$, and $\eta$ can be arbitrarily small subject to the earlier bound. All estimates include the storage. The worst-case count uses at most $t$ candidate records, even in a block where many false candidates could require expensive checks.

## What remains possible at an adaptive prefix

Call a bin marked when either of two monotone events happens.

1. The observations in its three words together exceed $L/5$ distinct sites.
2. At most $J$ pieces of the partition remain possible for its first word.

At an unmarked bin choose a remaining piece with a nonexceptional forward entry. It exists since fewer than $J$ entries are exceptional. It is possible to force the bin empty using the unused symbol. It is also possible to force **any** record with a nonexceptional reverse entry. Set the first word to a completion in that piece and use the two lookup guarantees on the other words separately. For any fixed $`(e,P)`$, fewer than $`mJ\le2^s`$ copies are excluded jointly by reverse exceptions across all the unmarked bins. For the last inequality use $`m\le s`$, $`L\le 2^s`$ and $`s/L\le\eta`$ for large parameters.

Let $U$ be the marked bins, with $`|U|\lt m/2`$. Make all unmarked bins empty. No record can then hold. Now take any edge $e$ outside
```math
\bigcup_{z:A_z\subseteq U} C_z .
```
Then $`P=[m]\setminus U`$ meets every scan set whose cut contains $e$. Choose one common copy for $`(e,P)`$ and set all these unmarked bins to this record. Exactly that edge lights up. Hence both zero and the unit vector at $e$ are possible in the block after the very same observed bits. Under uniform input, conditional on a transcript of actual bit queries, each has probability at least $`2^{-M}`$. This lower bound can be extremely small. Using the most likely output as a predictor on one such block would miss the purpose of the construction.

## How many bins can be marked?

Run any adaptive tree reading at most $1/80$ of the input length across any number of independent blocks. Allow repeats, arbitrary computation and independent coins. The following simultaneous bound will be used even if reads in different blocks are interleaved.

The first condition marks a fraction at most $`(3/80)/(1/5)=3/16`$ of all bins. For the second, fix one bin and all randomness and words other than its first word. Simulate to the end of the tree. If at most $L/5$ bits across that bin were probed and its remaining list has size at most $J$, finish identifying the piece by testing **all but one** of these remaining candidates. This needs at most $`(J-1)s\le L/64`$ further first-word reads and saves at least $3L/4$ against reading all $L$ sites. On the complement, finish by reading all remaining sites. This is an exact identification procedure, so the stated saving occurs with probability at most $`4\eta/3`$ under the uniform first word. The fixing is legitimate even when the simulated procedure uses lookup outcomes, since those outcomes must be obtained from probed bits.

Average over bins and apply Markov. Except with probability at most $`128\eta/3`$, the fraction of bins in the second condition but outside the first at termination is at most $1/32$. With that exception, at most a $7/32$ fraction of all bins are marked. Consequently at least a $9/16$ fraction of the blocks have strictly fewer than half their bins marked, **throughout** the tree path. Every one of these blocks has at most $D$ scans completely marked through that path by (1).

## Verification

[Records.lean](Records.lean) proves the common-copy incidence step, the correctness of exposing a holding record on a crossing edge, incompatibility of overlapping records and two saving inequalities. On pinned Lean with trust zero and warnings fatal, the two logical record facts use no axioms. The rest use only `propext`, `Classical.choice` and `Quot.sound`. The scan and storage constructions, correspondence with the [partition lemma](partition.md) at `85746699e97593a87bdfb942a7d70c5d3e47dd98`, and adaptive marking probability are hand proofs.

[check_records.py](check_records.py) checks 324 restricted entry images for a small parity lookup and 4,096 forward and reverse membership tests. A second instance uses four vertices and five bins with 72 records omitting copy numbers. It checks 38,598 cut replies in configurations with a potential record, a disrupted candidate or two competing candidates. It also checks 5,184 possible individual flips outside covered edges, keeping the marked bins fixed. The finite cases test the implications using small sets, without taking an asymptotic limit.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_records.py
```
