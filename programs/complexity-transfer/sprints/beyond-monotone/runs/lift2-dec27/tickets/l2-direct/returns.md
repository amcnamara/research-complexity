# Which rank methods need linearly many intervals?

**ESCAPE · circuit.** Use the full closures, physical costs and $`K_a`$ of [the grouping proof](groups.md). Here $G$ can be any connected simple four-regular graph of order $v$ and expansion at least $`\alpha\gt0`$, with any fixed odd charge. Partition its vertices once into groups of at most $`v/2`$ vertices each. They can grow with $v$. Use the boundary strings realizable by coherent internal choices in each group, exactly as in the grouping proof. Write $D$ for the number of external incidences and $R$ for the sum of the affine dimensions of these lists. Then $`D\ge\alpha v`$ by summing the cuts. A crossing edge has two incidences, so there are $`D/2`$ such edges.

## Every score occurs, often on both sides

For a coherent global assignment, pin each incidence at its assigned bit and fix all internal edges. Permit **independently** a second value at any chosen external incidences, taking the whole product at a vertex. The original global assignment still fits. Every group boundary list is a coordinate subcube with dimension equal to the number freed there. Thus an increasing chain of legal positives attains every rank from zero through $D$.

Choose one crossing edge $f$ with slope one, all other slopes zero. Require address zero at its first end and one at its second, with zero demand elsewhere. These demands sum to one, so their sum with the public charge has even total and is the boundary of edge offsets. Solve for the offsets by summing demands up a spanning tree. Thus **one** Bob table word realizes these two constraints and is full elsewhere. Start with one tuple per vertex agreeing with these two pins and internal address zero. Release all other external incidences one by one. This gives an increasing chain under that same Bob word at ranks zero through $`D-2`$. All lists are nonempty. Components off the one active edge are idle. Even the vector of local ranks can match a positive example by making the two pins agree instead.

There is no scalar score decision on these ranks. If a method must additionally recover both signs of every boundary membership test on positives, at least $`D+1`$ different NOT words are needed. At each step some membership increases and its complement falls. With the NOT word fixed the remaining computation is monotone, and along an increasing chain the word can only decrease lexicographically by the first differing bit. This limitation alone would say little about a single decision output.

## An output count for a specific recursion

Consider instead the [explicit rank recursion](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#replace-a-negative-test-by-a-smaller-rank-problem). Permit arbitrary sharing and redesign of wires computing its returns. Suppose a selected consecutive interval begins at $u$ and has length $w$. At depth $h$ the method exposes one Boolean return per sequence of $h$ coordinate restrictions on different crossing edges, always using the **same original** interval selection. It suffices to expose one wire per unordered set, and any one designated end per edge. Only require the following return contract on original inputs of this interval.

* An empty restricted list forces zero. A restricted positive at rank $u$ returns one.
* For the stronger nonempty test below, require rejection on a restricted negative of rank at most $u$, and acceptance on a restricted positive at rank $`u+1`$ when the remaining width is at least two.

“Restricted positive” means the intersection still contains a common assignment. In the examples, “restricted negative” has opposite pins on a crossing edge, so the group equations of a single Bob cover witness it. The full recursion meets this contract by its lower and upper guards and correctness inside the remaining interval. This is a restriction on **which answers have to be available**, even if the implementation is different. It permits selecting the returns with the original interval flags.

Fix $`1\le h\le D/2`$ and $`w\ge h+2`$. If necessary intersect the interval with $`[0,D]`$ first. Every $h$-subset $S$ of the crossing edges specifies pins to zero at their designated ends. I claim that for size $s$,

```math
s+P+2\ge\binom{D/2}{h}.
\qquad (1)
```

Choose another such set $T$ and an edge $`f\in T\setminus S`$. Use a coherent assignment which is one on $f$ and zero elsewhere. Keep the $h$ designated incidences of $S$ fixed to zero and the designated incidence of $f$ fixed to one. Free any $u$ of the remaining incidences by the product construction. This fits since $`u\le D-h-1`$. Its score is $u$. The return for $S$ must be one by the preserved assignment, while $T$ empties a list at $f$. These are distinct functions even just on the original **legal positive** words. There are at most $`s+P+2`$ available wires including all inputs and constants. This proves (1). The test also applies if the implementation explicitly computes the negative tests with their chosen coordinate intersections but fuses all equivalent subcalls.

For $`w\ge h+3`$ empty lists can be avoided altogether. Keep the $S$ incidences fixed to zero, pin the **opposite** incidence of $f$ to one, and free the designated incidence of $f$ plus $u$ other incidences. This fits since $`u\le D-h-2`$. The starting score is $`u+1`$. The $S$ return accepts unchanged. The $T$ return sees nonempty lists, now with opposite pins, at rank at most $u$. These lists are subsets of the single-edge Bob example above. Both tests use only membership in the two closures before and after the relevant restrictions. Requiring a specified answer on a gap word would be a stronger assumption than needed here.

## Consequence for a fixed cap

At $`a=8`$ take $`h=9`$. Since $`D\ge\alpha v`$ the right side of (1) eventually exceeds $`P^8+P+2`$. Hence every interval for this explicit return method has length at most ten. For any fixed $`a\gt0`$ use $`h=\lfloor\max(1,a)\rfloor+1`$ instead. If one of at most $`2^k`$ consecutive intervals is selected by the $k$ NOT outputs, then eventually

```math
2^k\ge\frac{D+1}{h+1}\ge\frac{\alpha v}{h+1}.
\qquad (2)
```

Thus the method can save only $`O_{a,\alpha}(1)`$ NOTs, even on a subsequence. The conclusion includes the construction in the grouping proof. It does **not** lower-bound the cost of a different monotone circuit for a rank interval. That distinction is essential because the exposed answers may cost more than the one requested output.

The [SUPPORT omission argument](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/omissions.md) counts simultaneous responses for a particular vector configuration on Hamming layers. Here every partition on the stated host supplies the test, with one pin per crossing edge and original inputs inside the promise. The [REVERSE joint-cost comparison](https://github.com/amcnamara/research-complexity/blob/c8baaf23259b856a29b93f099421feed0055a27c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md) can expose a rank and decision network for arbitrary separators. That comparison alone does not supply the coordinate returns assumed here. The calculation is a restriction on one form of simulation. Priority and independent review are open.

## Verification

Run `python3 -B programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.py` from the repository root. The [finite checks](groups.py) passed 53,200 count identities and cost bounds, 13,824 ordered groupings, eleven ranks with both signs on the five-vertex complete graph using one Bob table, and 955,320 tests distinguishing the two returns. The small alphabet and degree cases check the inequalities only. The incidence tests use product restrictions so that each free coordinate contributes exactly one to dimension.

[Lean](Returns.lean) checks the guest identity, both numerical estimates under the displayed counting assumptions, the selector inequalities and the binomial lower count given the test values. Constructing the graphs and tests, the circuit logic and asymptotic comparisons remain hand proofs. Use Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the existing build. The five declarations reported only subsets of `propext`, `Classical.choice` and `Quot.sound`.

```sh
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/Returns.lean")
```
