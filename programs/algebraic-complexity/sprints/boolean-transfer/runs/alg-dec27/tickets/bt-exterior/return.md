# What near-minimal AND count forces on Boolean coefficients

**CONTEXT · formal · candidate.** Both requested bounds hold by the arguments here. A single univariate coefficient suffices per schedule after subset cancellation. Simply identifying all loss variables fails. The sharper derivative estimate is asymptotically tight, and a separate support condition gives a lower bound on binary AND count that the derivative dimension alone misses.

## Model and results

Take any single-output Boolean circuit with $g$ binary AND gates and free affine operations, constants and reuse. Work over $`\mathbb F_2`$ on the whole cube of $N$ bits. Let $P$ be its unique multilinear polynomial. Write $`d=g+1-h\ge1`$ for the requested degree. The original formal computation can have exponential degree. The theorem uses neither a bound on that degree nor a promise about any other Boolean layer.

* [Formal computation, (1)–(12)](exterior.md). The homogeneous layer $`P_d`$ has a division-free formal circuit over the binary field of size at most

```math
 100(N+3g+3)(3g+3)^3(2h+1)^2
 [t^h](1+2t)(1+3t)^g .
```

  The coefficient is over the integers and is at most $`3^h\binom{g+1}h`$. In particular $`h=o(g)`$ gives polynomial overhead times $`2^{o(g)}`$ gates. The proof counts all coefficient operations, including the determinants. This result and its first derivative estimates are in [the original revision](https://github.com/amcnamara/research-complexity/blob/da7a3ee3fedc35dc327f750c27d99968164e7f29/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior/exterior.md).

* [A shared linear space, (13)–(18)](space.md). All degree layers use the same space of at most $g+1$ linear forms, with at most $h$ factors outside it in a spanning exterior expansion at degree $d$. Give individual coordinates distinct integer weights. If two minimum-weight degree $d$ supports cover $d+a$ variables, **every** realization needs at least $`d+\lceil a/3\rceil-1`$ ANDs. This can be tight even when the layer is below the top.
* [Translation and derivative dimensions, (19)–(22)](translation.md). The binary rank of the matrix $`(f(x+y))_{x,y}`$ is at most $`2^{g+1}`$, with equality exactly at Boolean degree $g+1$. The full mixed derivative dimension of $`P_d`$ is at most $`(h+1)2^{g+1}`$. This is $`2^{d+o(g)}`$ for $h=o(g)$. A product of $g+1$ affine forms on $`g+1+O(h+\log(g+1))`$ variables attains the upper bound to relative error tending to zero throughout that range. These later results are separate from the original review scope.
* [A Boolean separation between tests, (23)–(26)](comparison.md). Plain products of $`a_i b_i+c_i d_i`$ have exact cost $3m-1$ by a short affine restriction. Instead let one bit select between two disjoint products of $m$ complemented pairs. On $4m+1$ inputs the degree is $2m+1$, the translation and derivative dimensions permit $g=2m+1$, and even the nested degree tests through any two prescribed points permit $g=2m+2$. The common-space argument forces $`g\ge2m+\lceil2m/3\rceil`$. This lower bound survives arbitrary alterations of all other coefficient layers. A circuit with $4m-1$ ANDs suffices for the stated predicate.

For a target layer with formal lower bound $`2^{\Omega(d)}`$ and $`\log N=o(d)`$, the first conclusion would force $`g\ge d+\Omega(d)`$ in every full-cube realization as $d$ grows. Indeed on a subsequence with $`g+1-d=o(d)`$ the displayed price is $`2^{o(d)}`$. No such formal hardness premise is needed for the support comparison. These are linear-scale Boolean consequences. No complexity class separation or sparse-promise recovery is claimed.

## Provenance and limits of comparison

The supervisor supplied the backward wedge calculation, diagonal coefficient suggestion and Cauchy–Binet question. The later fresh-product translation bound was reached independently here just before the supervisor sent the same argument. See the separate attribution in [translation.md](translation.md). The earlier [degree argument in this sprint](https://github.com/amcnamara/research-complexity/blob/ae687a857fea4f6822a2edc20779c72d952a36b5/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-decision/degree.md) uses reverse elimination with Boolean placeholders. The [earlier rank-six calculation](https://github.com/amcnamara/research-complexity/blob/f5353d93951fae1d9d315486e8a8756229db4ab5/branches/character-support-compression.md#a-sharp-lower-bound-from-the-boolean-multiplication-operator) has a different target. This ticket does not invoke any recent graph contraction premise.

* The classical baseline is [Schnorr's degree bound](https://doi.org/10.1007/3-540-51083-4_47), also stated on [page 2 of Braulov et al.](https://arxiv.org/pdf/2612.22834v1#page=2). The original chapter was identified bibliographically. The elementary degree step is reproved here.
* [Boyar and Peralta, Lemma 7](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51208) gives a sequence of hyperplane restrictions forcing a degree drop. [Carlet, Feukoua and Sălăgean, Definition 3 and Theorem 3](https://arxiv.org/pdf/2409.20211v1) describe restriction stability and the single-hyperplane factor criterion. See the [journal version](https://doi.org/10.1007/s10623-025-01702-z). The common-space estimate instead constrains how many factors in **each** layer may lie outside one low-dimensional space.
* [Çalık, Sönmez Turan and Peralta, Theorem 2](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=928931#page=7) charges half the affine dimension. The [Braulov et al. preprint, Lemmas 3.1 and 3.4 and Theorem 1.1](https://arxiv.org/pdf/2612.22834v1#page=5) supplies the affine, pair-preserving and directional comparisons. That theorem gives stronger lower bounds on other families. The numerical comparisons in this ticket are for (23).
* The translation dimension itself is the binary rank of the incidence matrix of translates of the support, a standard invariant of designs. See [the definition of 2-rank on page 1647](https://link.springer.com/content/pdf/10.1007/s12095-025-00801-x.pdf#page=7). The new questions here are its dependence on the AND budget, equality, and the cost of extracting one degree. The [Varlamov report TR26-380](https://eccc.weizmann.ac.il/report/2026/380/) advertises a formula bound and restricted sharing results. The report server did not deliver the full PDF during the search. Overlap beyond its abstract remains unchecked.

Searches covered published program records, historical exterior and derivative calculations, circuit multiplicative complexity, affine degree drops, ranks of translates and homogeneous extraction. The historical semantic query fell back to lexical search due to stale local vectors. The paper search used lexical and vector retrieval. The wider offline graph included S2AG CS v2 dated 10 November 2026, Crossref links dated July 2026 and arXiv metadata through 25 December 2026. The chapter, hyperplane and dimension DOI searches returned two, nine and nine S2AG citing records respectively. The restriction-stability preprint and DOI both returned six. The Braulov preprint and its arXiv DOI had no resolved S2AG neighborhood. Recent and non-CS coverage remains incomplete. **Priority is open.**

## Replay and research decision

Run at the repository root with the sibling math checkout's mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior
for f in exterior space translate flags; do python3 -B "$d/$f.py"; done
python3 -B programs/algebraic-complexity/control.py
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Loss Pivot Translate; do
  "$HOME/.elan/bin/lean" +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$d/$f.lean"
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

The evidence files describe the tested cases, the declarations and their axiom reports. In particular the formal determinants were tested before Boolean evaluation, the translation experiment compares the exact identity on all four-bit truth tables, and the affine comparison imposes the proposed equations directly on the canonical polynomial. Lean covers local identities and dimension steps. The circuit compilation, asymptotic bounds, equality classification and family lower bounds remain hand proofs requiring independent assessment.

Keep the original review pin separate. A next test with a different decision is to determine the exact cost of the one-selector predicate in (23) between $`2m+\lceil2m/3\rceil`$ and $4m-1$. A stronger coefficient obstruction would need information beyond the union of the two minimum supports. The sharp example in [space.md](space.md#sharpness-below-the-top) shows why a universal increase in that coefficient alone is insufficient.
