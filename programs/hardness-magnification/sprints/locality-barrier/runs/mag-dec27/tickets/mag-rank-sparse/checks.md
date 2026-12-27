# Sparse cubic masks on the exact quadratic threshold

[Deletion proof](sparse.md) · [Larger shifts](pairs.md) · [Rank obligation](../../../../../../OBLIGATIONS.md)

**Candidate.** Take all rejecting columns. The table length is $`N=2^n`$ and $`b=\lfloor\log_2 n\rfloor`$. In addition to the permitted tree and $`t=\lfloor nb/8\rfloor`$ edits there is one common address polynomial, with all linear and quadratic coefficients allowed and at most $`\lfloor n^2/32\rfloor`$ cubic terms. For sufficiently large $n$ the rectangle has the following real nonnegative widths.

| Shift | Upper bound | Key estimate |
| --- | --- | --- |
| $`0\lt\epsilon\le(t+1)/(1+N/2)`$ | $`24N+o(N)`$ | Direct differences and exact clipping on both sides |
| $`0\lt\epsilon\le c/(nb)`$ for an absolute $`c\gt0`$ | $`O(Nb^3)`$ | Active pairs, triangles and a column cutoff with a paid buffer |

The first bound suffices for deletion at additive cost $`O(N)`$ in the **minimum** over shifts. Shrinking a common shift on the residual costs at most one additional factor. Both proofs price all translated columns with every correction against the same tree class. The total gate cost includes $`2t`$ edits and is at most $`(13/16+o(1))n^2`$. The direct estimates have exactly the original support cap before applying corrections. The second proof permits an additional $`n+O(b^3)`$ cubic terms on translated columns, within the displayed gate charge. No promise of accurate votes on columns enters either proof.

## Two controls for the row set

Use $`X_2`$ for the [quadratic family](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/quadratic.md) and $X$ for the [present family](sparse.md). Let $`g_j`$ be the XOR of products on $`\lfloor n/j\rfloor`$ disjoint sets of $j$ address bits each.

