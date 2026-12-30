# Resampling handback

**Candidate for [faces](../../../../../../OBLIGATIONS.md), 30 December 2026.** [Mixed-face experiment](../../../../SPRINT.md). Parent [common kernel (24)](../mf-common-kernel/shared.md) at `9dae1d80b1a5f21de2e80d5090e3b414667c238a`. Assume the exact fixed-section relation test there, including unrestricted real lifts with free equations and possibly unbounded preimages, $`p=m`$ and $`b=O(pm^{3/2})`$. All supporting arguments here are author results pending independent review.

* [Fixed inputs](fixed.md), `0ddacd13a310e9980dbc96c3a2fb8ea841e20469`. At nearly all labels the same physical inputs give quadratic partial rank for every completion meeting (1) and every minimal decoder, with a choice from a fixed finite partition. The exception probability for (1) at retained labels can be made arbitrarily small under one prescribed choice.
* [Independent outputs](independent.md), `09bbdfb8f9f561d14afcb47abbfc5470b8b8ec5c`. Fix a retained label and its winning choice. Even after coordinated minimal decoder choices on the pool, one common cut and an exponential subfamily give independent images of the same $`\Omega_k(m^2)`$ inputs across every up to $k$ cheap tests, for each fixed $k$. The cut follows decoder selection. This does not require the same left normalization everywhere.
* [Joint change](stack.md), `6dcea096a1397e6628a98cf8232fa0f312066e82`. On a space shared with unchanged labels, one cut gives stacked change rank $`\Omega(pm^{3/2})`$ for $`O(\sqrt m)`$ changes of blocks of at most $`\lceil\sqrt m\rceil`$ labels. A uniform $`o(m^2)`$ rank cap on such decoder changes would force a strict width gain. No such cap is established.
* [Simultaneous example](example.md), `02e90bcad82de95e153c4767683b012858e62df1`. Indispensable pairs realize these ranks on a residual subsystem supported on $`O(pm^{3/2})`$ inequalities, even with support minimization. Coordinated refreshes can behave differently from independent ones. Some choices of the initial inputs lose all partial rank after refresh. The full example costs $`\Theta(pm^2)`$ and preserves values and the section relations only.

The unrestricted width question remains open. No inference to cancellation or signed computation is made. The shared index comparison for resampling and joint partial rank identified the parent above. The [parent source comparisons](../mf-common-kernel/verification.md) apply to the contraction and support bounds used here. The finite product of minors is a standard simultaneous rank argument, also used in [Koetter and Médard on network coding](https://web.mit.edu/medard/www/page2/mpapers/networkcoding.pdf). The probability calculation is related to [concentration of self-bounding functions](https://doi.org/10.1214/EJP.v14-690). Both ingredients are proved in the notes. The source and citation comparison was incomplete at early wind-down. Priority remains open.

## Verification

From the repository root run

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-resampling
python3 -B "$d/replay.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Readings.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Exact replay](replay.py) checked all 672 bank and word choices in (13) at half-sizes two, three and four, the affine support counts at four, sixteen and sixty-four tags, a horizontal versus vertical rank example and 64 triangular cut cases. [Lean](Readings.lean) checks the implication from quotient injectivity to independence in (6) and the last-batch argument used twice in (10). Both report only `[propext, Classical.choice, Quot.sound]` on Lean 4.19.0. The probability estimates, rank witnesses, generic choices, asymptotic bounds and construction are hand arguments. Finite tests do not certify them.
