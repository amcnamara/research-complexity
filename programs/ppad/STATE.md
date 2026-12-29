# Starting evidence

The [problem statement](CONTROL.md) fixes the source, the two valid endpoint types and the promise. The route to P versus NP is a sufficient implication. No intractability theorem, completeness theorem for the promise, or priority claim is assumed. No run result is recorded here.

## Published comparisons and preprints

* [Liao, Sotiraki and Zampetakis, *On the Complexity of Low-Depth Total Search Problems*, v1, 8 December 2026, §3.2](https://arxiv.org/pdf/2612.13413v1#page=11). Theorems 3.6 and 3.11 distinguish polynomial-time permissive End-of-Line at each constant locality from PPAD-complete Exact-EOL at some fixed locality. External preprint. The latter result allows endpoints of different colours. Compare source validity and which outputs the reduction accepts before transporting any claim.
* [Göös et al., *Separations in Proof Complexity and TFNP*, JACM 2024](https://doi.org/10.1145/3663758), [v3, Theorem 3 and §3](https://arxiv.org/pdf/2205.02168v3). Published characterization via unary Nullstellensatz in the query model. Record degree, log size, and the price of reading a full pointer. The query model has a different input from the explicit wiring above.
* [Alekseev and Gaevoy, ITCS 2026](https://doi.org/10.4230/LIPIcs.ITCS.2026.8). Published intersection results for proof systems. A transfer needing two proof premises must provide both on the same formula.
* [Ghentiyala, Korten and Pitassi, *Power and Limitations of TFNP Hierarchies*, TR26-319, 4 November 2026](https://eccc.weizmann.ac.il/report/2026/319/download/). External preprint. Compare oracle inside a circuit with successive calls to a search oracle. [Hajiaghayi, 24 December 2026](https://aixiv.online/abs/2612.09935) reports collapse for nested PPAD. Only the abstract was inspected. Retrieve the [primary version](https://hexagonmath.org/2612.06984) and confirm witness consistency before using it. Treat this as a lead.

## Local evidence

1. [Switched count chain review](../guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md). The real mass lower bound permits arbitrary degree and support on the fixed Boolean cube. Extension variables are excluded. A solver may add intermediate gates.
2. [Communication review](../guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-eleven/review.md). The separation charges one valid label per term. A colour can identify many labels. Recheck every inequality after that merger.
3. [Pointer comparison](../guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-pointer-bits/decision.md) and [closeout](../guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/reports/2026-12-26-122058-closeout.md). The separate-bit saving is a proposed result with its own hypotheses. A bit of a successor at a specified vertex and a bit shared by all endpoints are different tasks.
4. [Redesign closeout](../structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/2026-12-28-043551-closeout.md). Test every proposed necessary statistic against an implementation that returns only the required answer.

The closest prior comparisons are starting points for the sprint. Recheck newer versions and distinguish a published theorem, a preprint, a repository review and a first derivation in every handback.
