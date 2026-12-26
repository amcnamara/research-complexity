# Independent check of the prefix host

**Confirmed for both languages.** The [prefix claim at 8a38be06](https://github.com/amcnamara/research-complexity/blob/8a38be06a53dfe79cdd0849087f42779dbc6d9fc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/prefix.md) uses one graph for all lengths and all size exponents. The proof needs a common finite construction with a **separation** lower bound. Merely knowing that some difficult matching graph exists at each length would leave two gaps, uniform generation and hardness of the second predicate.

The freeze discloses the earlier padding and signed-call reviews. This verdict covers the stated prefix theorem only. The default pin also recorded files outside that claim. I tested the randomization step by extracting one block directly from an AND, without dualizing the circuit or fixing a different restriction per outcome.

## The finite input and the two predicates

I used [Cslib Frontier at 377e003c](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential) (CF) and the pinned [Blocks.lean](https://github.com/amcnamara/research-complexity/blob/8a38be06a53dfe79cdd0849087f42779dbc6d9fc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/Blocks.lean). The theorem `common_blueprint` chooses one finite blueprint and area threshold $`m_0`$ **before** the torus side $z$. Each split graph has $`Kz^2`$ vertices per shore for fixed $K$. Once $`z^2\ge m_0`$, separating its perfect matchings from its subgraphs with surplus requires strictly more than $`2^{2z^2}`$ monotone nodes, including input nodes. CF allows empty conjunctions and disjunctions. This is an external machine-checked input. The weaker `degreeThree_lower_bound` statement alone is insufficient here.

Each port has at most two internal neighbors and one external neighbor. Each link has two internal neighbors. The external maps are permutations, giving the same bound on the right. Pairing the zero ports by the first permutation and exchanging link $j$ with port $`j+1`$ gives a bijection. Number the right vertices by the inverse pairing. Round $K$ up to $`P=2^p`$, add only twin edges for the surplus kinds, and put $`z=2^h`$. The resulting block has $`B=P4^h`$ rows and $`\ell=3B`$ slots. It contains every diagonal edge.

A perfect matching implies every component has even order. A surplus witness consists of left and right sets closed under adjacency with cardinalities differing by one. Their union is odd and is a union of whole components, so some component is odd. Both predicates therefore separate the two promised classes. They may disagree elsewhere. For a monotone Boolean test of size $s$ on the block, either predicate forces

```math
2^{2B/P}\lt 3B+s \qquad (B/P\ge m_0).
```

[EvenSlots.lean](EvenSlots.lean) checks this transfer at the abstract block interface. `pm_even` and `surplus_reject` use actual connected components, including isolates. `aligned` transports separation under any right permutation. `block_cost` uses CF's embedding for twin padding, then the permutation, then a projection from edge variables to slots, zeroing missing slots. The gate graph has one node per slot plus at most $s$ gates. The premises require an embedding, the padding edges, coverage of the relabeled host, and a correct test of the decoded predicate. The concrete layout supplies these by hand.

## Prefix and space checks

Use the pin's dyadic intervals and freeze slot zero as the diagonal. Keep other neighbors in increasing order before suppressing out-of-prefix slots. The first row and unallocated positions use only their diagonal. None of the block boundaries needs to be recoverable from the selected edges.

For a row below $r$, even the end of its dyadic interval is at most $`2r`$. Find the interval, the half and the smaller allocation by scanning powers and subtracting lengths. In searching for a block size one can stop at the first power exceeding capacity. The scale test $`2^i(j+1)`$ uses logarithmically many bits too. Recover the kind and two interleaved coordinates from the offset. Each [blueprint](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean) entry consists of finite data and a fixed word of modular shears, translations and inverses. This permits both the forward and inverse neighbor computations with a constant number of logarithmic registers. Enumerating rows produces the slot table in space $`O(\log(r+2))`$. The machine can hardwire the one finite table chosen by the theorem. There is no length advice. This existence proof does not produce practical numerical tables.

For $`r=\lfloor N/3\rfloor`$, ignore the last $`N-3r`$ bits. [Bipartite matching](https://doi.org/10.1137/0202019) gives PM in P. For EVEN count the parity of the reachable vertices from each vertex using [Reingold's logspace theorem](https://doi.org/10.1145/1391289.1391291), recomputing adjacency as needed. Include the source itself. Put one binary incidence column $`e_u+e_v`$ on each occupied slot and take the all-ones target. Every span vector has even parity in each component. Conversely pair the vertices of each even component and add the path columns for each pair. Internal vertices cancel. The target is nonzero for $`N\ge3`$ and enumeration uses at most $`3r\le N`$ columns, with the same space bound. For $`r=0`$ both predicates accept.

To extract $b$ equal complete blocks, set **every other row** to diagonal only, including any partial final block. No selected block has an edge to the remainder. Both predicates now compute the AND of $b$ independent copies of the block predicate $g$, which accepts the all-ones input. The restriction is common to all coins. Merely adding diagonal rows to an arbitrary shorter input can change EVEN. Two old rows with selected pairs $`(0,0),(0,1)`$ have components of orders three and one. Reactivating $`(0,2),(1,2)`$ with the new diagonal $`(2,2)`$ merges everything into one even component with no perfect matching. This degree-three control explains the use of complete blocks.

## A common restriction for random circuits

Fix $N$ and a finite input-independent distribution. Each one-output DAG has at most $s$ gates and $q$ NOTs, binary AND and OR, charged constants and free wires with arbitrary sharing. Draw $`T=12u`$ tapes with replacement, $`u=6(N+1)`$. By [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) the chance that any input has fewer than $`7u`$ correct votes is at most $`2^N\exp(-T/72)\lt1`$. Fix a single successful list before restrictions. Its number $V$ of one votes is at least $`7u`$ on yes inputs and at most $`5u`$ on no inputs.

Set $`M=2^q`$. For each sampled circuit take the integer $r'$ whose bits are the inputs to its NOT gates in topological order, most significant first, padded on the left by zero. Write $y$ for its output. Then $r'$ is nondecreasing on comparable inputs, by looking at the first differing NOT input. Each of the $M$ tests

```math
[r'+y\gt j]=[2r'+y\ge 2j+1],\qquad 0\le j\lt M,
```

has a monotone circuit. Freeze the NOT outputs to complements of the bits of $j$. Compare backwards starting at the frozen answer, using OR with the frozen gate input at a zero bit and AND at a one bit. The first differing bit sees its true input and overrides the suffix. On equality the answer survives. A bit beyond the actual transcript length is handled by the leading zeros. This is the comparison of [Fathi, Lemma 7, p. 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9), used here even for unattained comparison words. The sum of these indicators is $`r'+y`$.

Let $R$ be the sum of ranks over the sample. Start all $b$ blocks at the top. In a configuration $c$ with every block accepting, test a fresh top block by substituting $w$ for its input, giving $`c[w]`$. Use the single threshold

```math
R(c[w])+V(c[w])\gt R(c)+5u.
```

A rejecting $w$ cannot pass since $`R(c[w])\le R(c)`$. If the test fails on an accepting $w$, keep that filling permanently. The rank sum drops by at least $`2u`$. Initially it is at most $`12u(M-1)`$. Hence for $`b\gt6(M-1)`$ some stage gives an exact test of $g$ with a common setting of every other block. [OneBlock.lean](OneBlock.lean), `six`, checks this argument from the vote, order and rank hypotheses. The theorem `oddCut` verifies the displayed integer identity.

Let $`J=TM`$. Each comparison costs at most $`s+q+1`$ gates plus two constants shared throughout for restrictions and freezing. A threshold over $J$ outputs costs at most $`J(J+1)`$ binary gates by the usual descending update of all partial count thresholds. Thus the exact test costs at most

```math
U=2+J(s+q+1)+J(J+1).
```

This direct estimate fits inside the pinned vote budget. The pin instead uses [CF's OR packing theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L181-L208) by duality. Swapping AND with OR and complementing constants preserves the unary NOT count. The seed dual rejects zero. Both arguments require simultaneous pointwise guarantees and a budget on each outcome.

## Lengths and floors

Let $j$ index the last complete dyadic interval, so $`2^{j+1}\le r\lt2^{j+2}`$ and $`N\lt12\cdot2^j`$. Eventually the largest block fitting the first half has $`B\gt2^{j-3}\gt N/96`$. With $`q=0`$, one block suffices. The exact cost comparison gives $`2^{2B/P}\lt3B+U=O(Ns+N^2)`$, proving the exponential lower bound.

For fixed $A$ put $`G=\max(4,\lceil A\rceil+2)`$ and choose $`i=p+\lceil\log_2 G\rceil`$. These are proof parameters only. Assume $`s\le N^A`$ and $`q\le L=\lfloor\log_2 N\rfloor`$, since larger budgets already meet the conclusion. Then $`J\le144N^2`$ and $`3B+U\le2^{16}N^G`$. Eventually the second-half interval of length $`2^{j-2-i}`$ fits the first admissible block with $`B\ge2^i(j+1)`$, and $`B\lt4\cdot2^i(j+1)`$. Both lengths are powers of two. Also

```math
2B/P\ge2G(j+1)\ge16+G\log_2 N
```

for $`j\ge6`$, using $`\log_2 N\lt j+4`$. The area eventually exceeds the external threshold. Consequently

```math
\frac{N}{192\cdot4^i(j+1)}\lt b=\frac{2^{j-2-i}}B\le6(2^q-1).
```

Since $`j+1\le L\lt2^{\lfloor\log_2 L\rfloor+1}`$ and $`2304\lt2^{12}`$, integrality yields $`q\ge L-\lfloor\log_2 L\rfloor-(2i+11)`$. This gives one admissible $`D_A`$ for both languages. No optimization is claimed.

## Verification and attribution

* I checked the CF manifest digest, dependency revisions and import source fingerprint with the pinned replay checks. I re-elaborated `Blocks.lean`, `Slots.lean` and `AndTransfer.lean` from the pinned bytes using cached CF imports and Lean 4.38.0-rc2. I used that same toolchain for `EvenSlots.lean` and project Lean 4.19.0 for `OneBlock.lean`. All printed dependencies were drawn from `propext`, `Classical.choice` and `Quot.sound`. This is a cached replay. The infinite layout, uniformity, sampling and circuit realization, span program and asymptotics remain hand arguments.
* [controls.py](controls.py) checked 21,542 edge subsets across 55 small split prefixes, with nine EVEN successes without PM. It also checked 116,103 size and floor cases. On all 16,384 assignments of seven two-bit OR blocks, twelve one-NOT circuits meet the pointwise guarantee. Every circuit errs somewhere. Every block supplies a first NOT input in some outcome. The common restriction spends four then three rank units and succeeds on block index four. The parent's two layout controls reproduced 21,698 size cases and 680 toy prefixes. No toy graph witnesses asymptotic hardness.
* [Note 000153, Theorem 4.1, Proposition 4.9 and Corollary 5.2](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf) already gives finite hard hosts and the span argument. The December 2026 preprint matched the audit digest. CF supplies the particular finite witness used here. [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) treats disjunctions of disjoint copies. The prefix layout combines a large block with a collection of smaller scales selected only in the proof. Priority for the combined claim is open. The literature comparison was selective, with stale local semantic vectors, S2AG through 10 November and arXiv metadata through 25 December 2026.
* The verdict is for `host`. It gives no lower bound for unrestricted circuits or an extraction theorem for overlapping blocks. No band claim is reviewed here.

For replay, set `CF` to the absolute path of the pinned Frontier tree prepared as in the [parent build record](https://github.com/amcnamara/research-complexity/blob/8a38be06a53dfe79cdd0849087f42779dbc6d9fc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). Use the corresponding elan environment for each invocation.

```sh
dir="$PWD/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-prefix"
python3 -B "$dir/controls.py"
(cd lean && lean "$dir/OneBlock.lean")
(cd "$CF" && lake env lean "$dir/EvenSlots.lean")
```
