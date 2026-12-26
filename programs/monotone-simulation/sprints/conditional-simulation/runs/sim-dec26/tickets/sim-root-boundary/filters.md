# A positive test after projecting a restricted trace

Use the [one-child hypotheses and seven observations](transport.md#assumptions-and-rows). The ordinary K3 hypothesis supplies the signed DAG for $h$ as well as the description selection used **after** constructing the separators. This section gives a sufficient condition in place of any assumption on packings of minimal images. It asks for a representation of a restricted promise. We do not deduce that representation in general.

## Which count is charged

Fix one of the [contexts with column counts](transport.md#price-of-observing-all-increasing-column-tests). On an input row $x$ read its sequence of seven-bit columns in block order. Consider layered graphs with one step per position. In layer $i$ an edge is labeled by a possible low column $u$ and an emitted bit. It can be traversed when $`u\le x_i`$. Use specified initial and final vertices. All graph data are fixed before the input. Write $`\mathcal D(x)`$ for the set of **distinct emitted strings** on accepting paths.

Such a graph can require a candidate to have the fixed low type counts. Keep 128 counters only for the current block and check and reset at the end. It can test any fixed within-column rules. It can also test any specified $b$ signed clauses on low bits by storing $b$ flags and setting each when a literal in the guessed column satisfies it. None of these predicates use negative raw inputs. There are at most $`m^{O(1)}2^b`$ edges after expanding the counters and flags, polynomial in $n$ for $`b=O(L)`$. A bounded number of partial sums over polynomial ranges, or more with polynomial product of ranges, costs that product as a further factor. These are examples of filters on the possible rows, not assumptions that such summaries decide the seed. The graph may be nondeterministic and may have other states.

Supply a signed DAG for a bit $F$ on emitted strings. For an integer cutoff $`M\ge1`$ there is one positive circuit with the following promises.

1. It accepts if $`F(w)=1`$ for some $`w\in\mathcal D(x)`$, regardless of the count.
2. It rejects if $`|\mathcal D(x)|\le M`$ and all those $F$ values vanish.

Its gate count for graph size $G$ (vertices plus edges) and signed price $S$ is at most

```math
 M(m+1)^{O(1)}(G+S+1). \qquad (1)
```

Cap $M$ at $`2^m`$. Apply [the two label lists](calls.md#two-levels-of-additive-labels) to the emitted words, with $`7m+1`$ initial maps to cover all small output sets across inputs by the same union bound. The first bins number at most $`2M`$ and the second $`O((m+1)^2)`$. For fixed maps track the two bin indices at each vertex, adding the prescribed columns when the emitted bit is one. Gate each edge by the AND of those raw bits where its guessed column is one. OR incoming transitions. For each requested sign repeat allowing only edges emitting that bit at the specified position. A bin with several paths emitting the **same** word has exact signs. A witness of acceptance gives all its true literals even when there are other words. Conversely at small count there is a first map and a second map per first bin reducing the relevant guarded calls to single emitted words. The AND and OR order of [formula (5)](calls.md#two-levels-of-additive-labels) gives both promises. There are $`2m+1`$ passes per pair of maps and only polynomially many pairs in $m$. This proves (1). It pays for the positive gates including the signed calls, even when there are superpolynomially many paths per projected word.

For the matching lower scope require universal exact extension for all signed functions on emissions. On an input giving $M$ different outputs, compare the zero function and the $M$ different exact indicators, using [the same guarded calls](calls.md#why-the-price-is-at-least-the-multiplicity) and this **same input** in both runs. The baseline run must query all $M$ words. A source-dependent implementation has this count in the narrower complete consistent table model under its explicit coverage and consistency hypotheses. Neither requirement is inherent in merely separating positive and negative rows.

## A sufficient condition without a packing bound

Use at most $`n^H`$ positive pieces per context and at most $`n^H`$ graphs per piece, each with $`G,S,M\le n^H`$ for a fixed $H$. Each graph may have its own signed target and cutoff. Require the following two conditions at each large length.

* Each positive row has a piece where **every** graph emits some word accepted by its target.
* For each negative row and **each** piece there is at least one graph with at most its cutoff of distinct emissions, all rejected by its target.

Use OR over pieces, AND over the listed graphs of a piece. The second choice can vary arbitrarily with the negative row. It is never communicated. The two promises give exact separation for $`n^{4H+o(1)}`$ gates in a context. Empty domains admit constants. Crucially we need no count bound at all on a positive row or on the other graphs at a negative row.

For a concrete use take $`F=h`$ and emit an intermediate word between the candidate's $V$ and $X$. Require the graph to use the low profiles. It suffices that each positive in the piece has a path using its own columns. Every emitted word on a negative is contained in the negative's $X$, hence rejected. Thus the second condition reduces to a **count**. With only the terminal projection, [formula (4)](transport.md#how-many-direct-changes-are-possible) is an exact price parameter. With any block rule use the type formula there. A small value for even one rule suffices, regardless of the number of actual minimal images. No additional signed assumption is needed for this instance.

One can also take the positive pieces to be terms in a supplied disjunction on the **restricted** rows. Suppose every positive satisfies some term. For each term use a polynomial list of fragments, each consisting of $`O(L)`$ of its literal clauses tested on the low columns. A sufficient condition is that each negative and each term have at least one listed fragment leaving polynomially many distinct low terminal projections beneath that negative. The graph checks the fragment and the output test uses ordinary $h$. The fragment list can depend on the context. A polynomial cover of the full dense sparse promises by signed CNFs is [already excluded](anchors.md#the-promises-and-what-can-supply-them). This local filter condition only asks for coverage of the current positive rows and separately prices all the surviving candidates.

### What failure implies for the same laws

Suppose there is no width $`O(m/L)`$ rank with all comparisons at one polynomial price. Use the strengthened restriction [in (1)–(2)](transport.md#price-of-observing-all-increasing-column-tests) and the [joint laws](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#fixing-the-joint-pattern-and-charging-the-wires) with the exponent raised for (1) and the lists. For any fixed constants $`H,J`$ we can require the following on the **same pair of laws** for each selected start. For every menu as above, let $A$ mean that the positive condition holds on that row and $B$ that the negative condition holds there. Then

```math
 \Pr_+[A]+\Pr_-[B]\lt 1+n^{-J} . \qquad (2)
```

Indeed the positive circuit accepts on $A$ and rejects on $B$, so its directed advantage is at least the sum less one. In particular, for any one piece of filters each preserving every positive row and outputting only intermediate words, the probability on the negative side that **any one** cuts the distinct count to $`n^H`$ or less is below $`n^{-J}`$. This is simultaneous across polynomial lists, with no averaging over chosen partitions. For each list the exceptional negative rows may differ. This concerns newly obtained hard laws under failure. It does not assert that such laws exist on K3.

## A limit on using short fragments of a supplied term

This filter hypothesis has a genuine representation issue, even for a very simple accepting term. Use the [actual seed control](transport.md#a-family-of-adverse-rows-on-the-actual-seed) with $s$ changing blocks and $a$ core positions in each. Recall the minimal image $I$ and pivotal position $v$. Choose one extra terminal position of the high word in each changing block, outside $I$, giving positions $`e_1,\ldots,e_s`$. On a word $w$ use the term

```math
 C(w)=\bigwedge_{i\in I\setminus\{v\}} w_i\space
 \ \land\!\space
 \bigwedge_{u\in\{0,1\}^s}\space
 \left(w_v\lor\bigvee_{j=1}^s [w_{e_j}\ne u_j]\right).
 \qquad (3)
```

Every displayed mismatch is a literal. The second conjunction is exactly $`w_v`$, by taking the tuple of actual bits for $u$. Thus (3) has polynomial size in $n$ and tests containment of $I$. It can be made the **only accepting branch** on the designated positive in a signed circuit for the seed on the entire cube, by OR with $`h(w)\land\neg[I\subseteq w]`$ from the ordinary premise. This remains a general signed DAG. Even a sparse anchor can use this exact source with the common padding in the control.

Fix any $`K\gt0`$. On the negative, consider the terminal projections of structural candidates. By [the exact count](transport.md#a-sharp-count-with-every-column-test), these choose independently one omitted position in each of $s$ sets of size $`a+1`$. They all lack $v$. **Every** fragment of at most $`KL`$ clauses of (3) still leaves at least

```math
 2^{(3/2-o(1))s\tau}
 \qquad (4)
```

distinct projected words. Indeed the chosen unit clauses exclude at most $`b_j\le a`$ possible omissions in block $j$, with $`\sum_j b_j\le KL`$. No designated extra $`e_j`$ is a unit clause. The log of the number remaining is at least

```math
 \sum_j\log_2(a+1-b_j)\space
 \ge (s-KL/a)\log_2(a+1)
```

by the chord bound for the concave log. In the uniform product of remaining choices there are at least $`s-KL/a`$ blocks with at least two options. In each such block neither value of the designated bit has probability exceeding $`a/(a+1)`$. Each of the other clauses therefore removes at most a fraction

```math
 \left(\frac{a}{a+1}\right)^{s-KL/a}\space
 \le\exp\!\left(-\frac{s-KL/a}{a+1}\right).
```

Multiplying by $`KL`$ still gives $`o(1)`$ since $`a=\Theta(\ell^{3/2})`$ and $`s=\Theta(L)`$. This proves (4) even if the fragment can be chosen after seeing the high row. Padding positions are fixed in the candidate family. Thus direct filtering by a few original clauses cannot always control the number of distinct candidate words. A simplification to the single unit $`w_v`$ in place of the second conjunction immediately removes this effect. The example does not limit rewriting a particular source, processing (3) as a whole by a small graph or intersecting many filters before evaluating the source.

## Paying for the full rank

Here is the precise implication of the menu condition. Fix the constants of the shift construction, including the allowed exceptional fraction $`\eta`$, and use fixed polynomial bounds in the condition. For all sufficiently large lengths, require it in every remaining restricted context of the [trace construction](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#fixing-the-joint-pattern-and-charging-the-wires) with the additional column tests above. One can ignore contexts handled by the short bands. It suffices to cover all starts $`p\ge K m/\log_2\log_2 m`$ up to $`m-r`$ except at most $`K m/\log_2\log_2 m`$ of them, for a fixed $K$. Then some **one rank** $`0\le\rho\le W=O(m/L)`$ has all thresholds of $`2\rho+h`$ positive of total size $`n^{C_0}`$ for a constant $`C_0`$.

To check the costs, let $`n^P`$ cover a supplier. The row length $u$ and all polynomial multiplicities below have fixed bounds.

1. Follow the [parent's two guards](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#restrict-to-inputs-still-needing-the-terminal) and [extra replay](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#why-passing-to-a-minimal-support-costs-no-extra-gap). Per binding pay for $`2d+O(1)`$ suppliers up to constant duplication, $`O((d+1)(m+r)^2)`$ gates for counts and clips, both separate endpoint tests and the common one. All address bits are present. The virtual minimal subset $V$ on positives is used to prove separation. After gluing, substitute $U$ in its place by positivity, since $`V=U`$ already on negatives. No ideal child or minimality computation is free in the final circuit.
2. Split by the constant list of weight and address labels, including all column-test weights, and the polynomial list of assigned partitions. Pay the product of the positive and negative list sizes by [AND and OR gluing](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#gluing-at-a-shared-position). For $B$ blocks and any word's gap $`g\le 7r`$, the [block transfer](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#short-labels-of-count-vectors) uses modulus $`M_g=1+(g+1)\binom{B+g-1}{g}^2=2^{O(L)}`$, at most $`\prod_{f\in\mathcal F} M_{g_f}^2`$ label pairs in all, and $`O((m+B+1)m^3 M_g)`$ positive gates per word per pair for the count and sign tables up to polynomial overhead. Since $`|\mathcal F|`$ is fixed this is polynomial. Common patterns themselves could be far too numerous to list.
3. For each pair use [the all-length selector](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#choosing-among-more-than-polynomially-many-contexts) on those signs. With $`T=n^{4H+o(1)}`$ gates per context or the larger short-band price, a description takes $`D=O((T+1)\log(u+T+2))`$ bits. Test extension of a prefix by one existential block for a description and one universal block for row correctness. The row predicate, including minimality by testing each deletion, labels, both traces and the context, has ordinary polynomial size. For a predicate of size plus input length $S$ each quantified block uses a compatibility graph on $`O(S)`$ vertices after padding and [ordinary K3 at length eight times the squared vertex count](https://github.com/amcnamara/research-complexity/blob/8fb51528d0eb5aab1b30aa6685c7c63bd931db78/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-restrictions/restrictions.md#a-separate-restriction-for-every-small-tree), hence $`O((S+1)^{2A+2})`$ gates for $`A\ge1`$. Apply twice and pay $D$ copies for successive prefix bits and both polarities, plus $`O((u+T+1)^3)`$ positive gates for description evaluation. The selector checks a circuit, without recognizing the filter hypothesis.
4. For (2), raise the internal degree for the requested tests. In the absence of hard laws, [finite voting](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#positive-tests-and-implications) adds $`N=\lceil8(2u+1)n^{2J}\rceil`$ test copies and $`O(N^2)`$ gates in a context. Apply the preceding selection and gluing at this larger price. This gives (2) by the same contrapositive even though the final laws may depend on the degree.
5. Use [the aligned interval count](https://github.com/amcnamara/research-complexity/blob/1457328a3c3a919c46145391935db3ec13578b07/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-jumps/move.md#many-starts-are-needed) with span $r$ and the [short bands](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) on the omitted range, exceptional blocks and ends. One residue class uses at most the total exceptional count divided by $`r+1`$. At span $`\lfloor L/\log_2\log_2 m\rfloor`$ the short tests cost $`n^{A+5/2+o(1)}`$ together. The total interval count is $`O(m/L)`$. Take $`\rho`$ to be the interval index from zero. Its even cuts are entry weight thresholds. At each odd address AND the agreement test with entry into the interval and OR with entry into the next one. All addresses, including out-of-range constants, need only a further polynomial in $m$ for repetitions and counters. Take the degree $`C_0`$ after these products.

This implication moves the missing premise to the existence of the filters. The claim that an arbitrary given signed test should itself provide the requisite short fragments fails by (3)–(4).

[Filters.lean](Filters.lean) checks equal projections with different paths, the order of the two choices, rejection by containment and the identity in (3). [filters.py](filters.py) checks 10,368 signed tables on 1,296 inputs with redundant completions, four different choices of sufficient filters and 192 conditional frequency bounds. It also enumerates every fragment through four clauses in a small instance of (3).
