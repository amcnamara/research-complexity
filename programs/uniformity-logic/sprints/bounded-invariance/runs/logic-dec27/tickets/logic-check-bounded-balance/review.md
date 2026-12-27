# Exact balance under a fixed degree cap

Statement-only CHECK of [logic-symmetry-degree](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/result.md) for [symmetry](../../../../../../OBLIGATIONS.md). The [review record](../../results/logic-check-bounded-balance.json) preserves the test, exposure and source list. I checked the sixteen digests of the linked ticket and its record at `65c92b2356fd6c203e4bb7815879cd642ee42c06` and used `git show` for the proof and controls.

## Verdicts

Write $`B_D`$ for existence through the supplied unary bound of a positive size $n$ and **one** labelled simple undirected graph of maximum degree at most $D$ with $`2b=n`$. Here $b$ counts vertices for which setting the unique first point there makes the sentence true. Only equality, adjacency, a singleton $F$ and two reusable first-order names are available. Write $W$ for existence through the bound of a positive size and **one** finite relational structure where two choices of auxiliary linear order give different truth values for a supplied least fixed-point sentence.

| Assertion about a single deterministic algorithm, polynomial per fixed description | Decision | Decisive check |
| --- | --- | --- |
| For each fixed cap zero, one or two the balance algorithm exists | **Confirmed** | Count component contributions with the rest of the graph held in the appropriate logical type. |
| A degree-three balance algorithm gives an order-disagreement algorithm | **Confirmed** | Every balanced graph supplies at least one accepting square that fits the requested bound. |
| An order-disagreement algorithm gives a degree-three balance algorithm | **Confirmed** | Match the ranks of the two classes of starts and vary the first element of the order. |

Both questions reject zero. All transformations fix the output description before seeing the bound. The uniformity claim needs no effective polynomial degree for either hypothesized inspector. The equivalence leaves their existence at degree three open.

**Prior exposure.** Before the freeze at 13:36:20 UTC on 2026-12-27 I had reviewed earlier half, order, path, clock, power and minority arguments, including bounded-degree locality. A prior overview mentioned the degree-three cell idea, the horizontal-letter example with 107 true and 321 false starts, and using exact half to force coverage. I knew two-name type arguments and had seen program summaries and search listings. I had not deliberately opened this degree-three proof for this assignment before freezing. In particular the reverse comparison and timer were familiar. My tests targeted cancellation across components, ambiguous local ownership, identifications across seams, and the two directions at the inclusive boundary.

## Degree at most two

Here is a direct bounded check independent of the [word proof](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/paths.md). A connected component is a path, including a singleton, or a cycle of at least three vertices. A walk from an endpoint cannot branch. Without an endpoint a nontrivial component closes into a cycle. For cap one keep only paths with at most two vertices, and for cap zero only singletons. At cap zero every start is equivalent.

For a sentence of rank $r$ and bound $J$, list the allowed connected components through $J$ up to isomorphism. To summarize one without the mark, set $F$ empty. The rank-zero type of an assignment records which names are set and all defined atomic answers. The next type retains the old type and, for each name, the set of old types obtained by assigning any vertex to that name. Take the type at the empty assignment after $r$ rounds. For fixed $r$ only finitely many types occur because each step uses two subsets of a fixed finite set. They are effective by tabulating assignments to both names, allowing an unset value for either name. Use one common numbering of equal records.

**The outside graph matters.** Iterate over every possible vector $d$ of counts of the unmarked component types, each clipped at $`r+1`$. To score a component $C$ of type $u$ with $`d_u\gt0`$, keep $C$ itself. For each type $s$ add copies of any listed representative, in number

```math
 \min\{r,\ d_s-\mathbf{1}_{s=u}\}.
```

Compute $`b_C`$ by testing all first points in $C$ in this surrounding graph. Only the marked copy is scored.

To justify this, consider any actual union having final vector $d$ and the given copy of $C$. Remove that copy from the counts. Both outside populations now agree up to $r$ per type. In $r$ moves pair the marked components by the identity. When a previously untouched component is chosen, pair it with a fresh one of the same type. At most $r$ new components can be touched. Within a pair use the local type correspondence, which permits rebinding either name in either direction. One may keep old local assignments for names that have moved elsewhere, overwriting them on their next local use. Only names currently in the component are compared globally. Equality and adjacency across components are both false. This gives agreement by induction on formulas through rank $r$. It also explains the extra unit before subtracting the marked component.

