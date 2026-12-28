# Checks for the scheduled two-vote slice

[Result and cost](result.md) · [Integer lemma](separation.md) · [Executable controls](boundaries.py)

## What fixed residues can and cannot force

The initial prediction was that a fixed congruence would fail to isolate queries because legal time-zero descriptions admit arbitrary input bits. It does fail, even though a long deadline gives exact isolation by a different argument.

Use the immediate accepting table $`e_0=u(1)u(1)u(3)u(0)`$ in the [original machine syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md). Here $`u(r)=1^r0`$. Its description length is nine. For any $m$, take **all** input words of length $m$ and deadline exponent zero. These are accepted without a move and give $2^m$ consecutive indices of binary length $`21+2m`$. Leading zeros in the input are permitted. Even the case $m=0$ is well formed.

Given a modulus $`M\ge1`$ and a target index $j$ of binary length $`L\ge22+2m`$ where $`2^m\ge M`$, take accepted $i,z$ from that shorter interval with $`i\equiv j`$ and $`z\equiv-2\pmod M`$. Then

```math
w(i)^2+w(z)^2\equiv w(i)^2+2w(z)^2\equiv w(j)^2\pmod M.
```

The original polynomial has $`w(-2)=0`$. Both congruences use only actual accepted summands, including the repeated one. This defeats any exclusion using just that modulus or any fixed finite collection by taking a common multiple. The statement also applies to growing $M$ in the displayed range. It does not supply an equality of integers. In particular it does not treat a target's entire long deadline as a small modulus.

For an odd target index, reduction modulo four forces exactly one odd summand index among two or three, since $`w(i)^2\equiv i\bmod 2`$ and a square is zero or one modulo four. Every even index has deadline exponent zero and odd binary length, because any nonempty deadline ends in one. Odd indices can have exponent zero too. The [rounding argument](result.md) uses the actual three marks on **every** summand. It never applies the target's long suffix to a competitor.

## All-times control

Take the rejecting description $`u(2)u(1)u(3)u(0)`$ and the empty inner word. At deadline exponent zero its height $j+1$ is 8,386,233, which is three modulo five. Appending $a$ ones multiplies that height by $2^a$. At $`a\equiv3\pmod4`$ this gives $`5\mid j+2`$, hence $`5\mid w(j)`$. Such deadlines can exceed the threshold in the result. For $`v=w(j)/5`$,

```math
w(j)^2=(3v)^2+(4v)^2 .
```

If every positive side is available, these two squares do give a deficit-two graph at that same order, alongside the easy exact single square. For the actual CLOCK set on the protected slice the two sides cannot both be accepted. Thus a rule about squares alone would miss the effect of the syntax. This control plays no role in the reduction.

## Scope of verification

The integer parameters of [Frames.lean](Frames.lean) allow all binary payloads. To match `fromDigits` let the machine and input payloads have respective lengths $e,m$ and unsigned values $E,M$ (empty value zero). Let $o$ count leading pad zeros, $a$ the actual deadline exponent, $h$ the height and $A$ the height with everything after the machine frame filled by ones. Binary concatenation gives

```math
L=o+2e+2+2m+1+a,\qquad A+(2^{e+1}-1-E)2^{2m+1+a}=2^{L-o},
```

```math
h+(2^{m+1}-1-M)2^a=A,\qquad E\lt2^e,\qquad M\lt2^m .
```

Indeed the integer value of the prefix through the machine frame is $`2^{2e+2}-2^{e+1}+E`$. The input frame has value $`2^{2m+1}-2^{m+1}+M`$. The final string of $a$ ones and the extra unit in $h$ together supply $2^a$. These identities are the interface between binary syntax and the checked natural-number argument.

`Deadline.fromDigits` derives the bounds and grid memberships from these equations and positivity. `Deadline.protectedArea` uses the target frame at offset zero and the deadline bound. It selects the empty interval, proves that no rounded endpoint equals the target, and applies [the separation lemma](Isolation.lean) to two and three smaller frames. For two, use any duplicate as the third frame when choosing the interval and then omit that term. The formal interface assumes `FermatLastTheoremFor (k+1)` with $k+1=2d$. The mathematical input is the classical theorem as described in [the integer proof](separation.md). No additional Lean axiom is declared. The interpretation of the fields, index monotonicity, graph compilation, small-deficit law and complexity reduction are outside this formalization.

Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report `propext` and `Quot.sound` for `fromDigits`, with `Classical.choice` also present for `protectedArea`, `isolate` and `margins`. To check from the repository root with built dependencies at the given location use

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums
python3 -B "$d/boundaries.py"
node graph/github_math.cjs "$d"/*.md
cd lean
build=$(mktemp -d)
export LEAN_PATH="$build:$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" -o "$build/Isolation.olean" "../$d/Isolation.lean"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/Frames.lean"
```

[The finite replay](boundaries.py) imports the hash-pinned [CLOCK controls](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/controls.py). It checked 155 immediate acceptances, an empty inner word taking the sole allowed step, a dead start, a malformed empty outer word, both sum arities for moduli one through 256 and twelve all-times identities. At sample exponents 2, 3, 7 and 19 it tested all four rounding cases at one eligible interval, including marks at $t$ and $2G+1$. A separate length-only control places one mark in each of the first nine intervals using admissible shapes of immediate-acceptance frames. It leaves only the tenth free. This checks the pigeonhole argument, without claiming that those shapes solve an area equation. Even at $d=2$ and $t_0=23$ the sufficient total length is 27,457,112,354 bits. The test represents such lengths by integers and does not allocate those words or enumerate large powers.

## Relation to earlier work

* The [shortfall calculation](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md) is essential. It also gave a shifted-size reduction. Here both queries use the identical order. The [other schedule](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/tolerance.md) added legal sides, and the [headless construction](https://github.com/amcnamara/research-complexity/blob/d7797b5d7c0f32a83450ee869a32e83fdced2ed0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original/result.md) allowed enough failed votes to lose whole corner tails. Neither is an input to this isolation proof.
* The [clock review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) checks precisely the universal time layout under the compiler premise. The [one-isolate review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) concerns the underlying compiler. Neither independently reviews the new two-vote result.
* [Wiles, Theorem 0.5](https://metaphor.ethz.ch/x/2026/hs/401-3005-00L/texts/wiles_1995_paper.pdf#page=7) excludes two positive leading powers as specified in the [proof](separation.md). It says nothing here about three terms with polynomial corrections. [Bell, Hare and Shallit, v1, Theorem 1.1](https://arxiv.org/pdf/1710.08353v1#page=2) characterize asymptotic additive bases among automatic sets. This question fixes the summand count, the target family and the accepted set, without assuming that set is automatic.

**Priority open.** I checked published prior tickets and the shared lexical and semantic index for scheduled sides, sums of accepted areas, clock prefixes and repeated square contributions. The history shard reported staleness. The academic graph covered S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25, and Crossref to arXiv of 2026-07. Searches included equal sums of like powers, restricted binary digits, sparse sets and additive bases. Both directions of citation search for the two Annals DOIs lacked corpus matches. For arXiv 1710.08353 there were eight S2AG citation leads and no S2AG references. The journal DOI 10.1090/bproc/37 had Crossref leads but no S2AG match. I used the preprint numbering and did not establish complete edition or priority coverage.

**Next independent test.** Check the arithmetic translation of a frame with empty input and no deadline, the ceiling at the machine delimiter, the sign of the lower-order contribution in the three-term case and whether the exact small-deficit law excludes every spurious graph at this order. The general short-deadline question remains separate.
