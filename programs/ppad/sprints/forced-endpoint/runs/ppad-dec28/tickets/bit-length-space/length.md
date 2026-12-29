# Exact lengths and the two failure languages

## A fixed-width gate list

The [gate theorem](gap.md) uses ordinary binary gates with one wire per **physical** output and free reuse. Here is a complete length convention. There is no uncharged predicate code or macro for the graph, and no unbounded reference table.

For a nonnegative integer $a$ let $`\ell(a)`$ be the binary length of $a+1$. Print that many ones, a zero and the binary digits of $a+1$. Let $`H(a)=2\ell(a)+1`$. Print three such integers for the raw width $n$, the fixed prefix gate count $g$ and the available predicate slots $s$. The first $n$ wires are the input bits in order and the next two are constants zero and one. All later wires are single-gate outputs. Number them from zero. Set

```math
W=\lceil\log_2(n+2+g+s)\rceil .
```

Each gate gives four truth-table bits in input order $00,01,10,11$ and two $W$-bit indices into earlier wires. This allows ignored operands, repeated indices and any sharing. Give the prefix gates, the $2n$ output indices for $S,P$, a reference to the shared verification result, the $s$ further gates and one predicate reference. Prefix references must use prefix or input wires. Check all lengths and ranges. Thus the entire query costs exactly

```math
N(n,g,s)=H(n)+H(g)+H(s)+(g+s)(4+2W)+(2n+2)W . \qquad (3)
```

Nothing follows the predicate reference. With the graph alone omit the verifier gates and that one reference, recomputing $g,W$. The same raw proof applies. Gate identity buffers may fill idle slots. For fixed printed graph and verification list the charge is strictly increasing in $s$, including at address-width changes. A smaller DAG together with dead gates is covered by the output cone argument. Reassigning a gate of the **fixed printed graph** would be a change of that graph description. The test hypothesis fixes the graph print and permits every predicate print at the length. No semantic invariance under changing the graph implementation is presumed.