For each fixed $d$ start with size zero, all counts zero and signed sum zero. Append any allowed component with positive final entry, adding its size, clipping the updated count at $`r+1`$, and adding $`2b_C-\lvert C\rvert`$ to the signed sum. Keep sizes at most $J$. Require a **positive** final size, exactly the chosen clipped vector and zero sum. Every run ending this way describes an actual disjoint union on which the scores are correct. Every balanced witness gives such a run. An arbitrary bijection supplies the labels.

There are $`O(J)`$ choices of component, a bounded number of vectors for fixed sentence and $`O((J+1)^2)`$ size and signed sum pairs per vector. The scoring graphs have $`O_r(J)`$ vertices. All type tables, evaluations, additions, storage scans and unary input handling cost polynomial time per fixed sentence. There is no uncomputed advice.

In the parent's word argument the mark substitution is checked at **all** positions in the entire word before projecting away the block information. This likewise preserves remote tests. For the bounded question one can propagate automaton states and signed sums one symbol at a time through the horizon. Epsilon-free transitions and a positive length guard suffice. My decision needs no claim about computing an unbounded minimum.

## From an algorithm for degree three to one for order disagreement

### Getting one computation at a controlled time

Given the fixed-point sentence $`\chi`$, let $`W_\chi(j)`$ denote disagreement at exactly $`j\ge1`$. On $j$ unary marks a nondeterministic evaluator writes **one** table per relation and two lists, each verified to contain every element once. Both evaluations use those same tables. A nullary relation contributes one bit. The empty vocabulary needs no guessed tables. A one-element order is unique, so disagreement there is impossible. This also catches an erroneous construction allowing the underlying tables to vary with the order.

There is a computable polynomial clock for this particular evaluator. At arity $a$ there are $`j^a`$ tuples. A positive fixed point from empty allows at most that many strict increases, followed by an equality test. Charge a full new table at each stage, with table lookups by scans, and recurse on the smaller formulas at each tuple. First-order quantifiers, list validation, guessing and work-tape setup all have effective polynomial bounds too. This recursion on fixed syntax allows enormous constants and nested iterations. Choose $`d\ge1`$ with $`(j+2)^d`$ strictly above the total for all positive $j$, absorbing coefficients using $`j+2\ge3`$.

A blank machine guesses a positive length. In parallel on the input and timer tapes it writes the left delimiter, the marks and the right delimiter. Writing the last delimiter steps back onto the last mark. Return over the marks and spend one step at zero. This costs $`2j+3`$ steps. Each timer receives signals, traverses $`j+1`$ spaces and on the next signal stays, reverses and relays. A simultaneous tape instruction can propagate several such relays at once since their number is fixed. Thus the first final signal is at tick $`(j+2)^d`$. Retain any early result and accept only on that signal with a positive result. An infinite initial guess yields no accepting history. The exact accepting times are

```math
 \tau(j)=2j+3+(j+2)^d,\qquad j\ge1,\quad W_\chi(j).
```

This machine specifies finite local witnesses. The inspector translation is deterministic.

### Verifying the graph reading

In [the pinned construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md), for an alphabet of size $Q$ take $`k=Q+10`$ and $`c=3+8(k+1)`$. Each cell has three hubs, eight arms of length $k$ each with one additional leaf, and a tail of length $c$. The total is $`2c`$. A join of two arms goes between their tips, so the hub-to-hub length is odd. Even a permutation loop uses distinct tips. The largest degree is three.

I checked how the apparently many names are implemented. Given previously defined unary formulas, their Boolean combinations and neighbor sets are unary formulas. Inhabitation and uniqueness use at most two names. A neighborhood equality can be tested pointwise. All subformulas start from $F$, so an inner quantifier can shadow the other name without losing an external value. For example, from a current singleton $U$ one can exclude leaf neighbors by requiring a neighbor outside $U$ at the candidate. For any fixed number of steps this gives finite syntax. Equalities of two walk results are equality of the resulting singleton sets. The two successive levels of cell checks have finite depth, including for walks returning to their origin.

At a genuine hub all code leaves are at depths through $`k-1`$ since the largest code is $`9+(Q-1)=k-2`$. No arm has joined another at these depths. From a tail position at distance $i$ from its root the two root leaves occur in the rootward direction at depths $`i+3`$ and $`i+10+j`$ for letter $j$, within $`c+k`$. The other direction, when present, has just the free end. These tests use existence of paths in successive distance layers, definable by recursively adjoining neighbors and intersecting layers backwards. On malformed graphs a successful designation must still pass every exact neighborhood check and locate the actual first point on the tail.

