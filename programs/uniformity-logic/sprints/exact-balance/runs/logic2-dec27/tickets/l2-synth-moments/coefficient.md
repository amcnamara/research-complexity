# Two adjacent even sizes recover an indexed history count

SYNTH · [Realization](../../../../../../OBLIGATIONS.md) · [Word populations](moments.md) · [Formal arithmetic](Calibration.lean) · [Graph checks](calibration.py)

**Conditional result.** Assume the [one-isolate compiler and free-field count](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md) with the specified product alphabet and port tests. A single augmented sentence has a labelled middle coefficient from which the exact indexed history count at time $t$ can be recovered by two nonadaptive queries and polynomial unary work. It uses the original coefficient on the one-isolate image and supplies a reference count two vertices later. This changes the sentence. With a path-preserving universal clock it gives a fixed coefficient function complete for $`\#\mathrm P_1`$ under this reduction. [Synchronization](shared.md) explains the needed change of machine for measuring a word moment.

## Three distinct counts

For positive $n$ consider all labelled simple undirected graphs on $[n]$ of maximum degree at most three. Use an ordinary sentence $`\theta(E,F)`$ with two reusable names and let $`b_\theta(G)`$ count singleton markings that pass **on the same graph**. For even $n$ define

```math
C_\theta(n)=[z^{n/2}]\sum_G z^{b_\theta(G)} .
```

