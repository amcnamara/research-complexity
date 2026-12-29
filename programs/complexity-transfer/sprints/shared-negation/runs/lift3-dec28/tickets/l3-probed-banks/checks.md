# Price, transfer and verification of the adaptive test

The [probe result](result.md) concerns a universal certificate for the specified middle promise. The only change from [the original trial charge](../l3-outer-family/price.md) at `6d5deabc2ac592b2f2ad3f51c35b5ebc65175914` is the power to select the family by reading individual permissions. There is no change to the completed decision or any of its suppliers.

## Physical accounting

A free tree for the obstruction is more permissive than charging its gates. It makes no observation except the queried raw values and knows the matrix and mark from the outset. Reading a coordinate may branch on either value, even though the actual supplier has no free negative literals. Merging nodes gives no advantage against the path argument. A list of independently computed banks at leaves would pay for all their physical gates plus selector logic, with common subcircuits counted once. For example if complementary input signs were available, a full binary tree with $A$ leaves could select among their answers by $`3(A-1)`$ binary gates. Obtaining those signs is an extra obligation. A permission can vary on comparable masks and no positive gate can give its opposite on such a pair. Only a positive binary AND/OR circuit on the ordinary mask, without signs, weights, ranks, bases, flags or bank advice, qualifies at (1).

