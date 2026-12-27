# Handback and verification

SYNTH · Candidate obstruction for the [online obligation](../../../../../../OBLIGATIONS.md) · Independent verification and priority open

**Finding.** Even after fixing the true number of positive completions for every first half and every second half by opposite cost, both reply prices can still reach $`2^{(1/4-o(1))s\log_2 s}`$. The witness is a modified relation that respects all one-address-bit restriction, selector and duplication tests. Claiming this lower bound for true circuit membership would require a new argument.

| Evidence | Revision on main | Coverage |
|---|---|---|
| [Construction and low-price comparison](split.md) | `4c6461f711cbfba32c0c569660e43146856f762e` | Exact cardinality, genuine gate budgets, equal margins of two comparison relations and a separate high-price relation with the actual margins |
| [Shared gates](shared.md) and [Lean](Switch.lean) | `14afb66eb6c69f74548a5d992f6fd82b61d891d3` | Every changed word has expensive cofactors. Even preserving all YES words having a witness with limited overlap leaves large price possible |
| [Receiving test](receiver.md) and [finite checks](audit.py) | `9bae76bc480de6652471b52ed3245d985cb64e15` | Price scales and signed matching criterion, including a large minor in a single pair of cost classes |

The stronger relation changes a vanishing fraction of the positive count. Each insertion is a genuine NO and each deletion was a genuine YES. The comparison pair at low and high price agrees with each other on all leading margins and with the truth on the count by cost class. It need not realize all actual margins. No candidate here separates complexity classes or proves that a computation must move. The receiving theorem concerns independent pairs. The raw-table question remains open.

## Source checks

* [Hongmin Li, *Tight Ordered Width for Exponential-Threshold MCSP*, version 3](https://rstation.ai/api/v1/papers/computer_science_2/versions/3/download), Section 1, Propositions 1 and 2 and Lemmas 4–5. The upper count uses the same gate convention. The printed lower count requires $`m\ge\log s+\log\log s+C`$, eventually true in both schedules. The all-orders width theorem fixes an exponential threshold and gives an identity obstruction in a strictly layered model. Its conclusion does not control these vector norms. The [SCALE tree and grid argument](../tape-scale-stream/cut.md) at `f8d6801feb03ac658231f08659784d708477d615` is the local precedent. The new packing uses shared data recoverable after any single fixing and two private supports with disjoint column coordinates. It supplies genuine YES rectangles whose entries can be switched at fixed margins. It also bounds the number of gates that must survive both restrictions.
* [Lee, Shraibman and Špalek, *A Direct Product Theorem for Discrepancy*, Definition 8 and Theorem 9](https://www.cs.columbia.edu/~tl2383/dpt.pdf#page=7) identify the weighted trace formulation for real matrices. [Matoušek, Nikolov and Talwar, *Factorization Norms and Hereditary Discrepancy*, 9 April 2015 v2](https://arxiv.org/pdf/1408.1376v2#page=10), Theorems 2.4 and 3.1 give this formulation and the determinant comparison. The polynomial criterion in [equation (7)](receiver.md#necessary-and-sufficient-test-using-actual-completions) specializes that comparison. The equation numbers here use the preprint, with [IMRN publication](https://doi.org/10.1093/imrn/rny033) identified separately.
* [István Tomon, *Factorization norms and Zarankiewicz problems*, 3 March 2025 v2, Claim 2.1](https://arxiv.org/pdf/2502.18429v2#page=7) gives the elementary degeneracy upper bound. [ONLINE's cardinality comparison](../tape-online-replies/prices.md#counting-positive-words) at `0bc7ce2e3a8142e090e25aec5deda96c682e5027` gives a stronger constant and a signed sparse example. The added result here is compatibility with the specified **actual circuit data**. No priority claim is made for the count, signed orthogonal example, norm inequalities, determinant criterion or movement argument.

Searches used the shared program index and historical sources for factorization norms, ordered width, circuit minimization and communication. The local historical vectors were stale in part. The offline graph used S2AG CS v2 dated 10 November 2026, with CS citations restricted to citing years from 2020, arXiv snapshot 316 with changes through 25 December and July 2026 Crossref links. The preprint and DOI citation and reference searches included arXiv 1408.1376 and 2502.18429, their arXiv DOI aliases, the IMRN DOI and DOI 10.1109/CCC.2008.25. A title search recovered a separate corpus entry for 1408.1376 with more incoming citations. The IMRN DOI did not resolve in the local graph, several outgoing lists were empty and no separate Tomon journal version was verified. The versioned Li text was read directly. Public searches and inspected statements do not establish absence of earlier work.

## Replay and limits

From the repository root with the adjacent Mathlib checkout built, use

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-split
python3 -B "$d/audit.py"
node graph/github_math.cjs "$d/"*.md
f="$PWD/$d/Switch.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f")
```

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked `flip`, `exchange`, `tile_bound`, `exceptional` and `perturbed_bound`. Their printed axioms are `propext`, `Classical.choice` and `Quot.sound`. The last inequality uses arbitrary real coordinates and squared norm limits, assuming the sign Gram identity, pointwise charged scores and nonnegative remaining score. The sign handles either reply. The finite-set lemma `common_gates` uses `propext` and `Quot.sound`, assuming the union and individual gate bounds. Building the circuits and their restrictions, selecting good cost classes, deriving the error counts, extracting the minor, taking the infimum and all asymptotics are hand arguments.

The dependency-free Python replay uses exact integer budgets at $`\log_2 s=2^{20}`$ with conservative integer roundings. It checks $`s=m^2`$ and $`s=2^{m/16}`$, each for the shrinking band and $`(\delta,\lambda)=(1/6,1/8)`$. The physical address test checks all 40 halves of two ten-bit layouts using independent symbolic data bits. Five synthetic cost arrays with sign orders 8, 16, 32, 64 and 128 check Gram orthogonality, forced entries, protected holes, both kinds of margins, both polarities and the signed inequality. Their numbers of switched tiles were 17, 105, 469, 1938 and 7973. For each polarity an additional seeded sample of 1600 order-four minors in a perturbed example reached absolute signed count three and verified sign reversal under a row swap. These tests neither compute minimum circuit sizes nor certify the asymptotic counting argument.

## Disposition and distinct follow-up

For ONLINE on `tape-online-replies` the prior prediction and versioned comparison appear in [the receiving note](receiver.md#what-must-transfer). Delivery by the requested thread method was unavailable at handback. No message was sent by an alternate route. Recipient decision pending.

The supervisor can close the proposed derivation from counts and coordinate tests. A distinct test, if separately assigned, would ask for an actual family of joins whose matching imbalance beats every $`M^{ck}`$ at one pair of fixed cofactor costs, or an upper bound via a disjoint rectangle representation with polynomial incidence per word. Test the same predicate and minimum-cost conventions on both sides. Equality is the positive control, and the modified catalogue supplies the adverse control. A proof relying only on data common to that adversary cannot settle the desired upper bound. Start with the shared-function rectangles, where a given circuit witnesses all diagonal joins. The first missing fact is which cross joins the true threshold admits. A successful result there would still require an argument covering the remaining position splits for a uniform upper bound.