**Why no two cells can both claim a position.** For this external argument delete the leaves once. A hub is now a vertex of degree three. Send a deleted cell position to its original neighbor and leave the other positions fixed. This map is intrinsic to the graph. Consider a chain $`a_0,\ldots,a_{2k+1}`$ from a hub through its arm and the opposite arm to the next hub. Every position at indices one through $`2k`$ is a nonhub with all remaining neighbors at the preceding or following index. This uses the reciprocal tip and the **other cell's** neighborhood check. It holds before any claim that cells are disjoint.

From $`a_i`$ with $`i\le k`$, a walk of length at most $i$ can end at a hub only at $`a_0`$. Indeed lift its successive steps to adjacent indices. The index stays at most $`2i\le 2k`$ and cannot reach zero before the last step. The inward path reaches zero in exactly $i$ steps. For the reduced tail use the same reasoning with arm length $`c-1`$, repeating the last remaining position once and reflecting back towards the root. All actual neighbors are still represented. No walk needs to take a fictitious loop. For a hub itself use index zero.

If a position has two descriptions, take the shorter inward path and apply the other description's bound to it. The hubs coincide. The root has the tail and codes $`2,9+j`$, the horizontal hub has $`3,4,5`$ and the vertical hub $`6,7,8`$. These disjoint code sets fix the hub's role. The latter two have an intrinsically determined route to the root by codes three and six. At that root the letter and all positions are unique. [Arms.lean](Arms.lean) proves the path and separation steps given these local conditions.

If $m$ distinct checked cells occur and $b$ starts pass, then

```math
 2b\le 2cm\le n.
```

At positive equality every position is covered and every tail point votes. A defective component cannot borrow a surplus from any other component. Each cell therefore enforces its rule. The specified joins pair outgoing and incoming tips reciprocally. Checks along the walks give checked destinations, so these maps are permutations $`h,v`$ on that same cell set. Conversely the intended graph of any satisfying permutation structure passes at every tail position. The inequality excludes any extra votes.

### Extracting just one accepting square

I checked [the local rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) using only the extraction needed through a bound. Work in one orbit of the commuting permutations $`h,v`$. First-column marks $X$ are invariant under $v$, and first-row marks $Y$ under $h$. A step is cut when it enters the corresponding mark.

* If $X$ occurs, every horizontal cycle in that orbit has it, since $v$ permutes the horizontal cycles transitively there. Likewise for $Y$. In a horizontal segment the signs must progress from nonpositive to nonnegative, with transitions $`(-,-),(-,0),(0,+),(+,+)`$. There is exactly one zero, also for a singleton. A closed uncut cycle permits no zero. The vertical test reverses signs. Thus a cut in just one direction is impossible.
* With neither cut, sum the local carry equations around a horizontal cycle. Its positive digit sum is doubled or divided by three on moving to its vertical image. The carries telescope even if the image row is shifted. Upon return, $i$ doublings and $j$ divisions would give $`2^i=3^j`$ with $`i+j\gt0`$. Parity forces $`i=0`$, then $`j=0`$. Hence both marks occur.

Take a first column and walk vertically to a first row. This gives a common corner $o$. Let $`w+1,t+1`$ be the positive distances to the next marks in the respective directions. On $`0\le i\le w`$, $`0\le j\le t`$, use

```math
 a(i,j)=h^i v^j(o).
```

By commutation each coordinate advances by its own permutation. By mark invariance $X$ holds exactly at $`i=0`$, and $Y$ exactly at $`j=0`$. In a proposed collision, cancel horizontal steps until one column is zero. The mark forces the other column to be zero as well. Now cancel the vertical steps in the same way. This proves injectivity even if the outside joins cross seams.

**Independent test of equal sides.** The first two boundaries force zero at the corner. At any diagonal zero with space left in both directions the next horizontal sign is positive and the next vertical sign negative. The opposite corner of this unit square must be both nonpositive and nonnegative by the two transition rules. Thus the diagonal stays zero. If the width ends first, the next vertical sign is negative in the last column, forbidden there. If the height ends first, the next horizontal sign is positive in the last row, also forbidden. Hence $`w=t`$. [Diagonal.lean](Diagonal.lean) checks the cancellation and diagonal arguments.

The computation fields now give a genuine run. Each row of a segment shares one full transition index, so different tapes cannot use incompatible nondeterministic choices. The first row fixes blank tapes and one head at column zero per tape. Given one head, the read test checks the correct symbol. Only its old column is overwritten. The arrival equivalence and no-exit test give exactly one next head, with no wraparound. The state passes to the next row. The last row requires the accepting halt and earlier rows disallow it. Thus this square witnesses $t$ steps and accounts for $`2c(t+1)^2`$ distinct vertices of the graph.

