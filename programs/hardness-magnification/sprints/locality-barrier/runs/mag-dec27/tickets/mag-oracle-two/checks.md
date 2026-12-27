# Two affine selectors · evidence and scope

**Disposition.** Candidate for locality at exact charged De Morgan size $`s=n^2`$. For each covered packed block, each attainable setting of two affine bits of its complement must distinguish every pair of local patterns of weight at most $`\lfloor n^2/16\rfloor`$. The hypothesis is sufficiency for the decision for every fixed complement. There is no restriction on physical paths. An outside OR can hide collisions on its zero branch. The claim is semantic and concerns actual settings.

**Read the proof in this order.**

1. [Copies, affine walk events and the count of accepted endpoints](branches.md). The decisive observation is (8). Every prescribed successful prefix of a walk is a known translation, even though a conditional flip can be nonlinear. This replaces the uniform group averaging in the [supervisor's one-bit argument](../../reports/2026-12-27-052444-hour-02.md#each-attainable-branch-separates-the-sparse-block) at `3c3260fe06387f49de0f6ae22f7dce9b87dd99a2`.
2. [Second distribution and wider prefix range](range.md). This is the strongest version for two bits. A constant minimum number of zeros and ones in the prefix suffices, leaving at most polynomially many exceptional rows. It uses the elementary determinant argument (3) in [the distribution note](law.md), replacing the polynomial vectors there by bucket indicators. Its smaller probability suffices for the endpoint count. This version avoids the polynomial independence theorem. The first distribution gives a separate half-uniform guarantee.
3. [Shared price, oracle control and redesign](price.md). With a fixed $`o(N)`$-width semantic vector, applying CHARGE's separate capped face inequality yields $`(3-o(1))N`$ ordinary gates charged once. A sublinear number of large Boolean queries realizes suitable messages. With the same orders of query count, arity, path and pins another oracle implementation forces at least $`B-1`$ raw observations per covered block for this fixed-message task. This does not apply to an adaptive path length.

The initial revision was `019377da4d21745a48a9461bcd7e40b8911c7136`. The first branch proof reached main at `6415e0358ab76b03691ee2273c29e4efe3dac5f0` and the extension at `b8ca1ac99e0e76bedf54045c7cd5d93331efcb05`.

**Remaining decision.** The block theorem does not produce a fixed vector in an arbitrary decision circuit. The ordinary redesign in the price comparison precludes imposing such a vector on all implementations at a prescribed sublinear width. A different test would ask whether one can *add* a vector of this kind at cost $`o(N)`$ to some near-minimum implementation, including the cost of any adaptive selection. A bound on reads along one path does not pay for that operation. There is no conclusion about a size minimizer, an unrestricted coefficient of three or the class endpoint.

## Reproduction

Run from the checkout root.

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-two
python3 -B "$dir/controls.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Walk.lean")
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

[Finite controls](controls.py) passed on December 27, 2026.

* On three labels there are 1,331 systems of nonempty two-equation guards after identifying equal enabled sets on the two other bits. For 19,965 nonempty ordered walks without repeated labels, the translated event agreed with sequential evaluation and was affine or empty. Using the initial tests throughout gave 10,140 wrong events. Among the separate ordered pairs of different labels, 1,056 inverse images of tests under conditional flips failed affine closure. The finite walk check also tested the vertex pruning count.
* For 2,730 independent binary row systems of rank two or three on four addresses, the test checked greedy basis weight and the determinant term for 47,040 bucket maps separating the chosen basis. Of these, 17,976 lost rank if every scaling monomial was set to one. The occupancy checks covered 23,082 admissible vectors. These are small controls for (3) and (12), with no sampling inference about exponentially many addresses.
* On two four-bit blocks, a toy catalog containing all inputs of weight at most two and two inputs of weight four gave exact decisions on all 256 inputs with both oracle designs. Of 256 raw tap subsets, 25 retained separation of the units inside both blocks after guarding. All 25 had at least six taps.
* There were 43 integer comparisons for the walk parameters and final counting inequalities. The numerical choices of the gate constant in these controls are illustrative. The asymptotic choice of the group count in (11)–(14) is made after the uniform gate constant exists.

### Formal coverage

[Walk.lean](Walk.lean) compiled on Lean 4.19.0 with `import Std`. The `#print axioms` results were as follows.

| Declaration | Coverage | Axioms |
|---|---|---|
| `event` | Dynamic legality agrees with a fixed translated system | `propext`, `Quot.sound` |
| `size` and `rows_affine` | At most $`rk`$ equations for $k$ steps with at most $r$ tests each, with affine closure | `propext`, `Quot.sound` |
| `transfer` | An affine-event comparison of two finite start laws adds across a list of walks | `propext`, `Classical.choice`, `Quot.sound` |
| `accepted` | A legal walk from an accepted start stays accepted given the single-step rule | `propext`, `Quot.sound` |
| `records` | With private unit representatives the endpoint determines membership of a label for repetition-free walks | `propext`, `Classical.choice`, `Quot.sound` |

The counting of distinct orders, template and predicate instantiation, existence and circuit cost of the laws, asymptotic estimates, redesigns and application of the graph inequality are hand arguments. This is no independent review of the two-bit result or of CHARGE.

## Sources and priority

* [Lovett, arXiv 1803.02523v2, Theorem 1.7](https://arxiv.org/pdf/1803.02523v2#page=5) supplies the independence of the symbolic coefficient rows in (2). [Forbes, Saptharishi and Shpilka, Lemma 3.10](https://www.cs.tau.ac.il/~shpilka/publications/ForbesSS13.pdf#page=16) supplies the rank condenser argument. The proof here specifies how address monomials isolate a basis. [Fredman, Komlós and Szemerédi, Section 2](https://www.cs.princeton.edu/courses/archive/fall09/cos521/Handouts/storingasparse.pdf#page=2) supplies the two-level hashing idea. The proof of (12) accounts for guessing sizes in a distribution independent of the tested system and paying for the resulting lookup circuits.
* For the price comparison, [CHARGE equation (5)](../mag-charge-semantic/cost.md#a-general-capped-face-inequality) is the input to (16). It adapts [Zhang v1, Section 4.4](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content#page=12), a December 2026 external preprint. Neither is needed for the branch separation itself. [The comparison](price.md) pins the MERGE and SYNTH sources, with the adaptive result used only to compare hypotheses.
* Program and archive searches used small bias, affine selectors, affine dispersers, perfect hashing and GM-MDS. The academic search included small-bias spaces and the citations of arXiv 1803.02523. The local S2AG coverage was partial through November 10, 2026 with arXiv metadata updates through December 25. Public lookup and these searches are incomplete. No priority claim follows.