At the active length take $s=p$. For a negative row condition even one additional gate requires a strictly longer print by (3). Reserializing a predicate, changing Boolean basis among all binary gates, using gates of the verifier, introducing fresh wires, computing other predicates internally or arranging fanout differently cannot change the count in (2) of [the proof](gap.md#lower-bound-against-arbitrary-suffixes). No predicate is selected by a tag.

## One common polynomial clock

As in [the original menu model](https://github.com/amcnamara/research-complexity/blob/717bff1404b2d3980f33efe1937b91c0ca1f3e57/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-pair-advice/calibration.md#what-constants-and-complements-determine), the two tests are fixed programs on the **whole query**. They receive the same length and never consult tests at a rescaled length. Put $`J=|Z|=1+4(1+tp)`$. Each test can tabulate the $J+1$ answers of $C$ on the known names and apply the rule in [the gate theorem](gap.md#two-extensional-tests). These are evaluations of exactly the given description. Repeated requests need no additional inputs. Verification inside that description includes **every** wire of the printed two compositions, comparisons, nonzero check and final Boolean output in $g$. When a different computation is included in the variable part of a predicate, its new gates must fit in $s$.

For explicit accounting even of the two test values, there is also the following version of the layout. It is optional since fixed test programs are ordinarily outside the object they read. After the predicate put a canonical readout for both tests, with no new input variables. For each of the $J+1$ fixed words copy the $g+s$ gates once, substituting the appropriate constant references for the raw inputs. Share these evaluations between the tests. Compute $J$ XORs of the invalid-name answers with $C(e)$. For each $i$ start from its designated XOR and accumulate the negations of all other XORs using $J-1$ binary gates, then XOR once with $C(e)$. Exactly

```math
f=(J+1)(g+s)+3J
```

additional gates and two more outputs suffice. Include $H(J)$ in the header, and use everywhere $`W'=\lceil\log_2(n+2+g+s+f)\rceil`$. The complete bit cost in this convention is

```math
H(n)+H(g)+H(s)+H(J)+(g+s+f)(4+2W')+(2n+4)W' . \qquad (4)
```

The readout positions are reserved and determined by the supplied graph and predicate. They cannot be reassigned as predicate gates. Every original suffix has such a print, of the same common length as all the other suffixes at that budget. The readout gates are constant as functions of the raw vertex. Even constant folding these values into the predicate could supply no more than the two constants already available. A purported readout need never be trusted. Recompute it or check the whole canonical printing. This variant concerns test values on the fixed query. A test on a **variable** interior description would have to pay its own circuit cost within the predicate. The main result uses (3) and does not rely on reserving any test gates.

The number of listed words and the count of gates in (3) are each bounded by its bit length $M$ up to an absolute factor. Even with linear scans of the wire table for each reference, a fixed machine can evaluate both tests in polynomial bit time. The extra readout construction in (4) has polynomial bit cost too. We give the remaining uniformity details next. All clocks, including preprocessing, recognition, length arithmetic, verification and evaluation, can be dominated by one $`(M+2)^c`$ with $c$ a constant for the fixed pair of languages. No advice or randomness is used.

## From a pair of unary languages to a pair of tests

Let $`L_0,L_1`$ be disjoint tally $`\Sigma_2^{\mathrm P}`$ languages. For each positive integer $d$ use the common form

```math
1^d\in L_i\quad\Longleftrightarrow\quad\exists y\in\{0,1\}^{p(d)}\ \forall z\in\{0,1\}^{k(d)}\ A_i(1^d,y,z)=1 .
```

Take strictly increasing polynomial widths at least $d$ by ignoring unused bits. The empty input may be treated separately. Fix the two matrix machines and polynomial clocks. For each $d$ print their bounded computations by the usual time unrolling with tape, state and head indicators, using one block of gates per time step. A clock of $T$ steps including input length needs at most a constant times $`(T+1)^2`$ gates by scanning all cells at each step, and all addresses are polynomial-time printable. Use the prescribed local computations once per block, with the side bit choosing the matrix **inside** that block. The block comparisons, per-column OR trees, pairwise activity test, muxes and explicit verification are all polynomial in $d$. In particular the verifier uses the very same block and column wires.

Choose a fixed increasing integer polynomial $g(d)$ bounding that count. Use identity buffers on $r$ for any excess prefix positions, with the buffered output as a copy of the corresponding successor coordinate. These additional wires are constant on each of the guard and counterexample comparisons. This gives one printed prefix per $d$, including the name of every wire. Put

```math
h(d)=N\big((p(d)+2)(2+p(d)+k(d))+3,\ g(d),\ p(d)\big).
```

This is strictly increasing, at least $d$, polynomially bounded and computable in polynomial time from $`1^d`$. Only the stated bounds on the common padding map are used. The reduction uses its exact integer value including all address widths. With (4) one obtains the same properties by using that formula throughout instead. No test reply is transported between these lengths.

Given $`1^M`$, scan $`1\le d\le M`$ for $h(d)=M$, generate the unique prefix once if present and check literal equality to the graph and verification portion. Reject out-of-range fields before allocating space. Every well-typed predicate suffix on this prefix is admitted. The two programs apply the extensional tests there and can use a common correct fallback on any other supported graphs. The construction does not test whether any suffix was produced by the upper-bound procedure.

For this one-graph family each active length has the same ordinary instance for both sides, with a known witness $e$. The number of invalid names is polynomial in $M$. The family also embeds in the larger domain of **all** ordinary printed graphs with a fixed polynomial upper bound on invalid names, for instance $`(M+2)^3`$ including the source. On every other eligible print test both by evaluating the predicate at the first valid name. Among the first one more than the bound many names, or all names if fewer, one is valid by totality. This scan has polynomial bit cost and can time out to a fixed bit outside the domain. If a verification wire is advertised on other prints, one can treat it as just another computed wire and check the actual graph directly. On every fixed graph the replies on equivalent predicate prints agree. This fallback does not require an all-input separator for unrestricted graphs.

Let $`B_i`$ denote unary lengths at which some query has a missed prediction by test $i$. The two fixed programs have

```math
B_i=\{1^{h(d)}:1^d\in L_i\}.
```

By disjointness, at least one coordinate is correct on every eligible query throughout each length. The surviving coordinate may vary. The extra-gate comparison in (1) is a statement about representability. These programs need not use the active test at a longer length on a copy of the graph.

## Upper bound and interpretation

On a polynomial-time typed domain, guess an entire request of length $M$ and universally exclude a valid witness attaining the predicted bit. This puts both failure languages in tally $`\Sigma_2^{\mathrm P}`$ for **any** fixed polynomial-time tests. If membership also requires the promised polynomial bound on invalid names, a violation has a polynomial list of distinct invalid names, checked using the actual graph. Its exclusion can go in the same universal block. The menu assumption gives disjointness. The upper bound is thus exact up to the common padding just specified.

Consequently, in the explicit shared layout, a tally $`\mathrm{NP}`$ upper bound for the length events of *all* such menus would hold **if and only if** every tally $`\Sigma_2^{\mathrm P}`$ language is in $`\mathrm{NP}`$. For necessity pair an arbitrary such language with the empty language, and unpad by the polynomial-time unary map. This is a realization of a richer quantifier pattern. We do not prove a strict class separation.

Choosing one correct coordinate from $`1^M`$ for each fixed menu is exactly separating its disjoint pair, returning one on $`B_0`$ and zero on $`B_1`$. Thus universal polynomial-time choice on this class of menus is equivalent to polynomial separability of all disjoint tally $`\Sigma_2^{\mathrm P}`$ pairs. By [unpadding](https://github.com/amcnamara/research-complexity/blob/4128eea6056f6998d40494e911a0a90b56beac7b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-calibration/length.md#unpadding-the-exact-condition) it would imply $`\mathrm E=\mathrm{NE}`$. In contrast, evaluation at $e$ is a uniform separator on our one-graph family and the bounded-invalid-name domain has the uniform scan above. There is no hardness implication here for an arbitrary separator of the full canonical pair.