* The [earlier residual](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/checks.md#what-is-newly-covered) satisfies $`g_3\oplus X_2\subseteq X\setminus X_2`$ because $`\lfloor n/3\rfloor\le\lfloor n^2/32\rfloor`$ for large $n$ and the old lower-degree terms are arbitrary. The proof here works for the union over **all** allowed cubic supports without splitting the rectangle by support.
* There is a new residual of the same logarithmic size as $X$. Namely $`g_4\oplus X\subseteq A\setminus X`$. The translation costs only $`O(n)`$ extra gates. To see disjointness, intersect the leaf subcubes for a translated row and an original row, ignoring edits temporarily. In cells where the two path lengths sum to less than $`\lfloor n/4\rfloor`$, at least one group of four bits remains entirely free. Fixing all other free bits leaves its product plus a polynomial of degree at most three in the difference. On these sixteen inputs the weight is odd, since every lower monomial has even weight. The other cells have total mass $`O(b/n)`$ by Markov's inequality and the two expected path lengths. Thus the distance, including both edit sets, is at least $`(1-O(b/n))N/16-2t\gt0`$. The same argument for three bits proves disjointness in the first control.

Translation is injective, so the residual still has $`2^{\Theta(n^2\log n)}`$ rows. Any fixed translation such as $`g_4`$ can in turn be accommodated by applying it to both inputs. The spare inner budget pays for it at the root. This explains why one fixed translate is insufficient evidence of a rank obstruction.

## Verification and limits

Run from the checkout root with the built sibling math checkout.

```sh
p=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-sparse
python3 -B "$p/lean_check.py"
python3 -B "$p/check.py"
python3 -B "$p/groups.py"
node graph/github_math.cjs "$p/sparse.md" "$p/pairs.md" "$p/checks.md"
node --test graph/test_markdown_math.cjs
```

**Lean.** [The replay helper](lean_check.py) builds the pinned [tree factors](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/Factor.lean), [threshold and pullback factors](https://github.com/amcnamara/research-complexity/blob/ba9ede2a25a3908673d35983e00a8fe0a10d6563/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared/Pullback.lean) and [expansion](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/Expansion.lean) in a temporary directory. Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked the following at trust zero with warnings as errors. All printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`.

* [Clip.lean](Clip.lean) proves `SparseMasks.cubicSlack` for equal constant terms at prices $`N/2,N/4,N/8`$ and width $`12N`$. The theorem `clipSlack` proves width at most $`(2M+1)^2`$ for twice the raw distance minus the clipped distance. It includes the partition, zero padding, both orientations with ties assigned once and the rectangle with no cutoff. The `Cut` hypotheses require a prefix, of weight exactly $r$ when a cutoff occurs, and weight at most $r$ throughout. Taking the position of the $r$-th one for positive $r$ satisfies them directly. The zero cap case is separate in the hand proof.
* [Overflow.lean](Overflow.lean) proves `SparseOverflow.overflow` for any finite word alphabet with a common count per label in $`[0,n]`$. On opposite sides of a buffer of size $n$ the sum of word disagreements less one has width at most the number of words times alphabet size plus two. The other indicators in the [overflow proof](pairs.md#paying-for-rerouting-and-overflow) are added separately.
* The disjoint schedules, tree moments, label selections, graph and threshold estimates, circuit accounting, tree action instantiation, rank lower minor, two translations and the assembled deletion inequality are hand arguments. The formal results concern components of the proof. Independent review remains open.

**Finite checks.** These use synthetic tables only. No MCSP labels are computed.

* [check.py](check.py) covers 189,324 ordered pairs with caps including zero and oversized caps for lengths one to seven, with 2,608 nonzero cases attaining the factor two. It checks the error bound and the column cap against arbitrary correction words. Evaluating all monomial basis vectors simultaneously checks 17,984 choices of support and draws in dimension four, including dependent draws with collisions.
* A separate 16-bit schedule uses 30,720 distinct addresses, five trials per coefficient, a dense lower part and eight true cubic terms. A depth-three product adds a unanimous false cubic bit before eight targeted edits. Keeping eight cubic ones drops a true coefficient. There is one raw error and the correction has weight two. An opposite table forces all 560 cubic estimates high. The trial and expansion slacks and the scaled pullback identity hold against that table and a seeded random table at $`1/N^2`$ and the small-shift endpoint. These finite sizes test identities only. The proof of sample concentration and the gate bounds are asymptotic.
* [groups.py](groups.py) checks 196,608 active nonzero slopes over all 65,536 four-bit perturbations, the triangle bound on all 32,768 graphs on six vertices, and 262,144 combinations of flag patterns and directed word differences on four bits with sampled labels. The buffer identity holds on 1,936 overflow pairs in a five-bit example. In 1,320 boundary cases toggling one column bit changes the retained layer from six terms to zero.

## Prior work and next decision

[Hrubeš, 2020, Theorems 2.3 and 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) bounds the minimum on the full decision by $`O(C(f)+N)`$ and compares it with linear programming separation up to $`2N+1`$. [Observations 3.7 and 3.8](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=14) give the ambient Hamming comparison and positive-shift limit. [Hard submatrices](https://doi.org/10.1007/s00037-025-00269-4) addresses extracting witnesses from a lower bound. Here the claim is an upper bound for a specified row set on this exact slice. Its inner gate count alone would not give this bound.

[Reed's majority principle](https://doi.org/10.1109/TIT.1954.1057465) and [Bhattacharyya et al., pages 3–4](https://arxiv.org/pdf/0910.0641#page=3) give context for polynomial differences and tests on affine subspaces. Here the direct estimates omit the origin of a parameter cube and vote for individual coefficients. The total error is bounded across coefficients by the tree paths, allowing even unanimous errors. See also [Hoza, Lemmas 1.3 and 1.4](https://williamhoza.com/teaching/autumn2025-analysis-of-boolean-functions/total-influence-v3.pdf#page=1) for the query comparison and [Samorodnitsky and Trevisan, page 12](https://arxiv.org/pdf/math/0510264#page=12) for the four-point expression. None of the proximity statements is assumed on rejecting columns.

The [CHARGE recurrence](https://github.com/amcnamara/research-complexity/blob/40ce169b4d22cf0379ba133a07a1b4ecc9d10e6a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge/obstruction.md#one-shared-evaluation-on-the-full-input), the supervisor's downstream weighting and mixed-face argument, and the [two quadratic estimates](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/checks.md) supply the shared starting points. The global cubic support, loss in clipping and interaction between a grouped estimate and the overflow rule are the additional issues here.

Searches used the local program and history indexes, the mathlib index, primary statements and the offline academic graph, including citations and references for the Hrubeš DOI and the affine testing preprint. The graph reports S2AG CS v2 dated 10 November 2026, arXiv metadata through 25 December and Crossref to arXiv through July. Citation coverage varies by date and identifier. Other terminology and editions could change the comparison. Priority remains open.

**Decision.** Remove the entire family when pursuing growth beyond linear width at the minimum. The cardinality of the residual supplies no such growth by itself. A larger-shift argument would have to change the charge or the subtraction to overcome the [forced inactive pairs](pairs.md#threshold-blocks-and-the-shift-limit). A distinct test for the minimum is a shared sum of products of four variables with a global support constraint. It must handle varying supports and all rejecting columns simultaneously.
