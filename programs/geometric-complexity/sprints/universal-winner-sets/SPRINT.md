# Universal Winner Sets

[Geometry and Topology of Computation](../../README.md) · [Decision model](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md) · [Proposed transfer and adverse example](TRANSFER.md) · [Team and clock](../../../../harness/programs/geometric-complexity/sprints/universal-winner-sets/sprint.json)

**Proposed run `winners-dec31`.** Six hours from explicit launch. Seven authors, one independent reviewer and one supervisor. Use an independent roster and clock. No other sprint needs to finish, start or change course.

## Must one pair of linear programs pay for every possible list of winners?

Engineer a problem in which we can select **any** $k$ words out of $`2^n`$ after seeing both lifts. Then change how we expose that same set. A cheap representation has to remain correct even when the extra summand changes its optimizer, the two lifts change their active constraints and the input stops revealing the chosen list.

For $`n\ge2`$ let $`r=\lfloor\log_2 n\rfloor`$ and $`k=2^r`$. Append tags to each binary word's single bits and unordered pair products. For each of the first $`n^2+1`$ primes $p$ and each residue $a$, append the indicator that the word as an unsigned integer is $a$ modulo $p$, followed by that indicator times each bit. Let $U_n$ be the convex hull of these vectors. The [exact encoding](TRANSFER.md#1-polynomial-dimension-and-arbitrary-lists) has dimension at most the displayed coordinate count $`D_n=O(n^5\log(n+1))`$. Word length, coordinate count and input bit length are different parameters.

For a polytope $K$ write $K^w$ for all maximizers of price $w$. Fix two nonempty polytopes $R,Q$ in the same coordinates as $U_n$. Require one identity

```math
                 R^w=U_n^w+Q^w
        \quad\text{for every real }w\text{ with exactly }k\text{ winning words.}\qquad (1)
```

Minimize $`W(n)=\mathrm{xc}(R)+\mathrm{xc}(Q)`$ over all such pairs. Count every physical inequality once across the two descriptions. Permit arbitrary real coefficients, affine projections, unbounded fibers, free equations, hidden ties, changes of optimizer and complete redesign. The pair is chosen before the prices. It has no obligations at other prices. Full face equality fixes the one-sided directional derivatives in every direction, even when a perturbation breaks the tie. Identical scores at the centers alone are insufficient.

**Aim for $`W(n)\ge 2^{\Omega(n^\delta)}`$ for some fixed $`\delta\gt0`$.** Excluding every polynomial at arbitrarily large lengths would suffice. Pursue a polynomial-time generator of polynomial-bit rational pairs if the construction route breaks through. Separate any nonuniform polynomial upper bound. A superpolynomial result for the full sum identity also matters, even if (1) remains unresolved. Compare every size with $D_n$. A larger fixed polynomial, a new coefficient or a count of lists alone earns no decision.

### Why the target is consequential

For $`V(K)=\min_A(\mathrm{xc}(A)+\mathrm{xc}(K+A))`$ and the original correlation hull $C_j$, the proposed comparison is

```math
           V(C_{n-r})\le W(n)\le V(U_n)\le V(C_{m(n)}), \qquad m(n)=n^{O(1)} .
```

