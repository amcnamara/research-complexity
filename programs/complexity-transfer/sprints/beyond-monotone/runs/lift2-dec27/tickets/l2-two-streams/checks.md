# Exact simultaneous computation with limited negations

**Candidate for reuse.** For two arbitrary circuits with at most $k$ NOTs each and total size $s$, the [shifted comparison](comparison.md) returns both answers on the whole cube with at most $k+1$ NOTs and size $`O((k+1)^2s+(k+1)^3)`$. For $`1\le k\le\lceil\log_2 P\rceil`$ this answers the assigned polylogarithmic question. The case of zero NOTs uses the original gates. No structural assumption on the circuits or the graph enters this conclusion.

At $`N=2^k`$, crossing the streams directly only tests the midpoint. To handle a moving threshold, each predicted digit of the shifted second transcript uses one monotone comparison with that circuit's **unshifted** transcript. Only an opposite prefix has to supply the boundary in both rails. One further query just above the exact sum forces opposite digits all the way through. This is why the price counts only one copy of the first stream and at most $k+1$ copies of the second per query, regardless of earlier decisions.

The [cap calculation](price.md) specifies the two full closures, the common acceptance condition and free gap. Total input size at most $`P^8/(2(\lceil\log_2 P\rceil+2)^2)`$ suffices for the AND at literal size $`P^8`$ for sufficiently large $P$. Proving that no size slack is needed would require more. One extra NOT can be necessary for arbitrary answers even for AND, by [the disjoint parity example](price.md#sometimes-one-extra-not-is-necessary). There is no new necessity result for the port promise, and no charge imposed on a redesigned separator for retaining either computation.

## Finite and formal checks

From the ticket directory run `python3 -B -Werror gates.py`. The [gate replay](gates.py) uses Python 3.14.0 with the standard library and assertions. It builds a bit-parallel example with the same operations even in the unreliable tail of a comparison. At a fixed port word the next cut input of a circuit is an increasing function of the earlier supplied NOT outputs. Every such function has a unique antichain of minimal true patterns. We use coefficients for those patterns on all subsets, including the empty subset. Independent choices at every cut include constant producers, nested dependencies and bypasses. The number of input patterns tested is the square of the product of the successive antichain counts.

| Cuts per stream | Pairs | Threshold comparisons | Binary gates per old producer network | New binary gates | New NOTs |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 2 | 0 | 50 | 1 |
| 1 | 4 | 16 | 1 | 345 | 2 |
| 2 | 36 | 288 | 4 | 1040 | 3 |
| 3 | 1296 | 20736 | 12 | 2417 | 4 |
| 4 | 518400 | 16588800 | 32 | 5062 | 5 |

Every threshold from zero through $2N-1$ was tested with zero NOTs in the comparison. The last two columns count only the subsequent adaptive computation, including final recovery. The generic implementation deliberately runs even at width zero. The test compares every digit of the two actual transcripts and their sum, both rails, and the second replay's producers against scalar evaluation. It counts the binary gates of these particular networks, which have no separate answer suffix. Arbitrary answer suffixes are justified by replay in the hand proof. Large examples and the asymptotic gate bounds are not certified by this finite experiment.

[Cross.lean](Cross.lean) uses only Lean 4.19.0 core. From the checkout root run

```sh
d="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams"
cd lean || exit 1
"$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -R "$d" "$d/Cross.lean"
```

The six declarations checked. `below` bounds the value of a digit list. Under reliability through the first equal pair, `compare` proves the reverse fold correct and `replay` proves every supply correct on complementary total. `clip` proves the saturation identity, `digit` the comparison with an interior midpoint, and `final_query` the complementary total. The axiom reports used only `propext` and `Quot.sound`, with `Classical.choice` also in `compare`, `clip` and `digit`. The circuit-to-list invariant, ripple arithmetic, the wiring of the search, the gate and slack counts, and the lower example are hand arguments.

## Precedents and novelty status

* [Markov's theorem for systems](https://doi.org/10.1145/320941.320945), in the [system formulation on p. 2 here](https://arxiv.org/pdf/1506.04485#page=2), already implies the unary ceiling without a gate cap. The number of decreases of the pair on a chain is at most the sum of the two individual counts, at most $`2(2^k-1)`$. The present claim concerns simultaneous **size**. The lower example is the usual chain argument applied to an AND.
* Compare [Fischer's survey](https://doi.org/10.1007/3-540-07407-4_9), [Blais et al., Theorem 1.1](https://arxiv.org/pdf/1410.8420#page=3) on monotone layers, and [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) on windows for monotone functions. The number of allowed NOTs here is calibrated to the **given circuits**, which can have far fewer than the logarithm of the port count. Neither output is required to be monotone.
* In this run the [earlier asymmetric comparison](https://github.com/amcnamara/research-complexity/blob/405f76f37e1019129044825247b9306123d0d5e4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/merge.md) needs the cuts for one rank already exposed. [The serial conversion](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/evidence.md) can pay for many frozen settings. The [earlier block theorem](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md#arbitrary-circuits-with-arbitrarily-small-fixed-degree-loss) pays exponentially in the block width. The present construction remains serial, using a fresh threshold comparison for each shifted bit without producing the full table of thresholds. It improves that sufficient size estimate for two streams. It establishes no lower bound on other implementations of the earlier method.

I searched the program and cross-source indexes, including semantic search for inversion complexity, simultaneous functions, shared transcripts and negation-limited circuits. Some sources fell back to lexical matching with stale vectors. I checked related titles, references and citing records under the indexed Markov and Fischer DOIs and the relevant preprints, including both identifier forms for Kardeş. I compared public statements in the linked versions. The local coverage includes S2AG CS v2 from 10 November 2026 with citing years from 2020 and abstracts from 2018, Crossref to arXiv from July 2026, arXiv metadata through 25 December and selected updates. Several older records have no indexed references. I have not reconciled all editions or ruled out other size-preserving simulations. Priority and independent verification remain open.
