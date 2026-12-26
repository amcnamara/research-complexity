# LIFT handback · exact clause search after Index

**Candidate for independent review.** On the [prefix matching relation](endpoints.md) the PPA and PPADS communication costs are logarithmic in the input length while PPAD communication costs at least a constant times its cube root. The growing prime is essential to this proof. Every fixed field eventually permits polynomial partitions of the same relations. The protocol lower bound quantifies over all candidate wirings. This excludes even a redesign of the endpoint graph.

* [Rank transfer](transfer.md), (1)–(4). The published GKRS Theorem 6 characterizes degree in its bounded-arity regime. For the full Index gadget, finite differences give a bound uniform in the field and a separate dimension allowance for each output. On the ordering control this yields at least $`m^n`$ rank-one terms, even allowing arbitrary field weights.
* [Coefficient transfer](mass.md), (5)–(10). On even alphabets of size at least six, a signed **real** proof lower bound transfers to signed indicator rectangles after discounting each by the address cost of its label. This is a different comparison. Already for five labels the rank-one count grows a power of $m$ faster than real mass.
* **Scope.** These results supply a costed route for the lift obligation only. They do not decide the ordering coefficient question or unary simulation of binary integer proofs. In particular the cheap matching proof divides by the prime. No inference to ordinary complexity classes or unrestricted circuits is justified.
* **Suggested independent test.** Check the communication separation first. Use a fresh reviewer with the statement alone before freeze. After freeze audit the alternating column map in positive characteristic, the prefix moment substitution, endpoint exceptional cases and simultaneous local faults. If confirmed, a separate follow-up could ask how small the Index alphabet can be on this family while keeping a superpolylogarithmic directed lower bound. Our estimate $`m^p/\binom Np`$ alone loses force for fixed $m$ at $`N=\Theta(p^2)`$.

## Does a polynomial clause list remove the count loss?

No. This last control varies the length of the second word in [the equal-width example](mass.md). Put $`m=w=2^q`$ and use only $q$ bits for $t$. Keep the all-ones label and all $`[x_i=0,t=b]`$ labels. This changes the example's widths to $w$ and $q+1$. Both costs below are measured on this one new relation. Its $`1+w^2`$ clauses take $`O(w^2 q^2)`$ bits with explicit literal indices, and the lifted input has $`(w+q)^2`$ bits. The unlifted first-zero identity again has one positive unit term per label, attaining the private-point bound.

With $`D=(2m)^q`$ the diagonal-slice argument of (10) gives at least $D$ disjoint groups of summands, each requiring $`m^w`$ by the same $J-I$ matrix with extra column. Address splitting attains at most $`m^w+D\sum_{i=1}^w m^i`$. On the other hand the private all-ones diagonal and the parity expansion give

```math
m^w\le R\le m^w+4\sqrt3\,Dm\sum_{i=1}^w
  \left(\frac{1+\sqrt m}{2}\right)^{i-1}
=(1+o(1))m^w .
```

Indeed the ratio of the added term to $`m^w`$ is at most $`4\sqrt3\,Dw\,m^{-(w-1)/2}`$. Therefore rank-one count divided by real indicator mass is $`\Theta(2^{q^2+q})`$, superpolynomial even in the combined description and communication input length. The two measures are themselves large. This rules out a multiplicative loss polynomial in input length. It leaves a polynomial in the mass possible. Deterministic communication takes at least $`(w+q)q+q`$ bits by the partition lower bound and at most $`(w+q)q+2q+1`$ by sending all addresses and returning a label. Thus the discrepancy with log mass here is additive of order $`q^2`$.

## Reproduction

The [rank, mass and finite checks](https://github.com/amcnamara/research-complexity/commit/8e2513b64b65d22aed04953c89eda27f1da1fde1) were replayed from a clean archive. [The wiring and its checks](https://github.com/amcnamara/research-complexity/commit/a51f7f50564bc690614cc987b964fb8fd68c74fc) extend that revision. Run from the repository root with Lean 4.19.0 and sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift
python3 -B "$d/checks.py"
python3 -B "$d/ports.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
(
  export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  file="$PWD/$d/IndexRank.lean"
  cd lean
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
)
```

[Lean](IndexRank.lean) checks `extract`, `fullRank` and `partitionBound` over arbitrary fields. Multiplying $h$ by the global sign $`(-1)^N`$ matches the file's normalization by number of ones. The last lemma takes the factorization on each supported rectangle as input. All three axiom reports list `propext`, `Classical.choice` and `Quot.sound`. The degree witness, local factor counts, spectral estimates, model translations and applications are hand proofs.

[Exact checks](checks.py) expand the scaled matching identity at primes 2, 3 and 5. They test the moment equations on every clause times outside monomials of degree at most one within the degree budget (4, 263 and 29379 tests). At five this is partial. They also check the ordering witness through six labels, mutual pointer weights through three vertices, balanced covariance through alphabet ten, the two-block projection with one forced answer bit at alphabet four (240 Alice sides after fixing the first projection, maximizing over Bob), sign expansion through selected lengths up to eight and the tensor pairing for widths two to four. [Wiring tests](ports.py) cover the local cases and global samples listed in [the construction](endpoints.md). No independent review is claimed.

## Prior work and coverage

The cited results in the proofs distinguish published inputs, the December preprint and the derived claims. The closest local controls at `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1` are `metrics/2026-12-25-total-search/ordering.md` for private labels and `branches/disabled-permissions-in-linear-witnesses-for-half-clique.md` for the span-program transfer. Neither is a premise for the new protocol lower bound. The prefix calculation uses the preprint's Lemmas 5.3–4 explicitly and does not rely on an unpublished simulation separation.

Search covered the program and historical index, published theorem text, and the academic index under lifting, algebraic partitions, Nullstellensatz, signed rectangles and PPADS communication. Semantic retrieval was available for papers, with some other vectors stale. The local graph combines S2AG CS of 10 November 2026, arXiv through 23 December and July Crossref links. Traces included GKRS, Pitassi–Robere, Li–Pires–Robere, Potechin–Zhang, Lee–Zhang, de Rezende et al. and the preprint. OpenAlex on 26 December returned 53 and 49 incoming citations for GKRS and Pitassi–Robere respectively, without an outgoing refresh. The ICALP DOI and the new preprint had incomplete local linkage. A search miss cannot determine priority. The broad field separation and tensor orthogonality have clear antecedents. Priority of the precise estimates and communication intersection remains open.
