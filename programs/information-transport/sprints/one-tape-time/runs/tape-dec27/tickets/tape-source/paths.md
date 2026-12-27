# What the deadline means for machines and coins

Use the [source construction and bounds (1)–(2)](source.md). Fix the same $I$, $D$ and $L$ throughout a comparison, and put $`\varepsilon=2^{-128D}`$. The main substitution is $`D=n`$ and $`L=L_0`$, the inclusive deadline in [Khanukov v1.0.1](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Distribution.lean). All machine sizes below count actual finite-control states at the length under discussion.

## Soundness up to the deadline suffices

**Derived in [Deadline.lean](Deadline.lean).** A local machine $M$ with $`q\le N`$ states now needs only $`F_M(L)\subseteq Y`$. There can be false accepts later. For the proof, replace each state by a pair consisting of the old state and the step count in $`0,\ldots,L`$. Start at count zero. Copy the old step while increasing the count by exactly one and keep the old final predicate. There is no step beyond $L$.

Projection of every finite accepting path gives a path of $M$ by time $L$. Conversely each such path lifts with no change in time. The new all-time language at this length is exactly $`F_M(L)`$. By (1), $`4096L\le N^2`$ and the new state count satisfies $`q(L+1)\le N^3`$. The clock is part of the auxiliary finite control charged in (2). No clock is supplied to the original machine. Therefore

```math
\Pr_{y\ \mathrm{uniform\ on}\ I}\big[y\in F_M(L)\big]\le\varepsilon .
\qquad (3)
```

The same hand argument works for a schedule of local relations fixed by time before input, with up to $N$ labels per time. Use the corresponding relation on each layer. A hidden history on which future choices depend needs its own accounting.

## One table and several machines

For any preselected family of $h$ eligible machines the union of fast sets has fraction at most $`h\varepsilon`$ in $I$. Thus $`h\lt 2^{128D}`$ guarantees a common table outside all of them. If machine $i$ is complete on $I$, this table requires more than $L$ steps on every accepting run of that machine. For different admissible budgets one can sum the separate error bounds, because the image is fixed first.

This also yields a limited uniformity statement across lengths. Along any admissible schedule, number the countably many fixed finite machines once. At length $N$, retain the eligible machines among the first $N$ descriptions. A common table exists for this finite collection. Any sequence so chosen eventually works for each fixed machine at the lengths where it qualifies. The selection uses semantic eligibility and an existence argument. It gives no polynomial time for printing that sequence.

**Counterexample in [Scanner.lean](Scanner.lean).** For any one $`x\in Y`$ fix a partial deterministic scanner for $x$ at the given length. A state remembers the number of completed pairs. Work cell zero remembers parity. A matching input bit advances the input, toggles parity and increments the pair count precisely on the second bit. A mismatch has no step. The full pair count is final. On length $N$ the machine accepts exactly $x$ and does so in $N$ steps with $`N/2+1\le N`$ states. The lower threshold gives $`N\le L_0`$ already from $`n\ge8`$ and $`\lfloor\log S\rfloor\ge16`$. Thus each $`x\in I`$ is fast for some sound machine. Two distinct image points give disjoint nonempty fast seed sets. All these machines together cover $I$.

The change of quantifiers is essential. These scanners depend on the word and length and need only soundness. They do not establish the analogous assertion for machines complete on all YES inputs or for one fixed uniform machine across lengths.

**Sharp scale at a linear deadline.** At $`L=N`$, set $`D=\lfloor b/4096\rfloor`$. Then (3) and the scanner give

```math
2^{-2KP}\le |I|^{-1}\le
\max_{M:\ q\le N,\ F_M(N)\subseteq Y}
\Pr_I[F_M(N)]\le 2^{-128\lfloor b/4096\rfloor}.
```

Here $`n\lt2P`$ and $`|I|\le2^{nK}`$. The negative log of the worst fast mass is thus $`\Theta(KP)`$ for this source. This matching scale concerns the linear deadline. The scanner alone does not show tightness at $`L_0`$.

## Where to put the random choices

**Local fresh coins.** At each visible local configuration allow exactly the transitions of positive conditional probability. Suppose every finite path of that relation up to $L$ has positive probability on its input, as happens with fresh independent finite coins and a local transition rule. Then zero probability of accepting each NO word by $L$ makes the whole relation deadline-sound. Apply (3) once. For all but an $`\varepsilon`$ fraction of the distinct donor tables there is **no** fast accepting choice of supported coins. If the machine eventually accepts each YES with probability at least $`p\gt0`$, then on these tables it accepts after $L$ with probability at least $p$. Counting nontermination as infinite running time, its expected time on each such table is at least $`p(L+1)`$. Rejection may occur immediately. Even positive completeness on every donor by time $L$ is impossible.

**External choice.** Suppose instead an input-independent draw $R$ selects an entire eligible machine or time schedule, with zero false acceptance probability per NO input. There are only finitely many NO words at length $N$. Outside a null set of draws none can be accepted by $L$. This argument presumes deterministic schedules or that the chosen component's supported accepting paths have positive probability. With $`p_y`$ the overall probability of acceptance by $L$, averaging gives

```math
\mathbb E_{y\in I}p_y\le\varepsilon,\qquad
\Pr_{y\in I}[p_y\ge\alpha]\le\varepsilon/\alpha\quad(0\lt\alpha\le1).
```

There need be no table free of fast choices. Draw the singleton scanner for a uniform element of $I$. Every table in $I$ has a fast choice with probability $`1/|I|`$. The chosen description is external advice. Merging its transitions without retaining that choice would mix different scanners. For example, the bitwise union for the all-zero and all-one tables allows every word, violating soundness. Both constants are in $I$ by constant polynomials. This example has no completeness promise and tests the support inference alone.

**Individual paths.** Even full eventual one-sided completeness does not prohibit an early acceptance on a particular exceptional input. Given a complete sound machine with spare states, add a fixed positive chance of the fast all-zero check and otherwise run the original machine. A local test needs only constant control and the end marker. The example presumes no fixed short bound on the other branch. Likewise an immediate rejecting branch can be added to an exact machine while retaining half completeness. A two-sided error bound or one-sided error permitting false acceptance cannot imply path soundness. An initial positive chance of unconditional acceptance already defeats the support step.

[Thistlethwaite, Corollary 3 and its proof](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L65-L74) compares the time for half completeness with all-time soundness. The [proof fixes a coin string](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L248). Its machine uses a different tape and alphabet convention and its circuits lack primitive constants. We use no threshold translation or rank premise from that work. Statement (3) is a deduction in Khanukov's model. A nondeterministic circuit guess is already allowed by the relation, so no extra deterministic update cost has been proved.

## Formal coverage

After [the dependency replay](source.md#replay), use a scratch directory containing copies of the three local Lean files and the upstream directory on `LEAN_PATH` alongside the pinned mathlib dependencies. Put the scratch directory first on that path. Within it use Lean 4.19.0 to run

```sh
for module in SourceTail Deadline Scanner
do
  lean -t0 -j2 -DwarningAsError=true -o "$module.olean" "$module.lean" || exit 1
done
```

`Transport.untime`, `timeRun` and `clockWidth` prove the clock simulation, `deadlineSource` proves (3) for a time-independent local relation, and `atPublishedLimit` specializes it at $`L_0`$. `scanSelf`, `scanOnly`, `linearFits` and `noCommonWord` prove the fixed-length counterexample. On replay `#print axioms` reports `propext` and `Quot.sound` for `untime`, `timeRun` and `scanSelf`, with `Classical.choice` additionally for the remaining declarations. The across-length, probability, time-indexed and asymptotic arguments here are by hand.
