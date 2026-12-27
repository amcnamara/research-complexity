# Independent review of the fixed sparse basis test

**Both inequalities confirmed.** This verdict concerns only [equation (1) in the published proof](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md) of `l2-windows` at `b4a855b667c831804812cc37fd76022e6a57308a`. It uses the binary field, one enable bit per column, and nonuniform deterministic circuits of binary AND and OR gates. Each physical gate costs one. Inputs, constants, wires, fan-out and depth are free. Required answers are exact.

| Claim for every $`1\le g\lt n`$ | Verdict | Reason |
|---|---|---|
| $`B(n,g)\le H(2M,g+1)`$ | Confirmed | One instance of the window problem answers both endpoint sets. |
| $`H(n,g+1)\le 2^g(n+1)^c(B(n,g)+1)`$ for one absolute $c$ | Confirmed | The surplus bound limits the number of tests for a missing target. Row completions concentrate even with adverse answers on unconstrained trials. The tree substitution preserves deficiency and the missed coordinate. |

**External inputs.** Neither conclusion needs an external theorem about circuit size, complexity classes, hosts or expanders. The proofs use elementary finite linear algebra, counting and probability. Samples specify a finite circuit for each fixed matrix, target and interval. The circuit must work simultaneously on all promised words. All copies are charged. There is no efficient uniform construction claim.

## Independence and first objection

I froze the test and exposure at 17:26:28 UTC on 27 December 2026. The [supervisor report linking the returned proof](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) identifies the parent. I resolved its published result at that report revision and pinned the full parent at 17:27:53 UTC. All ten files match their SHA-256 digests and the report revision. I read the proof by Git object at the pin.

This session previously checked historical search, GLOBAL, per-row edits, uniform hosts, weighted parallel producers, total Alice edits and one-bit products. I knew the two-address span extension, weight-layer and threshold ideas and may have seen related report summaries or commit subjects. I had not deliberately read the basis proof before the freeze. That prior work informed the concern about shared gates and unknown positions. The [second derivation and controls](independent.md) distinguish the frozen tests from ideas developed after disclosure.

The rival explanation was that the reduction would produce a redundant spanning set on the low side, too much deficiency or the wrong missed unit on the high side, or need $`n^{\Omega(g)}`$ guesses of the extra positions. Rank information alone can indeed be ambiguous. For columns $`(e_1,e_2,e_2,0)`$ and target $`e_1`$, the sets $`\{1,4\}`$ and $`\{2,3,4\}`$ have the same rank one and opposite answers. Even a basis of the relations after appending the target has rank one when restricted to either complementary set of original indices. The relations have free coefficients on the paired first and target columns, on the paired second and third, and on the fourth. Each complement sees only one parameter. The pinned proof tests how forms act on the target, so this collision does not defeat it.

## First inequality

Here $`m=2n`$, $`M=2m(2m-1)`$ and $`H(N,d)`$ maximizes the minimum target-membership size over the allowed data and windows of at most $d$ weights. The $`2m`$ trees each have $`2m-1`$ vertices. The prescribed matrix has $`2M`$ columns, dimension $`M\le2M+1`$, and the prescribed first-root unit is a valid target. Use the interval $`[M,M+g]`$, which fits since $`g\lt n\le M`$. Every basis spans that unit. Every designated negative misses it. Thus the minimum for this window bounds $`B(n,g)`$ from above with no extra gate, and is at most the maximum defining $H$.

## Second inequality, audit of the pinned proof

### From target membership to full row rank

Zero or unreachable targets are constant cases. For all other targets restrict coordinates to the total column span of dimension $R$. Any shorter interval can be included in one of length $`g+1`$. At bottom zero use $`[1,1+g]`$ and also require nonempty input. This fits even at $`g=n-1`$. Thus let the bottom be $`1\le a\le n-g`$ and put $`b=n-a-g`$. For an enabled set $X$ write $S$ for its span, $r$ for the rank and $`\nu=|X|-r`$.

**Surplus.** For $`1\le p\le\min(a,R)`$ the guard is true when $`p=a`$ or $`R\le p+g`$. Otherwise it asks for $`\nu\ge a-p`$. Every passing branch has $`r\le p+g`$. On a true word $`r\ge1`$ and the branch $`p=\min(a,r)`$ passes. A basis of the column relations loses exactly $`\nu`$ dimensions on restriction to the complement, since the kernel consists of relations supported by $X$. Thus dualize its complementary rank test at threshold

```math
k=n-R-a+p+1=b+g-(R-p)+1\le b .
```

The inequality uses $`R\ge p+g+1`$ in this branch. For $`k\le0`$ the guard is false. This includes any nontrivial branch at $`b=0`$. For positive $k$ the complementary interval is $`[b,b+g]`$. Exchanging every AND and OR and exchanging the constants computes the required complementary answer on positive wires. Induction over the gate order works with shared gates.