Conversely an accepting run of $t$ steps fits these columns since heads advance at most one position per step. Use modular successors and cut each at the zero coordinate. Give each cell the sign of column minus row. To see that the carry fields never forbid a length, start at slope one. For slope $`\alpha\le3`$ choose $`(p,q)=(2,1)`$ and otherwise choose $`(p,q)=(1,3)`$. The next slope $`\beta=p\alpha/q`$ stays in $`[1,6]`$. Set

```math
 \begin{aligned}
 D_i&=\lfloor(i+1)\alpha\rfloor-\lfloor i\alpha\rfloor,\\[0pt]
 C_i&=p\lfloor i\alpha\rfloor-q\lfloor i\beta\rfloor .
 \end{aligned}
```

Use adjacent $`C_i,C_{i+1}`$ as carries. The digit is between one and six. On doubling, the carry is zero or minus one. On division, it is the remainder of $`\lfloor i\alpha\rfloor`$ modulo three. Taking differences gives $`pD_i-qD'_i=C_{i+1}-C_i`$ where $`D'_i`$ is the next row's digit. [Carries.lean](Carries.lean) proves these bounds and equations with integer quotients at arbitrary indices. The construction supplies a single square. No common choice of labels across unrelated components is needed.

### The inclusive cost

The finite rule checks letters along fixed walks and compares reached roots for equality, in particular at the two orders of one horizontal and one vertical step. This enforces commutation everywhere. All fields, instructions, arm lengths and walks are fixed by $`\chi`$ alone. Given $`J\gt0`$, the one query through

```math
 L_\chi(J)=2c\bigl(\tau(J)+1\bigr)^2
```

works in both directions. A disagreement at $`j\le J`$ gives a graph of size $`L_\chi(j)\le L_\chi(J)`$. Conversely any qualifying graph through this bound supplies a square at some accepting time $`\tau(j)`$ with $`L_\chi(j)\le n\le L_\chi(J)`$. Strict increase gives $`j\le J`$. This proof uses neither uniqueness of a square nor equality of the whole graph size to an individual image.

Counting the unary input, computing the fixed-degree expression in binary and emitting its unary expansion are polynomial per fixed description. The output length is $`O_\chi((J+2)^{2d})`$. Even a scan per output symbol suffices for the claimed polynomial bound. Compiling and writing the possibly very large sentence costs a computable amount fixed before $J$. Composing with a polynomial for this sentence preserves polynomial time without having to find its exponent.

## From order disagreement to degree-three balance

Given a two-name sentence, replace $`F(x)`$ by $`x=z`$ with a fresh parameter to obtain $`T(z)`$. In full least fixed-point syntax guard a nonempty irreflexive symmetric relation with no vertex incident to four distinct neighbors. This is a fixed first-order test. Form the complementary subsequences $U$ and $V$ of the auxiliary order according to $T$. Their first, last and next relations are first-order definable by excluding a relevant earlier, later or intermediate point.

Use a positive binary least fixed point. Seed it with the pair of firsts and advance both coordinates by their subsequence successors. From empty, after $i$ stages it contains precisely the pairs of equal one-based ranks at most $i$ that exist on both sides. This follows by induction since a successor increases each rank by exactly one. Require a pair of lasts and require that the first point of the whole order belongs to $U$.

If either side is empty the seed is absent. If they differ in size there is no pair of lasts. At positive equality either side can supply the first point of the same graph, making two orders disagree. A singleton or an odd size can never pass, and a malformed graph is false on every order. This gives the same truth value as the requested **existence of disagreement** on taking the existential query. The bound is copied unchanged. Construction costs only a computable description-dependent amount plus the cost of copying the unary bound. At bound zero both translations can reject directly.

## Finite checks

