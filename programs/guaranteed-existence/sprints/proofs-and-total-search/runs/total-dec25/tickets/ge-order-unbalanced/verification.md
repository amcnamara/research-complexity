# Unbalanced rectangles at the minimum degree

**Decision for the ordering investigation.** The proposed uniform bound fails, even with arbitrary real coefficients. More degree can change the answer. This is a candidate result. The central lower bound has a Lean proof. The constructions and the allowance above the minimum still need independent checking.

## The fixed certificate

For each $`2\le a\le b`$ choose one finite list before seeing any cell. It must sum to one on **every** Boolean $a$ by $b$ matrix, with all cells independent. Each product specifies a whole row of ones, a whole column of zeros or either alternating rectangle, and may fix arbitrary additional literals. There are no extension variables, random choices or errors. Delete conflicts and merge equal products across all outputs. Charge support by nonzero products, mass by their sum of absolute coefficients and maximum degree by distinct fixed cells. A block test must be fully expanded before charging.

Set
```math
D_0=2b+a-2,\qquad N=\binom{b+a-3}{a-2}.
```

* **At the minimum.** Under cap $`D_0`$ both support and mass in degree exactly $`D_0`$ are at least $2N$, even for signed reals. For $`a\lt b`$ one positive unit partition attains both equalities in that layer. Its total cost for each resource is at most $`16b^2 N/(a-1)`$. This closes the cost comparison up to a uniform polynomial factor at minimum degree. At $`b=a^2`$ already $`N\ge a^{a-2}`$, so signs cannot recover the proposed $`2^{O(a)}`$ times a fixed polynomial in $b$.
* **With an allowance.** For each integer $`s\ge0`$ impose cap $`D_0+s`$. Put $`R=\max(1,b/(a+s))`$. The logarithm of each of the four minima, real or integer support or absolute mass, is $`\Theta(a+\log b+a\log R)`$. One signed integer list attains the upper bounds together. For $`b=a^2`$ this gives the requested cost exactly when $`s=\Omega(b)`$ along the family. Each fixed positive fraction suffices. For general dimensions the criterion is $`a\log R=O(a+\log b)`$.
* **Positive alternatives.** The minimum-degree comparison needs no signs. At $`b=a^2`$ and extra degree of order $b$, an exact positive substitution for each block leaf separately is too expensive, as is any deterministic comparison tree even with unlimited depth. For general nonnegative lists the pair constraint (16) is unavoidable at every degree, and signed lists can remove it. It gives only polynomial cost. Whether arbitrary nonnegative lists can reach the relaxed scale is open here.

For example, at $a=24,b=576$ the lower bound at degree 1,174 exceeds $`2^{132}`$ in total support and mass, while degree at most 1,703 permits fewer than $`2^{117}`$ signed units. These are bounds by integer arithmetic. At $4$ by $16$ the explicit signed lists tested actually cost more than deletion.

## Why the prediction changed

The starting prediction was that telescoping column prefixes might share row tests at the minimum degree. The competing explanation was that many choices of distinct columns would have to occur even with signs. I had developed the [deletion partition](../ge-order-joint/proof.md) at `c1507a07aa1b869743f6d0d11779198f17f96f99` and [first-zero list](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case) at `a9f569f7f83eeba01539fb01ba79940da86c8333`. This is a follow-up derivation.

The simple substitution of the OR of full rows for the row outputs, keeping deletion's other corrections, gives two on a matrix with a unique source. The first two rows lose only at columns two and one respectively, the third wins throughout, and extra rows can be zero. Deletion has already assigned this matrix to a rectangle. A different correction by itself cannot repair the cost at minimum degree.

The main obstruction is that a full-row term must meet a specific vector of **column counts** to contribute to a particular signed test. At the minimum the vector identifies the test uniquely. Summing over weak compositions forces $N$ such terms. Cancellation in the top monomials forces an additional $N$. Above this degree one product can pay several tests, and the first-zero list even has a product paying every test. For support the number of accessible tests suffices. For arbitrary real mass the size of each response matters too. Only the columns of positive demand require the transportation estimate. The upper construction groups columns and pays explicitly for a local rectangle or zero column when a whole block wins.

## Evidence and verification status

| Evidence | Revision | Scope |
|---|---|---|
| [Column tests (1)–(8)](compositions.md) | `dd29b28ea6d23fcd693ca783df4f11582c089295` | One unit per composition on full-row terms and support with extra degree |
| [Top degree and real mass (9)–(10)](tradeoff.md) and [checks](profiles.py) | `7b6c095da6b60e4416a387c8f1f4510cdd1bbf3b` | Compensating terms, tight layer for unequal sides, mixed products and compression failure |
| [Transport.lean](Transport.lean) | `d015dc989f061d4e27c1e402d0a5024cfe3c2a52` | Formal lower bounds at the cap |
| [Signed upper and interpolation (11)–(15)](blocks.md) and [expansion](blocks.py) | `5f5eab97d27a10e08517ef2ece03826fdcce3ae0` | Cost law with one simultaneous witness |
| [Sign controls (16)–(17)](signs.md) and [checks](signs.py) | `f43e511ca3771ba6e770baf117c9d5bb565daed2` | General pair payments, failure on triples, exact local substitutions and comparison trees |

### Formal scope

`Columns.rowLower` proves $N$ for both the support and real absolute mass of full-row terms at degree $`D_0`$. `Columns.topLower` proves $2N$ for the same two costs over all outputs in that degree. Take the finite index type to be the merged list. `Exact` tests every set of zero cells. The premises are disjoint positive and negative masks within each product, `Legal` for every product, the degree cap, and $a=h+2$ with $h$ natural and the column set nonempty. The two lower bounds do not need $`a\le b`$.

