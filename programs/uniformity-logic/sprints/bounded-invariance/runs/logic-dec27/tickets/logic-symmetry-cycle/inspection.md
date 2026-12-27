# Exact sizes and inclusive bounds

For a sentence $`\psi(E,S)`$ with equality and at most three names, $`D_\psi(s)`$ means there is a graph on $s$ vertices and **two undirected spanning cycles on those vertices** giving different answers with that graph fixed. The cycle edges are auxiliary and need not be graph edges. Use $`D_\psi(s)=\mathrm{false}`$ for $`s\lt3`$. Write $`D_{\psi,\le}(n)`$ for $`\exists s\le n\,D_\psi(s)`$. Take the complements for agreement. Compare testing on arbitrary $E$ and testing only on perfect matchings. The latter restriction permits arbitrary truth off this class. They coincide on the compiler image.

A deterministic inspector is one computable algorithm on the description and a unary integer, polynomial in that integer for each fixed description. The polynomial need not be effectively obtainable. Its use of the description is unrestricted. The following are existence criteria.

| Family | Question | Criterion for such an inspector |
| --- | --- | --- |
| Three names on either domain | Agreement through the bound | TAUT has a p-optimal proof system |
| Three names on either domain | Agreement at exactly the supplied size | $`\mathrm E=\mathrm{NE}`$ |
| Two names on either domain, even with counting | Agreement through the bound | Unconditional via global decidability |

The first two are equivalences. Neither existence question is settled here. Determinism allows swapping agreement and disagreement in each row.

## Two distinct uses of the machine map

Write $`H_M(t)`$ for blank acceptance in exactly $t$ transitions and $`H_{M,\le}(n)`$ for acceptance by time $n$. For the [compiled sentence](result.md) put $`N_M(t)=2K_M(t+1)(t+2)`$. Since $`N_M(t+1)-N_M(t)=4K_M(t+2)\gt0`$,

```math
\begin{aligned}
D_{\psi_M}(N_M(t)) &\iff H_M(t),\\[0pt]
D_{\psi_M,\le}(N_M(n)) &\iff H_{M,\le}(n).
\end{aligned}
```

Disagreement is false at exact sizes outside the image. The maps use the same description at every bound. An exact inspector answers an inclusive question by a scan of the smaller sizes at polynomial cost per description. Pointwise answers to the inclusive question remember only the first failure. For example a blank machine accepting exactly at positive even times gives false exact disagreement at $`N_M(3)`$ and true inclusive disagreement there. A machine also accepting at time three and having the same first acceptance can be given the same alphabet scale by padding both alphabets with forbidden letters. It has the same entire inclusive answer sequence but a different exact answer at that size. This observation concerns what the answers alone determine.

## Effective clocks and the full inclusive problem

