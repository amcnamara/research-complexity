# Verification scope

**Candidate for cost, December 27, 2026.** Starting revision `6ede85da7472b3fc53913232e1ce48517d7b3001`. The [parity proof](parity.md) reached main at `71f06eced53ba4013ed21a89a5108ccf403f3242`. The [capped face inequality](cost.md) gives a lower bound of $`3N-4D-O(N/\sqrt n)`$ on the joint ancestor count, where $D$ includes the polynomially many uncovered rows. The [redesign](decision.md) excludes a direct transfer to every decision DAG. A remaining test is whether a minimum decider can always be transformed at cost $`o(N)`$ into one containing suitable semantic observations.

## Reproduction

From the repository root, using the pinned Lean 4.19.0 and mathlib build in the shared math checkout, run

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-semantic
python3 -B "$dir/controls.py"
for f in Swaps Capped
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$dir/$f.lean" || exit 1
done
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

### Formal coverage

Both files compiled. The listed `#print axioms` reports use `propext`, `Classical.choice` and `Quot.sound`, except `excess` which uses only `propext` and `Quot.sound`.

* [Swaps.lean](Swaps.lean), `no_collision`, takes an accepted seed, a transported replacement operation updating total parity, and a bound on the cardinality of the accepted set. It builds the accepted tables indexed by every subset of copies or pairs and proves that distinct patterns cannot have the same message at the selected exterior parity.
* [Capped.lean](Capped.lean), `excess`, checks the arithmetic of (7) assuming the pin and owner counts. `blocked_bound` and `pack` prove (8) and the capped induction for arbitrary fixed path families. Set $`h=t-R+1`$ in this file. `face_cost` bounds the dimension of a face by the size of its cut plus one bit per block. `cap_contradiction` derives the contradiction from the existence of a one-batch cut for each permitted ineligible set, a backwards disagreement path for differing outputs, and recovery on capped faces given the block bits.
* The charged inner construction, orbit sizes and symmetry, DAG interpretation of the path and recovery hypotheses, conversion from short walks to one batch, the walk count, asymptotic choices and avoidance argument remain hand proofs. Neither file certifies MCSP end to end.

### Finite falsification tests

The standard-library [controls](controls.py) passed. They check small instances of the steps separately.

* On four indices and all ordered distinct four-bit patterns of weight at most two, both settings and every swap subset gave 1,728 equal-parity and 1,792 opposite-parity cases. Every visit had the chosen exterior parity. The linear split variance held on 45 layers and the masked-word fiber count held over 2,044 inputs. A four-by-four table with four different nonzero diagonal entries has just two outputs per row or column and five overall. Thus adding losses inferred from separate restrictions without a common path argument would be invalid.
* There were 9,450 topologies with four inputs, three ordered gates with unordered operand pairs including repetitions, and one of three output lists. Across all 16 eligibility sets, 102,804 instances had an unused eligible input, 11,622 more had a shared owner and 36,774 reached the graph density test. All 126 edge subsets having more edges than endpoints lifted to cuts checked by forward reachability on the original wires.
* In the large-indegree controls, excluding one private input preserved 30, 126 or 510 incoming incidences as explicit endpoints. The respective 2, 8 and 32 batches had the same single cut vertex. This checks the overlap and capacity rules using batches of size at most three.
* The group guard was checked on all 8,192 inputs to three groups of four plus one outside bit. All 20,349 ways of observing five local OR-tree nodes, including leaves, admitted two different patterns of equal parity with the same observations. Other wires are constant for a fixed active group.

## Comparison and priority

The [prefix argument](../../reports/2026-12-27-035444-prefix.md) at `a9cd91032731962ef6b95e59ead42905e0f9f3d1` uses an isolated local summary. [ORACLE](../mag-oracle-selector/ports.md) at `d977e7202cd80dcd9e6368906aab699fa7a29d84` allows several arbitrary exterior bits with physical stops, and already uses the larger live suffix radius. Our proof removes the physical hypothesis for **one exterior parity**, narrowing the permitted selector function. The [MERGE control](../mag-merge/singleton.md) at `631e983a5990a58374c8b0e1a296ba6adedbbbf3` concerns singleton residuals in a strict subset of the positives. [SYNTH](../mag-synth/recovery.md) at `9561db577c33ede7dcb5e2eb922c16ba67c7a0c2` supplies the group guard. Here the groups are placed inside qualifying prefixes so that a same-parity collision refutes the required semantics.

The main external comparison is [Yifan Zhang, December 20, 2026, v1, Theorem 4.6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12). The Zenodo metadata and PDF inspected at [the deposit](https://zenodo.org/records/25438060) gave SHA-256 `16a6d92edea237a47eb31c4714e008c741de3417b4556b814847c7fe3c560f24` for the PDF. Sections 4.1–4.4 give single-exit compression, the dummy endpoint, short walks and repeated losses. The cap changes which owners may be hidden at the dummy in each round. The three-walk predecessor is [Hsieh, McKenzie, Mohanty and Paredes, Appendix A, pp. 36–37](https://arxiv.org/pdf/2302.01212#page=36), [STOC 2024](https://doi.org/10.1145/3618260.3649705). The [decision comparison](decision.md#scale-and-ordinary-gates) uses the [Thistlethwaite v3 PDF](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=2), SHA-256 `b750bd3f97bd62556e0c58eca111cee9682891c34298b4001b394d56e41cf60a`. The preprints were checked for statements, models and relevant arguments. No full independent audit of either preprint is claimed.

The shared index searches included sparse injection, capped subcube information loss and Boolean circuits. The academic citation lookup found the STOC article and its arXiv version. It did not resolve an S2AG corpus entry for the two Zhang deposit identifiers or the v3 decision DOI. Coverage was partial, including the November 10, 2026 CS snapshot, July 2026 Crossref-to-arXiv links and arXiv metadata through December 25. The web search and the index leave priority open. No independent CHECK verdict is implied.
