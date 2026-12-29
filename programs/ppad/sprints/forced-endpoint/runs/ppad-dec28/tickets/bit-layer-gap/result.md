# Two signed comparisons with identity-dependent answers

**Candidate for alternative.** Both answers may vary within each layer. I obtained stronger necessary costs and a counterexample to inferring an exponential cost from the three rejecting means alone. The full $`2^{\Omega(n)}`$ lower bound for arbitrary pairs remains open.

## Result on one actual input

Use exact deterministic parity of up to $n$ marks among $`4^n`$ addresses, arbitrary placements, two parallel signed comparisons and any joint decoder. In the [observation model](tradeoff.md#from-observations-to-a-fixed-cube) the preparation, entire prints, both literal halves of each board, supplied data and postprocessing are charged. Each question must be valid on every allowed filling. An arbitrary valid full triangle can be furnished with each question at setup cost. No one supplies hidden information by choosing the triangles. Physical gates may be reused without restriction. The costs $`H_1,H_2`$ count actual unsigned faces before cancellation on the **same** top input, or normalized active units for signed comparisons.

With the two probe budgets $`q,Q=2^{o(n)}`$ and subexponential caps, a $1-o(1)$ fraction of uniform $n$-sets are good. Each gives one frozen decoder on the entire subcube and one signed monomial expansion for each score. Set $`L_i=\log_2(2H_i)`$. On every good set,

```math
 \begin{aligned}
 \log_2\max_i H_i&\ge\sqrt{(\log_2 23)(\log_2 3)n}-O(1),\\[0pt]
 4 L_1 L_2&\ge n\log_2 3-\log_2 6 .
 \end{aligned}
```

The [first estimate](tradeoff.md#a-larger-leading-constant) raises the leading coefficient to about $2.678$ from about $0.629$ for the earlier worst cap. It also gives the same leading coefficient for expected total cost even without subexponential caps. The [second estimate](tradeoff.md#unequal-prices-on-one-restriction) forces $`2^{\Omega(n/\log n)}`$ activity on one board when the other uses only polynomial activity in $n$. Boundedly many occupied dyadic scales on one score force $`\max_i L_i=\Omega(n^{2/3})`$. Boundedly many distinct magnitudes on one score force $`\Omega(n)`$. The [earlier symmetry-based exponential estimate](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/layers.md#just-one-symmetric-answer-suffices-for-an-exponential-lower-bound) required a layer-constant answer. The new bounds require no symmetry.

At outer length $N$ and polynomial budgets, the unresolved range still includes $`n=\omega(\log N)`$ up to order $`\log^2 N`$. If each face cap is at most $`N^C`$ for fixed $C$, then along any such superlogarithmic sequence

```math
 n\le\left(\frac{C^2}{(\log_2 23)(\log_2 3)}+o(1)\right)\log_2^2 N.
```

The argument compares answers on valid questions only. It gives no lower bound against a separator reading an arbitrary explicit circuit with free answers on mixed instances. It does not establish a class separation.

## The rejecting layers and a stronger test

For any remaining decoder orient the scores $f,g$ so the exceptional answer needs both positive. The [parent layer test](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/layers.md#what-any-subexponential-exception-must-do) forces positive means of $f,g,fg$ on almost every interior rejecting layer of every linear-dimensional good restriction at subexponential cost.

* **Low cost and simultaneous positivity.** [One asymmetric pair](mixing.md) makes these means positive on every layer with at least $s$ free marks and at least $s$ free nonmarks for a threshold $`s=O(\sqrt n\log^2 n)`$, using $`2^{O(\sqrt n)}`$ faces per board. The same advice works for all placements and all fixed ones. It rejects everywhere, so it fails on accepting inputs.
* **Exact parity and simultaneous positivity.** [A different pair](moments.md#exact-parity-on-every-input-with-nearly-constant-layer-moments) gives exact parity and nearly constant mixed moments through separate degree $`\Theta(\sqrt n)`$ on all layers with any fixed positive linear margins, at exponential face budget. Both examples use polynomial-size nonuniform prints. Efficient selection of advice is open. The [exact abstract distributions](moments.md#two-exact-laws) also give a matching worst-case log-squared price for a universal polynomial test of the two scalar scores under termwise norm multiplication.
* **Concentration required by parity.** On any good cube of dimension $`b=\Theta(n)`$ with $`L=\ln\max(2,H_1,H_2)=o(n^{3/4})`$, fix any product law with biases bounded away from zero and one. Some $`Y=|f|^a|g|^c`$ with positive integer powers summing to order $`n/L`$ must have $`\ln(\|Y\|_4/\|Y\|_1)=\Omega(\min\{n^2/L^2,n^3/L^4\})`$. [Tilting the law](tilts.md) changes which sign cell has about half the weight. Using neighboring rational directions separates switches in the dominant score from actual growth along a single direction.
* **What survives rescaling.** The concentration requirement holds [after positive corrections](trends.md) of coefficient norm $`\exp(O(L))`$ and minimum at least one. A shared inexpensive factor can produce exponential raw ratios on every large restriction with all three rejecting means positive. Removing its linear contribution to each log magnitude eliminates that effect while preserving every answer. For parity, a bound of $`\exp(O(L))`$ on all the required corrected ratios for even one such cube and law would imply $`L=\Omega(n^{3/5})`$ and hence $`n=O((\log N)^{5/3})`$ under polynomial caps. This is a conditional improvement.

**Next decision.** Can one choose a common restriction and positive corrections making those ratios small, or force concentration even after optimizing the corrections? The construction rules out relying on uncorrected ratios and rejecting means alone. A positive result on the ratios would still leave the linear lower bound on log activity open.

## Exposure, comparison and priority

I had worked on the two linked parent results, including the common restriction, the three signed means and dyadic composition. Before comparing arguments I predicted that an asymmetric statistic would defeat the rejecting-layer test even on linear restrictions, while suspecting that the exponential cost of parity itself would survive. The first prediction is borne out. The second is unresolved. This is an extension by an exposed author. Independent verification is pending.

* The general signed geometric correspondence is prior in Kontogiannis, Panageas, Pollatos and Yan, [v3, Section 4, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23). We use [the pinned layout](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#to-a-board) with two positive bias pairs. No withdrawn analytic degree claim is used.
* Compare Beigel, Reingold and Spielman, [1995 journal](https://doi.org/10.1006/jcss.1995.1017), [author version](https://www.cis.temple.edu/~beigel/papers/brs-pp-jcss.html), Theorem 27 and Lemma 29, and Fortnow and Reingold, [Lemma 4.1 and Section 5](https://lance.fortnow.com/papers/files/pptt.pdf#page=4), [1996 journal](https://doi.org/10.1006/inco.1996.0001). Shifted products and enumeration of answer patterns are prior. The estimates here normalize real factors before charging actual active units, allow signed leakage and use different prices on the same restriction. [Sherstov, v1, Theorem 1.10](https://arxiv.org/pdf/0910.1862v1#page=10), [journal](https://doi.org/10.1137/100785260), already implies the scalar degree order. The explicit interpolating laws and weighted price argument are given directly.
* The sign moment inequality is [O'Donnell, Theorem 9.21](https://arxiv.org/pdf/2105.10386#page=262), [book](https://doi.org/10.1017/CBO9781139814782). For independent evaluations see [the interpolation argument, Claim 4](https://www.cs.columbia.edu/~rocco/Teaching/S24/Scribe/2024-02-27-scribe-notes.pdf#page=4). For the rational directions compare [Farey sequences, Section 15](https://mathweb.ucsd.edu/~jmckerna/Teaching/17-18/Spring/104C/l_15.pdf). The uniform overlap estimate, the two tests of all restrictions and the use of the determinant in the tilted sign argument are proved here.

Priority remains open. I checked the program and historical records, semantic matches, primary statements and the [offline academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph). Terms included intersection of majorities, threshold degree, rational approximation, parity, mixed moments, tilting, Farey neighbors, random hypergraphs and limited independence. Reference and citing searches covered arXiv 0910.1862, 2105.10386 and 2609.23879 and the journal or book identifiers above. The S2AG CS snapshot was 10 November 2026 with citing years from 2020. Crossref links to arXiv were from July 2026 and local arXiv metadata reached 25 December 2026. The historical and DOI vector indexes reported staleness. The intersection paper's journal identifier did not resolve locally and several reference lists were empty. Numbering refers to linked versions. Other editions and priority of the quantitative refinements remain unchecked.

## Verification

* [tradeoff_check.py](tradeoff_check.py) checks 22,001 rational grid points, 64,512 cases with arbitrary decoding and 65,812 parity tables.
* [layer_check.py](layer_check.py) checks 2,366 overlap bounds, 160 pairing bounds, 80,899 pointwise rejections, 139 exact matched moments, 65,536 nested choices and 27 complete small seam boards using the pinned parent enumerator.
* [tilt_check.py](tilt_check.py) checks 27,833 adjacent fractions, 4,996 parameter choices, row sums through 100, 34 exponent squares and 55,986 biased monomials. [trend_check.py](trend_check.py) checks 1,578 truncated totals, 1,024 examples of product laws and 625 affine corrections.
* [Layer.lean](Layer.lean) checks fifteen lemmas in Lean 4.19.0. Each reports only `propext`, `Classical.choice` and `Quot.sound`. These cover margin inequalities given the factor bounds, the pointwise rejecting polynomial, the coefficient bound given the reflection equations, sign cell positivity, conditional moment cancellation, a variation bound, curvature summation and the final angular and radial estimates. The restriction, interpolation identities, uniform probabilistic arguments, geometry, selection of directions and asymptotic deductions remain hand proofs. The tests do not serialize an entire circuit or find advice at asymptotic sizes.

Replay from the repository root with the pinned sibling math checkout.

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap
for f in tradeoff_check layer_check tilt_check trend_check
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
work="$PWD/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Layer.lean"
```