For $`s=\Theta(\sqrt n)`$ the [joint trial price](../l3-outer-family/price.md#physical-circuit-charge) budgets $`n^3 2^{g+O(\sqrt{\log_2 n})}`$ per trial. At $`F=\Theta(n/s)`$ the total is $`n^{7/2}2^{g+O(\sqrt{\log_2 n})}`$. Cutting $F$ by $`n^\epsilon`$ with all correctness and physical costs preserved, including any selector and actual sharing, could lower the leading direct exponent to $`7/2-\epsilon`$ before the width term. Even an unbounded subpolynomial reduction of the clean family is impossible with sublinear raw probes. This says nothing about an implementation that computes a different observable, cheaply shares the required full family, works only on host images, or bypasses a failed certificate. It also gives no lower bound on the cost of a circuit selecting by global gate values.

## Full comparison at actual prices

Use the [fixed Lift2 comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`, including the labelled ordered split family, trees, requests, matching, constants and first-core singleton charge before choosing a circuit. Count every physical binary AND and OR and unary NOT once, including input complements, votes and reuse. Inputs, constants, wires, fan-out and depth are free. Require one deterministic nonuniform output with zero error on both full closures. Gap behavior is free.

1. In [the port matrix](../l3-interfaces/columns.md#the-forced-vector) at `f710864360bdd4f45e268026587e9a4e263757d2` the column at star $z$ of vertex $i$ is $`c_i e_*+\sum_{e\ni i}e_{e,z_e}`$. A coherent row sums to $`e_*`$ by edge cancellation and the single charge. Every superset accepts. A covering word has the functional assigning one at $`e_*`$ and the common two-entry parity values at the other coordinates. Every enabled column and therefore every subset is killed. All such negatives reject.
2. At raw weight $x$ put $`D=1+\lfloor P/g\rfloor`$ and enable the first $`p=P-g\lfloor x/g\rfloor`$ padding positions. The [shared selector](../l3-outer-family/transfer.md#shared-selector-and-witnesses) computes all thresholds for $`O(P^2)`$ gates. At each depth OR the live-parent-gated midpoint tests, negate the resulting single bit and route both children. The unique path gives the **actual** NOT-input word $`\lfloor x/g\rfloor`$ in $`k=\lceil\log_2D\rceil`$ bits. The tree costs at most $`4(2^k-1)`$ gates plus shared leaf-prefix ORs. Weight becomes $`P+(x\bmod g)`$.
3. For [the pinned conversion](../../reports/2026-12-29-044629-masks.md#from-the-raw-word-to-two-intervals) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2` use identity padding and target zero on the appended block. In the notation of [the checked calculation](../l3-outer-family/transfer.md#using-only-promise-1), enabled rank $r$ gives supported kernel dimension $`x+p-r`$ and complementary supported row-space dimension $`R_A+P-r`$, where $`R_A`$ is the full port rank. For grid guesses $`u=0,g,\ldots,g\lfloor P/g\rfloor`$ the dual suffix guard starts at index $`R_A+u+2g`$. It passes when the second dimension is at least $g$ below that index and blocks when at least $g$ above, after the indicated simultaneous fixing. Appending $`(u-g)_+`$ fair rows with zero target on the new part preserves positives at $`u=g\lfloor(P-r)_+/g\rfloor`$ with nullity below $`3g`$ except for the bounded failure. On a negative with a possibly passing guard the first dimension is below $`u+4g`$, so the expected surviving homogeneous count is at most $`1+2^{5g}`$. Nullity above $`6g`$ costs at most $`2^{1-g}`$. All guesses are covered including the guard's ambiguous region.
4. At either count interval start $`a=P`$ or $`P-g+1`$, add $g$ enabled zero-bottom positions and $`M-a-g`$ top units. Their top space absorbs uniform top parts. Count enters $`[M,M+g)`$ and nullity rises by exactly $g$, hence enters $`[g,7g]`$ on required calls. The random projection to $`M+2g`$ rows and disabled completion have the same three augmented-matrix checks as in the pinned conversion. The fixed-word projection fails with probability at most $`2^{-g}`$ on a span of dimension at most $`M+g`$ including the target. Globally invalid draws are replaced by constants. The combined per-index per-word error is at most $`8\cdot2^{-g}`$. With the least odd $`H\ge16P/g`$ repetitions per index the majority failure bound $`2^H(8\cdot2^{-g})^{H/2}\le2^{-4P}`$ permits a union over all raw words and $`O(D)`$ indices. Dualization of the complementary circuit swaps AND with OR and constants, including the votes. It needs no extra NOT. OR the guarded target majorities.

For the [joint candidate](../l3-joint-operands/uniform.md) at `bd2be159b5ffb268ebbd1239cb7f2c99da0397fe` with the full unprobed family, take $`n=2M`$. Let $S$ be the entire fixed positive supplier size, distinct from surplus $s$. Including $`O(D^2)`$ calls, $`O(D)`$ positive votes at quadratic price per vote, the shared suffixes and selector gives

```math
 \begin{aligned}
 S &\le P^{7/2}2^{g+O(\sqrt\ell)}\le P^{9/2+o(1)}=O(M^6),\\[0pt]
 O(D^2(S+1)+D^3+P^2)
 &\le P^{11/2}2^{g+O(\sqrt\ell)}/g^2+O(P^3)
 \le P^{13/2+o(1)}=o(P^8).
 \end{aligned}
```

This use is conditional on that candidate. Even $`S=o(P^6g^2)`$ suffices. Its arbitrary-nullity extension separately permits direct zero padding at $`n=2P`$ for $`P^{7/2}2^{g+O(\sqrt\ell)}+O(P^2)`$. Zero padding alone falls outside (1), already at the empty negative. The reviewed alternative [using coded single-position exchanges](../l3-review-sharing/review.md#direct-receiver-and-literal-caps) at `32caac989876363cf7284d1ffa17d79a2432ab55` uses the full number of trials at its own surplus and has direct price $`P^{15/4}2^{g+O(\ell/\log_2\ell)}`$. It escapes the small-bank obstruction and fits the literal eighth power.

All these comparisons use $`k=\ell-\log_2 g+O(1)`$. For $`L=\log_2\ell`$, the choices $`g=\Theta(\sqrt\ell)`$ and $`g=\Theta(\ell)`$ give $`\ell-L/2+O(1)`$ and $`\ell-L+O(1)`$, and slower divergence saves $`\log_2 g-O(1)`$. At each fixed degree above the corresponding baseline $`11/2`$, $`7/2`$ or $`15/4`$ choose a positive logarithmic multiplier below the fixed degree slack. These apply at every sufficiently large order. Retain [induced packing, Index lifting at the prescribed alphabet and connected odd rational Tseitin degree](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), with alphabet $`2^{32784}`$. Under these premises the lower side at eight is $`\ell-L-O(1)`$. The reviewed upper already rules out the proposed stronger universal lower midpoint and constant-loss endpoint there. The adaptive obstruction gives no new NOT saving or general lower gain, even on a subsequence.

## Verification

Run from the root with the checkout toolchain and Mathlib.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-probed-banks
git diff --exit-code 1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2 -- "$d/../../reports"/{MiddleMasks.lean,middle_masks.py,2026-12-29-044629-masks.md}
for file in probe ../../reports/middle_masks; do python3 -B "$d/$file.py"; done
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  for file in Probe ../../reports/MiddleMasks; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Probe.lean](Probe.lean) checks transcript stability by structural induction including both answers, surviving a deletion, the quantifier order for a bank-dependent completion, uniqueness of a surviving annihilator conditional on pair witnesses, the count and rank budget and the numerical inequality of (3). These six declarations and the eight [conversion declarations](../../reports/MiddleMasks.lean) passed at Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings fatal. The printed axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`. The matrix existence estimates, rank argument, whole-copy construction, asymptotic scaling and physical price remain hand arguments.

[probe.py](probe.py) tested all seven hyperplanes of a three-dimensional binary space after every single deletion of a nonzero vector. All 49 retained bases. Removing two positions inside a plane destroyed it in all 21 designated controls. A two-read tree choosing its second position according to its first reply gave 12,348 completions over bank, sign and normal choices. A separate test preserved 288 assignments over every pair of erased positions among three copies of three inputs. A probe of a designated uncopied coordinate separated two inner words. An initial sweep assumed every finite order had an eligible replicated level. Nine configurations were below the first scale. The test now checks the exact inequality for those and verifies 396 eligible weight and nullity endpoints. [The pinned Python conversion](../../reports/middle_masks.py) again checked 626,388 configurations, 2,838,301 potentially live guesses, 31,215 blocked cases, 74,963 maps and 152 support estimates.

## Attribution and search

The [fixed-bank argument](../l3-outer-family/obstruction.md) already supplies the common normal and the embedded instance. [The nested comparison](../l3-nested-ranks/deterministic.md) at `de4e7889fbdf99d6b49b713b3dc5fe64a57b38e4` uses a fixed menu with nested thresholds. [The interior comparison](../l3-reattachment/suffix.md) at `c6c9cde7b2ebf20594eb08acbd9c73ffc8f96113` embeds a suffix under a missed renewal. The change here is a tree choosing arbitrary banks from a potentially exponential menu by individual probes. Deletions and hidden representatives preserve a common transcript.

[Bishnoi et al., The generalized trifference problem, Definition 4.3](https://arxiv.org/pdf/2505.07706#page=10) defines strong blocking sets with a specified strength by survival after arbitrary deletions. [Theorem 4.7](https://arxiv.org/pdf/2505.07706#page=11) gives a probabilistic bound over the ternary field. The locators are for version one, 12 May 2025. The [published edition](https://doi.org/10.1109/TIT.2026.3665439) is indexed separately. Our elementary ordered-pair estimate uses the binary field and positions, with a fixed budget allowing linear deletions. There is no novelty claim for the robust geometric notion. See also the [previous condenser and blocking-set comparisons](../l3-outer-family/checks.md#prior-work-and-scope-of-comparison).

Searches included the program records and cumulative lexical and vector indexes, then primary texts and the literature graph.

```sh
python3 -B graph/ontology.py search "hyperplane common normal all outer trials" --source programs --limit 5
python3 -B graph/ontology.py search "permission probes tree erasure adaptive selector" --source programs --limit 5
.research-cache/venv/bin/python -B graph/ontology.py search "adaptive decision tree erasures robust strong blocking sets separating systems hyperplane bases" --semantic --limit 6
python3 -B graph/ontology.py scholar find "strong blocking sets" --limit 3 --titles
python3 -B graph/ontology.py scholar find "separating codes" --limit 3 --titles
for id in arxiv:2505.07706 doi:10.1109/tit.2026.3665439; do python3 -B graph/ontology.py scholar cite "$id" --direction both --limit 2; done
```

S2AG CS v2 dated 2026-11-10 covers CS-to-CS records with citing years from 2020 and abstracts from 2018. Crossref to arXiv is dated 2026-07 and arXiv metadata extends through 2026-12-25 with selected updates. Both keys for the strength paper resolved the same corpus entry, with two citing records and 21 references in the S2AG slice. The queries sampled at most two per direction per source. Crossref coverage was partial. Online primary texts supplement this comparison. Edition numbering beyond the cited preprint and priority remain open. No independent review was performed.
