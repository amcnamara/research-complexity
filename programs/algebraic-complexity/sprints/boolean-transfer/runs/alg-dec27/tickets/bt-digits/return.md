# Binary digit weight and the cost of recovering the multilinear polynomial

**CONTEXT · formal · candidate.** The general size question remains open. There are two sufficient conditions for converting a given arithmetic DAG, even with shared gates and cancellation. They both give exact agreement on the entire Boolean cube. A single family separates their costs from the cost of the best circuit for the same polynomial. There is also a lower bound for a restricted class of transformations using only the output.

## Statement and costs

Work over $`\mathbb F_2`$. Give a division-free DAG on $N$ variables $s$ binary additions and multiplications, free constants, inputs and reuse. Write $`M=N+s+2`$. Let $D$ be the maximum number of ones in the exponents of any surviving monomial of its formal output $P$, counted across all variables. For zero take $D=0$. Independent substitutions $`x_i\mapsto x_i^{2^{a_i}}`$ preserve $D$ by shifting bits. There are no supplied internal digit labels, degree promises at gates or bounds on fan-out.

The goal is a small **formal** circuit for $L(P)$, the unique multilinear polynomial agreeing everywhere with $P$ on bits. Each result below is a nonuniform size bound. No randomness is used at evaluation. A circuit for the original DAG already evaluates this function on bits in $s$ binary XOR and AND gates. A small Boolean implementation alone gives no upper bound here on the cost of its formal multilinear representative.

The following two tests give $`C(L(P))\le M^{o(D)}`$ as $D$ grows. They use actual gate polynomials after cancellation. The size proof does not require an efficient procedure to discover the auxiliary data.

1. **A cut in each exponent.** [Equations (1)–(7)](radix.md) split exponents into remainders and quotients at independent powers of two. Require the sum of the quotients and the number of nonzero remainders to be $O(D)$ on each surviving output monomial. If $m$ bounds the row dimensions, the cost of the resulting degree $O(D)$ polynomial is $`O((s+1)m^3 N(K+B^4))`$. Each required carry sum and the final support sum must either have at most $K$ surviving monomials or admit the common-order scalar ranks at most $B$ defined there. The test succeeds if this cost is $`M^{o(D)}`$. In particular polynomial parameters give polynomial cost.
2. **A variable per digit.** [Equations (10)–(15)](lift.md) and [the three choices (19)](differences.md) retain the exact lifted polynomial. At a product, after choosing a mixed part, count distinct pairs of sets of initially doubled positions and actual outgoing carries. With $p$ pairs charge $`1+\lceil\log_M(p+1)\rceil`$ if there is any double, and zero otherwise. Sums and uniform shifts are free in this count. If $H$ is the maximum path sum, the source of degree at most $D$ costs $`M^{O(1+H)}`$. Bounded $H$ gives polynomial cost. The test succeeds for $`H=o(D)`$. It also allows a bounded number of additional layers with $O(D)$ total outgoing carries per monomial by the ordered Hasse expansion (14).

