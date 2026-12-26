# Checking the cost of two separate parity tilts

CHECK · `rep-dec25/cr-pairing` · [reuse](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Confirmed** for [`cr-two-marks/product.md` (11) and the list-size statement in (10)](https://github.com/amcnamara/research-complexity/blob/df4df2948be8e3da92dc80d242db77afa661c38e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-two-marks/product.md#statement-and-application) at `df4df2948be8e3da92dc80d242db77afa661c38e`. I used the revision specified after the freeze. The later handback file is outside the review.

Let $`B_j=\binom j{\lfloor j/2\rfloor}`$ and $`b_j=B_j/2^j`$. For a partition of the signs into disjoint blocks of lengths $`r_1,\ldots,r_m`$, a prescribed vector of block products defines a cell $C$. Empty products are one. For every real polynomial $p$ of total degree at most two on these signs and every $`t\gt0`$,

```math
 \Phi(e^p,C,t)
 :=\sum_{x\in C}\min(e^{p(x)},t)-\sum_{x\notin C} e^{p(x)}
 \le t\prod_{i=1}^m B_{r_i}.
```

The constant is sharp over feasible cells. The [direct induction](induction.md) gives my proof, including empty blocks, arbitrary fields, additive constants and all cross-block terms. The signs being summed are precisely those in the blocks.

On two blocks of length $`n\ge1`$ with products $X,Y$, let $P$ have density $`(1+X/2)(1+Y/2)`$ relative to the uniform law. Charge the number $K$ of entries on **one prechosen list**. A label drawn with arbitrary probabilities selects a normalized visible quadratic exponential law on the whole word or a limit of such laws. There are no auxiliary sites or further shared random choices. For whole-word TV at most $`1/100`$, the minimum satisfies

```math
 \frac{7(n+1)}{150}\ \le\ \frac{7}{150 b_n^2}\ \le\ K_n\ \le\ (8\sqrt n+1)^2.
```

In particular the order is linear even when every component may couple the two blocks differently. The upper bound uses finite strengths. The resource is list size. No bound on sampling, learning or inference is implied.

## Audit of the pairing argument

I knew earlier collective-variable and forest summaries from this session. The [frozen record](../../results/cr-pairing.json) retains the exposure and challenges. I initially tried to control every quadratic threshold set. The one-block dimension argument on $`r=2s+1`$ signs uses characters of degree at most $`s-1`$. For positive even $r$ use the odd construction on $`r-1`$ signs with the last coordinate free. In either case products of two basis elements times a quadratic miss full parity. The space has dimension $`2^{r-1}-B_r`$ by binomial symmetry. Taking products of these spaces gives dimension one on two triples, short of the $`16-9=7`$ disagreements needed to force the desired one-sided threshold bound by that count. I did not use a multiblock threshold theorem.

The pinned proof makes a different choice. I checked the following potentially fragile steps.

* **Only hits are capped.** In (12), if a cell of mass $a$ exceeds the complementary mass $b$, remove $`a-b`$ in decreasing atom order. At the last positive size $t$, let $k$ atoms strictly exceed $t$ and let $w$ be the remaining mass to remove among ties. Then the fractional count is $`k+w/t`$. Multiplying by $t$ gives exactly the original capped cell mass minus $b$. The resulting cell and its entire complement each weigh $b$, so every cell is balanced. If $`b=0`$, this also permits removing every positive atom.
* **Product labels.** Fixing one partial word specifies one label of the other half by coordinatewise multiplication, even when a requested label has an empty fiber. Thus a balanced factor times any nonnegative factor is balanced. After splitting both factors as in (12), all terms except the product of the removed parts are collectively balanced. The latter fractions multiply pointwise and their sum factors. My [row estimate](induction.md#the-product-step-from-a-row-estimate) proves the same product bound without selecting or splitting atoms.
* **Pairing and degree.** Distinct outside cells contribute with a minus sign to the expanded negative square. Dropping them increases the bound. For the positive square, the product of the caps is at most the cap on the product at $`t^2`$. The disagreement set of two words in the same cell has even intersection with each block. Across this cut all quadratic crossing terms cancel in the sum of the two log weights. Internal interactions remain on their own sides. This is a factorization of paired weights at fixed disagreement, with no independence assumption on the original blocks.
* **Exceptional cuts.** The empty cut always survives, and the full cut survives exactly when every length is even. The zero-site base case handles coincidence. The pinned supremum $R$ is finite by the word count and is positive by the central example. When taking its square in (15), one may use a sequence of positive excesses approaching it. The coefficient doubling at the exceptional cuts stays inside the unrestricted quadratic family. My [separate closure](induction.md#counting-and-closing) charges each such cut at most $`ta`$, where now $a$ is the capped hit mass. It uses no extremizer or supremum.

The proof uses the full penalty on misses. For example, if all column mass four lies on one label, the row for any different label at unit scale has contribution $-4$. Capping the misses at one could give $-1$, violating the row estimate. This tests the proof step only. Also, the degree restriction matters. On three signs of product $Z$, the cubic $`p=(Z-1)\ln4`$ gives charge $`4-4/16=15/4\gt B_3`$ for $`Z=1`$ at cap one.

## From clipped mass to a list

Take $`C=\{X=Y=1\}`$ and $`t=(9/4)4^{-n}`$. There are equally many words in each parity cell, and $`P(C)=9/16`$ with mass $t$ per word in $C$. Thus $`\Phi(P,C,t)=1/8`$. At each word the contribution to $`\Phi`$ is one-Lipschitz in its mass and subadditive on nonnegative masses. For any admissible mixture $`Q=\sum_j w_j q_j`$ with TV error $`\epsilon`$,

```math
 1/8-2\epsilon
 \le \Phi(Q,C,t)
 \le \sum_j \Phi(w_j q_j,C,t)
 \le K B_n^2 t = (9/4)K b_n^2 .
```

A positive weight and normalizer shift the constant in the exponent. A zero weight contributes zero. Pointwise continuity on the finite word set passes the estimate to all component limits, including ones with zeros. No termwise approximation requirement is imposed.

At $`\epsilon=1/100`$ this gives $`K\ge7/(150b_n^2)`$. For $`n=2s`$, multiply $`((2j-1)/(2j))^2\le(2j-1)/(2j+1)`$ over $`1\le j\le s`$ to get $`b_n^2\le1/(n+1)`$. For odd $n$ use $`b_n=b_{n+1}`$. [ListCost.lean](ListCost.lean) proves the corresponding finite inequalities.

## One list with finite strengths

I checked the [pinned count-window construction](https://github.com/amcnamara/research-complexity/blob/332d02e3e0857b3c96ee097344009e6690e6cab2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-two-marks/counts.md#one-list-of-linear-size). Its Chebyshev estimate for a window of radius $`20\sqrt n`$ gives omitted mass at most $`9/3200`$. Here is an explicit finite choice using a fourth moment.

Let $i,j$ count the negative signs in their respective blocks. Under uniform signs, $`2i-n`$ is a sum of independent fair signs. Its fourth moment is $`n+6\binom n2=3n^2-2n`$. The same holds for $j$. Retain all integer count pairs within $`4\sqrt n`$ of $`n/2`$ in both coordinates. Using the uniform fourth moments and the density cap gives

```math
 P(\text{omitted})\le \frac94\cdot2\cdot\frac{3n^2}{(8\sqrt n)^4}
 =\frac{27}{8192}.
```

Choose a single label $`(a,b)`$ with the target count probabilities renormalized on this window. At most $`(8\sqrt n+1)^2`$ labels are needed. The target conditional on any pair is uniform on its fiber. For that label take the normalized exponential of

```math
 -(2n+8)\ln 2\ \big((i-a)^2+(j-b)^2\big).
```

Both counts are affine in the visible signs. On the nonempty fiber the weight is one at every word. Off it each weight is at most $`2^{-2n-8}`$, so even summing over $`4^n`$ words gives at most $`1/256`$. The component's TV distance to the uniform conditional is its normalized off-fiber mass. By convexity and the cost of conditioning $P$ on the retained window, the final TV error is at most $`27/8192+1/256=59/8192\lt1/100`$.

## What was verified

The general proof is by hand with machine-checked finite steps. I ran Lean 4.19.0 with trust zero and warnings as errors. All 17 printed statements reported only `propext`, `Classical.choice` and `Quot.sound`.

* [PairCut.lean](PairCut.lean) gives the signed bound for all matched labels, the ordered-pair calculation and the induction step. It assumes the mask bijection in summed form, the proper-cut coefficient sum and the bounds on each proper cut. [The hand proof](induction.md#paired-words) checks these premises for the given signs, including the cancellation of interactions.
* [ListCost.lean](ListCost.lean) proves the central binomial bound and the finite mixture calculation. `ParityCost.two_marks` takes the flat cell value, bias, TV inequality and component charges as hypotheses.
* The pinned [Product.lean](https://github.com/amcnamara/research-complexity/blob/df4df2948be8e3da92dc80d242db77afa661c38e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-two-marks/Product.lean) checks removal on positive atoms, the pointwise product bound, its sum under section hypotheses, the scalar closure and the one-block binomial identity. Neither formalization proves the entire Gibbs theorem or the upper construction end to end.

[check.py](check.py) uses only exact arithmetic. Its tests are finite controls.

| Check | Scope and result |
|---|---|
| Row estimate | 4,096 column measures on three labels, including ties, zero measures and 1,005 fractional optimal coefficients. All 161,097 row comparisons passed. |
| Pair enumeration | 44 examples through nine signs, including empty blocks, slanted count penalties, equalities and dense couplings. Grouping ordered pairs directly gave 888 masks and 23,548 cell, mask and threshold checks. |
| Two triples | All $`3^9=19{,}683`$ cross matrices with entries $`-1,0,1`$ for each of two fixed internal score families, in units of $`\ln 2`$. All four cells passed at all clipping levels. The largest strict threshold excesses were two and nine respectively, against a budget of nine. |
| Mixtures | Direct evaluation on all 1,364 words for $`1\le n\le5`$, including an extra dense component with weight $`1/200`$ and a zero weight. Ten separate checks of the window masses and fourth moments through $`n=2048`$. |

For the all-level test, sort the hit weights in decreasing order and discard the first $B$. The largest possible capped hit mass minus $`Bt`$ equals the sum of the remaining weights. Indeed the first $B$ terms contribute at most $`Bt`$ and the other terms at most their uncut sum. Equality holds at the first remaining weight, with threshold zero allowed when the tail is empty. This gives an exact check even for tied scores.

The [pinned Python replay](https://github.com/amcnamara/research-complexity/blob/df4df2948be8e3da92dc80d242db77afa661c38e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-two-marks/product_check.py) passed its 65 laws, 840 cuts, 3,054 cell-cap comparisons, 151 count identities and six mixture tests. Running the entire file confers no verdict on its additional entropy or cell-profile controls.

## Earlier results and boundary

[Aspnes, Beigel, Furst and Rudich, Section 3 and Theorem 3.1](https://www.cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf#page=14) give an optimal one-parity sign approximation result. The [earlier one-block application](https://github.com/amcnamara/research-complexity/blob/b0f7337e9629223424ad051c0fd9e5ed9b0be214/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-reuse/reuse.md#a-converse-that-allows-a-label-to-span-every-level) integrates threshold control for weighted components. One total parity does not impose both parity constraints of this target.

The conservation of paired energy on disagreement clusters is familiar from [Houdayer, 2001, p. 2](https://arxiv.org/pdf/cond-mat/0101116v3#page=2). The [local Gibbs comparison, Lemma 6.1](https://github.com/amcnamara/research-complexity/blob/92ee1f38d9f7bf914974eb25d8f659f8c466b5b2/preprints/GibbsMixtures.pdf) also conditions on a disagreement mask, there for a count of completed pairs. The step needed here is to bound the clipped excess on a prescribed vector of parities after this factorization. [Montúfar, Problem 1 and Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) concern coverage of whole families using support sets. The present lower bound is for one full-support target at fixed positive error.

I used program and historical searches, semantic and title searches on parity, thresholds and Ising mixtures, primary texts and citation lookups for the voting-polynomial conference and journal DOIs, Houdayer's preprint and DOI and Montúfar's preprint. The local graph included November 2026 S2AG computer science, July Crossref, arXiv metadata through 25 December and selected December updates. Several identifiers had no resolved S2AG record. Index misses do not establish priority. This review concerns the structural inequalities only. It leaves open how much sharing is possible for more general cell profiles with no heavy cell. In that case the positive excess used for the lower bound can disappear.

## Replay

From the repository root with a built sibling Mathlib dependency at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-pairing"
pin=df4df2948be8e3da92dc80d242db77afa661c38e
source_path="$pin:$base/cr-two-marks"
git diff --exit-code 332d02e3e0857b3c96ee097344009e6690e6cab2 "$pin" -- "$base/cr-two-marks/counts.md"
git show "$source_path/product_check.py" | python3 -B -Werror -
python3 -B -Werror "$dir/check.py"
files="$PWD/$dir"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  for file in PairCut ListCost
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$files/$file.lean"
  done
  git show "$source_path/Product.lean" | ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true
)
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```
