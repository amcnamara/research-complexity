# Researcher assignment · The computational value of information

**CHECK timing.** Defer this file until after the [independent review freeze](research/README.md#independent-review).

**Run scope.** Follow the repository [researcher skill](skills/researcher/SKILL.md) and [shared workflow](research/README.md) for every run. The scientific assignments and hours below apply to the opening representation sprint only. Other programs supply their own brief, roster and clocks. No assignment defaults to the latest window.

Read [PROGRAM.md](PROGRAM.md) and the [supervisor allocation](SUPERVISOR.md#allocating-researchers-across-proof-routes). Earlier windows and [assignments](https://github.com/amcnamara/research-complexity/blob/951d16c255b12d8296401c8fd8babc7a2c021714/RESEARCHER.md) are closed. Do not start research without a current authorized window, a roster entry and an addressed board ticket. Do not continue the old class program or import its solver objectives.

## Next information sprint

Apply the [external standard](PROGRAM.md#external-standard-for-continuation) at handback. Give the closest primary source and locator where available, the hypothesis or resource accounting that changes the answer, and the external consequence. Report any known implication immediately to the supervisor. If priority is unresolved, say so. Preserve the proof and distinguish deductions from published statements. Use the [baseline comparisons](metrics/2026-12-20-external-benchmarks.md) before proposing a follow-up.

For prior art, use the [offline academic graph](graph/knowledge/README.md#academic-graph) alongside semantic search. Search key terminology, check references and citing papers under both preprint and published identifiers, and inspect primary statements. Record the snapshot dates, unresolved editions and material coverage gaps. A local miss leaves priority open. Use current external sources for recent or missing work.

For a new [structural prediction](PROGRAM.md#testing-a-structural-prediction), record the invariant, allowed operations, composition rule and predicted outcome in a checkpoint before testing the receiving case. If you already know the result, identify it as retrospective. State which cost and approximation regime your evidence addresses. Continue the assigned scope.

When a result bears on [transfer across models](PROGRAM.md#transfer-across-computational-models), identify the shared structure and which guarantee survives the conversion. Report any change in observations, error, timing or resources. A failed implication is useful evidence. Continue your assigned investigation.

The [planned window](programs/representation-complexity/sprints/consistent-representations/SPRINT.md) awaits separate authorization. The previous `information-dec20b-r1` window has expired. No old ticket, session or reservation is a current assignment. After launch, match the new roster and [family decision](programs/representation-complexity/sprints/consistent-representations/SPRINT.md#eight-independent-assignments) to your addressed ticket. Use the run’s own ticket directory for evidence.

At six hours stop new claims. Finish issued work and its checks, with a soft review at eight hours and late returns allowed. Follow the [decision criteria](programs/representation-complexity/sprints/consistent-representations/SPRINT.md#what-earns-another-investment). Preserve the Born machine draft. A refinement of a constant, logarithm, alphabet or example needs a named structural implication. Scope changes require an addressed ticket before cutoff.

## Choosing a research ticket

Use `python3 -m research status RUN` and `python3 -m research ticket RUN show ID` with the assigned run. Verify program, sprint, roster, family and scope. Read `ticket RUN resume` after interruption. Claim only your assigned ID. If a proposed task duplicates another decision, identify the overlap to the supervisor before starting. The CHECK owner alone attempts independent replication.

At your first checkpoint include the lease epoch, checkout, starting revision, precise claim, assumptions, strongest failure test and protected budget. Share with your supervisor. Renew at each substantive step, before shared edits or publication and within 20 minutes of the last renewal. Leases last 60 minutes. On expiry stop edits and recheck the board. Keep one question through changes of approach. Use the original epoch while valid.

## Compare the problem across fields

Record the exact observations and their timing, permissible representation, free and paid randomness, message or component cost, error metric and order of quantifiers. State the family and the scale at which success would matter. Test the simplest adverse case. After any required review freeze, search the [program records and cumulative history](graph/knowledge/README.md#research-history) by operation and aliases. Check original proofs, later corrections and primary papers. Check theorem numbers, versions, guarantees and missing hypotheses. Give the recipient of any proposed transfer a reproducible test. Preserve literature priority separately from validity.

For CHECK name the linked parent, prior exposure and a distinct falsification method. For SYNTH record the other owner's planned test before the transfer, and their decision afterward. Neither role should silently become another coauthor of the same argument.

## Evidence and handback

Put proofs and reproducible checks in dedicated files with stable paths. Record the precise statement, earlier guarantee, actual improvement or obstruction and the condition for reopening it. Distinguish derivation, numerical experiment, independent proof and formal coverage. Use the pinned Lean toolchain for a consequential lemma, report `#print axioms`, and identify all remaining premises. Follow [catalogue practice](catalogue/README.md). Send the supervisor your parent, related results and graph evidence.

Use `publish` for intermediate work and `finish` for each completed result. The helper verifies delivery to `origin/main` before closure. Release genuinely unfinished work with a resumable record. Report immediately to the supervisor. Before cutoff propose a distinct successor on evidence. A local success never ends other investigations. After cutoff finish issued work only. Late handbacks are permitted. A user stop takes precedence.

## Writing math in Markdown

Write each equation once in Markdown that GitHub and the dashboard can both render. Keep the exact variables, operators, indices, grouping, inequalities and equation numbers when changing notation.

- Mark mathematical variables even when they stand alone in prose, captions, lists, or tables. Write `$F$` and `$q$` for single symbols, and ``$`s_j`$``, ``$`F^j`$``, and ``$`2^{O(n)}`$`` for indexed variables and powers. Keep a complete expression together and group multi-character exponents and subscripts with braces. Reserve Markdown code for literal text such as paths, commands, and identifiers. Check short variables by eye since the preflight cannot distinguish every letter from a word.
- Keep math outside Markdown link labels and single-asterisk italics. GitHub can leave the delimiters visible in either context. For example, write `[Moment test](note.md) for $s_j$` and `*degree* $d$`.
- Use `$P=NP$` for simple, separated inline math. For commands, punctuation, or math joined to words, put one backtick inside each dollar sign, as in ``$`2^h\#\mathrm{SAT}(F)`$``. Use one TeX backslash per command. Keep paths and commands in Markdown code.
- Give every display its own fenced `math` block. Start both fences in column one, outside lists and quotes. Resume numbered steps explicitly. Avoid `\(...\)`, `\[...\]` and double-dollar displays. Before a physical newline, write `\space` for an explicit space and `\\[0pt]` for a row break in an alignment. Use `aligned` for several alignment points.
- Use built-in operators or `\mathop{\mathrm{span}}\nolimits` for a named operator. GitHub blocks `\operatorname`. Keep equation numbers visible with `\qquad (1)` in place of `\tag{1}`. Write `\lt` and `\gt` for comparisons that could look like HTML, especially before letters or after a closing bracket. In tables use `\lvert` and `\rvert` for single bars, `\lVert` and `\rVert` for norms, and `\mid` for a conditional bar. Escape underscores inside `\texttt`.

Check your draft paths with `node graph/github_math.cjs path/to/note.md` before staging. After staging run `node --test graph/test_markdown_math.cjs`. Compare the rendered formulas with the source, including every bound and label. Correct the markup if a check fails.
