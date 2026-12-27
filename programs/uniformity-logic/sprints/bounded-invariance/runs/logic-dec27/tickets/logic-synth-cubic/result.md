# What a cubic-logarithmic word can supply

**SYNTH · [proof obligation](../../../../../../OBLIGATIONS.md) · candidate for independent review.** A single immutable word with $`L(n)^3`$ bits and squared-logarithmic work corresponds exactly to **a fixed number of reusable short rows**. A fresh row at every step is a stronger allowance in the model. A separation of the resulting proof-length statements is open.

## Decision for PROOF

Use $`L(n)=\lceil\log_2(n+2)\rceil`$. With the [original costs and branches](https://github.com/amcnamara/research-complexity/blob/0680d819f24d71937e4f461a48c2f61a5ae88648/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-cubic/compiler.md#precise-costs) put $Q$ for two forward heads separated by at most $`L(m)^3`$, $C$ for one head with $bL(m)$ crossings per cut, and $R$ for arbitrary rereads. $O(K)$ asks for one unrestricted polynomial-time surjection $V$ onto TAUT. For each globally sound competitor $P$ in $K$ there must be a polynomial $`p_P`$ such that on **every** full proof $z$ some $y$ satisfies

```math
V(y)=P(z),\qquad |y|\le p_P(|z|+1).
```

The target is deterministic and equality is of exact strings. There is no algorithm promised for choosing $y$.

Set $`g(n)=L(n)^3`$. In $A(g)$ one nondeterministic recognizer answers absence on the supplied read-only word $x$, $`|x|\le g(n)`$. The tested machine does not get $n$. A bad run accepts at time $`s\le n`$ with at most $`cL(s)^2`$ visited cells per work tape, including origins and the terminal move. The recognizer is correct everywhere, with polynomial shortest accepting time per fixed machine and coefficient, uniformly over words at bounds where **every** word is good. $J(g)$ instead recognizes that joint statement at unary $n$. $`N_j`$ is the blank version without a supplied word, using $`cL(s)^j`$ cells, and $`N_\infty`$ drops the space test.

The [full comparison and proofs](comparison.md) give

```math
\begin{aligned}
\mathrm{Opt}(\mathrm{TAUT}) &\iff N_\infty \Longrightarrow N_3
       \iff S_N(C)\iff S_N(Q),\\[0pt]
N_3 &\Longrightarrow O(C)\iff O(C\cup Q)\Longrightarrow O(Q)\Longrightarrow A(g),\\[0pt]
N_3 &\Longrightarrow J(g)\Longrightarrow A(g)\Longrightarrow N_2.
\end{aligned}
```

$`S_N`$ is short nondeterministic recognition of joint finite soundness on all descriptions through a unary horizon. The unrestricted endpoint is [Chen–Flum, Theorem 8(2)](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=7). Part (1) uses deterministic inspection for p-optimality. Neither yields a deterministic proof writer from short accepting runs.

**The missing operations can be stated on one fixed forward machine model.** With the same squared work, let the tested machine read one stream in order. A fixed external predicate determines admissibility. Recognize absence pointwise, fast at clean bounds, or jointly over all admissible streams through the bound. Equivalently for the pointwise column, require short proofs in one system for the [same padded language](interface.md#quantifiers) on the values of globally valid logarithmic-work forward generators.

| Admissible stream | Pointwise | Joint |
|---|---|---|
| Adjacent pairs from any fixed number of distinct short rows | $A(g)$ | $J(g)$ |
| Unrestricted short rows with fixed matching between adjacent blocks | $O(Q)$ | $`N_3`$ |
| Transcript agreeing on all visits of a logarithmically crossing walk | $O(C)$ | $`N_3`$ |
| Adjacent rows of polynomial width in the square format | $`O(R)\iff\mathrm{Opt}(Z)`$ | $`N_\infty`$ |

* **Allow updates.** In each block permit just one predetermined column to change, cycling through the row. Allowing this for only a bounded number of sweeps gives the first row. Allowing it during the first $`\lfloor t^{1/d}\rfloor`$ of $t$ blocks for any fixed positive integer $d$ already gives the second. This isolates the missing extension from $A(g)$ to $O(Q)$ and from $J(g)$ to $`N_3`$.
* **Change the consistency test.** The length converse from $Q$ to $C$ asks to move pointwise recognition from the short matching to the walk. Equality of the joint criteria leaves this open.
* **Quantify over all words.** Pointwise correctness covers individual good words even at mixed bounds. It gives no polynomial procedure for conjoining a superpolynomial number of certificates. This work also does not order $J(g)$ against $O(Q)$ or $O(C)$.

[One-sided representations](https://github.com/amcnamara/research-complexity/blob/90abfb181bc76e009188dbe6e6b5b4f8da8e0b75/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-onesided/record.md) can preserve a selected tautology while other representations make their producer unsound. The global promise on competitors is essential even for the length version. [Receiving prediction, decision on that route and pending uptake here](sources.md#receiving-question).

## Evidence and limits

1. [Forward interface](interface.md) gives a single pass construction of the reflected formula, with fixed slots per input position and one real step counter. [Deterministic version](comparison.md#deterministic-writers-are-a-separate-assertion) characterizes writers by deterministic pointwise time at clean bounds.
2. [Lists and raw queries](rows.md) give both simulations including repeated traversal, mixed bounds, empty words, scale coding and exact clocks. A fixed number of rows allows exponentially many schedules.
3. [Sweeps and cuts](cuts.md) prove the single-bit restriction and a limit on literal generation. With at most $s$ seed bits, $B$ bits of mutable state at each cut and $d$ independently prescribable shared rows of width $w$, a sound covering emitter must satisfy $`s+dB\ge dw`$. An out-and-back walk already requires $`s+B\ge h-1`$ at $2h$ steps. These inequalities concern emitting every admissible stream in order. They do not lower-bound proof lengths or exclude a direct test for errors.
4. [Sources and priority limits](sources.md) identify the parent arguments and external comparisons. The restricted equivalences are candidate deductions. Independent review should test the slot-to-clause layout, the timing on untrusted descriptions and the direction of the grouped simulation at a mixed bound.

From this directory run `python3 -B slots.py`, `python3 -B dictionary.py`, `python3 -B cuts.py` and `python3 -B horizons.py`. They passed 27,216 schedule cases, 262,164 streams, 24,772 row splices, 21,845 walk splices, 502 delayed stops and 40,960 through-bound comparisons, among other finite checks. The [horizon checks](horizons.py) use arithmetic image sets, including points just before and after a failure. No large tableau is materialized.

From the repository's `lean` directory use Lean 4.19.0 with `--trust=0 -DwarningAsError=true -j1` and each file path. All three passed. The axiom reports were as follows.

| Evidence | Checked | Axioms |
|---|---|---|
| [Slots.lean](Slots.lean) | Real runs iff fixed position blocks given legal steps decreasing fuel | `propext`, `Classical.choice`, `Quot.sound` |
| [Groups.lean](Groups.lean) | Joint cover, safety and speed implications, finite maximum before first failure | None for the first three. The same three as above for the maximum |
| [Cuts.lean](Cuts.lean) | Injection and integer estimate under splice and count hypotheses, single-coordinate sweep and recovery | Same three for counting. Only `propext` and `Quot.sound` for sweeps |

The machine encodings, compiler, resource bounds and proof-system implications are hand arguments. The [proof obligation](../../../../../../OBLIGATIONS.md) remains open. A distinct follow-up is to test pointwise recognition for $`b(t)=\min(t,L(t)^4)`$ cyclic update opportunities. The cut bound already excludes a general literal generator from one cubic word there. A positive result could use the particular error predicate without reproducing every stream.