* [contexts.py](contexts.py) compares complete multisets of rooted two-variable types against direct enumeration through twelve vertices at ranks one through three. Per rank it checked 12, 48 and 683 isomorphism classes at caps zero, one and two, respectively. All 22,314 individual rooted comparisons across ranks and caps and all sets of profiles agreed. Two isolates and one edge show why an isolated first point can gain a vote when another isolate becomes available. A triangle and a three-vertex path show cancellation of opposite surpluses for the triangle test.
* [joins.py](joins.py) supplies new malformed graphs to the pinned [reader](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.py). Start with two cells, a horizontal swap and vertical loops. Contract one horizontal tip join, leaving the freed label isolated. The two weak tests still pass, but their position sets share precisely the fused tip. Their two tails together have exactly half the vertices. The required opposite-arm check rejects every start. This held at arm lengths 11, 12 and 17 over 1,412 starts. It is a defect of relying on weak checks alone.
* The same test tried all 105 pairings of eight tips on one cell including internal joins and all 105 pairings of external tips on two cells. Testing all starts gave respectively one and four balanced pairings, exactly those predicted by the typed joins and commutation. For three cells all 10,395 external pairings were tested **only at each distal tail endpoint**. Eighteen passed all three probes and 315 passed some but not all. No prediction mismatch occurred.
* I reran the parent's [path](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/paths.py), [permutation](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.py), [history](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/histories.py), port and [integration](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/integration.py) controls. They passed, including 4,181 small automata, 983 commuting pairs, 79,872 horizon comparisons, 50,076 starts on the small port examples and 70,800 on the combined fixtures. These use particular alphabets and histories. They do not compile arbitrary input sentences.

## Formal coverage and replay

The pinned [cell count](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Cells.lean) assumes disjoint positions and tail addresses. [Closed rows](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ClosedRows.lean) checks telescoping and impossibility of a positive return. [Inclusive comparison](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Inclusive.lean) checks the cutoff given the sum spectrum. My three additional Lean files above check local chain separation given incidence and hub reading, absence of coordinate folds given the step and mark laws, equal sides from signs, and the constructive integer fields. Lean 4.19.0 accepted all six files with printed axioms contained in `propext`, `Quot.sound` and `Classical.choice`. The pinned cell count uses Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

The derivation of the local hypotheses from ordinary syntax, existence of the corner, machine simulation, component composition, reverse fixed point and time accounting are hand proofs. I have no end-to-end formalization. Replay from the repository root with the checkout's built Mathlib.

```sh
set -eo pipefail
pin=65c92b2356fd6c203e4bb7815879cd642ee42c06
root=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
here="$root/logic-check-bounded-balance"
parent="$root/logic-symmetry-degree"
check_balance_lean() {
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin)
}
for file in Arms Diagonal Carries
do
  check_balance_lean < "$here/$file.lean"
done
for file in ClosedRows Inclusive Cells
do
  if [ "$file" = Cells ]
  then
    export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  fi
  git show "$pin:$parent/$file.lean" | check_balance_lean
done
python3 -B "$here/contexts.py"
python3 -B "$here/joins.py"
python3 -B - "$pin" "$parent" <<'PY'
from pathlib import Path
import subprocess, sys, tempfile
pin, parent = sys.argv[1:]
with tempfile.TemporaryDirectory() as work:
    files = ["paths.py", "squares.py", "histories.py", "ports.py", "integration.py"]
    for f in files:
        (Path(work)/f).write_bytes(subprocess.check_output(["git", "show", f"{pin}:{parent}/{f}"]))
    for f in files:
        subprocess.run([sys.executable, "-B", "-u", f], cwd=work, check=True)
PY
node graph/github_math.cjs "$here/review.md"
```

## Closest comparisons and scope

[Chen and Flum, Definitions 5 and 6](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) distinguish the polynomial cost per sentence and the all-smaller-sizes condition. Here the order query explicitly seeks a failure. [Dawar and Kopczyński, LMCS 2017, Definition 2.3 and Theorem 2.4](https://lmcs.episciences.org/4050/pdf#page=4) encode partial injective functions at degree three with unary predicates and full first-order syntax. The present check has to recover the labels and local identifications from a single point with two names. [Bednarczyk and coauthors, FSTTCS 2021, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) allow repeated percentage tests in their finite satisfiability setting. Here only one external comparison counts the singleton substitutions.

The local arithmetic is closely related to [Kari's rational multiplication, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) and [Siefken, v2, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=4). The check here uses integer sums on finite cycles and constructs bounded fields at every finite side. These comparisons are for attribution. The arguments above establish the implications directly.

I searched the program and history records, semantic and title indexes, available references and citing records under preprint and publication identifiers, and checked primary texts. The snapshots covered S2AG CS v2 of 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv release 316 through 2026-12-25 and July 2026 Crossref links. History vectors were stale. The Siefken publication and the FSTTCS DOI lacked local matches, and several reference lists were empty. Priority remains open.

**Decision.** The degree boundary is supported for the assigned inclusive problems. The first missing step for a stronger exact-size claim would be ruling out extra squares contributing to a total. I give no verdict on such a claim, connectedness variants, eventual periods, unbounded questions, or existence of the full inspector.