Return zero at zero and odd sizes. A balanced graph contributes once. [COUNT](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/coefficient.md#exact-coefficient-and-costs) uses factorial moments $`\sum_G (b_\theta(G))_j`$ over this population to obtain the coefficient.

For a blank machine $M$, let $`H_t`$ be its number of legal indexed histories ending in acceptance at exactly $t$ transitions. This number enters the graph coefficient multiplicatively. Finally $H(w)$ in [the moment question](moments.md) counts histories of a machine **on one data word** by a common deadline. The sum of $H(w)^j$ concerns ordered tuples of histories with a shared word. There is no identity equating these moments to COUNT's moments of singleton votes.

## One rule for data, one rule for the reference count

Keep the [original one-isolate sentence](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) for $M$. With $q$ letters its port construction has $`c=3+8(q+11)`$. The fixed letter alphabet is a product of coordinate, sign, digit, carry, multiplier and machine fields, as in [the mass argument](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#why-the-factorization-is-exact). The following comparison uses this actual construction. The bare assertion that two sets of sizes agree would not suffice.

1. In branch one use the unchanged data rule and one-isolate geometry. At side $s=t+1$ its balanced size is $`n=2cs^2`$ and its labelled count is $`n! A_s H_t`$. The free digit-factor $`A_s`$ is positive, depends only on $s$ and includes the unconstrained final multiplier and carries. Each indexed path contributes separately, even for different instruction indices with the same action.
2. In branch two retain **the entire same alphabet, numbering and scale**. Keep precisely the coordinate, cut, sign, digit, multiplier and carry rules. Replace the machine tests by a requirement at each cell that the entire machine field equal one fixed tuple from that field's alphabet. No initial or terminal machine constraint survives in this branch. Apply [the two-isolate geometry](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). Even at a corner the tail has $c$ vertices, with only $c-1$ eligible there.

Let $I(x)$ abbreviate absence of neighbours. Gate the first branch by the closed test

```math
U=(\exists x\,I(x))\land
\forall x\forall y\,((I(x)\land I(y))\to x=y)
```

and the second by its negation. Each expansion of $I$ rebinds the other name within that subformula. Use the disjunction of the gated sentences as $`\psi_M`$. The gate is independent of the marked vertex. Within branch two, the original isolate and nonedge guards still apply. In particular at an isolated mark the test asks that exactly one *other* isolate exist. The unmarked gate does not need to count to three.

**Why the second branch counts exactly.** The [pointed tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) confine nonisolated votes to disjoint eligible tails. If the number of isolates is wrong, no isolate votes. With an isolate present that gives strict deficit. Without one, or without two nonadjacent nonisolated vertices, the guard fails. Thus there must be two voting isolates. With $a$ corners in checked cells, $v$ uncovered nonisolated vertices and $d$ missing eligible votes, the balance equation is

```math
2a+v+2d=2 .
```

The guard ensures at least three nonisolated vertices, so some cell was checked. At most one eligible vote is missing. Every checked cell has at least two eligible positions, hence a vote verifying its rule and neighbours. The reciprocal joins give a finite permutation system. The retained sign and multiplier constraints still force a corner in every orbit. Therefore $a=1$, $v=d=0$. The argument would fail if the guard were omitted, as witnessed by an edge and two isolates.

The [coordinate reconstruction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) gives one square. Its origin fixes both coordinates and its strictly ordered row zeros fix the sign array. Branch two has exactly one choice of machine data throughout. The two boundary cuts and all free digit choices are unchanged, so there are $`A_s`$ decorations, also when $s=1$. Conversely every such decorated array gives the required votes. The full-length corner tail changes no hub or arm code. As in [the rigidity argument](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#why-the-factorization-is-exact), the intrinsic hubs and directed codes distinguish cell roles, recover all letters and fix the origin and both successors. They fix every nonisolated vertex including the last tail vertex. All edges are specified. Two different arrays therefore cannot become isomorphic. The only remaining automorphisms exchange the two isolated vertices or fix both. Each array has $`(n+2)!/2`$ labelled realizations. The two isolates are not ordered.

The two size sets are disjoint modulo $2c$ since $c\gt1$. Branch one shortens exactly one tail by one and adds one isolate. Branch two keeps all tails full and adds two isolates. Thus with $`C=C_{\psi_M}`$,

```math
C(n)=n!A_s H_t,\qquad
C(n+2)=\frac{(n+2)!}{2}A_s,\qquad n=2c(t+1)^2 .
\qquad (1)
```

Other sizes give zero. In particular the second count is positive even if there is no accepting history. Consequently

```math
H_t=\frac{(n+1)(n+2)\, C(n)}{2\,C(n+2)} .
\qquad (2)
```

[Calibration.extract](Calibration.lean) verifies the exact natural-number division given (1). The graph argument is by hand. It uses the historical disjointness and port lemmas for the two modes. The [historical independent verdict](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) on one-isolate **existence** does not verify (1).

**Cost.** Include both unary strings, all output bits and integer arithmetic. Each graph can be specified by at most three neighbour positions per vertex, with blanks for lower degree. The two counts have $`O((n+2)\log(n+2))`$ bits, as do the intermediate numerator and denominator. Long division and multiplication are polynomial in $n+2$. There is no evaluation of the $`6^s`$-state digit transfer matrix or cancellation using approximate reals. Two exact coefficient evaluations remain charged. Formula (2) by itself supplies neither evaluation.

## One fixed complete coefficient

Use $`\#\mathrm P_1`$ for the functions counting accepting paths of a fixed polynomial-time nondeterministic machine on unary input, with a binary count output. We count distinct transition choices and halt at a single accepting state. This agrees with binary branching by using a fixed-length index for each list of choices and rejecting invalid indices, without padding accepting paths with free bits.

**Membership.** For any fixed sentence, on $`1^n`$ choose the upper triangle of a simple undirected adjacency table once in fixed order. Reject degree violations. Check the sentence deterministically at the $n$ singleton markings, and compare twice the total to $n$. For fixed syntax this takes polynomial time by explicit evaluation. There is exactly one path per accepted labelled graph. This proves membership including the prescribed rejection cases.

**Reduction.** Use a single realization of the [published universal clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language), implemented as in [the mass control](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md) with the following multiplicity conventions fixed before compiling.

* A positive tally $j$ is guessed by exactly one sequence of continue and end choices. Interpreting $`\mathrm{bin}(j)=1y`$ and setting up the inner test are deterministic. For each simulated transition, skip up to the selected row index, select once, then finish the scan deterministically. Reject illegal selections and failure to select. Different row indices, including identical-effect rows, stay distinct in the indexed histories. Every legal path has one such sequence. Check acceptance initially and through the inclusive inner deadline.
* There is just one deterministic continuation from any inner acceptance until the exact timer expires. The machine has a single forced accepting halt. Other branches have no accepting stop. The [timer](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger) has $`T(j)=2j+3+(j+2)^d`$ transitions with a single fixed sufficiently large $d$. The timer has no independent nondeterminism and $T$ is strictly increasing. This implementation is needed to retain the count. A general simulation preserving existence could duplicate paths.

Fix this blank machine and compile $`\psi_M`$ once. For any $`f\in\#\mathrm P_1`$ use a fixed inner table $e$ which on canonical binary $`x=\mathrm{bin}(m+1)`$ deterministically writes $`1^m`$ and simulates its counting machine with no extra accepting choices. All branch costs are polynomial in $m+2$. Choose one positive integer $K$ covering these costs by $`2^{K|x|}`$. This bound is fixed for the reduction, without extracting a clock from arbitrary input code. Using $`P(v)=1^{|v|}0v`$, put

```math
y=P(e)P(x)1^{K|x|},\qquad
\mathrm{bin}(j)=1y,\qquad
n=2c\big(T(j)+1\big)^2 .
```

The lengths satisfy $`|y|=2|e|+(K+2)|x|+2=O_e(\log(m+2))`$ for the fixed source and bound. Thus $j,T(j),n$ and writing both unary queries cost polynomial time in $m+2$, including $m=0$. By the path convention $`H_{T(j)}=f(m)`$. Equation (2) recovers it with two predetermined answers. This is a two-query polynomial-time reduction with arithmetic postprocessing. No equality between the raw coefficient and the input count is required.

Consequently polynomial-time exact evaluation of **this one** coefficient on unary sizes is equivalent to $`\#\mathrm P_1\subseteq\mathrm{FP}`$. The same condition characterizes polynomial time for every fixed sentence's coefficient. For comparison, [Beame et al., Theorem 3.1](https://homes.cs.washington.edu/~suciu/file41_paper.pdf#page=5) prove hardness for ordinary model counting with three variables. Here the counted object is a graph meeting an external exact-half test across all markings of one two-name sentence. This is distinct from ordinary two-variable model counting.

[Goldsmith, Ogihara and Rothe, Theorems 3.4–3.5](https://arxiv.org/pdf/cs/9809002v1#page=9) relate the unary counting condition to polynomial-time censuses of P languages and distinguish the condition for NP censuses. The reduction above concerns path multiplicity. It does not identify arbitrary projected word counts with path counts. Nor does failure of fast **exact counting** imply a lower bound on deciding positivity. The added reference sizes are recognizable by arithmetic and give no way to compute (2) from two yes/no bits.