The formal proof uses a full-matrix version of (3). The neighborhood of each nonempty column set $U$ must have at least $u(U)+2$ rows. With a full row this reduces exactly to (3) after deleting that row. `cancel` uses the full row in the case of disjoint deficient sets. `mixed`, `zeroAtom` and `normalize` control arbitrary literal refinements and the total signed weight. `signedSum` transfers the identity. `atCap`, `topSum` and `halves` force the two payments before aggregation. All ten axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`.

The Lean file does not prove attainment, the above-cap bounds, or (16)–(17). The [review of the square bound](../ge-check-fifteen/review.md) at `4715b6c06a007799cd3e000b13932157c4961b6e` supplies the unrestricted $`\Omega(a)`$ term in the logarithm by restriction. The [earlier cone argument](../ge-order-rectangles/matching.md#the-mixed-coefficient-lemma) at `5a2aeca486130796e2b1f137203e01d8fac027d5` used matching. Its application to the different margins in (10) needs a fresh check. Neither of these dependencies is needed for the formal obstruction at $`D_0`$.

### Finite checks and replay

* `profiles.py` checks 491,520 residual atoms over all compositions at $4$ by $5$. At $4$ by $4$ it tests 5,314,410 mixed products counting compositions. There are 2,352 responses of magnitude two, so a blanket unit bound above the cap would be false. At $4$ by $16$ the deletion partition has 26,165 terms, exactly 272 at the cap over 136 compositions. The source-plus-rectangle counterexample returns two at three sizes.
* `blocks.py` checks the local identity on all $`2^{20}`$ inputs at $4$ by $5$ and the full expansions exhaustively at $2$ by $5$, $3$ by $5$ and $3$ by $6$. At $3$ by $9$ and $4$ by $16$ the identity checks are samples. Legality, degrees, counts and merging there use every product. The $24$ by $576$ comparison does not enumerate a list.
* `signs.py` checks the pair test on all 59,049 mixed products at five residual rows, the failed extension, and the signed elimination of incidental full rows on complete truth tables up to $4$ by $5$.

Run from the repository root, with the sibling mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, Lean 4.19.0 and Python 3.14.0. The scripts load [joint.py](../ge-order-joint/joint.py) from the pinned deletion revision above. All Python checks use the standard library and require assertions enabled.

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-unbalanced
python3 -B "$d/profiles.py"
python3 -B "$d/blocks.py"
python3 -B "$d/signs.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Transport.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Published comparisons and attribution

* [Postnikov, July 2005 preprint, Proposition 5.4 and Definition 9.2](https://arxiv.org/pdf/math/0507163#page=24), gives the neighborhood condition and the draconian sequences. [Theorem 12.9 and Example 12.10](https://arxiv.org/pdf/math/0507163#page=33) give the degree vectors in a root-polytope triangulation, including the complete bipartite case. See also [the 2009 journal edition](https://doi.org/10.1093/imrn/rnn153). The graph condition, spanning-tree interpretation and composition count have prior attribution. Here the lists need not arise from a triangulation. The steps to check are cancellation against arbitrary mixed refinements, joining the full-row tests and forcing payments from an arbitrary real identity on the cube.
* [Beniamini and Nisan, February 2020 v2, Theorem 1](https://arxiv.org/pdf/2001.07642v2#page=2), also [STOC 2021](https://doi.org/10.1145/3406325.3451002), describe the ordinary multilinear coefficients of bipartite perfect matching. In (10) there are already fixed positive edges and the remaining margins can differ by column. The alternating sum over optional edges needs its own estimate.
* [Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30, §4 question 2 and Appendix C Theorem 32](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) give the literal weakening and coefficient conventions and a unit construction of cost $`2^n-n`$ on tournaments. The independent matrix lacks all within-side comparisons and can have multiple winners. The theorem here concerns this second family. It gives no improved tournament exponent or general unary simulation.
* [Filmus, Hirsch, Riazanov, Smal and Vinyals, August 2024 v2, Theorem 4.7](https://arxiv.org/pdf/2302.06241v2#page=23), also [ITCS 2024](https://doi.org/10.4230/LIPIcs.ITCS.2024.48), use the conversion of tree leaves to Hitting clauses. On the CNF that forbids exactly the three types of violations, falsifying sets of a Hitting refutation form a positive unit partition. Thus the minimum-width case inherits the $2N$ lower bound on the number of clauses at width $`D_0`$ after removing tautologies, and the deletion list gives the upper (2). The signed block construction does not supply a Hitting upper of the same cost at higher width.

The search covered program evidence, local history, the academic graph and public primary documents using matching, literal coefficient size, alternating rectangles, draconian sequences and Hitting. The partial local snapshot uses S2AG CS v2 from November 10, 2026, Crossref links to arXiv from July 2026 and arXiv metadata through December 25, 2026. The Postnikov preprint returned 22 Crossref citing records but neither identifier resolved to an S2AG corpus entry. For the matching, ordering and Hitting preprints the S2AG citing counts were 11, 1 and 2 and the reference counts 18, 27 and 66 respectively. The conference identifiers did not resolve in that graph. The ICALP DOI also had two OpenAlex citing entries. Recent citations, edition linkage and literature outside the covered fields remain incomplete. Priority of the certificate tradeoff is unresolved.

**Next decision.** Retain the minimum-degree obstruction for this independent family. For the quantitative extension, check first the signed count of the transportation cells in (10), then expand the reserved block in (13) on inputs that already have a source. The comparison with arbitrary positive lists above the minimum would change if a new argument controlled products with many distinct zero columns. The matching test for a pair already fails to extend directly to a triple.
