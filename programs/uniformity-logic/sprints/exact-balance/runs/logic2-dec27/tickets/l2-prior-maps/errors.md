# Which error guarantees survive grouping tests by position?

PRIOR · [Decision](../../../../../../OBLIGATIONS.md) · [Common position premise](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md) · [Exact pair reports](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#two-sets-of-fixed-reports)

**One chain separates the costs.** For arbitrary monotone reports on exact supports of size **at most** $d$, correcting changes at $E$ unknown common positions requires at least $`d(2E+1)`$ cells. Under the ticket's strict exponent inequalities this cost fits. An unrestricted monotone encoding from Alon and Hod with repetition also fits. Its conclusion gives no width-two certificates or succinct partition family. A stronger-looking error-correcting statement in another source fails a finite chain test under its printed definition.

## Positions, individual cells and a chain

There are $W$ positions with $m$ binary reports each. Let $`V=mW`$, $`t=2E+1`$, and let $`\pi`$ forget the report index. Use the [published distance comparison](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#the-distance-that-the-promise-supplies). A pair of exact report vectors must differ in at least $t$ positions. The exception locations are unknown. Each candidate input may have its own set of up to $E$ bad positions.

Along a chain $`\varnothing=S_0\subset S_1\subset\cdots\subset S_d`$ let $`F_i`$ be the cells with value one on $`S_i`$. Monotonicity makes the sets nested. Each increase uses at least $t$ positions, so

```math
 V\ \ge\ \sum_{i=1}^d |F_i\setminus F_{i-1}|
 \ \ge\ \sum_{i=1}^d |\pi(F_i\setminus F_{i-1})|
 \ \ge\ dt. \qquad (1)
```

The **cells** in distinct increments are disjoint. The same positions may occur in several increments. If the total number of individual cells that can change is instead $r$, arbitrary flips require $`d(2r+1)`$ cells. Even upward flips alone require $`d(r+1)`$, since otherwise some smaller word could be changed into the next clean word. These arguments also apply to non-coordinate decoders. They require the whole chain of inputs.

For three reports and three positions with $`E=1`$, compare the empty word with three ones. Three in a single position can be erased at once. One per position on the diagonal has the same Hamming weight and survives common position errors, but one separate error in each report column erases it. With two columns occupying the same three positions, their projected **difference** can have size three when the difference of their projections is empty.

For comparison, requiring generic scalar tolerance to $`r=mE`$ arbitrary flips suffices for the position model. This would already force $`d=O(W/E)`$ by the scalar chain. Requiring only $E$ scalar flips does not suffice. If a particular pair has at most $b$ distinguishing cells in each position, then $`2Eb+1`$ such cells suffice for that pair. The [pinned sweep](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#packing-a-sweep) exploits distinct positions for each designated label.

## A finite source exception

[Ngo, Porat and Rudra, ICALP 2011 extended abstract, pp. 10–11](https://cse.buffalo.edu/faculty/atri/papers/coding/npr11.pdf#page=10) define a monotone injection from subsets of size up to $d$ to binary words with recovery under up to $r$ changes from zero to one. [Corollary 21](https://cse.buffalo.edu/faculty/atri/papers/coding/npr11.pdf#page=11) states length $`O(d\log(N/d)+r\log d)`$. At $`N=d^2`$, $`r=d`$, this is $`o(d^2)`$, contradicting the upward chain bound. The length in Corollary 22 is also $`o(d^2)`$ there. This tests the uniform, growing-error reading. Keeping $r$ fixed while allowing arbitrary dependence on it would give no such transfer.

**Theorem 20 can be tested without asymptotic constants.** Its premises ask for a $`(k,k/2,r,0)`$ list-disjunct matrix at each $`k=d,d/2,\ldots,2`$, with $d$ a power of two. By [Definition 1, p. 6](https://cse.buffalo.edu/faculty/atri/papers/coding/npr11.pdf#page=6), it suffices that every disjoint pair of column sets $S,T$ of sizes $`k,k/2`$ has more than $r$ rows missing $S$ and meeting $T$. Even deleting any $r$ of those rows leaves a row witnessing one column of $T$.

Let $`N=2^b`$. For each $k$ there exists such a matrix with

```math
 H_k=24(r+1+2kb)
```

rows. Independently include columns in each row with probability $`1/(2k)`$, independently across rows. Missing $S$ has probability at least $`1/2`$ by the union bound. Meeting $T$ has probability at least $`1/5`$ since $`(1-p)^{k/2}\le(1+kp/2)^{-1}`$ at $`p=1/(2k)`$. These two events are independent. If $X$ counts witnessing rows, then

```math
 \Pr(X\le r)\le 2^r\mathbb E[2^{-X}]
 \le 2^r(19/20)^{H_k}
 \lt 2^{-1-2kb}.
```

The last step uses $`2\cdot19^{24}\lt20^{24}`$. There are at most $`N^{2k}`$ ordered pairs to cover. Fix a successful matrix for each level separately. The sum of the heights is exactly

```math
 24\big((r+1)\log_2 d+2b(2d-2)\big).
```

For $`(N,d,r)=(2^{20},2^{15},2^{12})`$ this is **64,387,560**. Theorem 20 gives that sum as the length, yet **134,250,496** cells are necessary. Even allowing a different matrix at each level cannot rescue that implication from these premises. This is a comparison with the linked version as printed. It does not challenge the scalar disjunct result in Corollary 19 or the individual list properties. A proof for exactly one weight, external weight information or a corrected length would require a separate comparison.

## Positive transfer without a certificate width bound

[Alon and Hod, Optimal Monotone Encodings, Theorem 3](https://web.math.princeton.edu/~nalon/PDFS/moncode11.pdf#page=2) give a monotone injection on all sets of size at most $d$ with $`O(d\log(N/d))`$ bits for $`2\le d\le N/2`$. Treat each output bit as a fixed monotone report. If necessary extend it to larger sets by taking the union of its positive conditions on allowed subsets. Repeat each bit at $t$ distinct positions within a column, using $`m\lfloor W/t\rfloor`$ available batches. Majority recovers the whole clean encoding for any allowed error set, and injectivity gives the exact support. All choices are made before observing reports.

For $`m=\Theta(N^\sigma)`$, $`W=\Theta(N)`$, $`E=\Theta(N^{1-\gamma})`$, this works at every $`\kappa\lt\sigma+\gamma`$ for $`d=\lfloor N^\kappa\rfloor`$ in the ticket range. Equation (1) rules out $`\kappa\gt\sigma+\gamma`$ in this unrestricted monotone model. This identifies the exponent as a supremum. Repetition leaves a logarithmic loss at equality. The [recursive use of obscured labels in the proof](https://web.math.princeton.edu/~nalon/PDFS/moncode11.pdf#page=4) supplies neither a maximum of two positive labels per certificate nor evaluation by one short program. No machine conclusion is being drawn from this finite existence argument.

## What scalar disjunctness gives

[Ngo and Rudra, CSE 709 notes, December 19, 2011, Proposition 1.14, equation (9), pp. 6–7](https://studylib.net/doc/10555109/cse-709--compressed-sensing-and-group-testing.-part-i) count **scalar** separating rows. Using $`d-1`$ competitors and multiplicity $t$, the lower bound is

```math
 V\ge\min\!\left\{dt+\frac{d(d-1)}2+t-1,\ tN\right\}.
```

This applies to exact OR reports by comparing supports differing by one label. For free intermediate replies the [singleton criterion](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#the-distance-that-the-promise-supplies) allows replacement of all monotone rows by OR rows before flattening. Distinct separating positions give distinct cells. In the ticket range $`V=o(tN)`$, so the triangular term already rules out $`2\kappa\gt1+\sigma`$ for these reports. I used the mirror of the lecture notes. This is the [antecedent recorded by the parent](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/checks.md#prior-results-and-the-flat-converse).

In the other direction [Ngo, Porat and Rudra, Corollary 19](https://cse.buffalo.edu/faculty/atri/papers/coding/npr11.pdf#page=10) supply scalar multiplicity $r$ with $`O(d^2\log N+rd)`$ tests and construction in time $`\widetilde O(N\cdot\text{number of tests})`$. That bound alone has no placement guarantee. At $`r=t`$ arbitrary flattening could concentrate the separating cells in as few as $`\lceil t/m\rceil`$ positions. At $`r=2mE+1`$ arbitrary placement suffices but the scalar cost is excessive. This is why counting positions can affect sufficiency even when a known cell converse applies.

## Verification

[Chain.lean](Chain.lean) proves the one-sided bound for any decoder on a monotone chain and the position charge under the separation premise. It checks the block inequality, total height and impossibility of the stated finite readout. The two numerical lemmas use no axioms. The remaining printed declarations use `propext`, `Classical.choice` and `Quot.sound` with the [same pinned build](occupancy.md#reproduction-and-scope). The random existence argument and interpretation of the sources are hand proofs. [models.py](models.py) checks the two finite cost comparisons, including $`N=d^2`$, and the distinction between positions and cells. Its selector and pair controls use only finite truth tables.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-maps
python3 -B "$D/models.py"
node graph/github_math.cjs "$D/errors.md"
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$D/Chain.lean"
)
```
