# Research harness

A **program** owns a scientific question and its history. A **sprint** is a reusable brief. A **run** is one authorized execution of that brief, with a unique ID, roster and clock. Multiple runs can share the primary checkout on `main`, even when they use the same brief. Always address a run by ID.

The [program and sprint directory](programs/README.md) links every roadmap, brief and team configuration. The [program map](../programs/README.md) explains how the research questions connect.

| To change | Open |
|---|---|
| Shared workflow, roles or reporting | This guide, the [supervisor](skills/supervisor/SKILL.md) and [researcher](skills/researcher/SKILL.md) skills, and the [report template](REPORT.md) |
| Program settings and sprint defaults | `harness/programs/PROGRAM/program.json` and `harness/programs/PROGRAM/sprints/SPRINT/sprint.json` |
| Scientific goals, claims and evidence | `programs/PROGRAM/` and its `sprints/SPRINT/` directory, including the brief and published runs |
| Board, publication and dashboard code | The [research CLI package](../research/) |

## How the harness works

One [scheduler](../research/dispatch.py) serves the checkout. It prompts each run’s supervisor at scheduled intervals. The [supervisor](skills/supervisor/SKILL.md) decides which questions to assign, and each [researcher](skills/researcher/SKILL.md) claims a ticket on that run’s [board](../research/board.py). The board tracks ownership, lease renewals and handoffs. Only the supervisor can issue new tickets.

At launch the [CLI](../research/__main__.py) reads the assigned sprint defaults. The [board](../research/board.py) records the actual roster and clock for that run. The [ticket logic](../research/tickets.py) handles claims, renewals and recovery. The [review checks](../research/reviews.py) protect independent tests and the [publisher](../research/publish.py) verifies delivery before closing a ticket.

