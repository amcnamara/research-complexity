# SHARE handback on paid preprocessing for tournament columns

**Candidate decision for [reuse](../../../../../../OBLIGATIONS.md).** With the same number of exposed bits there is a superpolynomial separation between exact equality and uniform error $`1/3`$. Put $`L=\log_2 n`$. For a suitable integer budget $`g=\log_2\log_2 L+O(1)`$ the following hold on **every tournament**, without a promise on the original comparisons.

* At error $`1/3`$, [the symmetric construction (12)–(14)](gates.md) uses $`O(n^2\log n)`$ Boolean gates, $`O(n^5\log\log n)`$ columns, nonnegative rational coefficients and absolute mass $`\Theta(n^3)`$. It exposes only a scale code.
* At zero error, [product elimination (3)](elimination.md) forces **each** of log support and log absolute mass to be $`\Omega(L^2/\log_2 L)`$, even for unrelated lists with arbitrary real signs and an arbitrary free input-dependent choice among $`2^g`$ words. Indeed (2) is quadratic in $L$ and the elimination loss divides that exponent by at most $`O(\log_2 L)`$.
* For any fixed error below one, attaining either polynomial list cost by paid preprocessing requires $`n^{2-o(1)}`$ gates. This is a lower bound for a translation with cheap columns. It gives no decision circuit lower bound in the single-output register.

The domain is all orientations of $n$ labeled vertices with one bit per unordered pair. Every term must still specify an actual winning star or directed triangle on raw comparisons. It may fix other comparison literals and shared output literals. Test the total real sum only at the outputs of one deterministic nonuniform DAG, with every distinct binary AND and OR and unary NOT charged, free constants and free fan-out. Support counts merged nonzero columns. Mass sums the absolute coefficients. Neither cost bounds the other by assumption. There is no shared tape, trial probability, requirement of unique assertion or promise of a designated answer. Sampling proves existence of one static table good on the whole domain.

## Which changes are decisive?

| Change | Verdict |
| --- | --- |
| No exposed bits, or all output settings legal independently | Superpolynomial for either cost at every fixed error below one. With independent settings freeze any one word. |
| One unrestricted bit at zero error | Both costs remain $`2^{\Theta(L^2)}`$. A fixed number of bits has the same conclusion. Polynomial cost requires $`g\ge\log_2 L-O(1)`$. |
| $`\lceil L\rceil`$ unrestricted bits | The last record index attains the private-input optima of $`n+2\binom n3`$ columns and $`1-\epsilon`$ times that mass, using $`O(n^2)`$ gates. [Block boundaries (11)](chunks.md) save $`c\sqrt L`$ bits up to rounding at polynomial exact cost for each fixed $`c\gt 0`$. |
| Outputs restricted to conjunctions of raw literals, either sign readable | [Demotion and prefix repair (4)](conjunctions.md) reduce both costs up to polynomial factors to the unassisted problem on $`n-g`$ vertices. At zero error the exact polynomial criterion is $`\log^2(\max\{3,n-g\})=O(\log n)`$. At $`1/3`$ polynomial cost requires $`n-g\le n^{o(1)}`$. |
| Free arbitrary label instead of paid preprocessing | For polynomially many codes, [the label conversion](labels.md) gives equivalence for polynomial support at exact or fixed rational error and for polynomial mass at fixed positive rational error below one. The code may change. Exact polynomial mass alone has no sparsification claim. |
| Nonnegative coefficients or bounded absolute contribution on each consistent input | At any fixed positive error below one, [the lower bound (8)](load.md) matches [the scale construction (5)](scales.md) to additive $`O(1)`$ bits. In particular, one bit fails. |
| One unrestricted bit at $`1/3`$, arbitrary signs | **Open.** Any polynomial solution needs a consistent input with $`\Omega(\log\log n)`$ cancellation, and [unbounded values on unchecked settings (10)](labels.md), possibly elsewhere. Bounded unchecked values alone already preclude this solution. |

## Tests and first missing implication

I started at `de7cb0b45c5698c159e20934a2ae347128d59104` knowing the earlier exact, approximate and randomized tickets. I predicted one output would fail and logarithmically many would suffice at both errors. At zero error both predictions hold. At $`1/3`$ the upper bound uses many fewer bits. The one-bit prediction is proved only with the stated additional controls. Multiplying residuals can give arbitrarily large error at positive tolerance, as the [two-slice test](elimination.md) shows.

For polynomial support the remaining question is precisely whether **two** polynomial raw lists can between them hit $`[2/3,4/3]`$ everywhere. The list chosen at a tournament may be the only bounded one. A cover would yield a paid one-bit implementation by rationalization and evaluating both lists. A lower bound against such a cover would also rule out polynomial mass by error reduction and sparsification. This is distinct from finding one valid asserted flag on random trials. A restriction of all high loads on *consistent* inputs, even if only to $`o(\log\log n)`$ for two words, already suffices for a negative answer. The exact minimum bit budget between (3) and (11) is separately open.