For polynomial conversion cost either test gives the stronger $`M^{O(1+D/(\log(2+D))^\beta)}`$ bound for an absolute $`\beta\gt0`$. For superpolynomial cost the [composition in (8)](radix.md#consequence-for-the-digit-question) keeps the log of the new source size separate from $D\log M$. Arbitrarily large fixed graph orders suffice. These conclusions and the many-carry gate estimate (13) use the internal hand proof of the graph bound below. The elementary transformations (6), (11), (15) and (19) and the obstructions are independent of that graph bound.

There is also a general elementary bound of $`O(1+\min(D,N)\sum_{i=0}^{\min(D,N)}\binom Ni)`$ gates by listing surviving supports. It suffices when $D\ge N$ or when $`D\le N`$ and $`\log(eN/D)=o(\log M)`$, by the usual binomial sum bound. The main open case includes $N$ polynomially larger than $D$ with $s$ polynomial in $N$.

## Tests changing the decision

* Visible common output powers and independent input powers can be bypassed for cube agreement. The degree of the exposed source still matters. In a hidden power, even finding a single nonzero quotient row at the output says nothing about the price of producing that row. The [dense symmetric example](radix.md#explicit-sources-and-boundary-cases) has a polynomial-size matrix calculation despite at least $`\binom N{\lfloor\sqrt N\rfloor}`$ distinct carry monomials.
* For $`G\mapsto G(G+1)+G`$, (19) gives a shift and a carry-free mixed part on the actual DAG. [Example (9)](obstruction.md) forces $`N^{\Omega(D)}`$ in (6) for **every** placement of the cuts, actual-row bases and allowed variable orders. The alternate lift has $H=0$ there.
* [Example (20)](differences.md#changing-just-the-chain-defeats-both-price-tests) computes the same power of the same multilinear $G$ through all intermediate integer powers, still in polynomial size. The all-cuts obstruction persists. In each of the three choices the last product alone has $`p\ge N^{\Omega(D)}`$ and at least $`\lceil2\log_2 n\rceil D`$ outgoing carries on one monomial, for $N=3n^2$. The canonical result is still the easy $G$. Thus neither price is controlled by output digit weight alone on all presentations. This does not rule out reorganizing the DAG.
* [Additive differences and (18)](differences.md) distinguish formal digit weight from low ordinary degree. A deterministic transformation observing only output substitutions truncated through degree $h$ below a common power $Q$ needs at least $`\binom ND-1`$ reply bits in the specified dimension model. This holds if its dependence on the hidden monomial mask through all branches has Boolean degree at most $t$, with correctness required for masks of weight through $t$. The bound applies even for polynomial-size promised sources. A nonlinear control shows why the dependence restriction matters. No unrestricted transformation or arithmetic circuit lower bound follows.

**Next decision.** Keep the unrestricted implication open. A distinct test is whether all consecutive multiplications by one shared factor, interspersed with arbitrary additions from earlier gates, can be replaced by a simultaneous low-degree computation. Require one cost for all uses. First separate an isolated power chain, where binary exponentiation works, from a dense polynomial in that factor with overlapping coefficient circuits. Example (20) rules out bounding either displayed price directly on the supplied chain. Independent checking should isolate the truncation and multiplicities in (14), the state cost in (8) and the all-orders rank argument in (9).

## Sources and review scope

The [supervisor's output-degree proposal](https://github.com/amcnamara/research-complexity/blob/83d0938759e2b8bf1960a271bd9307469fa41093/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/support.md) used ordinary total degree. Here the conversion is the additional step. The qualitative bound uses [SYNTH's internal complete-graph proof (11)](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/crossing.md) with [the connected marked-tree construction](https://github.com/amcnamara/research-complexity/blob/bd5e86fc970ec0ca872a3704cda498d4eff8cfaa/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-excess/width.md). Only the latter's combinatorial construction and accounting are reused. The internal bound replaces its external asymptotic premise. These arguments and the deductions here await independent review.

[Andrews, Lemmas 3.3–3.4 and Corollary 3.6](https://arxiv.org/pdf/2005.10885v1#page=11) gives all residues and root extraction with cost $`3sp^{2N}+2^N`$ in characteristic $p$ over the perfect closure. See the [CCC version](https://doi.org/10.4230/LIPIcs.CCC.2020.37). Here the price instead uses selected quotient rows and their contracted carry sums. [Oseledets, Theorem 2.1](https://doi.org/10.1137/090752286) supplies the unfolding-rank precedent, with the short field argument included in (6). [Drápal and Vojtěchovský, Theorem 4.8](https://arxiv.org/pdf/1509.05707v1#page=15) identifies formal difference degree with digit weight after subtracting the constant. See the [journal version](https://doi.org/10.1016/j.laa.2009.03.052). That equality alone does not pay for conversion to ordinary low degree.

Searches covered project history, published program records and literature on circuit roots, Frobenius substitutions, additive degree and combinatorial polarization. The offline graph included S2AG CS v2 of 10 November 2026, Crossref links from July 2026 and arXiv metadata through 25 December 2026. Both the preprint and DOI searches for Andrews found the same 15 citing S2AG papers. Neither identifier resolved a citation neighborhood for the polarization paper. Coverage of non-CS and earlier papers is incomplete. The theorem locators above refer to the linked preprints. Priority remains open.

## Replay and limits

Run from the repository root using the pinned Lean 4.19.0 toolchain and mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-digits
for f in radix obstruction lift differences; do python3 -B "$d/$f.py"; done
python3 -B programs/algebraic-complexity/control.py
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Join Carries; do
  "$HOME/.elan/bin/lean" +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$d/$f.lean"
done
node graph/github_math.cjs "$d/"*.md
```

All four Python scripts and the program control passed. The proofs list the finite cases, including independent checks of delayed cancellation, long carry runs, changes of basis, deletions and both power chains. [Join.lean](Join.lean) verifies three local identities with `propext`, `Classical.choice` and `Quot.sound`. [Carries.lean](Carries.lean) verifies the branch count with `propext` and `Quot.sound`. The gate constructions, coefficient extraction, graph estimates, lower bounds and asymptotic quantifiers remain mathematical arguments outside these declarations.