**Target.** For each $p$ the proof keeps lists of $p$ forms whose target evaluation vector is nonzero. For any true word of rank at least $p$, choose a $p$-dimensional subspace of $S$ containing the target. Independence on this subspace already ensures that evaluation condition. It occurs with probability at least $`\rho=147/512\gt9/32`$ for independent uniform draws. The first three factors of the binary independence product give $`21/64`$ and the sum of remaining losses is at most $`1/8`$. A union bound over $`2^n`$ words gives $`O(n+1)`$ lists per branch.

Keep the original list test and require independence also for every chosen modification $`f_i\mapsto f_i+f_i(\tau)\phi`$, where $`\phi(\tau)=0`$. A relation on a true span after modification evaluates to zero at the target, hence its modifier coefficient is zero. Independence persists. On a false span where the original forms are independent, exactly half the combinations have target value one, with distinct restrictions. A uniform modifier restricts uniformly to the dual of $S$, by extending a basis with the missing target. Matching one of those restrictions kills its combination in characteristic two. The probability is $`2^{p-1-r}\ge2^{-g-1}`$ after the guard. Hence $`O(2^g(n+1))`$ choices per list cover every such false word. Original dependence already causes rejection. The factor exponential in $g$ occurs just once.

**Ranks.** On an interval starting at $h$ every required positive threshold $p$ satisfies $`p\le h`$. Uniform row combinations restrict uniformly to the row span on that word. Taking $p$ of them followed by $`h-p`$ unrestricted random rows succeeds with probability at least $`\rho^2`$ when the rank is sufficient. The second stage has quotient dimension at least $`h-p`$. A dependency in the first rows persists whatever is appended. OR over $`O(n+1)`$ trials works by the union bound. Globally deficient matrices give zero. The resulting $`O(2^g(n+1)^4)`$ full rank problems have $h$ rows, where $h$ is $a$ or $b$ and $`1\le h\le n-g`$.

### Forcing the exact endpoints

Append $g$ spare zero columns, so $`N=n+g`$. Acceptance on the original bases suffices for every full rank word, by taking a basis inside the word. A deficient word of weight $w$ extends to a deficient top word using $`h+g-w\le g`$ spare bits. Monotonicity of the **combined** circuit on all $N$ wires therefore forces rejection at the original word with spares low. The spares may have nonzero entries after completion. The extension argument compares the two inputs to the same monotone circuit.

For each deficient rank $`0\le t\lt h`$ the parent uses $`O(N+1)`$ surjections onto dimension $`t+1`$. Extend each top span of rank $t$ by one dimension. A random linear map has probability at least $`\rho`$ of being injective on that extension, an event that implies surjectivity. The union bound over top words allows removal of all nonsurjections. Each original basis spans the image under every retained map. Each deficient top span has a map for its own rank that preserves it injectively.

For a fixed map put $`q=h-t-1`$ and append $q$ uniform rows. On a basis the restricted quotient has dimension $q$, so full rank is forced with probability at least $`\rho`$. On a top word preserved at rank $t$ the quotient has dimension $`q+g+1`$. The chance of failing to reach rank exactly $`h-1`$ is bounded by

```math
\sum_{i=0}^{q-1}2^{i-(q+g+1)}=(1-2^{-q})2^{-g-1}\le1/4.
```

This covers $`t=0`$, $`q=0`$ and $`h=1`$. On globally deficient trials zero is permissible because no input is a basis. On the other trials the two-set test below guarantees acceptance whenever full rank is reached on a basis and rejection whenever the specified top rank is reached.

The only quantities that need concentration are those two rank events. In units of $`1/128`$ the basis success probability exceeds $36$ and the negative failure probability is at most $32$. The pinned exponential-moment estimate follows since the centered indicator has absolute value at most one, mean zero, and $`\sum_{k\ge2}1/k!\lt1`$. With $`T=2^{17}(N+1)`$ independent trials the one-sided deviation probability for one unit is at most $`e^{-2(N+1)}`$. Even union over all $`2^N`$ words works separately per map. The forced yes fraction is at least $`35/128`$ on bases, while at most $`33/128`$ can be yes on the relevant negatives even under adverse answers. The threshold $`17/64=34/128`$ separates them. AND over maps and ranks preserves every basis and kills each deficient top word via its own good map. No independent behavior of circuit outputs is assumed.

### Eliminating the internal columns

Put a full rank trial into $`[I_h\mid A]`$ form by an invertible row change and a column permutation. Write $U$ for $`I_M+D`$, $S$ now for the absent identity indices and $T$ now for enabled extra columns. The weight offset from $h$ is $`|T|-|S|`$. Deleting the present identity pivots leaves $`A_{S,T}`$, hence deficiency $`|S|-\mathrm{rank}(A_{S,T})`$. Both $h$ and $`N-h`$ fit in $m$. No gate needs to compute absence.

