# Exact recovery at a cost governed by excess degree

**CONTEXT · formal · conditional.** Yes under the graph upper premise of [Zhou v3, Theorem 6.32](https://arxiv.org/pdf/2611.38525v3#page=128). Let $P$ be computed by $s$ binary arithmetic gates over $`\mathbb F_2`$ on $N$ variables, with unrestricted reuse, free constants and inputs, and total degree at most $d+h$ at the output after cancellation. Let $f$ use exactly one variable in each of $d$ disjoint slots per monomial, and no other variables. If $P$ agrees with $f$ on every Boolean input with **at most one active variable per slot** and all other variables zero, then the exact polynomial $f$ has gate size

```math
 C(f)\le (N+s+2^d)^{o(h)}\qquad(h\to\infty).
```

Full-cube agreement suffices. The argument uses test assignments that leave some slots empty. The constant one and the product of two singleton variables agree on exact-one inputs but have different transversal coefficients. The circuits are exact and nonuniform. The bound concerns gate count, with no estimate on construction time.

## The price and where it enters

1. [Correction, (1)–(6)](correction.md). The supervisor supplied the Hasse correction and the suggestion to retain all slots first. Each nonzero correction term preserves the source monomial's support. On supports of size at least $d$, at most $2h$ occurrences can belong to repeated identifiers. Singleton marks have weight zero. Thus truncating the expansion **before any masks** gives a circuit $Q$ of degree at most $d+h$ correct on all these supports. This part is unconditional.
2. The first implementation adapts [the position markers proposed by SYNTH, (1)–(3)](https://github.com/amcnamara/research-complexity/blob/db780bd127327244525219c539dfa58ddfc981f9/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/transfer.md#short-reduction-to-two-multilinear-dags). A total-degree implementation alone could charge $d+h$ positions. Here the diagonal carries the original variables, only marked positions shift, and two tags implement the signed multiplicity weights. The product estimate acts on flags alone, retaining ordinary polynomial coefficients. Under EXT-UP this yields $`C(Q)\le(N+s+2)^{o(h)}`$.
3. [Finite widths, (7)–(10)](width.md). The second implementation uses the supervisor's compressed paths and sorted identifier-position pairs. Carry the count of an unfinished run across all intervening groups. Cutting each marked tree into connected pieces with at most three crossing edges per piece permits summing internal gate identities locally. For every fixed $`\epsilon\gt0`$ EXT-UP gives $`1+C(Q)\le(2N)^{\epsilon h}(s+2)^{K_\epsilon}`$. Alternatively EXT-CROSS, [Zhou v3, Lemma 6.6](https://arxiv.org/pdf/2611.38525v3#page=105), together with the [finite complete-graph derivation, (11)](https://github.com/amcnamara/research-complexity/blob/a0d6017116615127b1f2d78851b970d1f5b84d9d/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/rate.md#finite-complete-graph-bound), gives for large $`h\le N`$

```math
 1+C(Q)\le (2N)^{O(h/\sqrt{\log h})}
                (s+2)^{O(h^{1/5}/\sqrt{\log h})}.
```

4. The final slot restrictions and degree extraction alone cost up to $`2^d((d+1)^2 C(Q)+1)`$ gates in total. For $h=0$ use $Q=P$. For $h\gt N$ interpolate on the whole cube to obtain the canonical representative first. This interpolation concerns the source polynomial, whose values are always available, even when agreement is only sparse.

## External consequence and limit

[Comparison with Goldman, (11)–(17)](comparison.md) treats the *intermediate* circuit in [Theorem 5.1 and Section 10, question 3](https://zenodo.org/records/24754647). It needs no agreement premise. For sources of size $`s=N^{o(h)}`$, in particular polynomial-size sources, EXT-UP gives $`N^{o(h)}`$ in place of the $N^h$ dependence. For unrestricted $s$ we pay a power of $s+2$ depending on $`\epsilon`$. Linear dependence on $s$ with a sublinear exponent in $h$ and the corresponding formula question both remain unresolved here.

For any formal target with $`\log_q(1+C(f))=\Omega(a)`$, $`N\le q^{O(1)}`$, $`d=o(a\log q)`$ and growing $a$, EXT-UP implies $`\log_q(s+2)=\Omega(a)`$ for every fixed multiple $`h=O(a)`$. Under EXT-CROSS the exponent is at least $`a^{1-o(1)}`$ for $`h=o(a\sqrt{\log a})`$ with $`h\le N`$. The [grid table](comparison.md#square-grid) specifies each width and separate formal lower premise. The [earlier GRID result](https://github.com/amcnamara/research-complexity/blob/9ef75adcdb7945b5d330f9afded7ff617e97d1de/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-grid/return.md) covers a wider excess range for its own polynomial-size threshold under its hypotheses.

Conversely, sources of size $2N-1$ with $h=d$ can force **every** intermediate circuit to have size $`N^{\Omega(\sqrt h)}`$ under the separate graph lower estimate in [Zhou v3, (45)](https://arxiv.org/pdf/2611.38525v3#page=119). Equation (16) in the comparison gives a stronger exponent under a separate grouped-power estimate and the hypothesis of no ports in characteristic two. The examples agree with their transversal target only on the sparse promise and fail at a single extra active entry. No lower bound for arbitrary Boolean implementations or for full-cube agreement at the edge-count excess of Goldman's question 2 follows. The output-degree cap is a genuine restriction on the realization.

## Source audit and verification

The linked preprints are inputs awaiting independent audit. The reductions, size estimates and applications here are deductions. The prior product work is used for two separate graph estimates and the incidence construction. The transfer of the SYNTH idea came through the supervisor. [Goldman](https://zenodo.org/records/24754647), draft of 2 December 2026, [source revision](https://github.com/goldmanron/transferring-lower-bounds/tree/eba58cbf55b5de75888751ca74ad38979809eda5), supplies the agreement identity, earlier excess simulation, extraction comparison and sparse oriented checks. [Huang v2.1.0](https://zenodo.org/records/25536683), Theorem A, supplies the stronger of the grid premises. Their latest-version records were checked on 27 December UTC. PDF SHA-256 values follow.

| Primary source | SHA-256 |
|---|---|
| Goldman | `7cb6f3321359dbb227ee2ac170d188a116cb66642c374696f7944079f1b84ff6` |
| Zhou v3 | `dbc53915b333e4c2ba8bc45d7ba3105b0a2acdb0eb8974955b04b2f41cc8fe03` |
| Huang | `a887cc762a2e5f4e54c1167494752696702c71ddac34b48b232ad659589269fa` |
| OpenAI, grouped powers in Theorem 3.1 | `a7bab8a78dfe73c3f59f190d7c6cc289c30c6340e06afaa5514621f88e62be01` |

The program, historical and paper searches covered functional computation, excess degree, multilinearization, Hasse derivatives and graph state sums. Academic coverage included S2AG CS v2 of 10 November 2026, arXiv through 25 December and July 2026 Crossref links. The citation search for [Forbes, Kumar and Saptharishi](https://arxiv.org/abs/1605.04207) found restricted-depth comparisons through the preprint identifier, with incomplete links under the proceedings identifier. Goldman's DOI and Zhou's preprint lacked usable local citation links. Searches of recent public records and references supplement that coverage. Priority remains open.

From the repository root with the pinned sibling mathlib checkout, run

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-excess
python3 -B "$d/correction.py"
python3 -B "$d/width.py"
python3 -B "$d/incidence.py"
python3 -B programs/algebraic-complexity/control.py
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$d/Truncation.lean"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Truncation.lean](Truncation.lean) proves the truncated monomial identity with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The axiom report lists `propext`, `Classical.choice` and `Quot.sound`. The mathematical argument connecting that identity to the circuit and pricing it remains a hand proof. [Correction checks](correction.py) include a power of 128, four identifiers in a single slot, equal operands and cancellation in three characteristics. [Grouped checks](width.py) cover 3,264 shape and word combinations, 35,250 tree partitions and 27,887 scans. [Incidence checks](incidence.py) cover 17,859 sparse assignments and four off-promise failures. These finite comparisons do not test the external asymptotic estimates.

**Next decision.** Review the marked-tree partition and table preparation in (7) independently, including the source-size term. For a stronger answer to question 3, test whether one can preserve linear source cost. For an unrestricted Boolean implication, one would need control over the best implementation across degrees or a different argument on multi-entry inputs.
