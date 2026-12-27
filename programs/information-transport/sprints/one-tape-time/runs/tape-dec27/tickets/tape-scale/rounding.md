# A one-gate rounding difference can change the decision

Use the [simulation note’s](simulation.md) free inputs, constants and output selector. Count binary AND and OR and unary NOT gates, with unlimited fan-out. Write $`C(f)`$ for minimum size, $`N=2^n`$ and $`Y_n(s)`$ for the tables with $`C(f)\le s`$.

**Claim.** For every fixed real $`0<\rho<4/5`$, for all sufficiently large $n$, every integer $`n\le u\le 2^{\rho n}`$ is attained exactly by some $n$-input function. For $`\rho<2/3`$ one can even take a monotone function, still measuring its complexity against **all** circuits in the basis.

In particular let $`\mu=a/b\in(0,4/5)`$ be fixed rational in lowest terms. At **each** sufficiently large $n$ with $`b\nmid n`$ the three sets satisfy

```math
Y_n(2^{\lfloor\mu n\rfloor})
\ \subsetneq\ Y_n(\lfloor N^\mu\rfloor)
\ \subsetneq\ Y_n(\lceil N^\mu\rceil).
```

In fact the fractional part of $`\mu n`$ is at least $`1/b`$ on these lengths. The first two cutoffs differ by at least $`(2^{1/b}-1)2^{\lfloor\mu n\rfloor}-1`$, eventually positive. The last two differ by one because a rational power of two with nonintegral exponent cannot be an integer, by unique factorization. Apply the claim with $`\mu<\rho<4/5`$ to both larger cutoffs. For $`b\mid n`$ all three agree. Each of the three schedules can be charged directly in the simulation, so the choice of rounding changes the language even though the asymptotic time comparison is the same. A lower bound proved for one of them should use the matching simulation.

For a small check take $`n=3`$ and $`\mu=5/9`$. The first two cutoffs are $2$ and $3$ because $`3^3\le 2^5<4^3`$. The complement of the three-way conjunction has size exactly three. Combining three essential inputs needs two binary gates, and using only those would give a monotone function.

## Finite attainment test

Choose $`2\le m\le n`$, $`r=\lfloor m/2\rfloor`$, $`u\ge r`$ and $`p=m+u+2`$. It suffices that

```math
p(1+3p^2)^u < 2^{\binom{m}{r}},
\qquad r+2\le 2(n-m). \qquad (5)
```

For the monotone conclusion use $`r\le n-m`$ in place of the second inequality.

**Short steps from the middle layer.** For each collection of $r$-element subsets of the $m$ variables, take the OR of their positive conjunctions. On an input with exactly $r$ ones the value records membership of its support in the collection. So there are $`2^{\binom{m}{r}}`$ distinct functions. A list of $u$ slots, with idle steps allowed, has at most $`1+3p^2`$ choices per slot and at most $p$ final selectors. By (5) some collection has complexity above $u$.

Start with zero and append the selected conjunctions one at a time. The **minimum** complexity can rise by at most $r$ at a step. Indeed, extend any optimal preceding circuit by $`r-1`$ ANDs and one OR. No monotonicity of minimum size is assumed. Immediately before the first crossing of $u$ the cost $c$ satisfies

```math
0\le u-c< r .
```

The witness is monotone and nonconstant since $`c>0`$ and constants are free. The middle layer allows a step of $r$ even though a test for an entire $m$-bit point would generally cost more. This is the part that sets the range in (5).

**Filling the gap.** For nonconstant $g$ and one fresh input $y$,

```math
C(g\land y)=C(g)+1,\qquad C(g)+2\le C(g\oplus y)\le C(g)+4.
```

The AND upper bound uses one gate. Fixing $`y=1`$ removes at least one direct reader by simplification and recovers $g$. The XOR upper bound uses $`(g\lor y)\land\neg(g\land y)`$. For the lower bound fix $`y=0`$ in a minimum circuit. Two distinct direct readers both disappear by constant propagation. A sole direct NOT and at least one consumer disappear as well if that is the only reader. A sole binary reader with two identical pins is redundant. With distinct pins its other input is independent of $y$ by acyclicity and uniqueness. Since the output changes with $y$ at **every** old assignment, that input must always equal the neutral value. Bypassing the binary reader contradicts minimality. Thus the restriction recovers $g$ with at least two gates saved. Unused inputs can be added without changing minimum size, by ignoring them in one direction and fixing them in the other.

While at least four gates are missing, use XOR with a fresh input. It cannot overshoot. Finish with at most three fresh ANDs. If there were $h$ XORs and $e$ ANDs, $`2h+e\le u-c`$ and $`e\le3`$, giving $`2(h+e)\le r+2`$. Condition (5) supplies enough inputs. Using just ANDs under the alternative condition preserves monotonicity. This argument is existential and does not require identifying the optimum of any intermediate circuit.

## Consequences and controls

Take $`m=\lfloor4(n-1)/5\rfloor`$ so $`r+2\le 2(n-m)`$. For the monotone conclusion take $`m=\lfloor2n/3\rfloor`$. The largest binomial coefficient is at least the average $`2^m/(m+1)`$. For all the stated $u$, the binary logarithm of the left side in (5) is $`O(n2^{\rho n})`$, strictly below that average for sufficiently large $n$ in the respective range. This proves simultaneous attainment. At $`n=160`$, $`m=127`$, $`r=63`$ even $`u\le2^{107}`$ with $`u\ge63`$ works. Here $`p\le2^{108}`$, $`1+3p^2\le2^{218}`$ and $`108+218\cdot2^{107}<2^{127}/128`$.

The one-gate statement is limited to the range proved. For the **larger** gap between rounding the exponent down and rounding the value down one can instead take any fixed rational $`0<\mu<1`$. Off the divisible lengths the gap eventually exceeds $`2n`$. Count on all $n$ inputs at $`u=\lfloor N^\mu\rfloor`$. The log number of circuits is $`O(n2^{\mu n})=o(N)`$, so some function has cost above $u$. Add its positive table entries one by one, ORing in a point indicator. At most $n$ inversions, $`n-1`$ ANDs and one OR suffice per entry. Just before crossing, the cost is at most $u$ and strictly above $`u-2n`$, as required. This does not fill a one-gate gap outside the earlier range.

## Provenance and formal scope

The [CSLib size hierarchy](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Circuit/Boolean/Hierarchy.lean#L153) uses single-point changes with an additive $`2n+3`$ allowance and charged constants. The [earlier exact-size argument](https://github.com/amcnamara/research-complexity/blob/4715a565a10821401f82bd710a507757afc1e583/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/answer.md#two-increments-with-one-fresh-input) uses fresh variables for a quadratic cutoff. Here the positive conjunctions distinguish all subcollections on one layer. Their step size and the input budget give (5). The restriction argument was checked with free constants above. No transfer of a circuit lower bound to head motion is made.

[Rounding.lean](Rounding.lean) instantiates the published [crossing and filling lemmas](https://github.com/amcnamara/research-complexity/blob/4715a565a10821401f82bd710a507757afc1e583/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/Exact.lean). It checks the gap and variable arithmetic and the two numerical examples. The gate facts, counting, asymptotics and membership interpretation remain hand proofs. [Replay instructions](comparison.md#verification-and-provenance).
