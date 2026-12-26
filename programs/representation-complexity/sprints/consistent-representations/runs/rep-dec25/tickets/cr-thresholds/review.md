# Independent check of the dyadic parity bounds

**Confirmed for the frozen statement.** I checked [cr-dyadic](https://github.com/amcnamara/research-complexity/blob/aaabbdc977f00eb62b9914c37165222975d143b7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-dyadic/result.md) at `aaabbdc977f00eb62b9914c37165222975d143b7`, in particular [matched (1)–(2)](https://github.com/amcnamara/research-complexity/blob/aaabbdc977f00eb62b9914c37165222975d143b7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-dyadic/matched.md) and [hierarchy (3)–(8) and the six-block application](https://github.com/amcnamara/research-complexity/blob/aaabbdc977f00eb62b9914c37165222975d143b7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-dyadic/hierarchy.md). This concerns [reuse](../../../../../../OBLIGATIONS.md). All seven pinned hashes matched main at review. I found no unsupported step in these claims.

## Verdict

Let $`m\gt s\ge1`$ be integers, $`p=2^s`$, $`B_r=\binom{r}{\lfloor r/2\rfloor}`$ and $`H(N)=\max(1,N-1)^{(s-1)/2}`$.

* **Clipping.** For arbitrary disjoint block lengths $`r_i\ge0`$ summing to $N$, let the cells record the parity of the negative count in each block. Take $`f=\exp(q)`$ with $q$ any real polynomial of degree at most two on all signs, including a constant. For cell totals $`f_i`$, any cell $c$, any set $T$ of at most $`p-2`$ other cells and any $`t\gt0`$, the [common cutoff proof](proof.md) gives

```math
\sum_{x\text{ in }c}\min(f(x),t)
-\frac{\sum_{i\notin T\cup\{c\}} f_i}{p-1-|T|}
\le t H(N)\prod_{i=1}^m B_{r_i}.
```

* **List length.** Take equal lengths $`n\ge1`$ and a target uniform inside each occupied cell with one cell of probability $`\rho\gt 1/p+\epsilon`$. Fix one list of length $K$ and a probability distribution on its labels before sampling the word. A sampled label selects a normalized exponential of a visible quadratic or a limit thereof. Fields, interactions across all blocks and strengths are free to change per label. No auxiliary sites, observations or free shared randomness. Use TV equal to half the whole-word probability one-norm. At error at most $`\epsilon\gt0`$, the [overlap calculation](proof.md#one-visible-list) gives

```math
K\ge\frac{p\rho-1-p\epsilon}
{(p-1)2^m\rho(2^{-n}B_n)^m H(mn)} .
```

* **Six half tilts.** With $`X_i`$ the sign product on block $i$, density $`\prod_{i=1}^6(1+X_i/2)`$ relative to fair signs and TV at most $`1/100`$, the minimum list length is $`\Theta(n^2)`$. The all-positive cell has mass $`729/4096`$, exceeding the required $`1/8+1/100`$ by $`4401/102400`$. A [direct mixture of affine planes](six.md) achieves the upper bound with finite coefficients and TV at most $`1393/160000`$.

## Attempts to break the argument

**An exception must be chosen before squaring.** Take $`m=3`$, $s=2$, one sign in the first block and two empty blocks. Set $`f(x)=(2/5)^{(1-x)/2}`$ and choose the negative cell with cap one. At $`T=\varnothing`$ the signed excess is $`2/5-1/3=1/15`$. Directly subtracting the sum of squared outside masses divided by three from the squared clipped mass gives $`4/25-1/3\lt0`$. This cannot bound the square of that excess. The parent first ignores the unit cell, raising the excess to $`2/5`$. The [minimum outside average](proof.md#squaring-without-changing-exceptions-across-cuts) gives cutoff zero and the same valid comparison. The minimum is taken over deleted sets before the pair expansion. Its square dominates the sum of the minima of the resulting cut products.

**Repeated differences.** In a subgroup of size eight take seven matches and ignore six nonzero differences. One difference is left but six ordered cross products survive. Counting only distinct differences loses the bound. I used an independently sampled subset of the matches to transfer the unweighted count to unequal contributions. Since zero differences are excluded, each surviving pair consists of two distinct matches. Their inclusion probabilities multiply. The bound also holds at $s=1$, and the induction handles both cuts retaining the entire input size without assuming score doubling fixes the law.

**Global list.** The lower bound retains all cross interactions and uses the same target atom cap for all weighted components. The upper check constructs the six-block profile directly by symmetrizing six plane types. Each realized tuple of four overlapping counts is a separate paid label, including its plane and permutation. The independent proof and the parent's paired triples both meet the error budget.

**Exposure.** I previously reviewed the [half-mass comparison](https://github.com/amcnamara/research-complexity/blob/25c4fde753344fcd173c3b4d536c6317efa3e761/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-pairing/review.md) in this same CHECK session. I knew of the multiple-cell question and had seen earlier program materials, searches and other ticket results. I cannot exclude incidental prior exposure. I froze the history and tests of heavy exclusions, shared signed counts, tied signs, empty blocks, TV and affine planes before opening the current evidence.

## Verification and replay

* [Trim.lean](Trim.lean) proves existence and the two-sided mass bounds of a common minimizing set, the fractional removal cost given the threshold split, the sum of cutoffs bound given the ordered pair counts, and the squared excess inequality given the per-cut bounds. The parent [Dyadic.lean](https://github.com/amcnamara/research-complexity/blob/aaabbdc977f00eb62b9914c37165222975d143b7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-dyadic/Dyadic.lean) proves the post-compression intersection estimate and the weighted estimate given the induced counts. All eight declarations passed with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. The full rearrangement, factorization, induction, TV and construction remain hand proofs.
* [check.py](check.py) uses finite quadratic powers of two and their maximizer limits, including signed count hyperplanes, opposite-site equalities, dense couplings and central levels. In 240 law and threshold cases it exhausts 12,890,880 target and exception choices. It checks 2,088 even cuts including 504 zero products, 4,273 fractional trims and 1,080 weighted budgets. A separate rounding check moves each inclusion probability to an endpoint without increasing the gap.
* [planes.py](planes.py) checks the exact six-block parity profile and all four equations for each type. The finite-list diagnostic uses integer bounds on sorted count orbits for lengths one and two. The in-scope parent replay includes 6,813,960 set budgets and 652,545 cap breakpoints. These are finite checks. The separate boundary repair and its tests are outside this verdict.

Run from the root with Python 3.14, Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
d="$base/cr-thresholds"
parent="aaabbdc977f00eb62b9914c37165222975d143b7:$base/cr-dyadic"
python3 -B -Werror "$d/check.py"
python3 -B -Werror "$d/planes.py"
git show "$parent/dyadic_check.py" | python3 -B -Werror -c '
import sys
d = dict(__name__="parent")
exec(compile(sys.stdin.read(), "dyadic_check.py", "exec"), d)
d["test_boundary"] = lambda: None
d["main"]()'
file="$PWD/$d/Trim.lean"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
  git show "$parent/Dyadic.lean" | ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Prior work and remaining decision

[Huczynska, Rakhmonov and Yip, v1, Theorem 1.5 (1.2)](https://arxiv.org/pdf/2609.07855v1#page=3) supplies the mixed rearrangement for two copies of the match set and an independently sized excluded set. [Chayes, Machta and Redner (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) give the doubled energy identity. [Montúfar, Kybernetika 49 (2013), Lemma 4](https://www.kybernetika.cz/content/2013/1/23/paper.pdf#page=6) and [preprint v4](https://arxiv.org/pdf/1008.0204v4#page=6) concern exact inclusions of exponential families in mixtures. These comparisons leave the clipped excess and the price of approximating the specified parity profile as separate steps.

I checked program and historical records, semantic searches, academic titles, primary texts and available citation and reference lists. The shared snapshots include S2AG CS of 10 November 2026, July 2026 Crossref links, selected 23 December OpenAlex updates and arXiv changes through 25 December. I checked the Chayes preprint and journal DOI, the additive rearrangement preprint and Montúfar's preprint and journal text. S2AG did not resolve those seed identifiers, and Crossref returned no citing records for the rearrangement. I did not establish a separate journal identifier for that preprint. Literature priority remains open.

**Decision for reuse.** Retain the finite heavy-cell bound and the six-block order. No uniform positive power-law constant follows when the excess over the threshold and tolerance tends to zero. The test alone cannot determine the optimum for general profiles lacking such a cell. This verdict covers representation size only.
