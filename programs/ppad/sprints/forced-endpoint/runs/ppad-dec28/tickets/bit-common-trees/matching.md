# Every common tree has a large promised identity matrix

**TENSOR · bit-common-trees · sharing · candidate.** At locality $K=2$, every Boolean completion of the [forced bit](../../../../../../CONTROL.md) has exponential rank on some edge of **each** binary tree on the printed bits. Even descriptions with exactly one answer, a source path of at most two edges and no other edges force the lower bound. A separate choice of tree for each wiring can make this particular family cheap.

## Model and bound

Fix $`m=2n+2`$ with $`n\ge1`$. Use two distinct ordered names per output, in increasing order, numbered from zero. Each has $`w=\lceil\log_2 m\rceil`$ bits. Pad a smaller support with ignored inputs. Each record ends in the four truth bits in lexicographic order. Print the $m$ successor records followed by the $m$ predecessor records. Thus $`q=2w+4`$ and $`N=2mq`$. The length fixes $m$. All positions, including every wire bit and unused truth entry, are accessible at once. No extra features, randomness, preprocessing or multiplicity of leaves are allowed.

Let $F$ range over all Boolean functions on those $N$ bits agreeing with the forced colour on every valid promised description. Malformed and mixed inputs are free. Regard the values as elements of $`\mathbb F_2`$. For each full rooted binary tree $T$ with these labelled leaves, the matrix $`M_e(F)`$ has the assignments below edge $e$ as rows and the rest as columns, with entries given by $F$. Then

```math
2^{\lceil 2n/3\rceil}
\ \le\ \min_{F,T}\max_{e\in T}\mathop{\mathrm{rank}} M_e(F)
\ \le\ 2^{2m-1}.
```

In particular the optimum is $`2^{\Theta(m)}=2^{\Theta(N/\log N)}`$. This uses unbounded nonuniform choice of the **same** tree and completion for all inputs of one length. The lower bound works over any field. The Boolean upper bound here uses characteristic two.

A scalar tree tensor network across $e$ with bond dimension $`D_e`$ has $`M_e=\sum_{i=1}^{D_e}u_i v_i^\top`$ by contracting the two sides separately. Rank is at most $`D_e`$, also with cancellation. On the same cut a sum adds the bounds and a pointwise product multiplies them by expanding pairs of indices. Thus for a sum of networks on a common tree, the sum of their bond dimensions at one edge must reach the lower bound. For a single network it also lower bounds the number of active indices there and hence the number of explicit nonzero coefficients touching that edge. This does not price descriptions that generate huge tensors implicitly.

## How one matching enters the promise

Fix any perfect matching of the $2n$ data sites, enumerate its pairs $`(i_j,k_j)`$ with smaller site first, and fix arbitrary data bits $`d_i`$. A vertex consists of two tag bits and a payload $u$ of $2n$ bits. The first tag bit is the colour. The first $n$ payload bits $`g_j=u_j`$ serve as guards, independent of which sites are matched. The tag maps are as follows.

| Input | Successor | Predecessor |
|---|---|---|
| 00 | 01 | 00 |
| 01 | 10 | 00 |
| 10 | 00 | 01 |
| 11 | 00 | 00 |

For each site $i$ in pair $j$, the successor payload output at $i$ reads the low tag bit and $`g_j`$. Its table is $`(0,1,d_i,0)`$. The predecessor payload output at $j$ is the XOR of input payload sites $`i_j,k_j`$. Its last $n$ outputs are zero. All tables have the specified arity. Both inputs of every data table are essential for either value of $`d_i`$. Importantly, **each data bit occupies exactly one fixed physical position** in the print, for every matching. Changing the pairing only changes wiring. Given the list of pairs, constructing the records takes $`O(N)`$ bit writes with indexed storage and no tests of data equality.

Write $`s=(00,0)`$ and $`a=(01,0)`$, with zero payload. We have $`P(s)=s`$, $`S(s)=a`$ and $`P(a)=s`$. The only possible mutual tag transitions are from 00 to 01 and from 01 to 10.

* From tag 00, each pair receives two copies of its guard. All their XORs vanish, so the predecessor of the proposed successor is $s$. This gives just $`s\to a`$.
* From tag 01, a guard equal to one erases both bits in its pair. Their XOR is zero, contradicting recovery of that guard. Thus every mutual tail has zero guards. The last $n$ bits must also be zero. Now the proposed payload is $d$ and recovery of every guard holds exactly when every pair agrees.

Hence the only possible additional edge is $`a\to(10,d)`$, present exactly on agreement. Every other vertex is isolated. The unique answer is that red target on agreement and $a$ otherwise. This checks the entire graph even on inconsistent guards.

## What changes with the order of choice

For a fixed matching, cut the data leaves in any way and let $k$ be the number of split pairs. Pin all other printed bits to the matching description. The matrix then has rank exactly $`2^k`$. Each crossing equality contributes a two-by-two identity. Each internal equality contributes a factor on one side. Alternatively, fix all unsplit data to zero for an identity minor and sum over the $`2^k`$ possible common crossing words for the upper bound.

In particular the split taking one site from each pair costs $`2^n`$. A tree joining mates first has maximum rank two on this face. It can extend the **restricted** task by ignoring the pinned positions, using width two at data leaves, equality at their parents, scalar products above them and $`O(N)`$ entries. This paired tree can evade the first split. Its extension need not answer other promised wirings.

