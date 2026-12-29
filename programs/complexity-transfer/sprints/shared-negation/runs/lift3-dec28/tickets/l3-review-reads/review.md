# Two tested weights with a read-twice proof per minterm

**Both bounds are confirmed** for the [assigned part of item 2](https://github.com/amcnamara/research-complexity/blob/ca6ac5be4f03fc6d57d92044363f26241c8da4f8/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-two-uses/record.md) of `l3-two-uses`. For each fixed $`a\gt0`$, let $`A=\max(1,a)`$. At all sufficiently large orders, a circuit of size at most $`P^a`$ satisfying the hypotheses below must have

```math
 g\lt 10(\lfloor 128A\rfloor+1).
```

In particular $`g\ge10250`$ is impossible under the literal $`P^8`$ cap. This is a sufficient exclusion threshold. Sharpness, optional filters, extra signals and bounds on unrestricted circuits are outside the verdict.

Keep the [labelled Lift2 family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) fixed before the circuit, including the split trees, requests, matching, labels and first-core singleton charge. At both integer weights $`4v\le w\lt w+g\le12v`$, the same positive circuit on $P=16v$ raw ports accepts all supersets of coherent edge-address rows and rejects all subsets of common table words satisfying the charges. It is deterministic, exact and nonuniform. Count each binary AND or OR once. Inputs, wires, fan-out, depth and constants are free.

For each inclusion-minimal true set on the **whole cube**, require one accepting proof reading each raw input at most twice. OR chooses one child and AND uses both, with all occurrences unfolded. This is an existential restriction on proofs. I checked the [placement](../l3-two-uses/placement.md) and [count](../l3-two-uses/pieces.md) by allowing different proof shapes, even different placements of holes, behind the same ordered list of physical wires.

## Getting many tests on the fixed host

Take $n$ a multiple of 32 of order $`v^{1/4}`$. We will fix a constant number $T$ of partitions of its positions into blocks of four. Each block occurrence $e$ has its own bit $`x_e`$, even if two partitions have identical blocks. Write $`N=Tn/4`$ and $`u_i(x)=\bigoplus_{e\ni i}x_e`$. Use one terminal per bit and one per parity position. Binary equality trees copy each bit to its four positions. At each position a binary XOR tree combines the incoming bits and feeds its terminal. A stem and two branches give degree three at each internal vertex. This graph is simple and has order $O(Tn)$.

**Routing.** Only the supplied connected four-regular host and its uniform positive edge expansion are needed. The [core matching estimate](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) bounds the smaller side of any cut by a constant times its boundary. No lifting or degree lower bound enters.

Here is a check of the [walk construction](https://github.com/amcnamara/research-complexity/blob/9b9070f9270e96a698a3d57173fe22a429c68523/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/paths.md#obtaining-the-paths). With expansion $`\eta`$, summing the boundary inequality for level sets of $`f^2`$ for a nonnegative $f$ supported on at most half the vertices gives

```math
 \eta\sum_i f_i^2\le\sum_{ij\in E}|f_i^2-f_j^2|
 \le \left(8\sum_i f_i^2\sum_{ij\in E}(f_i-f_j)^2\right)^{1/2}.
```

The last step is Cauchy–Schwarz and degree four. Apply this to the positive and negative parts after subtracting a median from a mean-zero vector. Their energies sum to at most the original energy and their squared norms sum to at least the original squared norm. The half-lazy walk therefore has spectral gap at least $`\eta^2/64`$ and nonnegative spectrum. After $`l=O(\log v)`$ steps all entries differ from $1/v$ by at most $1/(2v)$.

Divide each auxiliary edge into $`\lceil v^{1/8}\rceil+4`$ segments as in the pin. Place the resulting vertices independently uniformly, and take independent walk bridges given their endpoints. After averaging over endpoint choices, the likelihood ratio for a segment trajectory from $i$ to $j$ is $`1/(v M^l_{ij})\le2`$ relative to a stationary walk, where $M$ is the transition matrix. Indeed, the sampled endpoint pair has probability $`1/v^2`$ while a stationary pair has probability $`M^l_{ij}/v`$, and the conditional trajectories agree. Nonincident segments are independent. Their chance of meeting is at most $`4(l+1)^2/v`$. With $`O(Tnv^{1/8})`$ segments the sum over pairs tends to zero. We can keep every edge.

Take the union of incident first segments as a connected region at each original vertex. Regions are disjoint. In each chain, a shortest connecting path in the middle segments avoids the two regions internally. It cannot meet other regions or middle paths because those segments are nonincident. Each region has at most three contacts. A spanning tree connects them to their median by disjoint arms except at the median, allowing a zero-length arm. This realizes the graph by paths on $o(v)$ host vertices.

**Weights.** Use only equal triples at equality nodes, even triples at XOR nodes and equal pairs on path interiors. Keep unused address entries zero. At each terminal enable just its designated tuple, setting the used bit to $`x_e`$ or $`u_i(x)`$. Elsewhere include the zero tuple. These masks contain a coherent choice. Their initial weight is $`v+o(v)`$. Filling exterior ports alone can reach $`16v-o(v)`$, so one padding works for every word at $w$, even at the lower endpoint. Later doubling at most $g$ terminal rows leaves room to add exterior entries to reach $w+g$, even at $12v$. Exterior padding will see only zero slopes in the negative test.

## Cutting a proof without losing shared gates

On the coherent input for $x$, choose any minimal true subset by inclusion. It is globally minimal because every subset of it lies in the original input. A qualifying proof on that subset still works on the original input, even if the subset lies at a weight with no promise. There is a single enabled port at each parity terminal. Mark all leaf occurrences of these ports. There are at most $2n$ marks. No read bound on a restricted variable obtained by identifying different raw coordinates is used.

Put $t=n/16$. Process the unfolded proof from the leaves up. As soon as a remaining subtree accumulates at least $t$ marks, record its output wire and remove the piece, leaving a hole of zero mass. Each child contributed at most $t-1$ marks and $`t\ge2`$ eventually, so each removed piece has fewer than $n/8$. There are at most $`2n/t=32`$ removed pieces. Include the residual output piece even if it is only a hole. This gives at most $B=33$ pieces.

The following simplification independently checks the parent's count. A piece proves its output whenever its own leaves are present and **all earlier recorded wires** are true. This follows by replacing each hole by its true wire. Thus for two proofs with the same ordered list of recorded wires, use either donor at each index, independently. Induction through the list forces every output, including the last, whose name is fixed. This works even if the same physical producer occurs repeatedly and the proofs choose different OR children. The mixed proof needs no read bound. [Pieces.lean](Pieces.lean) checks this argument and preservation of leaf counts. Parent indices can be omitted. At physical size $s$ the number of lists, including their lengths, is at most

```math
 33 S^{32},\qquad S=s+P+2.
```

For each position $i$, let $`A_x(i)`$ be the set of piece indices using its parity port. It has size at most two, and each index occurs at fewer than $n/8$ positions. Large overlap between the two children of a single AND creates no difficulty for this count.

## One choice of partitions works before the proofs are known

Call a block good for $x$ if its four sets of indices are pairwise disjoint. First fix any possible assignment of index sets with the stated bounds. In a random permutation examine the first $`M_0=n/32`$ consecutive groups of four. During exposure at least $7n/8$ positions remain before each choice. After $j$ choices in the current group, at most $2j$ indices exclude at most $`2jn/8`$ positions. The three successive conditional success probabilities are at least $5/7$, $3/7$ and $1/7$. Thus even $`\gamma=1/343`$ is a valid lower bound on block success conditional on every prior group.

For the number $G$ of good groups, repeated conditioning gives $`\mathbb E[2^{-G}]\le(1-\gamma/2)^{M_0}`$. The probability of $`G\lt\gamma M_0/4`$ is at most $`\exp(-\gamma M_0/4)`$ by Markov's inequality. Take $`T=64\cdot4\cdot33\cdot343`$ independent permutations. There are at most $`2^{33n}`$ assignments of index sets. The chance some assignment fails in every permutation is at most $`2^{33n}\exp(-66n)\lt1`$. Fix a successful family **before routing**. This removes any dependence of the choice on the final proofs. For each word choose one successful partition and

```math
 m=\lfloor\gamma M_0/8\rfloor=\lfloor n/87808\rfloor
```

of its good blocks.

## Why a collision forces an error

Assume $`10k\le g`$ for a fixed positive integer $`k\le m`$. For each word $x$ and each set $F$ of $k$ of its chosen good blocks, record the ordered wire list, partition number and $`z=x\oplus{\bf1}_F`$. Suppose $(y,U)$ has the same record. Distinct pairs must have distinct flip sets. Choose $`e\in F\setminus U`$. The changed information bits are exactly $`F\mathbin{\triangle}U`$ in one partition. Thus at each of the four positions in $e$ exactly one incident bit changes, the bit for $e$.

Pick any $`i\in e`$. Use pieces from $x$ at the indices $`A_y(i)`$ and from $y$ elsewhere. Those at most two indices touch at most two of the four disjoint sets for $x$. Choose $`j\ne i`$ in the block with $`A_x(j)\cap A_y(i)=\varnothing`$. There is no demand for the tuple from $y$ at $i$, or from $x$ at $j$.

For a direct check, take the **union** of the two coherent masks, retaining at $i$ only the tuple from $x$ and at $j$ only the one from $y$. This works even if either row is missing from the mixed proof. All chosen leaves are present, so the output is one. At most $2k$ information rows and $8k$ parity rows could have changed. Add exterior ports to reach $w+g$.

Here is the common table certifying that this mask must be rejected. Select the two parity equations at $i,j$. Give all wires of those XOR trees slope one, and the other XOR trees slope zero. At each equality node propagate the XOR of the two branch slopes to the stem. Keep each slope constant along its path and set every unused slope to zero. On every row the dot product of the slope vector with the address tuple is constant over the enabled tuples.

- Internal contributions vanish by the equality, relay and even-parity constraints. Exterior contributions vanish even on full rows.
- Only the two selected parity terminals and the information terminals appearing an odd number of times in their equations can contribute. The changed bit for $e$ cancels. All other changed information bits are outside both equations. Any additional common bits also cancel.
- With both parity values from $x$ the sum of contributions would be even. Using the opposite value at $j$ makes the sum odd.

Call the contribution vector $b$ and the fixed charge $c$. Their XOR has even sum. On a spanning tree, set offsets from leaves inward to meet these vertex demands, setting other offsets to zero. The root demand holds by parity. For edge $f$ with offset $`p_f`$ and slope $`s_f`$, use the same two-entry table $`z\mapsto p_f\oplus s_f z`$ at both endpoints. Every enabled tuple now meets its charge. Hence the padded input is in the required negative closure, contradicting acceptance. Selecting just one equation likewise shows that flipping its parity terminal alone gives a negative at $w$.

The records are therefore injective. Cancelling the $`2^N`$ possible words against the $`2^N`$ possible centers gives

```math
 \binom{m}{k}\le 33 T S^{32}.
```

Since $`m=\Theta(P^{1/4})`$, the left side grows as $`\Theta_k(P^{k/4})`$ and the right is $`O(P^{32A})`$. Take $`k=\lfloor128A\rfloor+1`$. This fixed $k$ fits eventually. At degree eight the two exponents are $`1025/4`$ and $256$. The contradiction is strict even at $g=10250$. No correctness at intermediate weights was used.

## Independent checks and prior work

I had reviewed this run's earlier merge, scores, windows, cover, formula, face, projection, band and residual results. I knew the host and related questions about sharing. Before the parent was disclosed I froze a test of duplicated cones, different OR choices at one shared gate, minimal supports, surplus at both extremes and crossed proofs exceeding two occurrences. The published freeze records the exposure. All ten hashes, including the [parent result](../../results/l3-two-uses.json), matched the designated revision.

From the root with the pinned Git object and sibling Mathlib build, run `python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-reads/verify.py`.

- [Overlap](overlap.py) tests a 46-gate circuit with repeated physical roots, two choices at the same unfolded OR and a separate accepting route. The four minimal supports each have a qualifying proof. All 16 distinct mixes activated every recorded wire and the main branch. Eight exceeded two occurrences, reaching four. In an initial control the auxiliary inputs themselves occurred four times in an original proof. The checked example separates the two pairs of controls and verifies the read bound on every raw input.
- [Tables](tables.py) uses a separate 1,446-vertex simple four-regular control with two overlapping partitions, equality trees, XORs and relays. It verifies coherent choices and every enabled port against explicit common tables for 64 single flips and 144 mixed masks, including 48 double cancellations. Padding includes both central endpoints and exact gap 10,250. This finite graph tests the table argument. The embedding into the prescribed family is proved above.
- [Pieces.lean](Pieces.lean) checks the abstract binary proof cut with exact leaf counts, the 32-name bound and independent splicing given the gate implications. Lean 4.19.0, Mathlib `c44e0c8ee`, trust zero and warnings as errors gave `propext` and `Quot.sound` for `names` and `splice`, additionally `Classical.choice` for `cut`. The circuit interpretation, universal partitions, routing, common table construction and asymptotics are hand proofs.
- [The runner](verify.py) also checks the pinned `Splice.lean` and only the relevant `good_blocks` and `splice` tests from `controls.py`. All five lemmas passed, with no axioms reported for `odd`, `propext` and `Quot.sound` for `fill` and additionally `Classical.choice` for the other three. The finite tests passed 50,625 index assignments and 55,296 hybrids. The pinned injection lemma assumes the compatibility implication tested by the negative construction.

The [earlier test](https://github.com/amcnamara/research-complexity/blob/9b9070f9270e96a698a3d57173fe22a429c68523/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/record.md) used a single split with many exclusive links, available for read-once proofs. Here several small pieces and cancellation of one changed information bit remove the need for that split. The present proof still needs a per-input bound. A total leaf budget alone would allow the other donor to use too many pieces at the selected position.

[Jukna, v3, Definition 2](https://arxiv.org/pdf/2207.08701v3#page=8) describes the existential degree condition in terms of monomials. Unfolding chooses their factors, and on a minimal true set every supported input must occur. [Lemma 8](https://arxiv.org/pdf/2207.08701v3#page=24) separates one and two reads on a different function. [Xiao and Huang, v1, Theorem 3](https://arxiv.org/pdf/2612.38952v1#page=4) counts coverage by read-once accepting walks in branching programs. Here the witnesses branch at ANDs and may repeat raw inputs.

I searched the program and historical indexes lexically and semantically for bounded reads, proof trees and monotone circuits. The local history reported staleness. I checked both citation directions for `2207.08701` and [its journal DOI](https://doi.org/10.1016/j.dam.2024.09.023), `2612.38952` and its arXiv DOI, and `2201.02173` and `10.1016/j.dam.2024.09.028`. The S2AG CS v2 snapshot is dated 10 November 2026 with citing years from 2020, Crossref links July 2026 and arXiv metadata through 25 December. The two Jukna records differed. S2AG lacked a resolved record for the December preprint and the last journal DOI. I used the named preprint versions and did not reconcile every edition. Priority remains open.
