# Which shared rows survive restriction to their own witnesses?

**Author candidate under [faces](../../../../../../OBLIGATIONS.md).** One original active positive row survives with all three previous multiplicities. A paid change to **any supplied pair** limits the rank of every jointly active set on its retained witnesses to one, simultaneously for every subfamily. In particular even a claim of two independent rows for all polynomial budgets would already require excluding every polynomial budget at all sufficiently large sizes.

## Decision

Use the marked edges and facets of [the earlier sharing statement](../cv-target-rows/sharing.md#assertion) at `75ff62e00cfef754f903a8a77798960d42293bf3`. For the binary moment hull $`C_n`$ in dimension $`D=n(n+1)/2`$ use a single real $`R=C_n+Q`$ at all signed prices and all ties. Count $a$ negative and $b$ positive inequalities, equations free, arbitrary unbounded fibers and full redesign. At each test fix one winning negative **point** and an arbitrary supporting certificate. Use a common positive preimage table per marker. After retaining tests $E$ there, use only the negative points belonging to $E$. The mixed span uses four corners varying both a target column and such a negative point. A row is active when its multiplier is positive.

* **Universal lower bound.** For $`a+b\le n^p`$ and all sufficiently large $n$, one and the same physical row is active across $`2^{\Omega(n)}`$ markers, each with $`2^{\Omega(D\log D)}`$ remaining order arrays, each with $`2^{\Omega(n)}`$ subset choices. At each retained order its rank is one using just that order's retained points. [Equations (8)–(10)](labels.md) prove the stronger deletion threshold. This works for every initial choice of witnesses, tables and certificates.
* **Ceiling after redesign.** Given any such pair of cost $`a+b`$, at cost $`a+2b+4`$ there are choices of points and a simultaneous table for which every set of indices active throughout $E$ has rank at most one on these mixed differences. This holds for **all** certificates and **all** $E$ at once, even without the multiplicity conditions. [Equations (1)–(7)](trim.md) work for every extension exposing the indicated relative target facet and on its full underlying face. For ambient facets the ceiling holds on all target vertices even at $`a+2b`$ with [the same original positive inequalities](labels.md#ambient-facets-without-adding-any-positive-index).
* **Why the old argument cannot be iterated.** An active row can get its variation entirely from tests where that row is inactive. Indeed a single interval carries the displacement transverse to the target facet. With sufficient dilation, all remaining displacements stay in the facet. Every inherited active row is then zero throughout its own column. On the full table at a fixed marker, [the previous independent sets](../cv-target-rows/sharing.md#proof) may still exist, since their ranks were measured **before** the last deletion. Choosing the rows anew after each deletion never changes the ceiling once the witnesses must belong to tests using those rows.

[The cube check](controls.md#an-exact-three-dimensional-check) exhibits a drop from three to one. [The odd-component comparison](controls.md#the-published-odd-component-comparison) exhibits the ceiling at polynomial cost on a different family under the cited theorem, even with the earlier sharing argument on its full table. It uses the published evidence at `63a83804ccd813dabfb29498994e489a650bf1eb`.

### What this says about the correlation target

Suppose there are arbitrarily large $n$ with a pair of cost at most $`n^p`$ for some fixed $p$. For those sizes the obstruction costs at most $`2n^p+4\le n^{p+1}`$ eventually. Thus **any** universal claim of even two such independent rows, for every fixed exponent and all sufficiently large sizes, fails on that sequence. Conversely if every exponent is excluded eventually, the proposed universal assertion is vacuous. This quantifier argument also applies to every requested rank eventually at least two for each fixed exponent, including $`\Omega_p(n/\log n)`$. It does not give a counterexample inside a prescribed exact numerical cap without room for the stated overhead.

This is a conditional obstruction on the **target itself**. No polynomial starting pair for it is supplied or inferred. The unrestricted lower bound remains $`\Omega(D\log D)`$. There is no independently reviewed transfer. The first missing implication is a structural reason excluding the starting pair despite freedom to move variation onto the inactive columns. The negative witnesses used here need not be vertices. A requirement of extremal witnesses or of success for an analyst's best choice would change the quantifiers.

## Evidence and attribution

I authored the earlier sharing and MICRO results and had prior exposure to the active rank arguments. This is a separate test, with published comparisons at `344a12a4d0fac4497f6e31a0216802adbe22d2f9` unless pinned separately.

* [Outside switches, Section 1](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/outside-switches/absorption.md) already gives the scalar dilation and both costs. [Paired columns, Case 2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/redesign.md#case-2--a-facet-for-each-nonzero-price) uses tangential displacement at a relative interior point. [Earlier terminal averages](../../../../../price-of-reuse/runs/reuse-dec31/tickets/pr-design/adaptive.md) use the scaled pair on tied words. [The single interval payment](../../../../../price-of-reuse/runs/reuse-dec31/tickets/pr-red/escape.md) concerns selected crossed probes. Here the residual is tangent for **every** tested word in its own facet column. The conclusion concerns all common active indices for every subfamily.
* The [sprint comparison](../../../../LITERATURE.md), [search record](../../../../SEARCH.md), [apex wall test](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) and [supplier change](../../../../../exact-apex-coverage/runs/apex-dec31/reports/caps.md) delimit the role of exact contact. Only the exact support identity with full maximizing sets is used here. Neither qualitative PL stability, an integral jump nor a particular supplier structure protects independence under changes of the columns.
* The positive lower argument uses [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) with the [correction to the journal definition](https://arxiv.org/abs/1307.3543). The control alone uses the [odd-component theorem, v1](https://arxiv.org/pdf/2610.15909v1#page=2). Primary statements and model conventions were checked. These external results were not independently proved here.
* Search on 1 January 2027 UTC covered local published semantic matches and text for mixed rank, shared supports, facet sections, dilation and inactive columns, along with external title and citation checks. Offline sources were arXiv 316 through 29 December 2026, S2AG CS dated 10 November 2026 with citing years from 2020, and July 2026 Crossref links. The odd-component preprint and its DOI returned 20 S2AG references and no incoming hit. The rectangle and factorization records under preprint and journal identifiers had 13 and 20 S2AG incoming hits respectively and no S2AG outgoing hits. Coverage and edition matching remain incomplete. **Priority is open.**

## Verification

The hand arguments are [trim.md](trim.md) at `4985ca7528955621d0458df20f7d286c82a057b4` and [labels.md](labels.md) at `95cf20b44ddbdd6dbab330537dd9e20bfd596bad`. The [integer tests](controls.py) at `4e86668d5fae500c0368a959fb49ef309548c26f` and the supplied sprint controls passed.

[Trim.lean](Trim.lean) at `779c0f4393d6bc806663343768b6d67b9bd8d9b6` checks seven local lemmas covering the tangent equation, two column identities, interval signs, vanishing under nonnegative payment, the rank bound on the retained mixed arrays and equality of zero-bearing profiles. Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound`. The relative interior argument, simultaneous scale choice, LP interpretation, geometric application, counting estimates and literature inputs remain outside the formalization.

Replay from the repository root with the pinned local mathlib build.

```sh
S=programs/geometric-complexity/sprints/cost-of-convolution
T=$S/runs/convolution-dec31/tickets/cv-trim
python3 -B "$T/controls.py"
python3 -B "$S/controls.py"
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Trim.lean")
```
