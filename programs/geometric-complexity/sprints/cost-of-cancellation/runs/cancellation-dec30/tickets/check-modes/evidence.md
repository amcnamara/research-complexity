# Verification record for the two mode bounds

[The review](review.md) gives the separate verdicts and arguments. The CHECK result contains the original statement, frozen adverse test, exposure declaration, revision and digest map.

## Scope of the pin

I took the unique closing revision of the supervisor-linked `adaptive-references` ticket, `0f8a285888c5de3e74e594e385eb1804f06609de`. I verified ancestry on `origin/main`, enumerated the complete directory and [result record](../../results/adaptive-references.json) with `git ls-tree`, and recomputed SHA-256 on the `git show` bytes for each file. The path sets and all 13 digests agreed with the default immutable pin. The mathematical review uses those bytes.

* **Shared inputs.** [Adaptive, (3)–(4) and §5](../adaptive-references/adaptive.md) specifies the counts, shared tables and switch convention. [Secants, §1 and (15)](../adaptive-references/secants.md) supplies the norms and two-hinge read. The question gives the real inputs directly. I derived the costs and the switch support from these definitions. The derivative identity (9) is useful for testing and is unnecessary for the rank upper bound.
* **(i).** [Modes, (22)–(26)](../adaptive-references/modes.md) supplies the two opposite shifts, flags, mask scales, cap and final lowered offsets. I used independent comparisons against a fixed winner at both shifted prices. This gives the four-copy bound without treating a wrong label as a certificate of success.
* **(ii).** [Rounds, (27)–(28)](../adaptive-references/rounds.md) uses the same (24)–(25), original norms and original records. I checked simultaneous samples before each update, the full charge rule, and backward propagation through the entire sequence. The argument uses the common decoder but does not require the two-mode bound.
* **Other premises.** Exactness of the given graph at all real inputs is assumed. Finite maxima attain their values, affine inequalities interpolate on an interval, and a finite affine and hinge graph has finitely many affine branches. The rank of a matrix supported on a given set of columns is at most their count. These elementary facts suffice. No external construction, projection theorem, private item optimization, sorting theorem or prior verdict is needed.

## Independence and adverse cases

I had worked on seventeen earlier checks in this run, including [the mixed-price check](../check-mixed-price/review.md) and the conditional check. The previous work covered signs, common references, tied branches and related mode inputs. I had seen related summaries. I froze the test and exposure before opening any further assignment material beyond the statement and permitted instructions. I recorded the opposite shifts and successive suppression idea before inspecting the parent proof. I also saw the earlier supervisor comparison after freezing. This is a reused reviewer. I do not claim independent discovery of the construction.

The crucial distinctions were false labels versus true winners, zero control load versus zero individual hinge load, and a fixed common reference versus a reference restricted to the promise. For example, replacing the read by $`[x+4(2b-U)]_+-4b`$ gives the same values for $`b=0,U`$ and $`\lvert x\rvert\le U`$. At positive scale its formal load on $b$ at those two flags is respectively $`-4`$ and $4$ for unit output load. Scalar agreement alone would miss the loss of local cancellation.

## Independent checks

[Sampled.lean](Sampled.lean) was checked with Lean 4.19.0, trust zero and warnings fatal. Each of the four printed declarations uses only `propext`, `Classical.choice` and `Quot.sound`.

* `opposite` proves recovery of each central winner from one of the two scalar increments, given attainment, a strictly bounded spread and at most two close names. Substitute the step times the label times $H$ for the shift.
* `between` and `sample` prove the repeated-label argument on a finite grid, even when the sampled witnesses are chosen independently at ties.
* `chargeAll` proves the descending induction for all original winners. Its residual index is the number of rounds remaining. Use $`\eta H`$ for `band`, $`H/8`$ for `full`, and $`\epsilon_h iH`$ for the slope in round $h$. The hypotheses require the sampled maximum equations, the shift bound, nonnegative cumulative deductions that never decrease as rounds run, and a full cumulative deduction at an exact adjacent reading. The review verifies these hypotheses by hand. The compiled graph, mask adjoints, costs and rank argument remain outside this Lean file.

[stress.py](stress.py) constructs five fixed graphs independently of the parent's programs. It flattens affine wires before seeing inputs. The supplied graph has a biased shared hinge, a cancelling path through another hinge, a persistent equality and an unused comparison. The two executions per input use opposite lexicographic perturbations of all coordinates. Each whole-graph execution uses the same direction at every hinge and takes bit zero for identically vanishing gaps.

