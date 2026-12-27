# At logarithmic degree, exact sizes encode unary NP on bit lengths

**Candidate for symmetry and clock.** Both translations are effective. The prescribed-size inspector has the stated time equivalence. The existence of either deterministic algorithm remains open here.

## Statement

For a positive integer $n$ write $`k=\lceil\log_2(n+1)\rceil`$. Let $`A_\theta(n)`$ mean that one labelled simple undirected graph on exactly $n$ vertices of maximum degree at most $k$ has at least $k$ true and $k$ false choices of the first singleton for $\theta$. This is ordinary two-variable first-order logic with equality, adjacency and the singleton. Labels are invisible. Set $`A_\theta(0)`$ false.

Up to a computable finite prefix, the possible sets of successful sizes are exactly

```math
 \bigcup_{\substack{k\ge1\\[0pt]1^k\in L}}
 \{2^{k-1},\ldots,2^k-1\},\qquad L\subseteq\{1\}^*,\quad L\in\mathrm{NP}.
```

The equality is modulo finite prefixes of **sets of sizes**, with an effective cutoff in each construction. It does not allow arbitrary prescribed answers at small sizes. Size one can never succeed. The isolated-start test already splits the three-bit block between sizes four and six.

| Translation | Description fixed before the size | What holds beyond the computed cutoff |
| --- | --- | --- |
| Sentence to machine | A clocked nondeterministic machine for the first size of each block | Its answer on $`1^k`$ is the answer at **every** size of that block |
| Machine to sentence | A graph sentence whose forced table begins with a unary input | Every size in the block succeeds exactly when the machine accepts $`1^k`$ |

The empty input is rejected. Changing a unary language at length zero makes no difference to positive blocks. All exceptional graph answers and machine answers can be computed by finite enumeration with the supplied descriptions. The cutoffs concern structural validity and are independent of unknown inspector performance bounds.

## Proof and decision

1. [Whole blocks and the certificate](blocks.md). At fixed rank $q$ the degree-$k$ ball bound $`b=\sum_{i=0}^{q+1}k^i`$ is polynomial in $k$. Once $`2^{k-1}\ge2kb+5`$ and $k$ is sufficiently large, a small live part can be kept with the correct isolate weight across the entire block. In the other case up to two rooted patterns suffice. Guess them, check their answers and realize the votes simultaneously on one graph at the requested size. This charges the pattern size without enumerating the entire list.
2. [Exact input in the forced table](row.md). By the gate equality all $`m=k-3`$ selectors must pass. The low digit ranges over $m$ positions in the first row. Taking three further horizontal images gives exactly $`m+3=k`$ input marks, with a required blank after them. Compile the clock into the machine and take a fixed power of $m$ for the table side. For all sufficiently large $k$ the live layout fits already at $`2^{k-1}=2^{m+2}`$. Isolates fill every remaining size. The machine sees $`1^k`$, with **no input-length shift**.
3. [Uniform time comparison](inspection.md). One deterministic procedure deciding $`A_\theta(n)`$ on $`\theta,1^n`$ in polynomial time per fixed sentence exists **if and only if** one deterministic procedure deciding clocked nondeterministic unary polynomial machines on $`M,1^k`$ in time $`2^{O_M(k+1)}`$ exists. Use $`2^k\le2n`$ towards the graph test. In the opposite direction write one unary query at $`2^{k-1}`$. All preparation, expanded syntax, exceptional searches and writing are charged. Neither procedure requires a supplied inspector exponent.

The earlier [inclusive comparison](../logic-path-logdegree/clocks.md) uses acceptance by a deadline on a blank tape. That predicate is monotone in the deadline. Here a sentence can select exactly the even bit lengths after a finite prefix. A search for the first success discards the subsequent alternation. The prescribed algorithm would give the inclusive one by iteration. The reverse does not follow from that search.

## Verification and limits

[Sources and dependencies](sources.md) identify the reviewed fixed-degree argument and the earlier gate construction. The two translations and uniformity proof here are hand arguments. They await independent review. This comparison supplies no unconditional fast inspector, no lower bound for arbitrary inspectors and no proof of external priority.

* [blocks.py](blocks.py) checked 13,000 endpoint and interior rows. [Blocks.lean](Blocks.lean) checks the count transfer, space inequalities and permitted filler sizes.
* [inputrow.py](inputrow.py) implements the formula update on the earlier compiler for normalized transition tables. [examples.py](examples.py) checked alternating inputs and four accepting histories with wrong initial lengths. These are structural tests below the padding onset. Both endpoints were checked arithmetically across 128 subsequent blocks. The tests use shared subterms and measure expanded lengths without printing the full formula.
* [Input.lean](Input.lean) checks the nonwrapping interval after each image, the blank requirement and the lower endpoint under the stated spectrum hypothesis. Lean 4.19.0 reports axiom dependencies within `propext`, `Classical.choice` and `Quot.sound`. Graph parsing, the two-name interpretations, general machine normalization and the clock estimates remain outside Lean.

The first review question is whether the original common-gate and carry checks suffice for every malformed graph after replacing the initial condition. The distinguishing test is an accepting run on $m$ marks when the required $`m+3`$ marks would reject. The implementation checks that case explicitly. A separate issue for the clock obligation is whether the uniform machine bound can follow from per-language deterministic algorithms with no effective procedure selecting them.

Run from the repository root.

```sh
set -e
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-prescribed
for f in blocks inputrow examples
do
  python3 -B "$p/$f.py"
done
for f in Blocks Input
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/$f.lean")
done
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```