A price on the first $n-r$ labels with a unique best prefix leaves exactly $k$ possible completions. Conversely, a polynomial Boolean circuit for the tags can be imposed on a face of a larger correlation hull. See the [hand arguments](TRANSFER.md). Proving a superpolynomial lower bound would rule out P = NP under [V3](https://arxiv.org/pdf/2612.21167v1#page=5). A uniform rational construction for (1) would decide the original problem by projection and two linear programs. Check the directions independently.

## What the first experiment must defeat

**A cheap imitation.** Every list $S$ of up to $n$ words can be isolated by placing zero on its used tags and $-1$ on unused tags. The proposed [common pair](TRANSFER.md#3-a-cheap-pair-that-passes-every-canonical-test) recovers the complete list from these signals. It reproduces every winning face even in small neighborhoods of **all** these canonical prices at polynomial cost. Counting the faces, perturbing each center slightly or charging a decoder for every list would miss this escape.

**An attack on the escape.** For a fixed list $S$ of size $k$, vary the price through the relative interior of the entire normal cone of its simplex. At each price choose any $q$ in $Q^w$. Every $`q+f(x)`$ for $`x\in S`$ must occur in $R^w$, where $f$ is the tagged word. In the reverse direction every winning point of $R$ must admit a legal decomposition. No common $q$ across prices, compatible preimages across lists, or unique decomposition is given. Compare two lists differing in one word, then demand compatibility through several replacements on the same pair. At limits the two maximizing faces can enlarge. Use (1) only at eligible prices.

**A second attack.** Choose which $r$ labels will be silent after the lifts are fixed. At a generic prefix price all remaining bits, their products and all the tags of the completions must be present. Vary the prefix objectives and the silent set in one pair. A single projection reduces to the old problem. Identify what a common payment across incompatible projections would force. Test any inference against [padding by the positive body](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) and the [shared-payment controls](../price-of-reuse/runs/reuse-dec31/reports/2026-12-31-155734-hour-03.md). Pay for all substitutions.

## Opening assignments

Register `uw-transfer` first. Link `uw-check` with `--verifies uw-transfer`. Assign distinct questions without sending the reviewer the brief or other assignments.

| Seat | Dashboard question | First decision |
|---|---|---|
| 1 · CONES | Can one list force incompatible choices as its exposing price varies? | `uw-cones` · Seek a cost for moving across cells of the same normal cone after all optimizer changes. Compare the canonical price with prices that suppress the private coordinates. Identify what forces distinct physical rows instead of merely different bases. |
| 2 · EXCHANGE | Do chains of one-word replacements force a common representation to fail? | `uw-exchange` · Compare several overlapping simplices along a cycle of replacements. Derive a necessary consistency condition surviving fresh choices of preimages at every visit, or construct a cheap realization of the proposed cycle tests. Never impose (1) at an ineligible limit. |
| 3 · SLACK | Must a single numerical factorization accommodate too many incompatible lists? | `uw-slack` · Retain the cross entries between losing and winning translations on different lists. Seek a nonnegative rank lower bound with arbitrary optimizer-dependent offsets. Test every zero claim after adding the positive body to both sides. |
| 4 · SILENT | Can cheap lifts support every choice of free coordinates at once? | `uw-silent` · Use the silent-label prices and their complete exposed faces. Seek an obstruction to reusing the same rows under different projections. A valid proof must control overlap even after changing the projected optimizer at each price. |
| 5 · CONSTRUCT | Can the cheap decoder be replaced by one uniform pair for all eligible prices? | `uw-construct` · Extend the construction beyond tag masks to arbitrary objectives. Charge all branches and bits. Require both inclusions in (1) across all $k$-word ties, including when tags have zero weight. Identify a family of prices on which a proposed extension first fails. |
| 6 · ESCAPE | How much of an apparent obstruction can a cheap pair already pass? | `uw-escape` · Challenge a proposed lower bound using redundant tags, ambiguous buckets or a redesigned outer polytope. Aim to pass every price in a named test family with one fixed pair. Exhibit a missing or extra winning point at a further eligible price if possible. |
| 7 · TRANSFER | Can a growing prescribed number of winners retain the original decision problem? | `uw-transfer` · Independently reconstruct the projections and class implications, auditing every size and uniformity quantifier. Test the transfer under a further restriction on which prices may be used. Compare prior neighborliness constructions and identify the exact added demand. |
| 8 · CHECK | Do the stated size comparisons and simultaneous neighborhood claim hold? | `uw-check` · Give separate verdicts on the exposure property, the cost comparisons and the simultaneous control below. Reserve the next eligible review for the strongest complete result on the full target. |

[Chinese remainder group testing](https://ics.uci.edu/~goodrich/pubs/C-107.pdf) and [neighborly Boolean polytopes](https://doi.org/10.1007/s10958-014-2171-x) are starting inputs. Each author should compare the closest theorem at the actual number of winners and at the actual cost under cancellation. Verification, attribution and priority are separate decisions.

## Statement for CHECK

Supply only the dashboard question and the following statement before [freeze](../../../../harness/README.md#independent-review). Keep the source, proof, other questions and tests withheld.

> For $`n\ge2`$ write $`j(x)=\sum_{i=1}^n2^{i-1}x_i`$ for a binary word. Let $c(x)$ be its singles and distinct unordered pair products. For every one of the first $`n^2+1`$ primes $p$ and every residue $a$, append the block $`(b,bx_1,\ldots,bx_n)`$ where $`b=[j(x)\equiv a\pmod p]`$. Call the full vector $f(x)$, its length $D_n$ and the hull $U_n$. The original hull on $d$ bits is $C_d$. Denote the support and maximizing face of $K$ by $h_K$ and $K^w$ respectively.
>
> For each list $S$ of one to $n$ distinct words let $w_S$ be zero on the original coordinates and all appended coordinates used by any member, and $-1$ elsewhere. Does this expose exactly the simplex on $S$ with all outsiders losing by at least one? Is $`D_n=O(n^5\log(n+1))`$?
>
> Let $`r=\lfloor\log_2 n\rfloor`$, $`k=2^r`$. Let $W(n)$ be the least sum of real extension complexities of two fixed nonempty polytopes $R,Q$ satisfying $`R^w=U_n^w+Q^w`$ for every real price with exactly $k$ winning words. Require nothing elsewhere. Count inequalities with free equations, arbitrary affine projections and possibly unbounded fibers. With $`V(K)=\min_A(\mathrm{xc}(A)+\mathrm{xc}(K+A))`$ over nonempty polytopes, is $`V(C_{n-r})\le W(n)\le V(U_n)\le V(C_{m(n)})`$ for some polynomially bounded $m(n)$?
>
> Separately, do there exist polynomial-time constructible rational lifts for a single pair per length, of polynomial total bit length, with $`h_R-h_Q=h_{U_n}`$ on every closed max-norm ball of radius $`1/(8D_n)`$ around all $w_S$ and with full face equality throughout all the closed balls of half that radius? No conditions outside those tests.

After the exposure record and freeze send only the full pre-launch revision on `origin/main` and [TRANSFER.md](TRANSFER.md) as the registered `--source`. Pin it before evaluation. Each later theorem needs a new linked review with its own statement, freeze and immutable parent evidence.

## Six hours from launch

| Time | Decision |
|---|---|
| First hour | Check the two extremes. Reproduce the cheap control and identify the first family it cannot answer. Require each lower-bound proposal to name its path beyond every polynomial. |
| Hour 2 | Challenge claims under free redesign. Drop arguments confined to visible lists, resolution of individual lifts, constants or pricing each face separately. Protect promising work through its review. |
| Hour 3 | Keep at most two routes with a credible path to a decisive bound or uniform construction. If none survive, verify the strongest failure and state exactly what would reopen it. |
| Hours 3–5 | Attempt a full counterexample to the surviving implications. Seek a published parent by hour 4½ and freeze and pin the strongest available independent test before cutoff. |
| Hour 5 | Stop admissions, new claims and reassignments. Existing owners finish and hand back. |
| Hour 6 | Close with separate verdicts on (1), the full sum, the proposed transfers and the cheap control. Record **Open** for every unresolved target. No automatic continuation. |

Use the [workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Prioritize Lean for decisive steps and exact counterexamples where useful. Report each verified main handback once, grouping nearby returns. Keep rosters local. This plan starts no run.