The [supervisor standards](skills/supervisor/STANDARDS.md) cover protected research and decisions to continue or stop. The [researcher standards](skills/researcher/STANDARDS.md) cover evidence, comparisons and math notation. CHECK reads the standards after the [freeze](#independent-review).

The [read-only archive viewer](../research/archive.py) supports historical comparisons with the original ledger. Use `python3 -m research.archive show ID` for an old ticket. Named runs use the [run CLI](../research/__main__.py).

Git ignores the entire `.tasks/` directory. Keep the original ticket ledger in `.tasks/research/` and per-run databases, rosters and recovery records in `.tasks/research/runs/`. The [historical sprint records](../archive/README.md#original-program) preserve the earlier assignments.

### Following one claim

Suppose a researcher claims that a construction stays small for every choice of tree. The supervisor assigns a second agent to test that claim on a separate ticket linked to the first by `--verifies`. The harness records the reviewer’s test on the local board and publishes the verdict alongside the original evidence.

```mermaid
sequenceDiagram
    accTitle: Publication and independent review of a claim
    accDescr: A researcher publishes evidence. A reviewer records a test before seeing the proof, checks the exact revision and publishes a separate verdict. The supervisor records the remaining gap.
    participant S as Supervisor
    participant A as Researcher
    participant R as Reviewer
    participant H as Harness
    S->>A: Assign a question
    A->>H: Submit evidence and scope
    H-->>A: Confirm delivery to main
    A-->>S: Return the claim and revision
    S->>R: Give the statement and assumptions
    R->>H: Record prior exposure and test
    S->>R: Disclose the source and revision
    R->>H: Pin the exact evidence
    R->>H: Publish a separate verdict
    R-->>S: Report the first unsupported step
    S->>H: Publish the decision and remaining gap
```

The reviewer might find that the size bound relies on a balanced tree. The supervisor can then record the narrower result in the [proof register](../programs/representation-complexity/OBLIGATIONS.md) and leave the arbitrary-tree question open. If a pinned file changes, the [dashboard and index](../research/register.py) flag the review for reassessment.

### What teams share

| Component | Scope | What it records |
|---|---|---|
| [Run board](../research/board.py) | One run, local SQLite | Roster, clock, tickets, checkpoints and scheduler receipts. Session IDs stay local. |
| [Publication helper](../research/publish.py) | All teams, one checkout | Serializes Git delivery. For a finished ticket it verifies the commit on `origin/main` before closing the local claim. |
| [Review records](../research/reviews.py) | One linked claim | The reviewer’s first test, prior exposure, exact source revision and file hashes accompany the published verdict. |
| [Literature queue](../research/corpus.py) | All teams, local | Combines duplicate requests, retains requesting roles and updates the shared academic index when drained. |
| [Program index](../graph/knowledge/programs.py) | All programs, local | Makes published work searchable across runs. A match is a lead until someone checks the hypotheses. |
| [Dashboard](../research/dashboard.py) | All programs, public | Builds the research graph, highlights, proof paths and archive from published records. The hosted view reflects the last deployment. |

A second team can find the tree construction in the index and cite its run and ticket with `--link uses=RUN/ID`. Its own supervisor decides whether the assumptions apply. That citation changes neither team’s clock nor the original verdict.

## Reading the dashboard

* The [research graph](https://amcnamara.github.io/research-complexity/#tree) lists all active, paused and stopped programs. Active programs come first, with the most recently updated programs first in each group. Open a program for all its investigations or use a preview row to go straight to an investigation’s findings and earlier work.
* [Proof paths](https://amcnamara.github.io/research-complexity/#proof-paths) starts with the most frequently investigated question in each program’s latest sprint. Search the full registers or select a program. Each question shows its standing, scope, remaining test, direct inputs and claims that use it. Findings, independent reviews and parked assignments can be viewed separately. A review applies to its linked revision and stated scope.
* The [research archive](https://amcnamara.github.io/research-complexity/#archive) covers all programs. Search across them or choose a program and sprint first. Search by question, result, ticket ID, outcome or evidence path. For a run with reports, **Final review** opens the closeout when available and **All reports** includes the intermediate notes.

The [physical experiments](https://amcnamara.github.io/research-complexity/#archive/program/physical-systems), [first 37 iterations](https://amcnamara.github.io/research-complexity/#archive/sprint/iterations), [historical proof paths](https://amcnamara.github.io/research-complexity/#proof-history) and [early information studies](https://amcnamara.github.io/research-complexity/#archive/program/value-of-information) retain their original records. The **Retrospective grouping** label identifies programs and sprints reconstructed for navigation. [The archive index](../research/dashboard_history.py) uses the original iteration labels, evidence paths, board identifiers and dates from cited revisions to place records in [these groups](../research/dashboard.history.json). A catalogue family may appear under several sprints. These groupings create no runs, tickets or review verdicts.

### Research highlights

[Research highlights](https://amcnamara.github.io/research-complexity/#highlights) are selected by hand across programs. A highlight has an independent internal check, a clear statement of scope and a reason it matters beyond its investigation. Featured results address a published question or establish a broad theorem. Ticket counts and the amount of formal code do not determine either status.

Give each entry in [dashboard.highlights.json](../research/dashboard.highlights.json) a stable ID for `#highlights/ID`. Link one historical `decision` or a `ticket` in the form `RUN/TICKET`. Link proof notes and checks under `files`. Set `featured` when appropriate. Manuscript status is independent of that choice.

| Manuscript status | Dashboard record |
|---|---|
| Evidence only | Omit `paper` and `draft`. |
| Provisional draft | Link the PDF under `paper` and set `draft` to `provisional`. |
| Attribution pending | Link the PDF and set `draft` to `attribution`. Credit known prior work and specify what is still missing. |
| Preprint available | Link the PDF, omit `draft`, and include a dedicated Markdown comparison under `files` with the label `Attribution review`. |

Only PDFs belong in the tracked `preprints/` directory. The [December attribution review](../research/dashboard.attribution.md) illustrates how to distinguish prior methods, new claims and unresolved overlap. An internal check or literature review does not establish priority.

### Updating the dashboard

Use `python3 -m research dashboard` for a local copy in `.research-cache/programs.html` with local board status. Pages builds from published snapshots, preserving the original evidence viewer and bookmarks. Result links point to the deployed revision. Reviewed sources link to the exact commit the reviewer checked.

A program is **Active** while a run is accepting work or draining. After its last run ends the program defaults to **Paused**. For an extended pause, set `"status": "stopped"` in its `program.json`. **Stopped** programs stay visible alongside paused programs. To move a retired program into the [archive](https://amcnamara.github.io/research-complexity/#archive), set `"status": "archived"`. Active runs take precedence. Programs awaiting their first run appear as **Planned**. These labels only affect the dashboard and preserve each run’s outcome, including **Blocked**.

[Blocked runs](https://amcnamara.github.io/research-complexity/#archive?kind=Blocked&browse=1) lists whole runs stopped by model guardrails. After a confirmed shutdown, the supervisor or the conversation registered for updates can run `python3 -m research mark-blocked RUN model-guardrails`. This classifies an already stopped board. The stop time, private reason, assignments and dispatch history stay intact. The next published status snapshot carries the flag to Pages. Keep private notes and session IDs out of that snapshot. For a withdrawn launch predating the harness, use a dated entry in `research/dashboard.history.json` with a link to its withdrawal commit.

Leave ordinary stops, missed slots, service errors and individual blocked tickets under their own statuses.

Optional `groups`, `directions` and `starting_points` in a sprint’s JSON supply graph headings and links to earlier work. Add a short, scoped closeout summary under `progress` by run ID in [dashboard.descriptions.json](../research/dashboard.descriptions.json). The graph shows it alongside the published closeout.

Run `python3 -m unittest research.test_dashboard research.test_portfolio` to check the index and generated page. For an optional browser check, run `node --test research/test_dashboard.cjs` with Puppeteer available to Node. Set `CHROME_BIN` to use an existing Chrome executable. The browser test builds a temporary copy from public records.

### Research tree descriptions

The green heading asks one short question about the current or latest assignment. Open it and choose **Full assignment** to read the original statement. The archive searches both texts.

* Supervisors supply `--description` on each ticket. Use one line, ideally under 160 characters, with a maximum of 220. Keep proof instructions and the complete hypotheses in `--question`. Write a neutral question for CHECK without disclosing sources, hints or outcomes.
* Researchers use the `finish` summary for a short finding on the linked result card. Put technical details in the evidence and scope fields.
* Use inline LaTeX between single dollar signs for every formula. Quote shell arguments with single quotes, for example `--description 'Can $P(x)=\sum_j f_j(x)^2$ hold on one tree of polynomial size?'`. The dashboard escapes HTML and renders explicit math only.

For old records, [dashboard.descriptions.json](../research/dashboard.descriptions.json) supplies short questions and selected result labels by `RUN/ID`. Preserve the published questions, summaries and review pins. An assignment without display text can fall back to the proof register or sprint brief.

## Prepare a sprint

Use the same program and sprint IDs in both trees. Preserve earlier evidence at its published path.

1. For a new program, write the [program overview](../programs/representation-complexity/README.md) under `programs/`. Put the title and repository-relative history paths in the matching [program settings](programs/representation-complexity/program.json) under `harness/programs/`.
2. Write the [scientific brief](../programs/representation-complexity/sprints/consistent-representations/SPRINT.md) in `programs/PROGRAM/sprints/SPRINT/SPRINT.md`. Define one independent decision per role. Reserve CHECK for independent verification of a named ticket.
3. Supply [sprint defaults](programs/representation-complexity/sprints/consistent-representations/sprint.json) in `harness/programs/PROGRAM/sprints/SPRINT/sprint.json`. Include a title, positive integer `admission_hours`, later `review_hours` and distinct uppercase roles. Source paths are relative to the repository root.
4. Link the brief and settings in the [directory](programs/README.md). Run `python3 -B -m unittest research.test_portfolio` to check them without creating a board or starting a run.

Use Python 3.12 or newer from the repository root. The offline CLI uses the standard library. Live staffing and delivery use the running local Codex app server and `uv` for the pinned WebSocket client in [sessions.py](../research/sessions.py). Dispatch names the [supervisor](skills/supervisor/SKILL.md) and [researcher](skills/researcher/SKILL.md) files in this checkout directly. To route manual invocations of installed skills here too, inspect `python3 -m research.wire`. Running it with `--apply` upgrades older routes and saves backups under the Codex home.

### Proof obligations

For a program with a proof register, use the [representation table](../programs/representation-complexity/OBLIGATIONS.md) format. Each row has a stable lowercase ID, a claim, standing, proposed inputs separated by comma and space (or —), scope, remaining test and one relative Markdown evidence link in programs or metrics. Cycles and missing inputs are errors. Use the optional `obligations` map in sprint.json for role defaults. A linked review defaults to the parent's published obligation or, while the parent is active, its role default. On handback name the actual obligation with `--obligation` if it differs. Include `--premises` for the model, quantifiers, witness, costs and assumptions, and `--gap` for the first unmet implication or precise scope boundary. These two fields are required for all registered programs, including reviews and null results. Completed work is evidence for reassessment. It never automatically discharges an obligation.

## Launch only on explicit authorization

1. Confirm main is current with its configured upstream origin/main. Verify capacity. Every supervisor and researcher uses **GPT-6.3-Astra with Max reasoning**, independently of the caller. Keep the initiating thread outside the roster. The harness leaves global settings unchanged.
2. Use `prepare` to reserve blank threads without sending prompts or starting a clock. It saves each ID under the ignored `.tasks/research/runs/` directory and can resume partial setup. For existing idle sessions supply a private roster such as `{"supervisor":"SESSION1","A":"SESSION2","CHECK":"SESSION3"}` with exactly the configured roles. One session belongs to one live roster. No private IDs or credentials in reports.
3. Execute the following commands with the chosen slugs and roster file. Run the foreground host once for the checkout. An existing host picks up additional runs automatically. A service manager may instead invoke `tick` every minute. Do not run the historical host.

```sh
python3 -m research prepare PROGRAM SPRINT RUN
python3 -m research launch PROGRAM SPRINT RUN .tasks/research/runs/RUN.json --notify
python3 -m research status RUN
python3 -m research serve
```

Launch fixes start, cutoff and review in UTC. The host uses elapsed quarter hours, with staffing, alignment and hourly review. The cutoff prompts handback only. There is one closeout slot, no recurring work after review and a 15-minute delivery grace for that slot. It skips missed slots. Restarting the host preserves the clock. Duplicate deliveries have one usable token. Check `slots RUN` for missed receipts. A silent queue gets a replacement token after five minutes. A running slot holds ordinary dispatch for up to 20 minutes. Closeout and cutoff take precedence. Resolve failed deliveries by verifying session state. Use `stop RUN REASON` as supervisor on an explicit stop. Stop disables dispatch and admissions immediately. Owners may preserve existing work.

Launch verifies the full roster before starting the clock. The host and supervisors recheck recipients before each `codex queue` delivery. Idle threads with drifted settings are corrected. Launch or delivery fails if the settings cannot be verified. Inspect the reported problem before retrying.

### Coordinator notifications

When launching runs from a coordinating Codex conversation, use `--notify` for each run by default unless the user asks for silence. This lets each supervisor send noteworthy results to that conversation. Supervisors filter before sending. Coordinators apply the same judgment to incoming notices and silently skip routine or duplicate messages, including across concurrent runs and resumed sessions.

**Relay a result only if it is particularly unexpected, particularly novel, or makes important progress toward the primary goal.** A counterexample that overturns the central premise of a promising approach can qualify. A ticket closing or a scheduled review passing does not by itself warrant a message. If nothing qualifies, stay silent.

For each relay, name the program and run. Explain in plain language what was expected or previously known, what the result changes and why that matters for the goal. State the scope, the strength of verification and the main remaining limitation. Give a short evidence reference. Distinguish a candidate from an independently checked result and avoid claiming priority without evidence. Combine related findings and follow up only when the conclusion or confidence changes materially.

Researchers still send handoffs to their supervisor. Keep every required handback, staffing check, audit, cutoff and closeout in the run's sessions and records. This rule replaces earlier instructions to forward each event to the coordinator, including in older briefs and scheduler prompts. Answer explicit user requests for status or details directly.

### Pausing one run

On the user's request, the supervisor or the initiating session registered with `--notify` can pause an accepting run now or at a specified time before the cutoff. Use whole seconds with a UTC offset. The run board applies the deadline even if the host is asleep.

```sh
python3 -m research pause RUN [--at TIME]
python3 -m research status RUN
```

At `pause_at`, new assignments, claims and scheduled prompts stop. Keep open tickets for later. Current owners may still renew their own claims, record checkpoints, publish and hand back. Their leases continue on wall time. Review freezes, pins and receipts stay on the same board. While paused, `remaining_at_pause` gives the seconds left to cutoff and review. The displayed pre-pause deadlines do not trigger closeout.

Only after the user asks to resume, use `python3 -m research resume-run RUN`. This retains the roster and shifts both deadlines by the actual time paused. Check the new deadlines with `status RUN`. If the single host exited for lack of active runs, start it once as at launch. Scheduled prompts continue at the next elapsed quarter hour without replaying a partial slot. The separate `ticket RUN resume` command only reads a researcher's recovery record.

### Early closeout

For an authorized early closeout, the supervisor or the initiating session registered with `--notify` can shorten an accepting run once.

```sh
python3 -m research wind-down RUN --cutoff TIME --review TIME [--keep-review ID ...]
```

Give both times as ISO 8601 timestamps with a UTC offset on quarter-hour slots measured from launch. The cutoff must be in the future and no later than the original cutoff. Closeout must follow the cutoff and precede the original review. The board immediately rejects new tickets. Repeat `--keep-review ID` for each open linked CHECK that may still start before the revised cutoff. All other open tickets are parked. Active owners keep their claims, checkpoints and review pins for handback. Check the effective deadlines and retained reviews with `status RUN`. The host picks up the new schedule without a restart.

## Issue, claim and recover

Use `python3 -m research list` to inspect all local runs. Each command uses CODEX_THREAD_ID or RESEARCHER_ID. Where unavailable, pass your own `--owner SESSION` before the subcommand. These identity checks prevent accidental routing errors in a trusted shared checkout. Everyone with filesystem access can read the private state.

The supervisor accepts the scheduled token, reads `ticket RUN list --all`, uses its current revision, and assigns an addressed question. A CHECK ticket additionally requires `--verifies PARENT` in the same run. For cross-team replication keep the receiving question local and cite the published source. Assign only when the recipient is ready. Check its first checkpoint. Use `receipt RUN TOKEN SUMMARY` after the action.

```sh
python3 -m research ticket RUN add ID --seen REVISION --family ROLE --description 'SHORT QUESTION' --question QUESTION --test TEST
python3 -m research assign RUN ID
python3 -m research ticket RUN show ID
python3 -m research ticket RUN claim ID
python3 -m research ticket RUN checkpoint ID EPOCH NOTE
python3 -m research ticket RUN resume
```

Claims last an hour. Checkpoint within 20 minutes, at meaningful steps and before publication. Resume is read-only. Reclaim an expired ticket with the original session, check the new epoch and resume from its handoff. To return unfinished work use `ticket RUN release ID EPOCH NOTE`. At cutoff open reservations are parked and new claims, tickets and reassignments stop. Existing owners may finish late. Checkpoints are private. Do not inspect another team's unpublished work for reuse.

## Independent review

Use a fresh CHECK session where possible. The supervisor puts only the mathematical claim and its scope in the question, with no verdict, proof, links or hints. Show and claim with the roster identity hide the parent, history and supervisor test until freeze. Before freezing use only those commands and public literature (`--source public`). Defer the broader startup reading in AGENTS.md. These are workflow safeguards in a trusted checkout. Record any previous knowledge honestly.

```sh
python3 -m research freeze RUN ID EPOCH --exposure "Prior exposure or none" --test "Competing explanation and independent falsification test"
python3 -m research ticket RUN show ID
python3 -m research pin RUN ID EPOCH FULL_COMMIT
```

Freeze and pin renew the lease and survive recovery. Each is immutable for this review. Both records become public with the handback. Omit private identifiers. After freeze obtain the exact revision from the supervisor. The default pin covers the linked parent's published ticket directory and its result record if present. For a historical proof use `--source REPO_PATH` with a path allowed in the brief's `review_sources` for the parent family. For the opening partition replication pin the historical proof separately this way. A review of that file conveys no verdict on the new parent's later findings. Inspect the pinned sources with `git show FULL_COMMIT:REPO_PATH`. Complete deferred reading after freeze. A revised claim needs a fresh review.

Use confirmed for the named claim under the stated assumptions, conditional for a remaining premise, mismatch for an inapplicable transfer and refuted for a demonstrated failure. Unavailable evidence may be returned as blocked or inconclusive after freeze. Describe the first failed premise, independent check, remaining limitations and any formal coverage. Never infer novelty from correctness.

## Publish immediately to main

Keep evidence under `programs/PROGRAM/sprints/SPRINT/runs/RUN/tickets/ID/` and supervisor reports under the sibling `runs/RUN/reports/`. Pass file names relative to the appropriate directory. Use stable simple names. Run applicable tests, including `node graph/github_math.cjs PATH` for math. Give one factual commit summary. Name all supporting files needed for replay at finish, including already published files.

```sh
python3 -m research publish RUN ID EPOCH "Record the first comparison" proof.md
python3 -m research finish RUN ID EPOCH --obligation witness --premises "Boolean, fixed tree, exact, one vector" --gap "Tree redesign remains open" --outcome candidate --subject geometry --prior "Paper and theorem, difference, priority open" --significance "External question addressed" --link uses=OTHER-RUN/OTHER-ID "Establish the restricted bound" proof.md check.py
python3 -m research report RUN "Compare the independent attempts" hour-02.md
```

Omit optional links when there is no dependency. Repeat `--link` for uses, extends, reproduces or challenges. Only a linked CHECK ticket can return confirmed. Other outcomes include candidate, conditional, mismatch, refuted, blocked, known and inconclusive. Record the exact scope, checks and limitations in the evidence. Pin older sources by path and SHA.

Publication takes a short checkout-wide lock, creates a temporary Git index, commits the named files plus generated records, pushes to main and verifies the remote before closing. Keep manual Git operations out of that critical section. No branches or separate worktrees. If delivery fails, inspect the error, fix connectivity and run `python3 -m research recover`. Every publisher first retries a pending delivery. If the remote or checkout diverged, inspect the private delivery journal and reconcile explicitly. Never force push. A search rebuild warning after verified delivery calls for `python3 -B graph/ontology.py build programs`, not another commit.

At launch, hourly and final reviews use a new dated report following the [decision template](REPORT.md). Include the pinned revision, scientific decisions by role, strongest claim, contrary evidence, prior art and attribution, replication status, transferred dependencies, remaining gaps, active owners by role and recommendation. Include actual late findings only. Keep immutable source paths and avoid editing another team's summaries. Status snapshots reflect the last publication. Use the local board for live status.

### Check Markdown rendering

Run `node graph/github_math.cjs` from the repository root to check all tracked Markdown, or pass individual paths for a quick check. The [checker](../graph/github_math.cjs) prints its results in the terminal and loads the renderer from `graph/research-tree.html`. The [Pages workflow](../.github/workflows/research-graph-pages.yml) also uses that file. Keep one-off HTML reports local.

The [reading copies](../graph/math/README.md) split large historical records for GitHub. Use `node graph/github_math.cjs --check-previews` to verify them and `--write-previews` to regenerate them after a source change. After staging file moves, run `node graph/github_math.cjs --check-links` to check relative Markdown links and images against tracked files. This check skips URLs and section anchors.

## Shared evidence and articles

After blind freezes, supervisors use `python3 -m research leads RUN` for cross-run candidate matches. Read the linked evidence before relying on it. The programs shard indexes published briefs, proof obligations, compact program notes, assignments, proof files, reports and results from origin/main. Proposed dependencies use `needs_input`. A ticket `addresses` its obligation. Neither edge is proof of completion. Rebuild the shard after corrections to reviewed sources, including historical metrics. Changed or missing source files mark a pinned review stale until reassessed. It refreshes after publication and can be rebuilt after pulling. The older graph remains searchable separately. Default search includes both local collections when available. Use [the academic index](../graph/knowledge/README.md) for the wider literature.

```sh
python3 -B graph/ontology.py search "common tree" --kind obligation --source programs
python3 -B graph/ontology.py search "representation conversion" --source programs
python3 -B graph/ontology.py search "representation conversion" --source all --semantic
python3 -B graph/ontology.py scholar find "representation conversion"
python3 -m research request RUN pdf arxiv:1907.03741
python3 -m research request RUN openalex doi:10.1000/example
python3 -m research requests
python3 -m research drain --limit 5
```

Only request actual public identifiers. Use pdf for indexed arXiv papers or openalex and s2 for references and citations. Any team can drain the shared queue. Drain serializes updates, coalesces identical jobs and attributes all requesters. It stops on throttling. Inspect failures and request again with `--refresh` to retry or update a completed item. Queries stay available on the last complete snapshots. A missing search match cannot establish novelty.

Run the isolated suite with `python3 -Bm unittest discover -s research -t .`. Tests use simulated sessions and temporary local Git remotes.
