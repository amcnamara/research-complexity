# Every large scheduled side admits the required tags

Use [the fixed unary clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) and the [original one-isolate product rule](https://github.com/amcnamara/research-complexity/blob/d7797b5d7c0f32a83450ee869a32e83fdced2ed0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original/local.md). Write $q$ for the number of states of the **outer** control, $c$ for the cell parameter and

```math
T(j)=2j+3+(j+2)^d,\qquad w(j)=T(j)+1,\qquad n=2c\,w(j)^2 .
```

**Claim.** For every $`j\ge2^q`$, one simple undirected graph of maximum degree three at this very order has $`n/2-b=c-1`$, where $b$ counts successes over the singleton choices on that graph. This includes rejecting and malformed indices. At any index with no genuine acceptance the minimum deficit might be smaller. The claim gives an attained value.

## The projected walk lengths

Keep the actual indexed joint instructions as edges from source to target, ignoring whether the scanned symbols enable them. Let $R_t$ be the subset of control states reachable after $t$ edges from the initial state. The same successor operation takes each subset to the next. Among the first $`2^q+1`$ subsets two agree. Consequently for some $`1\le P\le2^q`$ the subsets repeat every $P$ steps from time $2^q$ onward. A projected accepting walk of length $t$ exists exactly when the accepting halt belongs to $R_t$.

By the actual inner format, the nine-bit description with one state, one tape, three symbols and zero instruction rows accepts at time zero. Fix it, use all words of length $m$ and the empty deadline suffix. The resulting canonical numerals $`1f(e)f(x)`$ give $2^m$ consecutive indices since precisely their low $m$ bits vary. All pass, including words with leading zeros. Their first index tends to infinity. In particular choose a block of at least $P$ such indices starting above $2^q$.

For any $`j\ge2^q`$, this block contains an $i$ with $`i\equiv j\pmod P`$. Since $T$ is an integer polynomial, $`T(i)\equiv T(j)\pmod P`$. Both times are beyond the transient and the genuine accepting history at $i$ gives a projected accepting walk there. Hence the same accepting state belongs to $`R_{T(j)}`$. The argument uses every residue of the **indices**. Residues missing from the values of $T$ cause no problem.

For example consider a period-four constraint accepting only time residues in the image of $T$ modulo four. For even $d$ these are $`\{2,3\}`$. For odd $`d\ge3`$ they are $`\{0,2,3\}`$. Both omit residue $1$. The accepting indices 33532824 through 33532827 from the two-bit words already give the image in both cases. This tests a nontrivial period at the level of walk lengths. No phase test is installed in the machine.

The subset argument is elementary unary automata theory. Compare [To, v1, abstract](https://arxiv.org/pdf/0812.1291v1#page=1) on the stronger compact progression representation and its proof correction. Here the exponential subset bound suffices. The supervisor suggested applying periodicity to the consecutive blocks. The earlier [progression argument](https://github.com/amcnamara/research-complexity/blob/d7797b5d7c0f32a83450ee869a32e83fdced2ed0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original/result.md) used a single cycle and eight squares for general even orders. The present conclusion is restricted to the original scheduled orders.

## The actual deficit

Use one modular square with side $w(j)$. Give its first $T(j)$ rows the projected instructions and its last row the accepting stop. Use the original signs, digits, carries and cuts. Put blanks and zero head flags everywhere. A read or a forbidden boundary move is tested at a head. Copying and arrivals therefore work at every transition, and all state comparisons hold. Only the initial corner fails its head initialization. Even that product letter parses. The port test checks structure at destinations and requires the full letter rule only at the source, as detailed in the [local audit](https://github.com/amcnamara/research-complexity/blob/d7797b5d7c0f32a83450ee869a32e83fdced2ed0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original/local.md).

The square has $`2cw(j)^2-1`$ vertices and $`c(w(j)^2-1)`$ successful starts. The shortened corner has $c-1$ eligible positions, all silent. Add **one** isolated vertex. The guard passes, this isolate votes, and

```math
b=c(w(j)^2-1)+1,\qquad n-2b=2(c-1).
```

The construction preserves all edges across singleton tests. The projections need not be genuine runs. There is no extra branch and no assumption of a one-state guess loop.

[Schedule.lean](Schedule.lean) proves the eventual implication from arbitrary late accepted intervals of indices for any finite deterministic orbit. Instantiate its finite type by the control subsets. It also checks the final deficit equation. The frame block and graph interpretation are hand deductions. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported `propext`, `Classical.choice` and `Quot.sound` for `Scheduled.scheduled`, and `propext` and `Quot.sound` for `Scheduled.deficit`. Run from the repository root with the built dependencies at the indicated location

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-threshold
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/Schedule.lean"
```
