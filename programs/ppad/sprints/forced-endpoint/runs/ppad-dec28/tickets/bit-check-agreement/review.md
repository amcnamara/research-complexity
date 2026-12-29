# Independent check of agreement on every endpoint

**Confirmed for `promise`.** The [pinned trace construction](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) gives a polynomial-time bijection on answers that preserves orientation and the value of the label circuit. A conservative count gives locality at most 12 and width $`O(r)`$. This review covers only `bit-agreement/traces.md` at `b0788d5989d3f34732c4eefdc782c913de70b683`. It excludes subsequent results, comparisons with other search conventions and any optimality or hardness claim.

I had checked the baseline endpoint model and seen the sprint and parts of the Exact-EOL literature. I froze the adverse test before seeing this parent proof. The first risk was a global label flip when $`L(0^n)=1`$. I also tested whether an invalid trace could duplicate an answer. I checked the whole edge relation on small fixtures, including a deliberately omitted test, and derived the general incidence conditions below.

## Which words can have an edge?

Fix acyclic circuits $S,P,L$ of fan-in at most two on $`n\ge1`$ input bits with $n,n,1$ outputs. Count $r$ as $n$ plus their combined gate count. At $`s=0^n`$ require $`P(s)=s`$, $`S(s)\ne s`$ and $`P(S(s))=s`$. For the original mutual graph write $`o(x)=[P(S(x))=x]`$ and $`i(x)=[S(P(x))=x]`$. Let $A$ be the full trace in the pin, of width $h$ and maximum depth $D$. Include the input bits, the two flags and a dedicated wire for $`\ell(x)=L(x)\land[x\ne 0^n]`$.

**Independent check of the auxiliary registers.** Take any proposed direction and its reverse. For one test let $b,c$ be the two failure bits. Applying $`T_b(a,u,v)=(b,a\land\neg v,u)`$ followed by $`T_c`$ returns to the starting triple exactly when

```math
a=c,\qquad u=b\land\neg u,\qquad v=a\land\neg v.
```

A Boolean equation $`w=t\land\neg w`$ forces both bits to zero. Hence the round trip requires both tests to pass and all three starting bits to vanish. These conditions also suffice. Each triple is independent and the data maps ignore them. Thus a direction exists **exactly** when the data maps return, the data at both ends pass all tests, and the starting triples are zero. This excludes every incident edge at a corrupt word, including loops.

**Uniqueness of passing data.** A legal unary clock has a unique length $`t\in\{0,\dots,D+1\}`$. The pin's index is $`j=t-1`$. In a full register, fixing the input determines even unused gates by depth induction. In a partial register, freeze the opposite full register. Its designated outputs now supply constant input bits to the partial trace. Each position of depth below $t$ must match its rule and all later positions must be zero. Induction gives exactly one such word. Recomputing the rules at a new length $`u\le t+1`$ works because every retained or newly exposed gate has all parents below $t$. This justifies both shifts, including growth from the empty clock and erasure of the last input layer.

There is one hub $H(x)$ for each input $x$. The right register there is blank. At a forward tag the left register determines $x$ and $`o(x)=1`$ identifies the mutual edge to $`y=S(x)`$. At a reverse tag the right register determines $y$ and $`i(y)=1`$ identifies $`x=P(y)`$. This works even for an empty opposite register. Consequently each mutual edge has exactly one interior word at each tag and length. The tags and clocks distinguish positions, and the full register distinguishes edges at a given position.

## Orientation, inverse and first bit

On these words the forward rule grows the right prefix, changes tag at full length, then shrinks the left prefix. The reverse rule undoes each step. At the tag change both sides represent $`(A(x),A(y))`$ since both proposals match. The two empty-prefix transitions copy the appropriate full register to or from the hub. All these moves preserve validity. Thus every interior word has both directions. Each path has $`2D+5`$ edges, including the cycle replacing a loop.

At a hub a present proposal goes to a distinct interior word whose reverse returns. An absent proposal stays at the hub and becomes mutual only if **both** proposals are absent. The actual hub flags after these self proposals are therefore

```math
(o',i')=(o\lor\neg i,\ i\lor\neg o).
```

The only change is $`(0,0)\mapsto(1,1)`$. This detail matters for exact incidence even though neither type is an endpoint. The oriented endpoints are precisely the clean hubs of original oriented endpoints. This reasoning applies separately to every component.