For review, first check the arbitrary free-label version of (3), including support for unbounded coefficients. Then test whether the shares in (9) really remain active at the last occurrence of their original word. The key choices are hiding the order within the first active prefix, marking intervals away from that prefix, and using a short initial segment of the arrival permutation. Finally test the six pair choices and the distinction between the estimated mean in the DAG and the fixed list on the graph in (13)–(14). Independent review of the new results is open.

## Sources and related work

* [Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30, Theorem 32](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18) and [the longer version](https://arxiv.org/pdf/2205.03577v1#page=14) supply the two polarities and ordering violations. Their proof cost is on the original variables. [Göös et al., Section 4.1, (4)](https://arxiv.org/pdf/2205.02168v3#page=13) gives the uniform error requirement and [its quadratic error reduction](https://arxiv.org/pdf/2205.02168v3#page=14). The present extra literals see the graph of a common preprocessing function. No extension equations enter the list.
* Use [the earlier support argument](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/transfer.md), [the reviewed real mass bound](https://github.com/amcnamara/research-complexity/blob/3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-thirteen/review.md) and [the reviewed upper list](https://github.com/amcnamara/research-complexity/blob/56464b631f16faf61c752bee85b0ce4d15356ea7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) as exact inputs only. For positive error use [the unassisted law and bound](https://github.com/amcnamara/research-complexity/blob/150524b8f2e26ccc14fed58822e53d323ee8a09f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/result.md) with [their review](https://github.com/amcnamara/research-complexity/blob/6cc19c7b636334ebc47c44d2caac9c798dd56303/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-approx/review.md). The last-record finder comes from [the binary selector](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/selector.md).
* The [earlier weight proof](https://github.com/amcnamara/research-complexity/blob/4285daa839b75a816df7bb203cc578007ad0137e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-failures/weights.md) gives (6) and the [earlier persistence experiment](https://github.com/amcnamara/research-complexity/blob/4285daa839b75a816df7bb203cc578007ad0137e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-failures/persistence.md) motivates (8). The earlier work studies randomized one-hot success. Here (8) is about a pointwise sum and allows unrestricted extra literals and arbitrary label choice. The graph argument and weighted counting in [the gate comparison](gates.md) use the Caro–Wei bound and the classical transitive-triple count cited there.
* Shared program, historical, semantic, academic and web searches included `ordering principle extension variables`, `approximate Nullstellensatz`, `tournament signed identity preprocessing` and related coefficient and auxiliary-variable terms. The S2AG CS snapshot dated November 10, 2026 covers citing years from 2020 and abstracts from 2018. Crossref to arXiv runs through July 2026, arXiv metadata through December 25. Some vectors were stale. The index gave one S2AG citing record for `2205.03577` and two OpenAlex citations under the ICALP DOI with no resolved S2AG ID there. For `2205.02168` and its FOCS and journal identifiers it gave 42 citing S2AG records. Discovery and edition coverage are incomplete. Priority is open.

## Published inputs to the handback

The [elimination](elimination.md) and [conjunction comparison](conjunctions.md) were delivered at `8eefdc5a699cb04b5462686b8a30328e31aab678`. The [first scale construction](scales.md) and [load bound](load.md) are at `cbf5bd953ab508022e73359ebf698e2918464365`. The [label argument](labels.md), [block comparison](chunks.md), their finite tests and the last-visit formalization are at `fb78dc541e950b077945ed81f0e9f2effb49c267`. The near-quadratic gate comparison and remaining checks accompany this handback.

## Verification and limits

* [Residual.lean](Residual.lean) verifies the residual product, exact evaluation when one slice hits, and the two premerge costs for lists of functions closed under multiplication. Include the zero column and remove it afterwards. Turning frozen columns into this class and the external lower bounds are hand inputs.
* [Load.lean](Load.lean) verifies the last-visit inequality and its averaged use given persistence, single counting and the step lower bounds. The random restriction, interval estimates and asymptotics are hand proofs.
* [Weights.lean](Weights.lean) verifies both grouped sums in (14), the split of the six weights into two ordered contributions and the output rounding implication. The partition of triples, sampling, reciprocal bounds and Boolean implementation remain hand arguments. All eleven printed declarations across the three files report only `propext`, `Classical.choice` and `Quot.sound`.
* [Outputs](outputs.py) checks all tournaments through six vertices, 1,015,920 completions of sampled conjunction restrictions, 12,956 scale endpoints and a signed elimination control. [Block tests](chunks.py) cover 1,065,504 ordered partitions and boards through six vertices, with 444,188 triangle repairs. [Intervals](intervals.py) checks 720 permutations, 1,021 protected comparisons of active sets and 867 exact arrival frequencies. Removing the marked-interval test allows 90 failures in this sample. [Symmetric totals](symmetric.py) verifies the direct and grouped sums on 33,864 tournaments plus both ends of the sampling window. These computations do not establish the asymptotic statements.

## Replay from the repository root

Use Bash and the existing sibling Lean checkout. The script checks its mathlib revision.

```sh
set -e
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-outputs
(
export PATH="$HOME/.elan/bin:$PATH"
td="$PWD/$d"
cd ../math || exit 1
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b && test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)" || exit 1
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Residual Load Weights; do
  lean -t0 -DwarningAsError=true -j 3 --root="$td" "$td/$file.lean"
done
)
for f in outputs intervals chunks symmetric; do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```