Now choose any tree on the full print. Give weight one only to the $2n$ data positions. Starting at the root, descend to a heavier child until the first node with weight at most $`4n/3`$. Its parent was heavier, so this edge has at least $`2n/3`$ marked leaves on either side. Let $h$ be the smaller count. Choose a matching pairing **every** one of those $h$ sites across the edge, pairing the remaining even number inside the larger side. Freeze its wiring and all other constants on their respective sides. Fix internal pairs to zero. Each row word and column word of length $h$ now combine to a promised description. In matched order the entry is one exactly on the diagonal. All $`2^{2h}`$ entries survive every off-promise choice.

The cut and its identity submatrix depend only on the tree. In particular changing the Boolean completion separately even for this one cut would not help. A fixed permutation of the printed positions just renames the tree's leaves. If the wiring can instead select a new topology on each input, each matching admits the paired construction.

On the data leaves alone this minimax calculation is sharp when measuring the worst pinned matching. Partition the sites into three groups of sizes differing by at most one and attach their binary subtrees at a degree-three centre, rooting by subdividing an edge. For two sites use one split. Every edge has a side of size at most $`\lceil 2n/3\rceil`$. This upper bound allows different tensors per matching on that one tree. The next upper bound pays for the entire print.

## A Boolean completion of controlled rank

Take the parity of the number of mutual edges crossing the colour cut, in either direction. The parity of incident edge ends at red vertices counts red endpoints modulo two, since a vertex with both edges contributes twice, including a loop. Internal red edges contribute twice and blue edges contribute zero. All endpoints together have even cardinality by the same degree sum. The distinguished source is blue, leaving an odd number of answers. Hence crossing parity agrees with the promise. On malformed names set the corresponding record predicate to zero.

For each ordered vertex pair $`(u,v)`$ of opposite colour use the product of the $2m$ record predicates for $`S(u)=v`$ and $`P(v)=u`$. Sum these $`D=2^{2m-1}`$ products over the field. Each product is a pure tensor over whole records. Choose a binary tree of records and replace each record with a tree whose two children each have $`w+2`$ leaves. A bond above a whole record carries the common pair index, enforced by equality at internal nodes. Within a record transmit the assigned substrings up each half, then tabulate the predicate for the pair index and the two half words. These internal dimensions are at most $`2^{w+2}\le D`$. With dense arrays this costs at most $`O(ND^3)`$ one-bit entries plus $`O(N\log N)`$ bits for the labelled tree and $`O(N\log D)`$ for dimensions. The argument concerns representation size only.

## Boundary of the inference

Even on the whole matching family the output has a small Boolean formula. For each of the $n$ XOR records of $P$, its two printed names select data bits. An equality-to-name test and a disjunction over the $2n$ slots implement each selection with $`O(nw)`$ binary gates. Compare each selected pair and conjoin. With both polarities expanded this still costs $`O(n^2w)`$, without gate sharing. This family therefore refutes a polynomial size conversion from arbitrary Boolean formulas to common trees that is required to work on every such restricted promise. A conversion specific to separators correct on the full domain remains open. No general circuit or time lower bound follows.

## Comparisons and verification

The independent prediction recorded before the comparison was that a paired tree would evade one matching and that pairings selected on common raw slots would resist tree choice. The cut method has precedents.

* [Itsykson, Knop, Romashchenko and Sokolov, ECCC TR19-001, 4 January 2019, Proposition 4.2 and Lemma 4.3](https://eccc.weizmann.ac.il/report/2019/001/download/#page=16) give the paired order and the adverse cyclic shift for balanced partitions, citing Kushilevitz and Nisan, Example 7.9. See also the [journal version](https://doi.org/10.1017/jsl.2019.53). The locator is for the report. Here every matching occurs through the same printed data positions.
* [Van den Nest et al., Theorem 3, preprint of 7 August 2006](https://arxiv.org/pdf/quant-ph/0608060#page=7), [published 2007](https://doi.org/10.1103/PhysRevA.75.012337), relate Schmidt ranks and tree dimensions for complex states. The one-edge factorization above is direct over the chosen field. [The earlier four-leaf control](../../../../../../../representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-amplify/controls.md) at `7702833867043c9875de20d0c4ddcd8802c99041` contrasts fixed and control-dependent topologies for affinity.
* [Liao, Sotiraki and Zampetakis, v1 of 8 December 2026, Theorem 3.11 and Lemma 3.12](https://arxiv.org/pdf/2612.13413v1#page=11) use local fixed-point tests to enforce validity in exact search. That preprint supplies no premise here. The claim to check here is the locality-two embedding with one answer and single printed data occurrences, together with the rank consequences. Priority remains open.

[Matching.lean](Matching.lean) proves the guard test, mutual tails, source and unique other endpoint for any zero-preserving bijective routing of paired payloads. The implementation uses a coordinate permutation. [Cut.lean](Cut.lean) proves marked binary tree balance and the dimension lower bound for an identity factorization over a field. The placement of the matching, extraction from the print, tensor model and upper bounds are hand arguments. With the repository toolchain and sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` run from the repository root

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-trees
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Matching.lean")
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Cut.lean")
python3 -B "$ticket/matching.py"
```

Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound` across the listed declarations. [The finite replay](matching.py) parsed the encoding, compared every mutual edge and answer, and checked one-slot variation. Across $`m=4,6,8`$ it passed 1,012 descriptions and 1,012 pairing and cut combinations. Dynamic programming over all data subsets checked maximum edge ranks minimized over trees, obtaining two for individual matchings and respectively two, four and four for the worst matching on a common tree. Neither check confers independent review.
