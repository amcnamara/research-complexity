# Independent review of the signed-call bound

**Confirmed for the stated interface.** Both inequalities in [BAND at 4ea374e7](https://github.com/amcnamara/research-complexity/blob/4ea374e7852e83c010466d04f5c8ce75a1f64b42/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/barrier.md) hold. For fixed error below one half, a diverging central width rules out a polynomial number of sites in this model. The argument gives no lower bound for target-specific monotone circuits.

I previously reviewed the historical padding implication. The new freeze records that exposure. After freezing, I saw the supervisor's description of a guarded reversal test while locating the pin. My reconstruction uses the same threshold targets. The independent check counts all histories that lose order by induction, with a charge that ignores negative input wires and even allows inexact queries. It works for either priority when a missing pair and a clash coincide.

## Which circuits are being tested?

Fix integers $`0\le a\lt m\le b\le N`$ and $`d=b-a`$. For each random tape fix one target-independent monotone DAG on the data bits, including the wiring, topological order and at most $q$ signed call sites. The tape has a common law across targets and inputs. The template can reuse previous answers and any monotone maps for free. Each call receives one pair per variable, shared across all occurrences. It uses the supplied syntax, obtains both De Morgan signs and has no other access. The guarantee is pointwise for **every supplied description** of the specified size, so adversarial redundant gates are legal.

Use the bipartite graph of $a$-sets $X$ contained in $b$-sets $Y$. At a lower vertex evaluate on $X$ using the first target below. At an upper vertex evaluate on $Y$ using the second.

```math
H(P)=[|P|\ge m],\qquad
F_X(P)=H(P)\lor[X\subseteq P],\qquad
G_Y(P)=H(P)\land[P\not\subseteq Y].
```

They require answers one and zero respectively. Each vertex gets one description, independent of its neighbor. Both targets are total monotone. Computing all prefix thresholds by updating the threshold for $j$ with the old threshold for $j-1$ AND the new bit, OR the old threshold for $j$, costs $`O(N^2)`$ binary gates. The extra tests take $`O(N)`$. Empty conjunctions or disjunctions can use an ordinary tautology or contradiction if constants are unavailable.

For input rails $`u=(p,r)`$ let $`C(u)=\bigwedge_i(p_i\lor r_i)`$ and $`D(u)=\bigvee_i(p_i\land r_i)`$. Write $P$ for the positive support. With a fixed priority bit $s$ use the positive reply

```math
Q_f(u)=(D(u)\land(s\lor C(u)))\lor(C(u)\land f(P)).
```

For $`s=1`$ this is the pin's guard. For $`s=0`$ use $`C\land(D\lor f)`$. Replace $r$ by negated literals in the ordinary description, at linear overhead. On exact inputs $`C=1`$ and $`D=0`$. Empty tests implemented with literals need only give the intended bit there, since away from exact inputs the guard ignores its payload. By induction on the gates, the negative reply is $`1-Q_f(1-r,1-p)`$. Swapping signs at NOTs and exchanging AND with OR preserves this identity at every gate, even with sharing.

## A count on the original graph

Write $u,v$ for the actual queries at one site at vertices $X,Y$, with positive supports $U,V$. Charge the edge to the site if either event holds.

```math
L=[|V|\lt m,\ X\subseteq V],\qquad
R=[|U|\ge m,\ U\subseteq Y].
```

In particular, eligibility for $L$ uses the upper query alone and eligibility for $R$ uses the lower query alone, apart from the neighboring vertex label. No filtering by earlier answers occurs.

Suppose all earlier replies on this edge were ordered from lower to upper. Monotone wiring gives $`u\le v`$. The **negative** sign is ordered automatically. Flipping and complementing the rails reverses their order, and $`Q_{G_Y}\le Q_{F_X}`$ everywhere because the payloads are ordered on exact inputs and the inexact guard is common.

A **positive** drop forces $`C(u)=1`$ and $`D(v)=0`$. Indeed, if $u$ lacks coverage but accepts, its clash and priority force acceptance at $v$. If $v$ has a clash, it accepts whenever $u$ accepts, since coverage propagates upwards. Now every coordinate missing from $U$ has a negative rail at $u$, hence at $v$, so it is missing from $V$. Thus $`U=V`$ and both queries are exact. Below the threshold the drop requires $L$, and at or above it the drop requires $R$. Only one endpoint needs to contain or be contained in the query as indicated.

For fixed tape let $`B_i`$ be the number of edges whose first $i$ pairs of replies are not all ordered. Let $E$ be the edge set. Every site has the following two capacities **on the full graph**.

* Fix $Y$. Its run supplies a single support $V$ at the site. At most $`\binom{m-1}{a}`$ of its $`\binom b a`$ neighbors contribute to $L$, by choosing inside $`V\cap Y`$.
* Fix $X$. Its run supplies a single support $U$. An upper neighbor contributing to $R$ must contain $`X\cup U`$, of size at least $m$. At most $`\binom{N-m}{b-m}`$ of the $`\binom{N-a}{d}`$ neighbors qualify. A union larger than $b$ gives zero choices.

Summing each bound over its fixed side gives

```math
B_0=0,\qquad B_{i+1}\le B_i+|E|\rho_m,\qquad
\rho_m=\frac{\binom{m-1}{a}}{\binom b a}+
        \frac{\binom{N-m}{b-m}}{\binom{N-a}{d}}.
```

Since the final map is monotone, at most $`q|E|\rho_m`$ edges can give both correct answers. This remains true for repeated calls, overlapping charges and arbitrary reconvergence. On each edge, using the same random tape preserves both endpoint marginals. The probability of simultaneous correctness is at least $`1-2\epsilon`$ by the union bound. Sum on edges and average on tapes to obtain $`q\rho_m\ge1-2\epsilon`$. Independence of errors would be unjustified. For example, mixing a correct strategy with the two constant outputs at probabilities $`1-2\epsilon,\epsilon,\epsilon`$ attains exactly this simultaneous success probability on opposite answers.

**Adverse adaptive example.** Take $`N=4,a=1,b=3,m=2`$ and hold $`Y=\{1,2,3\}`$ fixed. First query $`\{1\}`$, then repeat it on a one and query $`\{2\}`$ on a zero. Both signs of the first reply realize the second exact query by positive wiring. Among three incident edges, one drops immediately. The second call adds one drop among the two survivors. Its conditional fraction $`1/2`$ exceeds the low-side capacity fraction $`1/3`$. The original denominator gives exactly $`1/3`$, as required. The replay also reverses the roles using $`m=3`$. Without a common guard even the local test can fail. For nonempty $X$ and proper $Y$, feed ordered positive supports $`X,Y`$ with all negative wires zero to the unguarded monotone payloads. They drop without either charge.

## Central estimate and scope

For even $N$, set $`a=N/2`$, $`1\le d\le N/4`$ and $`t=m-a`$. Denote falling factorials by $`(x)_{\ell}`$. The two ratios equal

```math
\frac{(d)_{d-t+1}}{(b)_{d-t+1}},\qquad
\frac{(d)_t}{(N-a)_t}.
```

Each factor is at most $`2d/N`$. Taking $`t=\lceil d/2\rceil`$ maximizes the shorter product length, giving

```math
q\ge \frac{1-2\epsilon}{2}
      \left(\frac{N}{2d}\right)^{\lceil d/2\rceil}.
```

The split need not minimize the exact sum. At $`N=8,d=2`$, $`m=5`$ gives $`17/30`$ whereas $`m=6`$ gives $`1/2`$. This does not change the estimate. For $`d\le\sqrt N`$ the base is at least $`\sqrt N/2`$, and for larger $d$ the base is at least two with exponent exceeding $`\sqrt N/2`$. This proves superpolynomial growth for diverging $d$ at fixed error. The number of layers is $`d+1`$.

## Verification and related work

* [Calls.lean](Calls.lean) checks the two-sign transport, growth of unordered histories and total deterministic count for a list of edges. `transport`, `increase` and `budget` use only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0. The formal statement takes the monotone wiring implication and the two incidence capacities as hypotheses. Circuit realization, the combinatorial capacities, averaging and the central estimate are hand arguments.
* [probe.py](probe.py) evaluates actual two-sign gates on all ordered rail pairs for all incident endpoints and splits through five variables, including both guard priorities. Across 49,287,222 cases, all 8,220 drops were positive, exact and charged. The unguarded control produced 463,140 uncharged drops. Independently maximizing over every positive support gave the predicted 3,584 endpoint maxima through seven variables. Both adaptive examples and all 4,096 central widths through 256 variables passed.
* [Kardeş v1, §5](https://arxiv.org/pdf/2612.00464v1#page=10) recursively substitutes missing literals with an exponent depending on width. [Fathi, Theorem 84](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=79) prices a compulsory comparison under evaluation access. [Krajíček and Oliveira, §2](https://doi.org/10.4086/cjtcs.2018.001) constrain local oracle rectangles. [Beimel and Nir, TR26-213](https://eccc.weizmann.ac.il/report/2026/213/) study formulas over multislice gates. These comparisons use different resources. None is used as a premise. The shared index, selected texts, citation links and the latter abstract give partial coverage only. Semantic vectors were stale, with S2AG dated 10 November and arXiv metadata through 23 December 2026. Priority remains open.
* The `middle` obligation survives for templates that inspect the target and redesign the computation. The hard targets here already have small monotone implementations. Supplying internal wires, changing literal occurrences independently, or using data-dependent nonmonotone control would require a new proof. The historical padding implication needs a simulator beyond the model ruled out here.

Run from the repository root with the pinned Lean toolchain on PATH.

```sh
dir=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-calls
(cd lean && lean "../$dir/Calls.lean")
python3 -B "$dir/probe.py"
```
