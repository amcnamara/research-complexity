# Proof Analysis Search

[Uniformity, Logic and Computational Self-Reference](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Proposed transfer](TRANSFER.md) · [Team and clock](../../../../harness/programs/uniformity-logic/sprints/proof-analysis-search/sprint.json)

**Proposed reserve run `proof-search-dec31`.** Four hours from explicit launch. Five authors, one independent reviewer and one supervisor. Use fresh capacity only. Preserve the two geometry teams, their deadlines and their review queues. No dependency on either sprint, a geometric compiler or a computational hardness assumption.

## Can a supplied proof reveal enough of a satisfying assignment to recurse?

Look for a uniform algorithm on one NP-hard **image** of proof analysis. The input is a normalized CNF $F$ with clauses of at most three literals and $n$ variables. A fixed deterministic polynomial-time reduction $R$ prints a CNF $`\varphi`$, a proof $`\pi`$ in a fixed system of a Resolution size lower bound for $`\varphi`$, and a unary size parameter. Verify the actual output convention of the chosen reduction. The analyzer can inspect both the original formula and the printed reduction.

**Primary target.** In deterministic polynomial time on every input, output at most $`n^b`$ partial assignments of the source variables for fixed $b$, each leaving at most $`\lfloor\sqrt n\rfloor`$ variables unset, for all sufficiently large sizes. On every satisfiable input at least one must extend to a satisfying assignment. No advice, promise oracle, free proof search or retrospective choice of a good candidate. A different distribution of residual sizes is allowed under [budget (1)](TRANSFER.md).

This target would decide 3-SAT in polynomial time. It is deliberately as ambitious as the original [goal](../../../../GOAL.md). Seek a decisive failure of the proposed extraction argument in parallel. A negative result about one proof format, a short proof or a restricted analyzer cannot separate P from NP. A reduction to a different problem earns further attention only with a proved new algorithmic step or an explicit obstruction covering the proposed route.

## Source comparison required at entry

| Input | Use and boundary |
|---|---|
| [Arteche, Atserias, de Rezende and Khaniki, The Proof Analysis Problem](https://narteche.github.io/files/papers/PAP_june2026.pdf) | Identify the Resolution extraction argument and the Extended Frege hardness result. Write down the precise size regime of the former before trying to move it. |
| [The Proof Analysis Problem for Constant-Depth Frege, Theorems 1.1, 8.4 and 8.5](https://arxiv.org/pdf/2611.08305) | The extraction algorithm acts on Resolution proofs. Its threshold-circuit implementation gives no automatic license to feed it threshold-Frege proofs. Track the quasipolynomial reduction cost in Theorem 8.5. |
| [Resolution Lower Bounds versus the Weak Pigeonhole Principle, Corollaries 6.8 and 6.9](https://arxiv.org/pdf/2612.22676#page=52) | The preprint reports polynomial-time hardness at a fixed threshold-Frege depth. Reconstruct the particular reduction and all printed parameters. Do not import the separate conditional statement for ordinary constant-depth Frege. |

The supervisor checks newer versions, independent critiques and competing constructions before allocating the second half. Record exact versions, theorem numbers, hypotheses, unresolved dependencies and attribution. Literature discovery alone earns no positive result. The opening [transfer](TRANSFER.md) is independent of these papers.

## Opening assignments

Register `ps-transfer` first and link `ps-check` with `--verifies ps-transfer`. Keep proof inspection, the extraction algorithm and the strongest adverse family in separate hands.

| Seat | Dashboard question | First decision |
|---|---|---|
| 1 · PRINT | Can the hard image be generated and regenerated in polynomial time? | `ps-print` · Pin one exact source construction. Trace the selector, auxiliary instance, proof alphabet, substitutions, unary parameter and bit costs. Identify which proof lines actually vary with $F$ and which claims depend on external results. |
| 2 · EXTRACT | Which part of the Resolution extractor survives on this particular proof image? | `ps-extract` · Attempt to recover a list of source restrictions from threshold lines. Prove extension of a genuine witness on every satisfiable source or isolate the first failed inference on a legal print. |
| 3 · ATTACK | Can the proof be generated while ignoring all information an extractor would need? | `ps-attack` · Attack the proposed observation after allowing all charged source-dependent decoding. Test independent unsatisfiable auxiliary branches and adversarial renamings. Specify exactly which analyzers any collision excludes. |
| 4 · SCOUT | Is a different new paper closer to a decision algorithm under the same clock? | `ps-scout` · Independently examine recent work outside geometric complexity and the three opening papers. Admit at most one alternative with a primary theorem, exact reduction to the original decision, and a concrete test of its missing step. Otherwise return a documented negative comparison. |
| 5 · TRANSFER | What amount of progress in one invocation makes recursion polynomial? | `ps-transfer` · Own [the budget and control](TRANSFER.md). Try an amortized bound for the actual lists, including duplicates, reprinting and all negative instances. Charge source variables left undecided after decoding. |
| 6 · CHECK | Do the recursion and information statements hold with the stated quantifiers? | `ps-check` · Return separate verdicts. Preserve independent review of any later extractor or alternative. |

## Statement for CHECK

Before the independent [freeze](../../../../harness/README.md#independent-review) send only the dashboard question and the following statement.

> A normalized CNF has clauses of at most three literals, no duplicates or tautologies, and consecutively indexed variables. Restrictions are normalized again. Fix any deterministic polynomial-time preprocessor $R$. An analyzer sees the formula $F$ and $`R(F)`$, runs in polynomial time on every such input and lists source partial assignments. On satisfiable inputs at least one extends to a solution. Each list on sufficiently large satisfiable inputs must leave $`m_i\lt n`$ variables unset per candidate with $`\sum_i(m_i+1)^c\le(n+1)^c`$ for one fixed positive integer $c$, where $n$ is the number of variables. Is existence of such an analyzer equivalent to P = NP for each fixed $R$?
>
> Is a bound of $`n^b`$ candidates with $`m_i\le\lfloor\sqrt n\rfloor`$ for fixed positive integer $b$ sufficient? On the family fixing each variable by a unit clause, if at most $`2^h`$ distinct final source lists ever occur, each with at most $`n^b`$ candidates leaving at most $r$ variables unset, must universal success imply $`h+b\log_2 n+r\ge n`$?

After exposure and test freeze send only the full pre-launch revision on main and [TRANSFER.md](TRANSFER.md) as the registered `--source`. Pin before evaluation. The first review excludes the literature claims, any extractor and any class conclusion from new work.

## Four hours from launch

At hour one compare the exact reduction and the independent lead. Reject routes that hide an oracle, replace a polynomial print by a quasipolynomial one or reuse a theorem on the wrong proof system. At hour two select **one** live algorithmic route or document the decisive failure. Protect promising proofs through review. Before hour three seek a published result for a separate frozen test. At hour three end admissions, new claims and reassignments. At hour four record **Algorithm**, **Specific obstruction** or **Open** with scope, novelty assessment, independent checks and the first unresolved step. No automatic extension or reactivation of another run.

Use the [workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Prefer Lean for the decisive lemma. Report each verified main handback once. Keep private rosters local. This brief starts no run.