For a fixed exact-size test on unary $`j\ge1`$ running in at most $`c(j+1)^a`$ transitions, use the [synchronized blank machine](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/result.md#from-the-full-inspector-to-the-restricted-one-and-back). It chooses a positive unary prefix of length $j$, sets up the prefix and scanner tapes in $`2j+3`$ steps, runs the test in parallel with a timer, and takes a final latched step to accept or reject. An infinite prefix never accepts. Use fixed $`c,a\ge1`$ chosen effectively from the test. Timer durations and total times are

```math
U_0(j)=c,\qquad U_{i+1}(j)=(U_i(j)+2)(j+1),\qquad
T(j)=2j+4+U_a(j).
```

The inner timer runs once at each of the $j$ marks and the delimiter, charging another step each time to advance or turn. A final $`j+1`$ steps restore the scanner. The timer dominates the test and all accepting branches for this $j$ finish at time $`T(j)`$. The total time is strictly increasing. This builds one machine for all $j$. The explicit bound belongs to the test we construct.

For the full least fixed-point problem, guess a single structure of size $j$ over the fixed relational signature, and two orders. Check valid orders and evaluate the fixed sentence twice using that same structure. Each arity $b$ requires at most $`j^b`$ table entries. A positive fixed point has at most $`j^b`$ strict increases plus a final comparison. Structural induction, including all nested calls and table scans, gives an effective polynomial. Apply the timer to this exact disagreement test. The resulting blank machine $M$ and the [cycle translation](circle.md) reduce full agreement through $n$ to agreement through $`N_M(T(n))`$ with a single fixed target sentence. Zero causes no exceptional case since the empty order is unique. Writing this unary bound and invoking the target inspector costs polynomial time per original sentence.

Conversely derive $S$ from a full auxiliary order by closing the immediate successor with the edge from last to first, then symmetrizing. On size at least three these are precisely all legal $S$. Conjoin the lower size condition and, for matching inputs, the order-independent perfect matching conditions to suppress other cases. Include simplicity if required by the chosen graph convention. This uses the same bound.

By [Chen and Flum, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), the full deterministic inclusive criterion is existence of a p-optimal proof system for TAUT. Indeed the inspector followed by ordered evaluation implements their bounded semantics $`L_{\le}`$. In reverse, on a size $n$ structure with all relations empty, disjoin the $`L_{\le}`$ checks of the sentence and its negation. Both fail exactly when invariance through $n$ fails. The zero bound is automatic.

## Exact sizes

Use $`\mathrm E,\mathrm{NE}`$ for deterministic and nondeterministic time $`2^{O(b)}`$ on inputs of length $b$. This argument specializes the [directed matching comparison](https://github.com/amcnamara/research-complexity/blob/911a1e1ff0c9640f8239acb429b5418b8a3f4843/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-matching/result.md). For the exact halting precedent see [Chen, Müller and Yokoyama, section 3.2, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10). Their theorem asks for fixed-parameter tractability. We give both implications for the inspector here.

* With $s$ given in binary, exact disagreement belongs to $`\mathrm{NE}`$ jointly in the input length. Guess one graph table and two lists on its vertices, verify the permutations and construct both cyclic adjacencies. Check the graph restriction when applicable. With the three-name syntax explicitly given, each subformula has at most $`(s+1)^3`$ assignment entries. Computing the tables with polynomial scanning overhead is polynomial in $`s+1`$ and the sentence length. If $`\mathrm E=\mathrm{NE}`$, a single deterministic exponential algorithm on this binary instance is polynomial in the unary size for each fixed sentence.
* Given any language in $`\mathrm{NE}`$, fix its time-bounded machine. Interpret a positive unary integer $j$ by reading its binary numeral as $1x$. Computing this numeral and simulating the machine on $x$ have a computable polynomial bound in $j$. Apply the preceding timer and the exact cycle map, producing a fixed $`\psi_M`$. On $x$ run its exact inspector on $`N_M(T(j))`$ written in unary and test for disagreement. The bound and running time are $`2^{O(\lvert x\rvert+1)}`$ since the description is fixed. This puts the language in $`\mathrm E`$. The argument needs no algorithm for extracting the inspector's exponent.

## A nearby decidable case

With two variable names, global disagreement on either domain is decidable, even allowing standard counting quantifiers. This follows directly from [Charatonik, Guskov, Pratt-Hartmann and Witkowski, Theorem 1](https://easychair.org/publications/paper/f6fB/download#page=2) on finite satisfiability with counting, two independent forests and other unary and binary predicates.

In the decision procedure use two forests $`R_1,R_2`$, oriented parent to child, and one shared ordinary $E$. Require at least three points, and in each forest require exactly one vertex with no parent and at most one child per vertex. Finiteness and acyclicity then force one spanning path. Name its first and last vertex by unary predicates defined by absence of a parent and of a child respectively. Define the cyclic adjacency for each forest by taking its edges and the pair from last to first, in both directions. Substitution of these tests is quantifier-free in the expanded signature. Require the input formula on the first adjacency and its negation on the second. For the matching domain impose symmetry, irreflexivity and exactly one neighbor per vertex on $E$. Every legal cycle pair can be opened to two paths independently. This proves equivalence to the two-forest test without inserting marks into the inspected language.

Decide first whether disagreement occurs at all. If it does, finite enumeration by increasing size terminates at a first failure. That computation costs a constant depending on the sentence, charged on each invocation. Then an inclusive inspector compares the threshold to the unary bound. This argument supplies no exact-size inspector. The global decision excludes an effective two-name map from blank acceptance to existence of disagreement, since blank acceptance is undecidable.
