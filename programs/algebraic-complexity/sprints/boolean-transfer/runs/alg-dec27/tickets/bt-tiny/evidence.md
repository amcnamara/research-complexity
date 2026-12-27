# How small a bias helps on a shared pool

**DEPTH · candidate · 27 December 2026 UTC.** The [exact construction](proof.md) handles both encodings of the [original DNF](https://github.com/amcnamara/research-complexity/blob/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense/proof.md#family-and-coefficient-model). The [projection](projection.md) tests the proposed signed prefix method. The count and the unrestricted-depth real arithmetic model are the ones used in [the earlier result](https://github.com/amcnamara/research-complexity/blob/92b74a60fd8c28f9e98b89381c6e2d343caef247/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/results/bt-dense.json). This calculation uses no earlier lower bound.

| Target | Finding |
|---|---|
| Original count minus $`2^{-2m}`$ | A nonnegative DAG has $`2^{O(\sqrt K)}`$ gates and wires. This shift is strictly below $`2^{-hn/12}`$. The same cost suffices up to shift one. |
| One full balanced prefix, even inside its local violation | Any nonzero bias projects onto a permanent of order $`\Theta(K^{1/4})`$ by substitutions on individual bit pairs. |
| Correct only on injections | The same consequence with polynomial overhead holds under symmetry on unused data, even with a bounded number of exceptional locations. Arbitrary completions defeat the fixed coefficient and can defeat the symmetric filter. |
| All certificates | The signed sum is easy. The permanent obstruction does not survive summing the prefixes. The optimal nonnegative size with a freely chosen shift is unresolved. |

Here $K$ counts DNF input bits, $m$ counts edge roles and $h$ is the fixed expansion constant. Among the three constructions tested, unlifted and private data yield polynomial cost at every shift in $`(0,1]`$. In the shared case the difficulty arises already with real signs and a **single** cut. It is present before conversion to nonnegative gates. The supervised question suggested extending the local violations, renormalizing signed gates, testing the top coefficient and trying an injection promise. The two-array implementation of the selector weights and the test on unused data give the conditions under which these suggestions work.

The [four source files at 3f7ec9ae4](https://github.com/amcnamara/research-complexity/tree/3f7ec9ae45efba0ecd3d847642ac9259301a8140/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-tiny) contain the proof, the projection and both sets of checks.

## What to check independently

1. Verify that all roles in the [two arrays](projection.md#two-copies-of-an-array) use only legal bit-pair substitutions, including the independent columns of the redundant decoder. A whole role variable with an arbitrary matrix of weights would be stronger than the given inputs.
2. Check the promise after the incident pins. On a collision the degree $t$ coefficients must be insensitive to all but fewer than $t$ distinguished locations for direct pairing cancellation. The [bounded exception argument](projection.md#a-bounded-number-of-exceptional-locations) pays separately for the small defects. No inference about arbitrary error tables follows from this symmetry case.
3. Check the disjoint scopes, fan-out and incoming wires in (7)–(8). Keeping only a sign on injections would leave the correction (9) or an alternative way to repair errors. For another approach, the relevant question is whether a polynomial signed extension that breaks the unused-data symmetry can have its total error split cheaply over equal pairs.

## Source comparison and priority

* [Fedor Part, arXiv:2611.01055v1, 31 October 2026](https://arxiv.org/abs/2611.01055v1), ``2.1–2.2, Lemma 3.27, Theorem 3.33 and `5 questions 1, 2 and 5. The certificate counts satisfied DNF terms. The unlifted telescope and the all-shift formula for the unlifted case are prior work. The theorem fixes a bipartition and gives mixed-product depth zero. The private comparison here uses general depth. It does not settle the corresponding lifted mixed-product question.
* [Yoon-Jong Lee, Zenodo 24668142, v1.0.0, 30 November 2026](https://zenodo.org/records/24668142), [Lemma 1.3 and Theorem 1.4](https://zenodo.org/records/24668142/files/Main.pdf#page=3), `4.2. The cutwidth upper concerns weak parity products on individual unlifted signs. Applying a lookup separately at every occurrence would reuse data scopes inside products. The new collision charge and the data tree address that issue at general depth. No optimality of a weak-parity rank bound is needed.
* [Yuval Filmus, arXiv:1406.0142v2](https://arxiv.org/pdf/1406.0142v2#page=4), Definitions 2.2–2.3 and 3.2. The polynomial for (5) is a normalized top-set polynomial, up to sign. The application to Fourier coefficients depending on a tuple-specific set uses just pair cancellation and interpolation.
* [OpenAI, 24 November 2026 edition](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/README.md), external preprint. I checked [Theorem 1.1 and its circuit model](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/intro.tex#L22-L51) and the [Lean statement `corollary12`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Computability/VPVNP/Separation.lean#L31-L38) at the linked revision. The quantitative claim permits degree-component border circuits. We use only exact formal polynomials over the reals in characteristic zero. The formal corollary gives eventual hardness against every fixed polynomial. I did not rebuild that external development or independently validate the lower-bound proof. The conditional consequence for sizes is separate from the direct reduction.

Priority is open. Searches included the shared program and historical indexes for selectors, signed circuits, permanent and prefix transfers, and the public literature for AMC, weak parity, Tseitin lifts, syntactic multilinearity and harmonic functions on slices. Historical vectors were stale. The partial academic index included S2AG CS v2 dated 10 November 2026, arXiv metadata through 25 December 2026 and partial Crossref data. No citing records were returned for Part there. [The published synthesis](https://github.com/amcnamara/research-complexity/blob/272fc07cc712ecef34af97d212dcfe8732d2cc4b/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-synth/sources.md) provided the external repository revision. No search absence establishes novelty.

## Replay and verification boundary

Run from the repository root. The Lean check used Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `packages` to the directory containing the built Mathlib package and its dependencies.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-tiny
python3 -B "$d/checks.py"
packages="$HOME/Workspace/math/.lake/packages"
(cd lean && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$d/Controls.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Controls.lean](Controls.lean) proves existence of an untouched pair and cancellation over all orientations for disjoint pairs, the local inequality for the residual, the weighted telescope given its steps, the two scalar normalization identities and the half-count repair identity. It does not formalize decoding, the array bijection, arithmetic circuit transformations, the full interpolation argument or the external lower bound.
* [checks.py](checks.py) uses exact integers and rationals. It checks 6,280 assignments on the complete four-vertex graph, including eight with zero residual and a failed last-prefix replacement. These are small decoded pools for testing identities. The two-row flag test contracts all 256 raw choices against all 256 data assignments after a linear relabeling. The four-row test counts fillers after the forced switches. The intersection sums give 166 cancellation cases, followed by four bivariate interpolation controls including an asymmetric failure. These tests do not establish asymptotic estimates.

The local source copies checked for Part and Lee had SHA-256 digests `70b263103e01bd4c65b8eea356ae527bb0738aa258bdc3b171df12e875909cd2` and `a7205f03d66478514c769f31962e594129b279a395a7aa1595b821981b867fe5` respectively.
