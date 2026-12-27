# What was checked

**Candidate for the local obligation.** Relative to [the parent at ed1b4b405](https://github.com/amcnamara/research-complexity/tree/ed1b4b4052fd45373d52e507cae602adbbece06f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local), the equality depth $b$ becomes $`b+1`$. The earlier all-zero witness on each full equality space no longer works. The [lower bound](result.md) instead counts affine halves through or away from a single common point, after one shared restriction of **all** outputs. The [upper bound](encoding.md) uses different branches to share comparisons. Both address the count of distinct nonaffine bit functions up to complement. A general gate lower bound for deciding MCSP does not follow.

## Two adverse cases

Four marked leaves really can occur in one tree. Write the four words as $`a,b',c,d'`$. If the first bits of $a$ and $`b'`$ differ, choose the one matching the first bit of $c$ and check its remaining bits against $c$. Otherwise compare the first bits of $c$ and $`d'`$. On disagreement finish the equality test for $`a,b'`$ and on agreement finish it for $`c,d'`$. The four possible detections involve four different pairs. Varying $`d'`$ can change which equality is checked, even with $`a,b',c`$ fixed. This tree alone need not detect every collision. It tests the per-tree capacity premise.

The large alphabet in the affine leaf lemma matters. For two-bit words, restricting three words to the same two-element subalphabet uses three equations and forces some collision without forcing any fixed pair. For a translation-invariant example, take $`x_2+x_1=(u,0)`$ and $`x_3+x_1=(1+u,0)`$ over the binary field with $u$ free. In this codimension-three space the colliding pair changes with $u$. Thus the separation of one large rank loss from the remaining small losses needs a quantitative estimate.

## Verification and replay

* [Count.lean](Count.lean) proves `ExtraQuery.prefix_unique` for a shared span of dimension $`2h+1`$ and pairwise disjoint pair spaces of dimension $b$, each compatible continuation having rank at most $`b+h`$. It proves `ExtraQuery.off_origin` by rank-nullity for homogeneous equations on merged slots given the hitting premise. It proves `ExtraQuery.output_bound` from this premise, covers by off-origin halves, two marks per anchored pair, the anchored count and the total leaf capacity. These hypotheses are supplied by the [hand proof](result.md).
* [Selectors.lean](Selectors.lean) proves `ExtraQuery.selectors`. For any coordinate array surjective along each row and column, all three types of adjusted flags vanish exactly when no cross pair and no omitted pair agrees. It treats simultaneous collisions. The query accounting and the packing are separate hand arguments.
* Both proofs were checked with Lean 4.19.0 (6caaee842e94), mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the sibling math checkout. The four axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The affine leaf lemma, extraction of the common restriction, tree capacity and the nonuniform threshold transfer have no full formalization here.
* [checks.py](checks.py) enumerates affine sets of dimension $`b-1`$ in the collision locus of three words modulo common translation. A leaf of codimension at most $`b+1`$ projects there with dimension at least $`b-1`$. At $`b=2`$ the test finds 27 exceptions to fixed-pair containment among 45 sets. At $`b=4`$ it finds none among 90. The four-word test ranges over $`16^4`$ lists and finds $2048$ detections at each of four leaves. Exhausting all $16384$ block assignments at $`b=2`$ gives 144 quiet cases and no mismatch. At $`b=4`$ a distinct control and every single omitted-pair collision against the reserved word are checked. The script checks triangle packings and reused reserved labels for 94 block counts and the numerical bounds for 15392 width and depth pairs through $`w=256`$. Finite tests target errors and include tiny instances outside the theorem range.

Run from the repository root with Python 3.14 and assertions enabled.

```sh
D=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-extra
python3 -B "$D/checks.py"
export LEAN_PATH="$(python3 -B -c 'from pathlib import Path; print(":".join(str(p.resolve()) for p in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if p.is_dir()))')"
for file in Count Selectors; do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -t0 -DwarningAsError=true "$D/$file.lean"
done
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

## Comparisons and remaining question

The independent representatives step is established, as in [Efremenko and Itsykson, CCC 2025, Theorem 17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=11). The [parent comparison record](https://github.com/amcnamara/research-complexity/blob/ed1b4b4052fd45373d52e507cae602adbbece06f/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local/verification.md#attribution) covers the distinct input models in local MCSP reductions, completion and fiber counting.

The closest external covering comparison is [Jamison, 1977](https://www.sciencedirect.com/science/article/pii/0097316577900012) and the [Brouwer–Schrijver blocking number, 1978](https://www.sciencedirect.com/science/article/pii/0097316578900134). For the binary hyperplane specialization see [Bishnoi, Boyadzhiyska, Das and Mészáros, arXiv v1, January 2021, section 1.1](https://arxiv.org/pdf/2101.11947v1#page=2) and the [journal version](https://doi.org/10.1017/S0963548323000123). Covering every nonzero vector in dimension $n$ by affine hyperplanes avoiding zero requires $n$ hyperplanes. Here only the clean distinct lists in the merged space need coverage. Its dimension is $`(s-1)b`$ and the required rank used in the proof is $b$. The full-space covering theorem alone does not supply this step. Our proof uses linear algebra and the leaf lemma.

Searches on 27 December UTC used parity decision tree, affine partition, element distinctness, local encoding, collision witnesses and subspace coverings. They covered the published program and historical indexes, academic semantic and lexical queries, public search and primary statements. Historical vectors were stale. S2AG CS v2 was dated 10 November 2026 with citing years from 2020 and abstracts from 2018, arXiv changes through 25 December and Crossref to arXiv through July 2026. Searching both identifiers of the multiplicity paper resolved to one record, with six incoming and 19 outgoing S2AG records. We sampled up to three each way. This is partial discovery. Independent review and priority remain open.

A useful next test is whether the coefficient of $`P/b`$ in the optimal saving can exceed $`2/3`$. The four-leaf control saturates one tree's capacity, but the global requirement that each pair be covered on every clean setting may waste some of those leaves.
