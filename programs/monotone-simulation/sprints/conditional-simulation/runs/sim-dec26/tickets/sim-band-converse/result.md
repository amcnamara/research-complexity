# What saturation says about positive bands

**BAND · sim-band-converse · [partition](../../../../../../OBLIGATIONS.md) · candidate**

The [parent trimming argument](https://github.com/amcnamara/research-complexity/blob/b7e1b439d93a5d86959be2331202241ed80385f9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight/trim.md) made **all** lower no inputs have rank zero and **all** upper yes inputs have maximum rank. This is sufficient for the two positive end bands. Retention of every run in the fixed layouts has a different consequence. It gives positive answers on specific sets of comparable words. Those sets can suffice to construct a saturating source even when positive end bands as wide as the trim are excluded.

**Decision.** For the direct and plain nested layouts with extreme branch pins, at a single polynomial degree the existence of a saturating source at even a quadratic logarithmic trim is equivalent to ordinary polynomial size. Under the separate matching premise a positive band of that width is impossible. A conclusion about **some** diverging width with unrestricted positive gates would solve precisely the original conditional band problem. The result here reduces that question to its original premise and rules out a class of extractions. It gives no lower bound excluding all slower diverging widths.

## Three scopes of the converse

| Question | Result |
|---|---|
| What follows for the very same signed circuit, with any initial rank? | [Cones (1)](cones.md#necessity-on-comparable-words). Every retained fall spends exactly one rank. The first and last odd cuts answer respectively below every first yes and above every last no. If there is just one run a positive cut answers the entire promise. |
| Can one force a positive end band of the trim width? | Conditional failure for either fixed layout, even jointly. [Graphs (5)–(8)](graphs.md) preserves any supplied polynomial run count for trims through $`\lfloor\log^2 n\rfloor`$ with stable pins. [The matching comparison below](#why-the-trim-width-fails) excludes even one such end band at every fixed polynomial exponent when the width is superlogarithmic. |
| Can one force any growing band of full layers at one degree? | [The equivalence below](#the-unrestricted-growing-width-question) holds for unrestricted positive circuits. For positive extraction from suffixes, [the two-layer obstruction](extract.md) already holds with arbitrary vertex relabelings, even after supplying nearly every raw edge in a full graph block. |

### Exact source, masks and cost

Take Kardeş v1 K3 with $`\varepsilon=1`$ and its original seed choices, at all sufficiently large lengths. The promise includes every input on the $d$ consecutive total weights $`[P,U]`$ in the middle third. Use nonuniform exact DAGs with binary AND and OR, unary NOT including input negations, free constants, wires and fan-out. The key is the ordered tuple entering the NOTs followed by the answer. Use one plus actual adjacent answer drops in the ordered distinct keys, including joins after restriction. The supplied signed size is $s$, the number of runs is $M$, and $`L=\log_2 n`$.

For the redesign assume $s$ and $M$ polynomial, with no condition relating the order of old ranks to weight. Pick the fixed data vertices and exterior lists first. Use the same $`\lceil\log_2 M\rceil`$ data edges for the code before choosing any blocks. All legal ignored and exterior fills are allowed. In [the direct and plain nested cases](graphs.md#statement-and-scales), at the extreme branch words the redesigned source costs

```math
O\big(M(s+n^2+1)\big)\quad\text{gates},\qquad
\lceil\log_2 M\rceil\quad\text{NOTs}.
```

At every mixed weight every code has a yes below a graph with at most two vertices per part, and a no in one of two multipartite ranges. [The local tests](graphs.md#graphs-giving-both-labels-with-local-positive-answers) handle deletions of the former and additions to the latter. A common rank comparison [clips the old rank](cones.md#sufficient-local-hypotheses-for-prescribing-ranks) on these regions. The hard inputs that are incomparable to the chosen witnesses need no positive answer from those tests. This resolves the overlap problem without a chain assumption about the witnesses.

For $`1\le h\le\min(d,\lfloor L^2\rfloor)`$ the new source has all $`2M`$ keys on every mixed block of width $x$ satisfying $`d-x\lt h`$, with both answers at every address. Concatenating $a$ such signed blocks costs **exactly** $`aM`$ runs including their joins. For any fixed opposite branch words the result holds at $`h=O(L/\log L)`$ with a further polynomial cost. [Fixed logarithmic panels](panels.md) can also be included, at an exponent depending on the panel bound. No claim here preserves the old gate cap or forces an arbitrary supplied source already to have these keys.

### Why the trim width fails

Use the [three-slot matching premise](panels.md#the-reverse-order-of-choices) separately. It is unnecessary for any saturation construction. For any fixed positive price $`n^D`$ choose its host on $`a=\lceil c_0(D+1)L/3\rceil`$ vertices per shore. Its at most $`3a`$ actual edges require more than that price for perfect matching. The following is the consecutive-layer case of [the earlier cap](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#putting-the-control-inside-both-targets).

Take opposite extreme branch words. For the graph vote with clique target $`b_v=\lceil v/2\rceil`$, use a padding clique of $`b_v-a-1`$ vertices joined completely to an anchor and one vertex per actual host edge. Put a variable on each anchor incidence to an edge vertex. Join two edge vertices exactly when their two host edges share neither endpoint. Isolate the rest. A clique of size $`b_v`$ requires the anchor and $a$ compatible edge vertices with their incidences high. Conversely a perfect matching supplies that clique. Every variable appears exactly once. Place zero flags at the start of the proposed positive band by **one fixed** ignored filling, possible since all active bits fit below that start and the ignored positions exceed it. Width at least $`3a+1`$ covers the whole cube. A positive answer on that band contradicts the premise. Thus any superlogarithmic end width fails at every fixed polynomial price.

There is also a price-specific obstruction **to retention itself**. In a panel placement chosen for the final signed price, if a full test fits above a zero-flag mixed block, a maximum-rank no in that block would force the last cut to compute matching. [The reverse order calculation](panels.md#the-reverse-order-of-choices) gives the strict loss. Fixing a panel of logarithmic shore before allowing a new degree is compatible with saturation. The degree in the panel upper bound depends on that shore coefficient. The unpanelled layouts require no such coefficient.

## The unrestricted growing width question

Fix $`h=\lfloor L^2/2\rfloor`$, $`d=2h`$ and one central window of that width per large length. Full placements fit because the nested graph can have $`u=\lfloor v/128\rfloor`$ vertices and both mixed lengths are linear in $n$. Consider the following family properties with one polynomial bound in each property, allowed to differ between them.

* **O** gives ordinary exact polynomial-size K3 circuits for all sufficiently large lengths.
* **S** gives polynomial-size signed sources on those windows retaining all their runs on every permitted mixed placement losing fewer than $h$ layers, in either one or both of the stated extreme-word layouts.
* **E** gives positive polynomial-size answers on a common band of full K3 layers of some width tending to infinity within the stated windows. The band may vary with length.

Then

```math
\mathrm{S}\iff\mathrm{O},\qquad
(\mathrm{S}\Rightarrow\mathrm{E})\iff(\mathrm{O}\Rightarrow\mathrm{E}). \qquad (11)
```

**O implies S.** Use the supplied circuit on the window, [the singleton rank](extract.md#starting-order) and (5). From size $s$ this gives size $`O(d^2(s+n^3))`$ with $`M=d`$. Take the construction parameter even as large as $d$ to include all mixed singletons. The fixed panel variant also works at its stated cost. In particular the forward implication works if S is strengthened to require $`M=d`$, and still holds if any polynomial run count is permitted.

**S implies O.** One signed circuit of size $s$ on even a single central layer of weight $P$ suffices. For each possible active weight $k$, use a copy with exactly $`P-k`$ ignored ones. This lies in range by the active and ignored lengths. Select the correct copy using signed equality tests of active weight and OR the gated answers. Cost is $`O(n(s+1)+n^2)`$, allowing arbitrary attained rank. No extra quantifier over larger input lengths is needed.

Both implications use fixed polynomial prices throughout. They also hold along a given common subsequence of lengths with their eventual quantifiers restricted to that subsequence. A universal converse allowing the premise at *some* growing trim on central windows would include these particular S examples. Conversely if O implies E, every centrally promised signed source already supplies O. A growing band can be moved to either end of any such growing window by shortening to the smaller width and applying [the ignored-prefix shift](https://github.com/amcnamara/research-complexity/blob/cbf6506143530cb9c7d5157969d540ef378ec9d1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/layers.md#one-circuit-for-both-endpoint-tests). A central positive band of width $g$ also gives at most $`\lceil n/g\rceil`$ positive intervals in that selector. This is why (11) leaves the original fixed-degree difficulty intact.

If the source is required to have a special smaller polynomial $M$, such as $`M=o(d)`$, (5) still preserves it when supplied. Existence of such a signed window with saturation is equivalent at polynomial cost to existence with that run count **without** saturation in these layouts and scales. O alone was used to obtain $`M=d`$. No assertion supplies $`M=o(d)`$ from O. No unconditional ordinary-size witness for K3 is claimed. The conditional counterexample at the trim scale uses O and the matching premise together.

## Checks, attribution and next decision

* [Cones](cones.md#verification) and [the extraction test](extract.md#checks) cover the first and last falls, interpolation and the adverse two-layer pairs. [Graph checks](graphs.md#checks) and [panel checks](panels.md#verification) cover the local domains and colorings. The three Lean files use Lean 4.19.0 at trust zero. The Python controls are finite. The reductions, graph asymptotics and polynomial counts are hand derivations. Independent review of this candidate remains open.
* Main inputs are [Kardeş v1, Section 3 and Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=6), [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), [the reviewed suffix interface](https://github.com/amcnamara/research-complexity/blob/5e30bcb7f6efc77df2b69d245d7721f5a0650e67/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs/review.md#what-forces-the-lower-bound), and [the matching reduction](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/native.md#the-logarithmic-scale-and-what-survives). The external [matching declaration](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L120-L156) is a separate input, inspected without a new dependency build.
* The comparison included program and local searches for rank interpolation and occupied ranks, the academic index for multipartite cliques, and the two-choice and perfect hashing antecedents linked in the proofs. Local semantic coverage was stale in part. The academic indexes include arXiv updates through December 25 and partial citation data. The claimed increment over the parent is the local interpolation, simultaneous growing trims, matching quantifiers and the relabeled two-layer test. Priority outside these comparisons is open.
* **Next decision.** A further converse needs a way to handle incomparable words. One concrete test is to seek positive coverage of all lower no words by first-yes down-sets, or all upper yes words by last-no up-sets, for a *chosen* representation. Another is to measure the runs remaining after actual positive simplification on a placement. Persistence of all old falls on fixed placements alone contributes no new existence premise in (11).
