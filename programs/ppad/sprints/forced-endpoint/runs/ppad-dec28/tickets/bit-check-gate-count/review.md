# Independent check of the unrestricted binary gate count

CHECK for [sharing](../../../../../../OBLIGATIONS.md) · [Equation (4)](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/size.md#L1-L11) and [its printed restrictions](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#L5-L47) in `bit-shared-crossings` at `a88b85e1895c63454c88bb560c146370e79d0ade`

For the printed maps $S,P$ on $m$ bits, an edge $`u\to v`$ requires $S(u)=v$ and $P(v)=u$. An endpoint has exactly one incident direction. Loops and isolated vertices do not qualify. Assume $P(0)=0$, $`S(0)\ne0`$ and $P(S(0))=0$. The colour is the first bit, red for one and blue for zero. Outside the relevant promise the output is free.

| Domain | Verdict | Reason |
| --- | --- | --- |
| Exactly one nonzero endpoint | **Confirmed** for all sufficiently large widths | Each test keeps the same data pins free on a complete cube of legal inputs. The two rates of gate removal apply successively to one sequence of minimum sizes. |
| Any number of nonzero endpoints with a common first bit | **Confirmed** at the same widths and cost | Restrict any separator on this domain to the unique instances. All the tests survive with the required output. |

For $`\ell=\lceil\log_2(m+1)\rceil\ge16`$, $`a=\lceil\log_2\ell\rceil`$ and $`N=2m(6+2\ell)`$, the check gives

```math
G\ \ge\ \left(\frac52-\frac{23+10a}{6+2\ell}\right)N
\ =\ (5/2-o(1))N.
```

Here $G$ counts each physical, genuinely binary Boolean gate once. The DAG can depend on $m$ and inspect all $N$ bits. All binary tables are allowed. Wiring, signs, constants and fan-out are free. The result is independent of any partition, redesign or choices on inputs outside the respective promise. The print uses two arity bits, two ordered one-based names and four truth bits per row, with zero padding. This is a linear lower bound specific to that encoding.

**Prior exposure and test.** I recorded my previous review of the ordered gate count, the model, agreement and traces, locality two, shared parity, unary mass, the three-to-one comparison, the signed seam, joint choice and relative margins. I did not recall inspecting the proof of this unrestricted claim. I tested parity compression, overlap between physical charges, two paths meeting after an earlier dependency, simultaneous validity of both name fields, and widths at changes of binary length. The main independent check below uses the last first gate in topological order. It suffices to omit its one row when counting distinct stops.

## A common set of freely varying pins

Put $`r=\ell-2a`$ and $`D=2^r`$. Reserve coordinates 1 through 30. Reserve eleven disjoint intervals of size $D$, beginning at $jD$ for $`1\le j\le11`$. Call these blocks zero through ten in order. All other coordinates are data rows. On **each** map let the low $r$ bits of both name fields of each data row vary. Write $x$ for the successor variables and $y$ for the predecessor variables. Their numbers per map and the unused print size satisfy

```math
n=2r(m-30-11D),\qquad
N-2n=4m(3+2a)+4r(30+11D).
```

Indeed $`2^\ell\le2m`$ and $`\ell^2 D\le2^\ell`$. For $`\ell\ge16`$ we have $`r\ge5`$. For $`a\le5`$ this follows directly, and for $`a\ge6`$ use $`2a+4\le2^{a-1}\lt\ell`$ by induction. Hence $`D\ge32`$ and $`12D\le m`$. Every offset of every block gives a legal name. Distinct blocks keep the fields strictly ordered even at extreme offsets. This reasoning includes $m$ itself a power of two, where the field gains one bit.

It suffices to fix the remaining printed bits in different ways so that the required bit on the whole $2n$-dimensional cube is, respectively,

```math
y_i,\qquad x_i,\qquad x_i\oplus x_j,\qquad
x_j\land(x_i\oplus x_l).
```

Here $`i\ne j`$ can be **any ordered pair**, even from the same field. For the last test the row of $l$ must differ from both their rows. The pin also supplies $`x_i\land x_j`$. I dispense with this separate test in the count.

### Why these are legal unique instances

For an edge write primes on head coordinates. The successor rows compute primed bits from the tail, and predecessor rows compute unprimed bits from the head. All checks below concern **any** mutual pair. The equations will also force every word off the constructed path to be isolated.

In a data row select the desired block by fixing just the high name bits. Both maps output zero on blocks zero and ten. At either end of any mutual edge both blocks therefore vanish. An unused field reads its corresponding extreme block. An unused data row uses OR on these two blocks. All these choices retain the independent low pins. Unused auxiliary rows are constant zero. Auxiliary binary names can be sorted with the table transposed when necessary. All uses of an out-of-range clock bit can be simplified to zero before printing, so inactive names and table slots can be zero padded.

**Clock.** At positions two through $L+1$ use the [pinned clock equations](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#L31-L41). The first head clock bit is one, the second copies the first clock bit of the tail, and later head clock bits take the AND of the two preceding tail clock bits. The reverse proposal shifts back one place, with zero at the end. Thus $`t_L=0`$ and $`t_j=t_j\land t_{j-1}`$ for $`2\le j\lt L`$. Every possible step goes from exactly $k$ initial ones to $k+1$ initial ones for some $`0\le k\lt L`$, and every such clock pair satisfies the equations.

**Predecessor projection.** With $L=2$, give the head colour $`\neg t_1`$ and the tail colour $`t'_2`$. In the selected predecessor field read a block whose head bit at each offset is the AND of $`t_1`$ with the chosen offset digit. Its reverse rows are zero. OR with the spare field. The selected row's tail bit $d$ is therefore zero at step zero and $`y_i`$ at step one. The remaining guard satisfies $`g'=d\land\neg g`$ and $`g=g'`$, so it forces $d=g=0$ on any edge. Step zero always exists from zero to a red vertex. Step one exists exactly at $`y_i=0`$, with that same red tail and a blue head. This gives the projection and a unique endpoint.

**Successor tests.** I checked [the two-sided guards](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#L51-L78) by solving for the full state at both ends. Here $L=5$. At most three data rows observe selected values. A row with activation time $b$ should hold zero before $b$ and a stable bit $z$ thereafter. Use $b=2$ for the third variable and $b=4$ for the later rows. The letter $a$ used for a local guard coordinate below is independent of the logarithmic parameter. Each active predecessor row uses OR on a dedicated block from seven through nine and a zero block. Every coordinate of its dedicated block has the same two equations, $`w'=t_b\land d`$ and $`w=t'_{b+2}\land d'`$. So $`d=t_b\land d`$ regardless of the low predecessor offset.

For each literal $A$ of $d$, the four guard coordinates use

```math
\begin{aligned}
a'&=t_b\land\neg u,&v&=a',&g'&=v\land A(d),&u&=g'\land\neg A(d'),\\[0pt]
v'&=t_{b-1},&a&=t'_{b+2},&u'&=0,&g&=t'_{b+2}\land A(d').
\end{aligned}
```

Eliminating the other coordinates from the first line yields

```math
u=t_b\land\neg u\land A(d)\land\neg A(d').
```

After activation, disagreement between $d$ and $d'$ makes one of the two guards impossible. At all feasible steps both feedback bits vanish. Thus $`d=t_b\land d'`$. More precisely, at vertex time $k$, let $e$ indicate $`k\ge b`$ and $f$ indicate $`k\ge b+1`$. The forced data and copy bits are $`e\land z`$ and $`f\land z`$. The guard in the order $a,v,g,u$ is $`(f,e,f\land A(z),0)`$. Substitution gives the same profile at the next time using its own indicators. In particular both polarities start at zero. There are at most $`3\cdot2\cdot4=24`$ guard coordinates, fitting with the colour and clock in the reserved thirty.

**Addressed values.** In [the forward blocks](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md#L80-L91), allocate a pair of blocks per observing row, respecting field order. The early row in a triple reads the offset digit for $`x_l`$. A one digit uses $`w'=1,w=t'_2`$ so that the block is live from vertex time one, and a zero digit uses constant zero. Hence the early row is stable from time two.

A late field should contribute a digit, replacing $`x_i`$ in the triple by its XOR with the early value. For two tested digits **of one field** apply the desired combination at each offset. Fixing that offset leaves a unary function of the early observation, so a constant or literal suffices even in the triple. For two fields in one row combine them in its successor table. A single active field uses OR with its zero partner. For a desired constant one the late block uses $`w'=t_2,w=t'_4`$. For a literal of the early value conjoin the literal from the respective input vertex to each expression. Constant zero uses zero both ways. The late block is live from time three, so late data become stable at time four. If two late rows participate, combine them at the successor colour. Otherwise copy the one late row. Both AND and XOR give zero on the all-zero pair. The predecessor colour is zero. Only the last head can have nonzero colour, and it has the required value.

For **any** candidate clock step, first determine the early block if present, its observed head, and then its forced state at both ends. Determine both late blocks, the late heads and their forced states. Finally the colour and all other rows are fixed. Conversely these profiles satisfy the equations on all five steps and agree between steps. Both constructions give $`P(0)=0`$ directly and a first mutual step from zero with nonzero head. Thus $`P(S(0))=0`$. On either constructed path only the final nonzero vertex has exactly one incident direction. There are no additional mutual pairs, including on words with inconsistent auxiliary bits.

## Charging one circuit over a sequence of restrictions

Use the minimum size subject to just the indicated tests still present. A gate reduction by $k$ from a current minimum to **any** circuit satisfying the next tests pays $k$ in the difference of the two minima. The differences telescope. This allows a new minimizing DAG each time. It never combines counts from independently chosen restrictions of the original DAG.

Every test omitting a variable holds on both values of that variable at every point of its control setting. Hence replacing the variable by any acyclic function of the remaining inputs, even control-dependent, preserves that test. Keep all tests omitting the variable. The projections force dependence on every surviving variable. When at least two data variables remain, the output cannot be a single one of them or an unrelated control. In particular no permitted deletion of one variable can force a constant output while a projection survives.

Minimize and trim at each step. Unary tables, repeated inputs including complementary copies, and constant inputs can be replaced by signed wires or constants. Repeated copies of the same input can be identified. Count uses by **distinct consumer gates**. Of the sixteen binary tables, the ten genuinely binary ones are XOR up to sign or AND up to input and output signs. A forcing value for an AND-type operand fixes the gate regardless of the other input.

### Removing the predecessor variables

Each $`y_i`$ used twice or more pays two gates by fixing its value. With one use, force its AND-type consumer to a constant or set the variable equal up to sign to the other input of its XOR-type consumer. The latter signal is independent of $`y_i`$ because there is no other direct use and the circuit is acyclic. The consumer cannot be the output, since the surviving successor projections include a nonconstant answer. Its successor therefore disappears too, possibly leaving a signed wire. These steps pay $2n$ and retain every successor test.

### Removing successor variables until branching is necessary

While at least two successor variables remain, seek a saving of three on one deletion.

* Three distinct consumers disappear on fixing the variable. With two consumers including an AND-type gate, force this gate constant. It must have a successor distinct from the other direct consumer. An output is impossible by projection. If its only successor were that other consumer, their composite would be a single binary table of the variable and the first gate's other operand, contradicting minimality.
* For one or two direct uses, all XOR type, take the earliest **reachable gate** in topological order that branches, is AND type, or is the output. Before it the reachable gates are unbranched XORs. If two paths joined at an XOR before or at this event, they would have used both starts without an earlier branch. Their two occurrences of the variable would cancel, leaving no route of dependence. This contradicts its projection. In particular each side signal on the chosen XOR chain is unreachable from the variable. This check also covers the case that one incoming edge at a join is a direct wire.
* End the chain just before an AND event, or include an XOR event. Its $`q\ge1`$ gates compute the variable XOR the parity of $q$ signed side wires. Build that parity from the side wires with at most $q-1$ new gates. Its sign lets us fix the chain end to either constant. No side signal depends on the deleted input, so installing the replacement even at a second direct use creates no cycle. Delete the $q$ chain gates. For an AND event force it constant and delete it and one successor. For an XOR branch delete two distinct successors. Neither event can be an output without contradicting a surviving projection. The net saving is at least $`q+2-(q-1)=3`$. This counts the rebuilt parity even if the second branch needs it.
* What remains has one AND-type first gate $`G_i`$ per variable. They are distinct. A common gate would let a forcing value erase the other variable, including on its projection. A first gate with at least two consumers again pays three by forcing it. Hence if the process stops at $`s\ge2`$, all $s$ first gates have one consumer each.

## Testing a shared path before its first split

Cut incoming wires at every $`G_i`$. Keep the union of directed paths from those gates to the output in this cut graph. Each first gate has such a path. Fix every other variable to its direct forcing value and program the projection of the one in question. Dependence must travel through its first gate and cannot travel through a forced gate. Likewise, no first gate is the output since another projection survives forcing it.

A split has at least two distinct successors in the retained graph. Starting at each first gate, follow the unique continuation up to its first split or the output. Call this vertex its stop. I used the following check of [the collision argument](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/size.md#L46-L68).

**Choose the last first gate.** Order the first gates topologically. Let $`G_l`$ be last. Consider any two distinct $`G_i,G_j`$ outside the row of $l$, earlier one first. Suppose they have the same stop. Their paths meet at some first common gate $C$ no later than that stop. They enter through different predecessors and neither path splits strictly before $C$. Neither first gate can be on the other path after the cut.

**Why the two ports can be treated separately.** Fix controls and force all other first gates constant. For the moment supply independent bits at $`G_i,G_j`$. A change at any nonsource must have come from a changed parent. Following changes backwards reaches one of the two supplied sources. All such wires lie in the retained graph when they lead to the output. Before $C$, a change from either source can only follow its unique continuation. It cannot enter the other port of $C$, since that would require an earlier split. If two evaluations agree at $C$, a change at the output would trace back along a path avoiding $C$. The same uniqueness would force the output to have a successor, impossible. Thus the function of the two supplied bits factors as two unary maps, the fixed physical table at $C$, and a unary output map. Arbitrary branching after $C$ is harmless. One must now restore the actual first-gate inputs.

**Restoring dependence between the sources.** Write $`x=x_i`$ and $`y=x_j`$. For the pair test, $`G_i`$ can depend only on $x$ after the other gates are forced. The other operand of $`G_j`$ can be a function of $x$. It may enable a signed copy of $y$ or block it. If it blocked $y$ at either value of $x$, the XOR test would fail there, since $`G_j`$ is the only direct use of $y$. Hence $`G_j`$ transmits a fixed literal of $y$ for both values of $x$. The first port of $C$ must take both Boolean values by dependence on $x$. The XOR test requires sensitivity to $y$ at **both** values. Consequently both rows of the table at $C$ distinguish its second input.

Program $`y\land(x\oplus x_l)`$ and force the other first gates except these three. Since $`G_l`$ is later than both, neither of the earlier gates can depend on $`x_l`$. The enable signal for $`G_j`$ is again a function only of $x$. For either value of $x$ there is a choice $`x_l=\neg x`$ making the required output depend on $y$. So blocking is again impossible. Now fix $`x_l`$ to its forcing value $z$, making $`G_l`$ constant. This leaves the same two paths and table, with possibly new unary maps. The required function $`y\land(x\oplus z)`$ depends on $y$ in exactly one row. The second unary input map and output map must both be nonconstant, hence bijective. Since **both** rows of $C$ distinguish the second input, both rows of the result must depend on $y$. Contradiction.

This tests the missing-triple condition directly. A mere two-variable product would not force the enable signal to pass $y$ at both values of $x$. Indeed $`G_j`$ could already form the product and an XOR meeting could pass it with a zero on the first port. The third test prevents this for **all** pairs outside the last row. It is available even when $i,j$ occupy the same row. This verifies the stop count without needing to assume that the two first gates were independent before the cut.

### Physical accounting

Let $d$ be the number of retained splits and $h$ the number of retained gates other than the $s$ first gates. Charge each variable in the last row to its distinct field and bit position, and each other variable to its stop. The preceding argument makes this an injection into $2r$ row positions and $d+1$ possible stops. Each retained vertex except the output sends at least one edge, and each split sends at least one more. Every edge ends at one of the $h$ gates with at most two input slots. The $s$ first gates have no retained incoming edges. Thus

```math
s\le d+1+2r,\qquad s+h-1+d\le2h,\qquad
G\ge 2n+3(n-s)+s+h.
```

The two final sets of gates are disjoint, and the earlier charges are differences of minimum sizes. No gate is charged by its number of paths. The inequalities imply the pinned $`G\ge5n-4r-2`$ with room to spare. If $`s\le1`$, just the elimination charge is at least $5n-3$, also sufficient.

Finally $`8rD\le m`$ follows from $`\ell^2D\le2m`$ and $`\ell\ge16`$. Hence $`20r(30+11D)\le30m`$ and $`8r+4\le2m`$. Using the unused print size above gives

```math
5N-2G\le5(N-2n)+8r+4\le m(92+40a).
```

Dividing by $2N$ gives the stated bound. Since $`a/\ell`$ tends to zero, this handles every sequence of growing vertex widths. The argument for the common-colour promise needs no further gate reduction. A unique nonzero endpoint is a unanimous set of size one. Every completion valid on the larger promise therefore satisfies every tested cube, regardless of its mixed-instance behaviour.

## Comparison, verification and decision

The relevant predecessors are [Paul, 1977, Theorem 1](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=3) on indexed access, [Theorem 3 and Cases III–IV](https://sites.math.rutgers.edu/~zeilberg/EM11/WJpaul.pdf#page=7) on pair tests and XOR chains, and [Blum, 1984, Theorem 3.1](https://sites.math.rutgers.edu/~zeilberg/akherim/blum83.pdf#page=4), particularly [Lemma 3.7](https://sites.math.rutgers.edu/~zeilberg/akherim/blum83.pdf#page=7) on the third-variable test. I checked the primary texts. Their numerical coefficients alone do not give the assertion for these prints. Here the predecessor tests supply only projections, the successor triple tests omit some row choices, and the restrictions must coexist on one legally encoded set of pins. The proof above handles those differences explicitly.

Scoped program, local historical, semantic and academic searches used gate elimination, splitting, Boolean circuit lower bounds and ordered names. The history index and the DOI vectors reported staleness. The offline sample covered arXiv release 316 through 25 December 2026, the S2AG CS snapshot of 10 November 2026 with citing years from 2020, and Crossref links from July 2026. The graph did not resolve [Paul's DOI](https://doi.org/10.1137/0206030). It returned thirteen citing records and no references for [Blum's DOI](https://doi.org/10.1016/0304-3975%2883%2990029-4). I did not establish separate preprint identifiers or edition equivalence. Priority remains open.

**Independent checks.**

* [adverse.py](adverse.py) covers 8,192 local settings, including all sixteen meeting tables and the possibility of blocking the second signal. With blocking allowed, even projections of that port or its complement can transmit an already computed product. With the third test the permissible product tables and parity tables are disjoint. The script also checks 9,360 signed substitutions with repeated or shared side wires and 3,027 widths at and immediately beside powers of two.
* [Hold.lean](Hold.lean) solves each guard, checks the joint data and copy equations and proves the forced profiles match across steps from an all-zero start, given the specified observed head. [Parity.lean](Parity.lean) verifies the binary table classification, cancellation through a parity join, substitution with arbitrary side wires and a second use, and the replacement budget.
* [Bypass.lean](Bypass.lean) proves the unary factorization for unbranched paths entering distinct ports, under propagation of every changed nonsource from a changed earlier parent. [Meeting.lean](Meeting.lean) proves the local contradiction, the injection into stops and one row under the meeting hypotheses, and the final gate arithmetic. [Fields.lean](Fields.lean) proves the layout and asymptotic loss inequalities from integer binary-length certificates.
* I separately replayed the pinned [Selectors.lean](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/Selectors.lean) and [full.py](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/full.py) with its [record routines](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/pins.py). At width 54 the 40 settings covered all 256 assignments each. At widths 55 and 77 the 144 and 960 settings covered every pattern of the selected bits with sampled other bits. The respective blue and red totals were 6,400 and 3,840, 594 and 246, and 4,716 and 1,764. These tests check clock choices and reduced feedback loops. They do not enumerate the full vertex cube.

The Lean checks report at most `propext`, `Classical.choice` and `Quot.sound`. The wiring of the whole restriction, clock and address interpretation, normalization and elimination of actual DAGs, extraction of the path hypotheses, edge count and passage to the limit remain hand arguments.

**Decision.** Retain the two gate-count conclusions for the stated encoding under `sharing`. A changed encoding would require a fresh bound on the number of independently programmable pins. This review gives no verdict on communication, other budget comparisons, or superpolynomial lower bounds.

### Reproduction

Run the following from the repository root with the pinned Lean 4.19.0 toolchain and the indicated Mathlib build.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-gate-count
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings
pin=a88b85e1895c63454c88bb560c146370e79d0ade
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
python3 -B -Werror "$here/adverse.py"
for file in Hold Parity Bypass Meeting Fields
do
  check_lean_file "$here/$file.lean"
done
git show "$pin:$parent/Selectors.lean" | check_lean_file --stdin
python3 -B -Werror - "$pin" "$parent" <<'PY'
import subprocess, sys, types
def source(name):
    return subprocess.check_output(["git","show",sys.argv[1]+":"+sys.argv[2]+"/"+name+".py"])
pins=types.ModuleType("pins")
sys.modules["pins"]=pins
exec(source("pins"), vars(pins))
exec(source("full"), {"__name__":"__main__"})
PY
```
