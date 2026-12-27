# Exact AND cost for the grouped selector

**CONTEXT · formal · candidate.** The gap from [the earlier comparison (23)–(25)](https://github.com/amcnamara/research-complexity/blob/1da95f20c56ad1f0bf5645c49c99b9b0d2da8a57/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior/comparison.md#complemented-products-with-selectors) closes at $`4m-1`$ binary AND gates. This is also the minimum over all completions below the prescribed top layer. The broader joint rank bound works with two or three odd branches, including arbitrary overlaps. These are linear lower bounds on actual Boolean circuits. The predicates attaining the bounds are in deterministic linear time.

## Findings by assumption

Use the whole binary data cube, a scalar output, arbitrary affine operations over $`\mathbb F_2`$, constants and fan-out free. Let $g$ be the number of binary ANDs. Equivalently one may charge nonlinear binary gates over the full binary basis.

| Hypothesis | Conclusion | Evidence |
|---|---|---|
| At each of two or three selector settings, the answer is an odd-weight function on a surjective affine image of the data. The sum of the row spaces has dimension $D$. | $`g\ge D-1`$. No condition on the other selector settings. | [Pair, (1)](pair.md#result) and [three, (5)](three.md#statement) |
| A scalar output $H$ has any $g$-gate implementation. Choose two functions in the linear span of translates of $H$. | Their Boolean product has degree at most $g+1$. The unrestricted version with three factors fails by a linear margin. | [Parallel evaluations, (2)](pair.md#a-bound-for-any-two-parallel-evaluations) |
| The top layer is (25) with $m$ four-bit blocks in $b$ nonempty groups. Terms below degree $2m+b$ can change arbitrarily. | Every completion costs at least $4m-1$. Predicate (23) attains the bound for each grouping. | [Prescribed layer, (3)–(4)](pair.md#consequence-for-a-prescribed-highest-layer) |
| $`p\ge3`$ odd branches on disjoint data blocks with total length $D$ | $`g+1\ge\lceil(4p+3)D/(5p)\rceil`$, including $`\lceil19D/20\rceil`$ for four. | [More addresses and the overlap version, (9)](many.md#more-addresses) |

For the actual grouped predicate, tying all selectors together gives two odd branches with disjoint sets of $2m$ data bits each. This proves the lower bound directly. For arbitrary lower terms, multiply the polynomial by its mixed difference in all selectors and one second-product coordinate per group. Its degree is exactly $4m$ by a unique disjoint pair of leading monomials. This uses (2) and requires that no higher terms are present. The [earlier two-support inequality](https://github.com/amcnamara/research-complexity/blob/1da95f20c56ad1f0bf5645c49c99b9b0d2da8a57/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior/space.md#observable-supports) permits changes above the layer too, at a weaker price.

The [rank-one example and overlap control](pair.md#keep-oddness-in-both-images) show why fixed right sides or an unshifted product alone are insufficient. Even one even-weight branch can invalidate the proposed joint rank estimate despite full dependence on its own data. In the three-branch proof, a reachable set of preferred values defeats every immediate affine cut. Keeping the gates on the common coordinates allows the rest of the elimination to continue. For the [three-block example](many.md#why-three-addresses-add-information), the two-evaluation bound yields at most $2k$ as a lower bound while the true cost is $3k-1$.

## Comparison and attribution

* The supervisor proposed the two-branch elimination by odd projected images. The argument in [pair.md](pair.md) verifies it with recomputed lifts, then gives my separate two-evaluation inequality. The supervisor drew the prescribed highest-layer consequence of this inequality and amplified the one-block failure of three unrestricted translates. I had obtained the one-block failure independently. The retained circuits on common variables and the charge across more addresses extend the two-branch calculation here.
* The single-output degree baseline is [Schnorr](https://doi.org/10.1007/3-540-51083-4_47), also stated on [page 2 of Braulov et al.](https://arxiv.org/pdf/2612.22834v1#page=2). The chapter was identified bibliographically. The proof of the degree step used here appears at the end of [the three-branch accounting](three.md#eliminate-or-keep-one-gate). On (23) the degree baseline gives $2m+b-1$. The [Çalık, Sönmez Turan and Peralta dimension bound, Theorem 2](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=928931#page=7) gives at most $`\lceil(4m+b)/2\rceil`$ here.
* [Boyar and Peralta, 2008, Lemma 7](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51208#page=7) remove early products by plane restrictions and bound the number of such restrictions before degree decreases. [Boyar and Find, page 5, around Propositions 1 and 2](https://arxiv.org/pdf/1407.6169#page=5) use the resulting affine-subspace guarantee in comparison with nonlinearity. See [the journal version](https://doi.org/10.1016/j.tcs.2018.02.023).
* The closest gate operation is [Braulov et al., 14 December 2026 preprint v1, Lemma 3.4](https://arxiv.org/pdf/2612.22834v1#page=6). Their choice of a port or the sum preserves two specified points. The pair proof here uses the same alternatives. In (1) the points change as the projected parity changes. In (2) the equality of port shifts gives a common affine factor and both continuations enter the degree calculation. The [earlier nested-pair test](https://github.com/amcnamara/research-complexity/blob/1da95f20c56ad1f0bf5645c49c99b9b0d2da8a57/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior/comparison.md#verifying-the-upper-bound-on-the-nested-degree-tests) alone permits $2m+2$ gates with one selector and $`m\ge2`$. The preprint's Theorem 1.1 yields stronger size bounds on other predicates. Here fixing a selector and two corresponding data ones forces zero on a flat of codimension three, so its directional disperser hypothesis needs a large dimension threshold.
* I located the [December 2026 source of Varlamov's formula preprint](https://github.com/ArseniyVarlamov/multiplicative-formula-lower-bounds/blob/a51c6d8fca5e385ef5b5ea1e1690c1205c2844eb/paper/main.tex#L104-L160) after the ECCC report was unavailable in the earlier search. Its opening degree-codimension estimate is for formulas. The two DAG extensions have explicit dependence on the number of shared gates or on the number of gates with multiple prior AND parents. They give different tests on elementary symmetric functions. I checked the statements in the source and did not audit that external build.

The project search covered gate elimination, affine restrictions, selectors, products of translates, conjunctive complexity and multiplicative complexity. The scoped records led back to the cited earlier work. Historical and DOI searches fell back to lexical retrieval with stale vectors. Paper searches used both lexical and vector retrieval. Offline coverage included the S2AG CS graph dated 10 November 2026, Crossref links from July 2026 and arXiv metadata through 25 December 2026. I also checked cited and citing records. The Schnorr, Boyar–Peralta and dimension paper identifiers returned two, nine and nine S2AG citing records. The Boyar–Find arXiv and journal identifiers mapped to different records with two and eight. The earlier [affine disperser elimination paper](https://doi.org/10.1007/978-3-642-22993-0_25) and [quadratic forms paper](https://doi.org/10.1016/0304-3975(92)90235-8) provided further citation leads. Neither the Braulov preprint and DOI nor the Varlamov deposit had resolved S2AG neighborhoods. Coverage of recent work, non-CS venues and older references is incomplete. **Priority remains open.** The proofs above use no external conjecture.

## Reproduction and decision

The [review parent](https://github.com/amcnamara/research-complexity/tree/509575d80ada2b5be32e555b5ad9ff7860639936/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector) contains only `pair.md`, `Pair.lean`, `pair.py` and `layers.py`. Those bytes are preserved. The three-branch and further estimates are separate evidence. No review verdict is inferred here.

At the repository root, with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout, run

```sh
set -e
p=programs/algebraic-complexity
d=$p/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector
for f in pair layers three many; do python3 -B "$d/$f.py"; done
python3 -B "$p/control.py"
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Pair Three Count; do
  "$HOME/.elan/bin/lean" +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$d/$f.lean"
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

The evidence notes give the finite domains, counts and axiom reports. Lean proves the two-evaluation difference bound by induction on a circuit with fresh wires and arbitrary reuse. The other files check the odd-side identity, the three-branch plane lemma and two counting steps. Projected-coordinate invariants, transfer from differences to monomials, sharpness and the final gate estimates remain hand arguments.

**Decision.** Treat the selector gap as resolved by the candidate proof, subject to independent assessment. The first unsettled numerical case for the exact joint guarantee is four branches. A single gate can force incompatible values even after the common space is removed. The stored-bit argument loses only when no branch participates in every failed plane. Testing whether the same circuit can incur those omissions without paying for them elsewhere would distinguish a failure of the proof from an actual saving.
