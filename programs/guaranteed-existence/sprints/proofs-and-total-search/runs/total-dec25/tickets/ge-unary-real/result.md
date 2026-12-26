# Real coefficient mass with unlimited support

**Receiving decision for the simulation question.** The original two-bit lift suffices. The candidate proof works on the count chain alone and on the same chain with both easy alternatives present. Real coefficients can be arbitrarily small and the proof can use every legal refinement. A single test bound applies to them all.

Use the [width-eight formula](../ge-synth-simultaneous/product.md#one-formula) at `0678f4e969e162e882d25e0ae2932376702c2740`. Write $A$ for the shrinking chain, $B$ for the optional link and $P$ for the pyramid, each with two-bit parity on every variable. Both formulas have $`N=\Theta(n^3)`$ input bits and $`\Theta(n^3)`$ clauses. A term specifies a violated clause and any further input literals of either sign, including tests on other blocks. One coefficient vector sums these terms to one pointwise on all assignments. There are no extension variables in the proof.

Let $`L_{\mathbb R}`$ and $`L_{\mathbb Z}`$ minimize the sum of absolute coefficients over real and integer lists respectively. Degree includes the complete violation. Support counts distinct nonzero cubes after collecting and removing conflicts. For the lower bounds neither degree nor support is restricted.

| Formula | Range | Minimum masses | Binary integer comparator |
| --- | --- | --- | --- |
| [Count chain with common port order](ceiling.md) | $`n\ge256`$ | $`8n(2n-1)2^n\le L_{\mathbb R}\le L_{\mathbb Z}\le O(n^2 2^n)`$ | Degree at most eight, $`O(n^3)`$ terms, $`O(n^4)`$ bits |
| [All three blocks](joint.md) | $`n\ge32`$ | $`2^n\le L_{\mathbb R}\le L_{\mathbb Z}\le O(n^2 2^n)`$ | Same proof on the chain |

Thus on $A$ alone both minima have order $`\Theta(n^2 2^n)`$. With all three blocks their base-two logarithms are $`n+O(\log n)`$. A polynomial support upper bound holds in both rows. In the second row Resolution takes $`O(n^2)`$ steps at width six and unary Sherali–Adams takes $`O(n^2)`$ units at degree at most eight including slack. Add the input separately if charged. The [count identity](count.md#formula-and-low-moments) accounts for coefficient bits, labels and formal twin side terms. On evaluation the side equations of any competing identity vanish. The mass bound applies already to its input terms.

The [earlier estimate](../ge-synth-simultaneous/product.md) gave a disjunction between large support and large mass. The [independent review](../ge-check-ten/review.md) at `89ab9a7ee8178a91e761f0398da423635e6df894` covered that earlier result. The current proof charges even the terms too numerous for simultaneous restriction. In fact for $p(W)$ partially read pairs across the entire formula the second row gives

```math
\sum_W 2^{-p(W)} |c_W|\ \ge\ 2^n .
```

This also holds for $A$ with either of the other blocks or neither. No assertion about ordinary computational hardness follows.

## What transfers from ordering

Fix a normalized linear evaluation before seeing the list. It can be a mixture over restrictions $`\rho`$ with conditional normalized evaluations $`Y_\rho`$. A sufficient condition for mass at least $`1/\epsilon`$ is

```math
\sup_{W\ \mathrm{legal}}\mathbb E_\rho |Y_\rho(W)|\le\epsilon .
\qquad (20)
```

Contradicted requirements cost zero. On every surviving event multiply its probability by an absolute bound on the residual evaluation, including effects of all extra literals and whichever high moments complete the test. Then sum over a disjoint case split. Applying the identity and the triangle inequality gives $`1\le\sum_W |c_W|\mathbb E_\rho |Y_\rho(W)|\le\epsilon\sum_W|c_W|`$. No simultaneous success event across columns is required. For a product on disjoint inputs, also bound generic cube values by one on each factor. A term can select its source in any one factor.

**Ordering.** Here is the cost comparison using the [truncated estimate (4)–(5)](../../reports/2026-12-26-053558-truncated-mass.md#two-estimates-on-the-same-restriction) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431`. Use $N$ now for the tournament size, $r=k+1$, $`m=2^r-1`$, $`p=m/N\le 1/10`$. Place the canonical $k$-row law on $m$ uniform leaders above a uniformly ordered tail. Set uncovered sign moments to zero. For a fixed legal comparison cube take $h$ disjoint pairs in a maximum matching of its requirements. Among their $2h$ endpoints fix the set of $a$ retained leaders. If $`a\lt r`$, these endpoints cover every internal requirement and the prescribed row law kills the violation. Otherwise let $j$ count labels outside the endpoint set required to beat at least one of these retained endpoints. Such labels must also be leaders. The internal cost is at most $`D_k 2^{a+j}`$ since every internal required winner is in one of these two sets, where $`D_k=2^k k![2(k+1)]^{4k}`$. The placement costs at most $`p^{a+j}`$ and the tail at most $`2^{a-h}`$ from disjoint comparisons. Dropping $`(2p)^j\le1`$ gives

```math
\mathbb E_\rho |Y_\rho(W)|\le D_k 2^{-h}
\sum_{a\ge r}\binom{2h}{a}(4p)^a
\le D_k(10p)^r(49/50)^h .
\qquad (21)
```

The final step weights by $`(10p)^{r-a}\ge1`$ inside the sum. After deleting sources, each triangle test loses at most a factor $N+1$ in the uniform estimate with the last decay dropped, since each subtracted intersection is also legal or empty.

The [completion ceiling (7)](../ge-order-completions/ceiling.md) at `e29d5c286607e916faf2558c36f03736d6a22e88` goes in the other direction. With $`H=\log_2 N`$, $r$ nearest $H/2$ and these same covered rank laws, the best post-deletion peak over **every** completion is $`2^{-H^2/4+O(H\log H)}`$ subject to those arguments. The canonical entries matter, as [the modified row laws](../ge-order-completions/scope.md) illustrate. This is a constraint on the chosen tests. A ceiling on their rescaling does not give a general proof upper bound. No ordering estimate is assumed in the count proof.

**Count.** The prediction before testing was that fixed parity length could overcome exponential growth of low cube moments. If a positive monomial on $j$ inputs has magnitude at most $`C^j`$, the naive expansion of its sign character costs $`(1+2C)^j`$. Even $C=1$ then gives only $`2^k`$ as a crude binomial average at width $k$, losing the entire pair discount. The [finer port records](count.md#controlling-the-characters-without-paying-for-every-complement) at `7c6288fef11cdbfd3a4f4b5fab5d384a2f41d20a` bound **each character through rank** $n$ by two. They account for every subset of unmatched ports and for the extra activity at full rank. This sharper bound is why the two-bit case works.

For a violation refinement fixing $k$ complete pairs and $p$ individual bits in partial pairs, uniform parity completions charge $`2^{-k-p}`$. Up through $k=n$ the raw price is at most $`2^{k-n}`$. Above it, setting high raw sign moments to zero bounds the full raw price by two at every width, by (2) of [count.md](count.md). Both ranges give $`2^{-n-p}`$. The [other two tests](joint.md) at `c3231d1c2da01e897e0fc5e66ce96af99aceb267` use exact differences on retained edges and cancellation of unread marks on paths respectively. They pay for every sign and every incomplete pair as well.

## Which freedoms change the conclusion?

1. **Uncovered moments can spoil a particular test.** On the raw count variables choose any $n+1$ coordinates containing a violation's coordinates. Add $a$ times their sign character to the density of the completed law relative to uniform. Every moment through degree $n$, including normalization, is unchanged by orthogonality. Fix all $n+1$ values consistently with that violation. Its raw signed value changes by $`\pm a2^{-(n+1)}`$, and that of a single full lifted preimage by $`\pm a2^{-2(n+1)}`$. This is unbounded in $a$. The condition requires finding one good completion.
2. **Even the best completion has a limit.** In [the sharp calculation](ceiling.md) at `faed619375a5f1d619484bdcb7b5773a889d0106`, fixing just the raw first-port mismatch totals already forces a lifted peak. With unmatched descent probabilities $`\pi_j`$ on slots $j$ the exact minimum peak is $`2^{-n}\max_j(\pi_j 2^{-d_j})/(2n)`$, where $`d_j=3`$ except $`d_n=2`$. This covers asymmetric lifted completions too. The first-slot rule permits rescaling by at most $`16n\,2^n`$. Changing low entries to $`\pi_j\propto 2^{d_j}`$ attains the first row of the table. This optimizes the stated constrained tests. The exact unrestricted minimum is open.
3. **Remove parity.** The negative test at one source together with a minimum set isolating it has absolute value one in (13) of [joint.md](joint.md). Thus the raw path test cannot witness exponential real mass. This says nothing about other tests for the raw formula.
4. **Remove optional activity.** Set every right activity of $B$ to one in the input. The link telescopes to one with signed unit coefficients and $`O(n^2)`$ terms even after lifting. This change actually destroys the lower bound. Allowing conical slack on the original formula also admits the short Sherali–Adams proof.

These give a positive transfer decision for the original count family. The common requirement is quantitative control of all surviving refinements under one extension of the marginals. Ordering uses the cost of placing the required labels and satisfying the tail. The count construction uses the exact cost of fixing parity bits and the bound on signed records. The rank and growth estimates are specific to their respective principles.

## External comparison and priority

* [Potechin and Zhang, ICALP 2024, Definitions 5–9, Remark 10 and Proposition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=4) give the mass model and dual method. Expanding a multiplier and multiplying by its axiom yields legal refinements without mass increase. Conversely factor each refinement at its source, using the free side corrections in that convention. [Theorems 1–2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) already establish exponential real mass for pigeonhole. Here a polynomial monomial upper bound coexists on the **same CNF** with exponential real mass. This addresses the larger-mass direction for Nullstellensatz in [§4 question 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) by an explicit constructed family. Naturalness is a separate judgment. Question 2 there concerns ordering specifically.
* [Göös et al., v3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10) concerns unary simulation. [Braulov, Filmus and Smal, v1, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=12) give the weighted dictionary and credit the qualitative separation to Cavalar, Göös, Riazanov, Sofronova and Sokolov by personal communication. See the [attribution record](../ge-synth-attribution/sources.md) at `81dc31a6a25935f7d31ea10c7a7e9891fb00930c` and its [rounding implication](../ge-synth-attribution/rounding.md). That implication needs small support and small real mass together. Rational encoding length alone gives no upper bound of polynomial order on absolute mass.
* [Filmus et al., v2, Lemma 5.3](https://arxiv.org/pdf/2302.06241v2#page=31) use parity restriction with a degree obstruction against short lists. [De Rezende et al., v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13) identify Nullstellensatz degree for pebbling with reversible pebbling price. Here a small degree proof already exists for the combined formula. The path calculation needs a bound even on refinements involving every vertex.

I had worked on the count construction and used the earlier support argument before this test. This is a further derivation. I queried the shared history and DOI index, with lexical fallback from stale semantic vectors, and checked primary statements and academic reference and citation leads. The local S2AG CS slice was dated 2026-11-10, Crossref links 2026-07 and arXiv metadata through 2026-12-25. Potechin–Zhang and Filmus et al. preprints returned one and two citing records and 27 and 66 references respectively. The ICALP and ITCS DOI lookups lacked corresponding S2AG seeds. The December hitting preprint had no resolved trail. Related pebbling leads included [the size and degree comparison](https://arxiv.org/abs/2001.02481) and [journal record](https://doi.org/10.1007/s00037-020-00201-y), with incomplete proceedings coverage. Priority for the quantitative real-mass result and possible overlap with the personal communication remain open.

## Verification and next decision

The three linked derivations include their own checks. In addition [Paths.lean](Paths.lean) proves the isolation and reverse-visibility lemmas, the actual sign-reversing involution, and the discounted bound for (13), including the zero case below the rank. Its `liftedPrice` assumes disjoint extra tests and a lower bound on each isolating set. The identification with a source violation, the pyramid rank, the count and matching laws, the formula translations and the final asymptotic claims still use hand arguments. The reported dependencies of thirteen Lean declarations across four files used only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The three Python checks passed. Finite enumeration and formal coverage are separate from independent review.

Replay the path extension from the repository root with the shared Mathlib checkout built.

```sh
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && python3 - <<'PY'
from pathlib import Path
import tempfile, subprocess, os
d=Path("../programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-real")
with tempfile.TemporaryDirectory() as t:
    os.environ["ELAN_TOOLCHAIN"]=Path("lean-toolchain").read_text().strip()
    cmd=[str(Path.home()/".elan/bin/lean"),"--trust=0","-DwarningAsError=true"]
    os.environ["LEAN_PATH"]=t+":"+os.environ["LEAN_PATH"]
    subprocess.run(cmd+["-o",t+"/Joint.olean","Joint.lean"], cwd=d, check=True)
    subprocess.run(cmd+["Paths.lean"],cwd=d,check=True)
PY
)
```

The next decision is independent review of the unrestricted mass claim, especially the marked-cell sum in (7), the terminal boundary cases in (16)–(19), and the reduction to (13). The [two-switch](../ge-unary-minimal/guard.md) and [one-extra-literal](../ge-unary-minimal/one.md) transformations at `07d9b0556f5c79d29b874987d13bdcb34668677d` also inherit $`L_{\mathbb R}\ge2^n`$ conditional on their stated projections. Each restriction takes every term to zero or a single old legal term. Apply it to the whole real list and collect without increasing mass. A distinct successor would decide the same question for the exact-three-literal construction, where the extra clause-splitting variables can also be read by every term. No such extension is assumed here.