Before renaming, the clean hub of $s$ has predecessor proposal equal to itself, a distinct first forward step, and an exact return from that step, by the three original source conditions. Put the left $`\ell`$ coordinate first and translate by the correspondingly ordered clean hub of $s$. Conjugating both maps by this permutation of the cube sends the hub to $`0^m`$ and preserves all three vector conditions. Since $`\ell(s)=0`$, translation leaves the first bit unchanged even if $`L(s)=1`$.

Encode $x$ by evaluating one trace and renaming its clean hub. Invert the renaming and read the left input bits to decode. This recovers $x$ for every encoded hub. Conversely, every answer was proved to be such a hub, so re-encoding its decoding recovers the entire word. Both operations are polynomial time. At every answer $`x\ne s`$ the first bit is $L(x)$. Both unanimous sides and mixed labels are preserved exactly.

## Cost including wiring

The circuits for both compositions need one extra copy of each map. Equality trees and the source and label tests use $`O(n)`$ further gates. Direct references handle repeated pins and arbitrary input occurrence. Thus $`h=O(r)`$ and $`D\lt h`$, with constants implemented by ignoring a designated input. A register stores one bit per wire over all depths.

For an explicit count, use two tag bits. Use one check per register position, choosing the appropriate blank, partial or full test by tag. Add a tag check, the empty-clock check at the hub, $D$ adjacent clock checks and two conditional degree checks. Then the test and width counts are

```math
q=2h+D+4,\qquad m=2h+2+(D+1)+3q=8h+4D+15.
```

For a single data output, take the union over its branches **before** counting named coordinates. Two tag bits, the two clock ends, up to three neighbouring clock bits at its layer, one hub flag for the chosen direction, the two same-position data bits and at most two rule inputs suffice. An input rule reads one opposite output pin in place of the two parents. This gives 12. Clock and tag outputs and each individual failed-test bit fit the same bound. The remaining two triple outputs read at most two old triple bits. An invalid tag can use a fixed local default. Neither the fixed XOR nor the coordinate permutation enlarges support.

A topological scan identifies these fixed references. Tabulate each output on at most $`2^{12}`$ patterns and print its indices in $`O(\log(m+1))`$ bits each. This takes deterministic polynomial time on the explicit lists and $`O(r\log(r+1))`$ output bits for both maps. The encoding needs no promise test and no traversal of the graph.

## Verification record

The [finite check](incidence.py) uses two unrestricted symbolic words. For each fixture Z3 4.15.4 checked whether the local proposal equations disagree anywhere with a literal list of directed path edges and completed hub loops, or any of the three zero-source conditions fails. All eight intact fixtures returned `unsat`. The code also compares the listed oriented answers and their first bits against independently supplied original maps and labels.

| Fixture | Bits per word | Mutual edges | Answers |
|---|---:|---:|---:|
| One-bit source, each of four label functions | 139 | 15 | 1 |
| Two disjoint paths with mixed labels | 195 | 30 | 3 |
| Aliased output pins and unmatched proposals | 195 | 17 | 1 |
| Two loops away from the source path | 247 | 51 | 1 |
| Detached two-cycle | 267 | 57 | 1 |

**Negative control.** Disabling only the last left-wire check in the constant-one case gave `sat` for an extra edge. Flip that unused gate bit at the source hub and at its first forward step. Both transitions copy it, and the altered hub still proposes itself backwards. The altered hub is now an extra source away from zero. Checking every wire, including unused ones, rules out this duplicate.

[Lean 4.19.0](Agreement.lean) checks prefix uniqueness and refresh for lower-depth rules, the exact register condition, the source equations and the oriented bijection with both inverse laws. The `Data` hypotheses on the unpadded paths, the concrete renaming and label equation, and the circuit and wiring costs are discharged in prose above. The finite checks use the equations directly. They do not verify a serialization implementation. The printed axioms are confined to `propext`, `Quot.sound` and `Classical.choice`. The one-triple test and left-inverse theorem use none.

Run from the repository root with `z3` on the path.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement
python3 -B "$ticket/incidence.py"
(cd lean && ~/.elan/bin/lean "../$ticket/Agreement.lean")
```

**Boundary.** The pin attributes the triple rule to Lee, Lemma 3.1. The calculation here is self-contained and makes no priority claim. The implication starts with a label correct on **all** answers. Correctness only at the reachable sink leaves the disconnected component uncontrolled, as in the mixed fixture. The construction supplies neither such agreement for arbitrary instances nor a separator lower bound.