In the programmed matrix each nonroot contributes one column. All root identities except $S$ are on and the only selected second columns at roots are $T$ at sinks. Thus the new weight is $`M+|T|-|S|`$. After eliminating present identities, order the remaining rows as retained internal vertices $J$ then sources $S$, and columns as $J$ then sinks $T$. The remaining block and its reduction are

```math
\begin{pmatrix}I+D_{J,J}&D_{J,T}\\[0pt] D_{S,J}&D_{S,T}\end{pmatrix}\space
\quad\longrightarrow\quad D_{S,T}+D_{S,J}(I+D_{J,J})^{-1}D_{J,T}=A_{S,T}.
```

The first block is triangular with diagonal ones in topological order. Its inverse is a finite geometric sum. With edge tails indexing rows the displayed entries count source-to-sink paths through $J$ modulo two. A pair admits precisely its own crossing edge, and its outgoing leaf survives exactly for a programmed one. This remains true under unequal halving. The deficiency is therefore unchanged. The index of any missed unit lies in $S$, and its lifted unit has zero internal coordinates. The same operations leave the corresponding unit in the reduced rows, so nonmembership survives.

Every deficiency-one span misses some standard unit. AND the $h$ copies that move each possible missed coordinate first, permuting the rows of $A$ **and** the associated identity wires. All copies must accept a basis and at least one must reject the designated top set. This pays for the unknown coordinate with positive wiring. Independently, [tracing a left annihilator](independent.md#trace-an-annihilator-from-the-sources) shows unique extension from the source values and preserves the first coordinate. The reversed adjacency fails the finite control.

### Total cost

Per full rank problem the parent has at most $h$ choices of rank, $`O(N+1)`$ maps per rank, $`O(N+1)`$ completions per map and at most $h$ copies of the fixed separator per completion. A threshold over the completions takes $`O((N+1)^2)`$ gates by the prefix recurrence in the [independent count](independent.md). The AND over copies, AND over maps and outer OR and AND gates fit the same total budget. Thus even separate copies everywhere cost at most

```math
O\!\left(2^g(n+1)^4(N+1)^4(B(n,g)+1)\right).
```

Since $`N\lt2n`$ and $`n\ge2`$, the constant is absorbed by one absolute increase of the exponent. No choice depends on the observed word. This proves the second claim for every allowed instance and hence for the maximum.

## Verification, comparison and limits

I replayed [the pinned finite checks](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/finite.py) with the matching `check.py`. The relevant totals were 525 modified lists, 382,515 guards, 296,749 completion trials and 256 tree cases. The seven declarations in [Bases.lean](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/Bases.lean) passed at trust zero with warnings as errors. They cover branch and guard arithmetic, modification implications under their linear hypotheses, the threshold implication given sample counts and monotonicity, and offsets given pivots. Axiom reports used only `propext`, `Classical.choice` and `Quot.sound`.

[The separate checks and replay instructions](independent.md#reproduction-and-scope) include 49,952 full tree comparisons, 20,674 completions, the window and form controls, and four additional Lean declarations. The second proof uses the first dependent row and a permanently disabled unit. The pinned proof stands with its original projections and permutations. The finite tests and local formalizations leave the general construction, sampling estimates, graph reduction and circuit cost as hand proofs.

For comparison, [Kardeş v1, Lemma 5.1, page 10](https://arxiv.org/pdf/2612.00464v1#page=10) obtains size $`n^{d+O(1)}(s+1)`$ for a monotone function of ordinary circuit size $s$ on $d$ layers, with specified outer answers. [CslibFrontier, SparseWindow, exists_sparseBand](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.html) controls a polynomial bound by width and distance to a tail. The [Beimel–Nir abstract](https://eprint.iacr.org/2026/2415) treats multislice formulas and real computation with different costs. I could not access the full [ECCC edition](https://eccc.weizmann.ac.il/report/2026/213/) in this check. The reviewed reduction concerns binary span inputs at arbitrary positions and leaves the size of the fixed separator as a factor. The earlier [global comparison reduction](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md) motivates the question and supplies no premise to either proof.

I searched the program, history and academic indexes for binary matroids, bases, span programs, monotone rank tests, consecutive Hamming layers and multislices. Some local and DOI vectors were stale. The academic snapshots covered S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026, arXiv changes through 25 December and selected updates of 26 December. Reference and citation checks under `arXiv:2612.00464` and `10.48550/arXiv.2612.00464` lacked a resolved S2AG record. There were five selected OpenAlex citing records. Other leads included corpus `292804809` with 44 references, `10.1145/3812798` and `10.5281/zenodo.25224352`. Edition matching and citation coverage are incomplete. Priority remains open.

**Scope and next decision.** The size of the best separator remains open. The two inequalities give no common polynomial exponent by themselves. A distinct next test is whether a monotone construction can combine the first dependence witnesses for arbitrary enabled subsets of the fixed matrix without being supplied a row ordering adapted to a chosen minor. This review gives no verdict on other results in the parent directory, the case $g=0$, subsequences, hosts, or lower bounds.
