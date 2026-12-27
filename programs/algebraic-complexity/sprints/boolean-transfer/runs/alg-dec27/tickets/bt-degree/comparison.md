# What a bound on formal output degree buys on the Boolean cube

**SYNTH · formal obligation · comparison candidate.** For a binary division-free arithmetic DAG over $`\mathbb F_2`$, let $s$ count binary gates and let $N$ count variables. The formal output after cancellation has degree at most $`1\le D\le N`$. Put $`M=N+s+2`$. Inputs, constants and reuse are free. Let $C$ denote exact unrestricted gate size and $L$ the unique multilinear representative on the entire cube.

**Finding.** [The marker reductions](transfer.md) and [the graph calculation](crossing.md) give a candidate proof, without an external graph hypothesis, that for an absolute $`\beta\gt0`$,

```math
 C(L(P))\le M^{O(1+D/(\log(2+D))^\beta)}=M^{o(D)}
 \qquad (D\to\infty).
```

The last estimate is uniform in $N,s$. This is a minimum-size conclusion with unrestricted intermediate degrees. No running time to find a circuit is claimed. The proof is awaiting independent review.

## Which input is actually needed?

* [CONTEXT at the requested pin](https://github.com/amcnamara/research-complexity/blob/eee1f1a19408dcef5b491e0586e311188670bed7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/upper.md) handles the smaller degree $k$ in a product of two multilinear outputs. In particular, it already allows both factors to be DAGs. By [the shift construction, (1)–(3)](transfer.md#short-reduction-to-two-multilinear-dags), one such product with $`k\le D`$ suffices for the supervisor's question. Its first factor gives each occurrence a position and its second factor returns the product of the variables touched. Extracting marker degree $D$ keeps exactly the subsets of each selected set of positions.
* Even the read-once case suffices. [Equations (4)–(5)](transfer.md#one-pair-of-read-once-formulas) implement all ordered expansion shapes in **one** read-once pair of smaller degree at most $5D-4$. Each formula reads a marker at most once. For $D=1$ the root is the sole leaf. Zero path weights can be removed. Conversely [equations (6)–(8)](transfer.md#reverse-reduction-when-one-degree-can-be-much-larger) reduce the general pair to one source of degree at most $4k-1$ even when the other factor has very high degree. Interval-specific symbols preserve powers of unmarked factors when gates have several parents. This compares worst-case exponents under polynomial changes of base. The reductions change the variables.
* [The supervisor's proof](https://github.com/amcnamara/research-complexity/blob/83d0938759e2b8bf1960a271bd9307469fa41093/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/support.md) is a separate route. It sorts pairs of variable name and leaf position. Attaining every guessed maximum prevents overcounting. If a name spans several groups, every continuation group sees that name at its preceding endpoint and skips it. This treats an arbitrary power, even with more groups than distinct names. The positive-path rule and this degree question are due to the supervisor. The incidence test and the matching of two derivative sets come from CONTEXT.

For both original qualitative arguments, [Zhou v3, Definitions 2.16 and 3.26, Theorem 6.32](https://arxiv.org/pdf/2611.38525v3#page=127) suffices since one binary graph tensor of maximum degree $`\Delta`$ has largest table dimension $`2^\Delta`$. Taking Kronecker powers gives one bit per copy on each edge. The exact polynomial clause is essential. A scalar calculation on base-field points could replace $`x^2`$ by $x$ although the two differ after formal substitution. Nor does a border-size estimate specify coefficient extraction cost to obtain an exact circuit.

It suffices to assume the following complete-graph condition, where $F$ is the log size defined in [the graph calculation](crossing.md#a-simultaneous-bound-in-order-and-width).

```math
 \liminf_{r\to\infty}\ \limsup_{\lambda\to\infty}
       \frac{F(r,\lambda)}{r^2\lambda}=0.
```

Indeed on either route let $u$ be $D$ or $k$ and use base $M$. At fixed $r$ the boundary degree in bits is $`O((u/r)\log M)`$ for sufficiently large $u$. The routing [after (13)](crossing.md#routing-the-read-once-case) gives width $`O(u\log M/r^2)`$, which can be padded to tend to infinity at this scale. Choose a sufficiently good fixed order first. The logarithmic overhead $`O((u/r)\log M+u\log r+r\log M)`$ is then as small a fraction of $`u\log M`$ as desired. The first assertion of [Zhou's Theorem 6.7](https://arxiv.org/pdf/2611.38525v3#page=108) would already imply this condition.

[The finite derivation, (9)–(13)](crossing.md) proves enough internally. The split into flip and residual, and the sum of geometric means, have explicit prior art in [Bulgaru v4, Section 2 and proof of Theorem 1.4](https://hexagonmath.org/pdf/2612.00814v4#page=45). For four labels the two lengths on the two cuts are bounded by $(1,16)$ and $(16,6)$. This gives $`4+4\sqrt6\lt16`$. The residual still has six rank-one blocks modulo two. The supervisor independently checked the complementary cut and pointed out the same estimate at larger alphabets. We retain four labels. The recursive orientation, grouping and routing strategies are credited in the proof. Its specific second-moment bound gives $`\alpha=-\log_2(\rho')/4`$ in (11) and $`\beta=\alpha/2`$ in (9).

For the stronger exponent $`O(1+D/\sqrt{\log(2+D)})`$, use [CONTEXT's later finite argument](https://github.com/amcnamara/research-complexity/blob/a0d6017116615127b1f2d78851b970d1f5b84d9d/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/rate.md) under [Zhou v3, Lemma 6.6](https://arxiv.org/pdf/2611.38525v3#page=104). This conclusion retains that premise. The asymptotic rank estimate in [Zhou's weighted graph rank paper, v3, Theorem 1.1](https://arxiv.org/abs/2610.34273v3) does not substitute for the simultaneous crossing lengths. For example, the ordinary rank of the complete graph tensor already has a quadratic exponent in the order by the balanced cut alone.


## When the cost changes a hardness inference

Three unconditional enumeration costs provide controls. The cube has $`2^N`$ points. There are $`\binom{N+D}{D}`$ ordinary monomials through degree $D$, and the support count is

```math
 B(N,D)=\sum_{j=0}^D\binom Nj\le(eN/D)^D .
```

For the last bound weight the terms by powers of $D/N$. The nonuniform model can take the actual coefficients as constants, so support enumeration costs at most $`O(1+D B(N,D))`$. Ordinary truncation is also valid through degree $D$ at every gate since higher degrees cannot fall back into that range. Its unmerged coefficient list has the ordinary monomial count. Neither control assumes a bound on unreduced intermediate degrees. Interpolation from the entire cube always works in $`O((N+1)2^N)`$ gates with the values supplied as constants.

The [supervisor comparison](../../reports/support.md#boolean-tests-and-what-remains) already identifies the two regimes. For $`D=N^{1-o(1)}`$ the support bound suffices for the qualitative exponent. For $`D=\lfloor N^\xi\rfloor`$ with fixed $`0\lt\xi\lt1`$ and polynomial $s$, both list counts have logarithm to base $N$ equal to $`(1-\xi+o(1))D`$ by the binomial estimates, and the cube count is worse. These are costs of those representations, never lower bounds for general circuits.

**A separating test.** Let $`d=\lfloor N^\xi\rfloor`$ and suppose a specified multilinear target $f$ of degree $d$ has unrestricted *formal* size at least $`N^{c d}`$ for some constant $`c\gt0`$. If $P$ agrees on the cube and has formal degree at most $`D=\lfloor d(\log_2 d)^\eta\rfloor`$ for $`0\le\eta\lt\beta`$, then (9) and $L(P)=f$ give

```math
 c d\log N
  \le O\left(\frac{d}{(\log d)^{\beta-\eta}}\right)\log(N+s+2),
 \qquad s\ge N^{\Omega((\log d)^{\beta-\eta})}.
 \qquad (14)
```

This excludes every polynomial-size functional redesign **within that degree cap**. For $`0\lt c\lt1-\xi`$ the counting controls above alone would not imply this. Such formal sizes are consistent with dimension counting. There are $`2^{\binom Nd}`$ homogeneous squarefree choices over the binary field and at most $`2^{O((s+1)\log(N+s+2))}`$ circuits of size at most $s$ by recording gates and ports. This gives no explicit hard family.

**Why the sprint's graphs do not supply (14).** For a loopless graph on $d$ vertices take independent local tables with $N$ entries altogether and common edge alphabet $`q\ge2`$. Its state sum of degree $d$ already has size

```math
 N^{O(1+d/(\log(2+d))^\alpha)},\qquad \alpha=2\beta .
 \qquad (15)
```

To see this, assign the vertices cyclically to $r$ groups, taking the largest order of (11) at most $`d^{1/5}`$ for large $d$. Thus $`\log r=\Theta(\log d)`$. Each vertex $v$ has at most $`\deg(v)\lceil\log q\rceil\le 2\log N`$ incident bits since its entire table is counted. Exclude invalid codes. A group has at most $`P=O((d/r)\log N)`$ incident bits even counting internal ends. Sum over internal labels for every boundary code in $`2^{O(P)}`$ gates. The routing after (13) gives width $`O(d\log N/r^2)`$ with the required minimum $`r^2`$ and all padding fixed. Equation (11) proves (15), with preparation absorbed. Isolates just supply scalar entries. This argument also covers parallel edges and an alphabet growing with $d$.

Consequently even the best formal lower bound on these state sums lies below the scale needed to beat the specific total-degree upper estimate (9) at $D=d$. This distinguishes a general-degree transfer from the finer slot or excess arguments. It leaves those arguments open.

**Degree is essential.** For example $`x^{2^j}`$ takes $j$ squarings and is $x$ on bits. Any smaller ordinary truncation misses it. Conversely, $`(1+x)^{2^j}+x^{2^j}=1`$ as polynomials in characteristic two. The latter has high intermediate degrees and constant output degree. Truncation and position flags preserve the latter cancellation. Replacing Boolean AND, XOR and NOT by multiplication, addition and addition of one preserves evaluations but supplies no comparable output-degree guarantee. A Boolean lower bound would need a degree-controlled simulation of every relevant cheap realization, or a new argument without that requirement.


## Receiving test and attribution

Before the comparison, CONTEXT expected its lowest-degree test on overlapping read-once factors to recover a graph state sum and tested whether a lower exponent proportional to $k$ might survive. Its pinned upper already excludes that rate conditionally. The supervisor expected a single ordered expansion to extend the bound to arbitrary output degree. The supervisor adopted the marker construction for comparison while retaining the separate sorting proof. CONTEXT adopted the position flags for excess, as recorded in [the published correction, under “Reduction to two multilinear factors in flag variables”](https://github.com/amcnamara/research-complexity/blob/4bc63ffbe81bdf0e3a5d6070f79fb21f34950559/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-excess/correction.md). The Hasse correction and cutoff there are the supervisor's and CONTEXT's work.

One way to test whether the degree comparison respects that application is to take a single positive order $t$. For an arbitrary $P$ form

```math
 L_y\!\left([u^t]P(x+u(y-x))\right)\Big|_{y=x}
   =\sum_{|\nu|=t} [z^\nu]P(x+z)
       \prod_i \left(x_i(1-x_i)^{\nu_i}+(1-x_i)(-x_i)^{\nu_i}\right).
 \qquad (16)
```

Here only $y$ is reduced. The one-variable identity follows by interpolating $`(y-x)^j`$ at $y=0,1$ before evaluation at $y=x$. To use the all-variable bound (9), take the interval recurrence of [equation (7)](transfer.md#reverse-reduction-when-one-degree-can-be-much-larger) for length $t$. At a terminal use $`w_{I,g,h}(y_i-v_{I,i})`$, where $`v_{I,i}`$ is private to that leaf interval and the later path substitution is just $`p_{gh}(x)`$. Other path substitutions are unchanged. The $2t-1$ path variables and the at most $t$ private or $y$ variables give degree at most $3t-1$ and a base polynomial in $M+t$. No private or path variable repeats within a term. Thus reducing everything and restoring $`v_{I,i}=x_i`$ and the weights afterward gives precisely (16). Pad with unused inputs if needed. This test preserves the cost parameter $t$ even if $`\deg P`$ is much larger. It does not extract selected slots by itself. For $`P=x^2`$ and $t=2$ the correct answer is $`x+x^2`$. Reducing the restored $x$ variables along with $y$ gives zero instead.

## Prior checks and limitations

* [Hrubeš, Theorem 1, Proposition 3 and Lemmas 4–5](https://users.math.cas.cz/%7Ehrubes/PDFs/Mult.pdf#page=3) gives VNP hardness of multilinearization for simple Boolean functions, the cube sum, homogeneous extraction and a way to recover weighted evaluations. A polynomial bound for all those lifts would imply $`\mathsf{VP}=\mathsf{VNP}`$. [Theorem 7](https://users.math.cas.cz/%7Ehrubes/PDFs/Mult.pdf#page=6) gives hardness for width-three affine products over the binary field and a linear upper bound at width two. This is compatible with a sublinear exponent in growing degree. The [journal record](https://doi.org/10.1145/2940323) and the [earlier internal comparison](https://github.com/amcnamara/research-complexity/blob/8a0519beacb3604cc4050c15f430d587bd251078/branches/diagonal-cut-projection.md) are separate from the present parameter comparison.
* [Arvind, Joglekar and Srinivasan, preprint Theorem 5 and Proposition 4](https://arxiv.org/pdf/0907.4006v1#page=10) use noncommutative Hadamard products and recover the permanent from row and column products. [Arvind and Chatterjee, Theorems 7–8](https://arxiv.org/pdf/2308.04854v1#page=5) describe the established weighted-automaton matrix substitution. The position shift itself is standard. Here the marker subsets in (1), the read-once slot implementation and the converse control support reduction and the degree parameter after forgetting order.
* [Forbes, Kumar and Saptharishi, Theorems 1.6–1.7](https://arxiv.org/pdf/1605.04207v1#page=6) bound functional computation at constrained formal degree in depths three and four, with a bounded individual-degree condition at depth four. Their lower bounds do not apply to all binary DAGs. [Stapleton, first section](https://zenodo.org/records/24735731) records Boolean compilation and obstructions to extracting a low layer. The external formalization was not replayed.
* [Goldman, 2 December 2026, Definitions 2.1–2.2, Theorems 4.2 and 5.1, Lemma 6.1](https://zenodo.org/records/24754647) uses output degree after cancellation. With $d$ slots and degree at most $d+h$, the circuit simulation preserves the transversal projection of the reduced polynomial at cost $`2^{4h+2}N^h(s+h+1)`$, followed by extraction with factor $`2\cdot3^d`$. This can be substantially cheaper near degree $d$. Its objective is the selected projection. Agreement allowing a blank in each slot supplies all restrictions needed for that test. Agreement only on exactly one entry per slot fails already for the constant one and $`x_1x_2`$ on two singleton slots. The formula interpolation variant has a field-size hypothesis. No large field is needed in (1)–(16).

**Priority remains open.** Searches covered support reduction, multilinearization, Booleanization, Hadamard products, functional bounds and crossing decompositions in the program and historical records, the shared literature index, DataCite and the primary versions linked above. The academic snapshot included arXiv through 25 December 2026, S2AG CS v2 dated 10 November 2026 and partial July Crossref links. Citation checks included Hrubeš's journal DOI, arXiv 0907.4006, 1605.04207, 2610.34273 and 2611.38525 and the Goldman deposit. Several identifiers lacked citation records. One broad support query ran out of local index memory and was supplemented with narrower metadata and source searches. Live OpenAlex citing lists were rate limited. No claim of priority follows from the absence of a closer hit.

## Replay and decision

The [marker checks](transfer.md#verification-and-replay) and [crossing checks](crossing.md#verification) include the failure cases, Python instructions, Lean version and dependency scope. Two additional checks use the same checkout and Mathlib as the marker checks.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree
python3 -B "$d/receiving.py"
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$d/Costs.lean"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[receiving.py](receiving.py) compares the position expansion with (16) for all $1155$ orders and monomials on three variables through degree eight. It also compares the counts at $`N=D^2`$ for $D=16,64,256,1024$. At the last point the logarithms to base $N$ divided by $D$ are about $0.5718$ for supports, $0.5719$ for ordinary monomials and $51.2$ for the cube. [Costs.lean](Costs.lean) verifies the geometric mean inequality of (10) from the simultaneous length bounds for arbitrary type and the strict saving. Both printed axiom lists are `propext`, `Classical.choice` and `Quot.sound`.

**Next decision.** A separate check should challenge the uniqueness of the pointer reconstruction and the passage from (12) to (11) across varying order and width. For the graph examples prioritize structure beyond total degree in view of (15). This comparison gives no unrestricted Boolean lower bound or independent verdict.
