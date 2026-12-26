# Vertex relabelling cannot force agreement from an arbitrary transcript

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** This concerns the exact native HALF-CLIQUE bit $F$ on $`N=\binom v2`$ labelled edge inputs with threshold $`k=\lceil v/2\rceil`$. Use [the shared gate model](../../../../../../../negation-bounds.md). Count binary AND and OR and all unary NOTs once, with free wires, fan-out and constants. A nonuniform DAG may have arbitrary depth and sharing. Fix any topological order of its $q$ NOTs and write $R$ for the number given by their input bits, first bit most significant. Set $`K=2^q`$. A score column for permutation $`\pi`$ consists of all comparisons to constants of $`2R(\pi x)+F(x)`$. The weight can also be supplied in any encoding. Conclusions about reading columns cover this interface only.

## Decision

* **At unchanged NOT count**, any small exact witness can be changed with polynomial overhead so that every polynomial list of its columns defeats every positive readout. On **each** weight in the middle third the readout misses at least $`2^{\lfloor N/64\rfloor-1}`$ words, even when chosen for that weight alone. The same holds after compressing every unused rank and pruning NOT outputs replaceable by constants. [Proof with two independent lower-bound inputs](ends.md#the-unchanged-budget-obstruction). Only the weaker input, a published monotone clique lower bound, is needed to block positive readouts.
* **With one extra NOT**, when $`K=O(N/\log N)`$, an exact witness can force all $q+1$ NOTs back for any readout even on a single middle layer, with all vertex permutations available and fewer than $`2^{\lfloor N/64\rfloor}`$ errors. This construction uses no external hardness assumption. [Alternating scores](chain.md) give the lower bound. Below we ensure every rank occurs and every NOT is essential under either constant substitution.
* **Across all small designs**, after removing gaps, the first and last $`\Theta(N/\log N)`$ rank positions cannot serve as accurate cutoffs for any order statistic of polynomially many columns. [Two invariant distributions](ends.md#quantifiers) force this simultaneously for all designs at a fixed size exponent, conditional on the pinned formal HALF-CLIQUE theorem. For $G$ layers passing the [supervisor's reversal criterion](https://github.com/amcnamara/research-complexity/blob/eda394fd4efce3579e68a6d8605f5a42f3726c7c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reversals.md), the [refined layer count](votes.md#how-many-addresses-can-actually-help) is $`\lceil G/(M-2D)\rceil`$, where $M$ is the number of attained indices and $D$ the excluded width at each end. The count applies when $`G\gt0`$. The constant in $D$ depends on both polynomial caps. The two distributions alone do not force reversals in the interior.
* **A positive test remains.** [Orbit means](votes.md) with an inverse-polynomial margin give one common list of permutations for all layers. Conversely every fixed list with few errors supplies such a margin after a controlled loss in **total** exceptional words. Votes mixing different score addresses can beat both a single order statistic and a thresholded raw score sum. The [five-vertex control](votes.md#a-strict-separation-on-five-vertices) distinguishes them. Reading a whole-cube order statistic preserves the $q$ NOT budget. Reading the entire sum of $J$ ranks costs up to $`\lceil\log_2(J(K-1)+1)\rceil`$ NOTs by the given construction.

No larger lower budget follows. Park a proof which must extract the desired layers from **every** small transcript by positive operations on score columns. A different design, raw graph predicates or a theorem forcing the existence of a favourable design remain available. The exact existence question at this scale is identified below.

## Making all rank values occur

Start with any circuit as above, without a minimum size or minimum negation assumption. Use the [degree construction](chain.md#one-positive-test-on-a-downward-closed-region). Write $H$ for having at least $k+1$ vertices of degree at least $k-1$. On the other graphs the positive eligible-edge test $A$ equals $F$. With $`h=\lfloor v/32\rfloor`$, we can put ranks zero through any $`L\le h^2`$ on the $H=0$ region using the truncated excess $J$ in that proof. In this paragraph $J$ denotes that excess. On every middle weight, every such rank occurs with both answers and multiplicity at least $`2^{\lfloor N/64\rfloor}`$ for each, invariant under every vertex permutation. The realization proof there uses only $`L\le h^2`$.

Let $m$ be the number of original rank values **attained on $H=1$**. It is positive since the complete graph qualifies. Eventually $`2K\le h^2`$. Use the following construction to occupy all $2K$ ranks, with a prefix of at least $K+1$ ranks as just described.

1. If $m=K$, take $L=K$ and use the shared endpoint in [equation (3)](chain.md#one-positive-test-on-a-downward-closed-region). The high ranks $`K+R`$ run from $K$ through $2K-1$.
2. If $`m\lt K`$, take $`L=2K-1-m\ge K`$. On $H=1$ put $`L+1+i`$ for the original rank at position $i$ in the increasing list of high-side values, beginning with zero. For $`d\le2L+1`$ use $`H\lor[2J+A\ge d]`$. For $`d=2(L+1+i)+e`$, $`e\in\{0,1\}`$, use $H$ AND the original score comparison at twice the corresponding original rank plus $e$. For data with $H=1$ the position comparison is correct by order. On the low side these upper cuts must vanish. This buys only $2m$ old cuts.

Both cases have total cost $`O(N^2+K(B+q+1))`$ with exactly $q+1$ NOTs for source binary size $B$. The low-side classes alone give at least $K$ forced drops on a single layer. The proof uses fixed thresholds wired nonuniformly. No promise is made about discovering the high-side list efficiently.

### Each NOT has two fault witnesses

Use the prefix decoder specified in [the construction](chain.md). For $p$ NOTs and $`2^p`$ ranks suppose ranks $`2^{p-1}-1`$ and $`2^{p-1}`$ each occur with both answers. The two binary codes are complementary. For any bit, fix just that NOT output to zero and use a yes word with that decision bit zero. Both possible child flags at the relevant node are now zero. The answer becomes zero. Instead fix it to one and use a no word with that decision bit one. Both children activate. The lower child has all its indices below the true one. At each subsequent step its midpoint succeeds, so its right child remains active. A lower leaf survives and its odd cut is one, giving a false positive. These errors concern replacing the signal at all its uses without any other changes.

The new circuit has these four witnesses on every middle layer, with $p=q+1$. This is stronger than adding an unused bit. It does not assert minimum inversion complexity from the raw edges. Indeed the starting circuit has fewer NOTs.

## Comparing the best and worst choices at the same budget

Fix any schedule $`K=2^{q(N)}=\Theta(N/\log N)`$ on native lengths. All assertions below use every sufficiently large graph order and a uniform polynomial size bound, allowing different fixed degrees in different assertions.

**Equivalence.** The following are equivalent.

1. Some exact polynomial-size circuit at the given NOT cap admits **one** order statistic from a common polynomial list of relabellings with at most $`2^{\lfloor N/128\rfloor}`$ disjoint reversed pairs per weight on $`\Omega(N)`$ middle weights.
2. Native HC has polynomial ordinary circuits and the [universal logarithmic band assertion (M)](https://github.com/amcnamara/research-complexity/blob/8e48723c868a4b07c5624e113a88686a3a46414c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md) holds. In (M), for some $`\alpha\gt0`$ and one exponent, every increasing function on $W$ bits of ordinary size at most $W$ admits one polynomial positive circuit on $`\lfloor\alpha\log_2 W\rfloor`$ layers beginning at $W/2$, for each large multiple of four $W$.
3. There are two polynomial-size HC circuits with **exactly** $q$ NOTs, **all** $K$ ranks attained and every NOT sensitive to both constant faults. In the first, the rank depends only on weight and there are no same-weight reversals. In the second, every readout from all relabelled score columns with fewer than $q$ NOTs makes at least $`2^{\lfloor N/64\rfloor}`$ errors on **each** middle layer.

**From 1 to 2.** The source supplies ordinary size. Pigeonhole over at most $K$ cuts of the chosen order statistic and apply the [common-list transfer](votes.md#how-many-addresses-can-actually-help) with $`v=640W`$. This gives $`\Omega(\log W)`$ layers at a common polynomial price. The two-distribution refinement and the external NOT lower bound are unnecessary for this implication.

**From 2 to 3.** For either $`U=K`$ or $`U=K/2`$, partition $`0,\ldots,N`$ by boundaries $`\lfloor i(N+1)/U\rfloor`$ for $`0\le i\le U`$. Use the index of the band as rank. All bands are nonempty and have at most $`C\log N`$ weights for a fixed $C$. As in [LIMIT's converse](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#consequences-with-one-size-degree), pad the circuit to the least multiple of four $W$ at least

```math
\max\big(4N,\ \mathrm{size}(F),\ N^{1+C/\alpha}\big).
```

Here ordinary size is used. Ignore added variables and set $`W/2-\ell`$ of them high to transfer the band starting at $`\ell`$. Thus (M) gives a positive answer on each band at one polynomial price $S$. Use a shared table of weight thresholds. Even cuts are band starts. Odd cuts gate the band answer by the start threshold and OR it with the next start threshold. The reader costs $`O(N^2+U(S+1))`$ total gates including $`\log_2 U`$ NOTs.

For $U=K$ this is the first circuit. The two weights straddling the boundary $`\lfloor(N+1)/2\rfloor`$ realize the two middle codes. Each weight admits a graph containing a fixed $k$-clique and also a subgraph of a balanced complete bipartite graph, which is a no graph for large $v$. Thus both fault witnesses exist. For $`U=K/2`$ the reader supplies a source with $q-1$ NOTs. Apply the preceding full-occupancy construction to obtain the second circuit at exactly $q$. This step uses the band premise for twice the band width. Its polynomial degree may grow by a fixed amount or more, independent of $N$.

**From 3 to 1.** Use just the identity permutation on the first circuit.

The equivalence is conditional in its applications. Neither the ordinary size hypothesis nor (M) has been established. At the looser assumption $`K=O(N/\log N)`$ the unchanged-count obstruction and the extra-bit construction still apply whenever a source exists. Thus a failure for one prescribed rank and a failure under every redesign have different content even after full occupancy and individual gate faults are tested.

## Prior work and verification

* The [earlier GLOBAL comparison](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/result.md) supplies the score interface. [Markov](https://doi.org/10.1145/320941.320945) supplies the inversion count for a chain. [Fathi v1](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), working paper dated 23 December 2026, already has transcript cuts and positive decoding. Especially close are [Proposition 64 and Theorem 65, p. 65](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=65). They use one positive comparison and a common distribution of no graphs forcing large ranks for a selector and matching function. The principle of a hard distribution for rank excess is prior. Here the native target is increasing, its unconstrained least rank is zero, and the bounds concern **both** tails on every middle weight after compression. The proof clips whole lists to a smaller signed budget. The preceding equivalence uses the [middle-layer question on p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240), with its coefficient fixed as in (M).
* [Simulation NATIVE](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/orbits.md) prices a guarded OR under soundness on a common domain and coverage in every yes orbit. A relabelled residual wire generally changes its labelled function. [LIMIT](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/votes.md) already distinguishes layer average from pointwise success and exhibits an internal guard reversing a corrected mean on HC. These are antecedents. We use actual exact transcripts, a robust orbit converse, extremal distributions and the full-chain obstruction. The [hour-one report](https://github.com/amcnamara/research-complexity/blob/7bfac9ddb56107440a41fcc952d7c644ae90aa88/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-105217-hour-01.md) notes the interface restriction on the first construction.
* [Rank bounds](ends.md) identify the external assumptions separately. I checked [Artsemyeu's pinned formal statement](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean) and [Cavalar, Kumar and Rossman, Theorem 3.23](https://arxiv.org/pdf/2012.03883v2#page=20). Neither an independent rebuild of that formal project nor a review of its full mathematical dependencies is claimed. The fixed-budget positive obstruction can use the published monotone theorem alone. The stronger two-sided statement uses the formal input.
* Starting revision `5f5eab97d27a10e08517ef2ece03826fdcce3ae0`. On 26 December the search included the programs and historical indexes, semantic matches, Lean declarations and primary text on transcript cuts, internal rank, inversion complexity, orbit symmetry, order statistics and limited negations. The offline scholarly graph covered S2AG CS from 10 November 2026 with citing years from 2020, Crossref links through July and arXiv updates through 25 December. Some vector collections were stale. I checked preprint and DOI reference and citation routes where available, including Markov, Koroth–Sarma and Cavalar–Kumar–Rossman. Local S2AG identifiers for Kardeş and Fathi were unresolved. I retrieved Fathi directly and matched the digest in the [source ledger](https://github.com/amcnamara/research-complexity/blob/5f5eab97d27a10e08517ef2ece03826fdcce3ae0/metrics/2026-12-25-circuits/documents.tsv). Search and proof work overlapped. Priority remains open.

### Replay

```sh
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits
for f in chain ends votes
do
  python3 -B "$d/$f.py"
done
for f in Chain Ends Votes
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

The three notes specify the scope of the 11 Lean declarations and finite replays. [Additional controls](votes.py) checked all 274 nonempty high-side supports through $K=8$ for powers of two and 182 individual constant faults through 13 NOTs. [Votes.lean](Votes.lean) checks the arithmetic in case 2 of the occupancy construction. The occupancy argument, graph witnesses, sensitivity of the prefix decoder, order of quantifiers, costs and equivalence are hand proofs. No end-to-end formalization or independent review is claimed.

**Reopening condition.** Look for a reason why some feasible design has the orbit margin on enough layers, or an argument excluding such a design. A proof that every arbitrary small circuit has it would conflict with the unchanged-count construction whenever the starting budget is feasible. Nothing here changes the standing of the lower-bound register or gives a class separation.