| Schedule | $`(\ell,E,z,k,\eta)`$ | Maxima | Branches | Probes | Observed rank range |
|---|---|---|---|---|---|
| (i) | $`(2,2,4,2,1/4)`$ | 2255 | 80 | 60 | 8–21 |
| (i) | $`(3,1,6,2,2^{-48})`$ | 2923 | 120 | 100 | 9–19 |
| (ii) | $`(2,2,4,1,127/128)`$ | 1558 | 80 | 48 | 6–16 |
| (ii) | $`(2,2,4,2,1/4)`$ | 3229 | 80 | 60 | 7–11 |
| (ii) | $`(3,1,6,3,2^{-48})`$ | 7353 | 120 | 100 | 9–18 |

Each graph uses every execution in its row as a reference, including the zero input. Across rows there were 24 executions outside the probe sets with a nonzero mixed gap slope in a private read. Test inputs include conflicting maximizing cells in the same group, scores exactly at the strict cutoff, zero private scale, a negative table entry of magnitude $`2^{32}`$, and more close modes than the tested limit. The probes include eight false exact label readings and eight contacts of the cap with a winning score. The fallback carried load on some excluded inputs.

The script checks the original scalar by a separate evaluation, all charged scores and the final call, the copy and table charges, and zero upstream adjoints on all 368 probes. It compares the union of nonzero retained columns with the explicit bound. Differences from one probe span all pair differences. For each reference it computes their exact rational rank and multiplies by the table slopes to check the gradient differences. These finite examples test the implementation and cannot establish uniform asymptotics.

## Reproduction

From the checkout root with the adjacent math build, run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-modes
python3 -B "$d/stress.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Sampled.lean"
)
node graph/github_math.cjs "$d/review.md" "$d/evidence.md"
node --test graph/test_markdown_math.cjs
```

## Earlier work and coverage

The closest internal controls are [paired-chains, §2](../paired-chains/reuse.md#2-a-common-matrix-of-gap-slopes) at `b0756cfbadd5e33e413c54979c9e52bd39c4b310` for the shared gap matrix and [consistent-lengths, (10) and (15)](../consistent-lengths/baselines.md) at `39e7b003d02bd383d19466fd383fd2566da6a902` for concentrating payments at preselected references. The latter fixes references before redesign and permits unrestricted generic probes. Here every common reference is allowed after redesign, on a probe family selected by the original mode gaps.

* Kolman, Koreček and Tiwary, [v1, Definition 3.1 and Lemma 3.2(2),(4), equation (1)](https://arxiv.org/pdf/2612.21167v1#page=11), give scale conversion and multiplication by scaled bits, including selection of a bounded real wire. This covers the scalar idea of passing a field. The individual physical hinge adjoints and the simultaneous bound over reference branches require a separate argument.
* Bartlett, Harvey, Liaw and Mehrabian, [JMLR 20(63), Lemma 13](https://www.jmlr.org/papers/volume20/17-612/17-612.pdf#page=8), recover a block of binary digits and the remainder from a finite binary fraction. An offset secant can give a completely wrong but integral label. Decoding its digits does not verify the recovered score.
* Sundararajan, Taly and Yan, [ICML 2017, §2.2](https://proceedings.mlr.press/v70/sundararajan17a/sundararajan17a.pdf#page=2), discuss implementation invariance for attributions to input features. The retained coordinates here belong to particular physical maxima and depend on the representation.

Program, cumulative and public searches included signed switched adjoints, adaptive references, repeated offsets, secant masks, scaled bits, bit extraction and implementation invariance. The partial local snapshots were arXiv 316 with changes through 29 December 2026, S2AG CS v2 of 10 November 2026 (CS to CS, citing years from 2020, abstracts from 2018), Crossref to arXiv of July 2026 and dated updates. I checked citation and reference results for `arxiv:1703.01365`, `arxiv:1703.02930`, `arxiv:2612.21167`, their arXiv DOI aliases, the additional Bartlett record `cid:1503891` and the ICML listing `doi:10.5555/3305890.3306024`. I screened citation titles and inspected the primary locators above. The older preprint records lacked outgoing references locally, the ICML listing did not resolve there, and a separate JMLR edition identifier was unresolved. The scaled-bit preprint had limited citation coverage and failed update requests. PDF and citation requests for the two older works were pending at review time. Edition identity and priority remain open.

## Limit of the decision

No verdict is given on the projected application, the other domains in the parent, optimal copy counts, signed lower bounds or lift complexity. For a broader rank claim the next test is a cluster with $`k+1`$ equally good modes and all other scores low. Positive shifts can repeatedly identify only the largest remaining label. A new argument would have to control the load of the final call there or change the mechanism that finds winners.
