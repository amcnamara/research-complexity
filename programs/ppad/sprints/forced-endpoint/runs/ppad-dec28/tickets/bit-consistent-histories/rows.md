# How much consistency must independent local evaluations share?

**Candidate for [promise](../../../../../../OBLIGATIONS.md).** Requiring every endpoint to have one colour can already make two complete pointer tables incompatible after a single local substitution. For the model below the cost in common bits is the rounded logarithm of a graph chromatic number. A family with one inner gate per evaluation needs $`r2^k`$ bits to retain every global behaviour. The same family needs only $r$ bits to retain the pointer rows that any one endpoint test can observe. The lower bound requires the original names and coverage of specified behaviours. A change of graph can avoid it.

## Three consistency rules

Fix a finite explicitly wired joint circuit returning $`(S(x),P(x))`$ on a name $x$. A gate may ask for any valid reply to a string $q$. The key is the whole string, including tags. Run every gate in order, including gates feeding unused outputs. Full replies have prescribed widths. Ordinary local Boolean computation is unrestricted. Use the [exact source and endpoint convention](../../../../../../CONTROL.md).

1. **By key.** A function assigns each key one legal reply. Each such function gives a complete pointer table. Equivalently for a single verification, record all distinct keys as they first occur and reuse each full answer. Any such finite table extends to a function by totality. Induction in gate and call order recovers every adaptive input on replay. This equivalence does not require the function to have a small circuit.
2. **By vertex.** Select a possible joint row separately at each vertex. Reuse that row at the same vertex. A gate need not agree with the same key at a different vertex.
3. **By visit.** Each evaluation can choose a row afresh. For the result on arbitrary circuits take internally consistent rows within each evaluation. This restriction is automatic on the example, even with independent gate replies. It can also be implemented inside one call with a table. Dropping this restriction on a circuit with repeated gates could introduce additional rows.

A test at $x$ takes its joint row once, then calls at $`y=S(x)`$ and $`z=P(x)`$ to obtain $`P(y)`$ and $`S(z)`$. Evaluate even coinciding names at the specified positions. A nonzero $x$ is exact if precisely one equality with $x$ holds. For a repeated call at the centre under a different verifier schedule, the fresh rule can change again. The example forcing the high cost uses **three distinct** names and survives that change.

Assume all by-key tables meet the source conditions and every other endpoint has bit $b$. No promise is imposed on any gate colour. The by-key rule is the consistency condition of [Ghentiyala–Li v3, Definitions 3.3 and 3.5](https://arxiv.org/pdf/2507.21550v3#page=11). [Ghentiyala–Korten–Pitassi, Definitions 3.3 and 3.7](https://eccc.weizmann.ac.il/report/2026/319/download/#page=10) compare arbitrary valid replies with that rule. Their variants use the outer problem's own verifier. Here the exact test replaces permissive failure. GL §1.2 also distinguishes consistent outputs at repeated circuit inputs. The present by-vertex experiment permits all mixtures of coherent rows. These conventions are compared on a concrete caller below.

## A complete test for a common summary

A summary is one of at most $`2^s`$ public states fixed before the tested vertex is chosen. It is shared by all local evaluations. For each state and name specify a nonempty set of allowed joint rows at that name. Every selection from these sets must be safe under the rule being priced. Safety means that the strict source tests succeed and no exact answer has the opposite colour. No obligation is imposed to output the same sink, or even the same number of sinks. Each original by-key table must be available in at least one state, meaning every row of that table is allowed there. This last requirement prices the ability to retain every whole graph. Public maps, local work, fan-out and preprocessing are free here. There is no additional state, communication, error or randomness. In particular the summary is not a fresh input chosen by each local circuit.

On the finite set of original tables form a graph. Join $`A,B`$ if one can start in either table and break safety by substituting **one** row from the other. In the by-vertex model change the row at a name everywhere. In the by-visit model change just one invocation. Consider only the given source and endpoint tests.

**Claim.** For either model the exact minimum is $`\lceil\log_2\chi\rceil`$ bits for the respective graph with chromatic number $`\chi`$.

Any two tables covered by a state must be nonadjacent. Assign each table one covering state. Conversely, use one state per colour class and allow all its projected rows independently. To check this direction start at a forbidden vertex with the table $A$ giving the centre row. Both tests in $A$ have equal truth values, including the case of two failures. A violation in the mixture must change at least one of the two truth values.

* For independent visits use just that changed invocation and retain the other from $A$.
* For fixed rows, a neighbour equal to the centre cannot have changed its row. If the two neighbours differ, change only the row whose test changed. If they coincide, use that single row from the mixture. In each case the result violates safety.
* At zero the centre always has $`P(0)=0`$ and $`S(0)\ne0`$. Only one other row could break reciprocity.

Thus the offending pair would already be adjacent. This proves the claim without computing the graph or testing the promise efficiently. [Splice.lean](Splice.lean) proves both endpoint arguments for arbitrary sets of tables, including self proposals.

The graphs can differ. Keep the edge $`0\to1`$ on two-bit names and let the red pair $`2,3`$ either loop or exchange, with $`S=P`$ on red in each case. All fixed-row mixtures still have $`S=P`$ there, so both inverse tests agree. With fresh visits, use the exchange at $2$, then a loop and an exchange at $3$. Now only one inverse test holds. This example uses the exclusion of isolates in the exact convention.

## A succinct caller with exponentially many incompatible choices

Fix $`k,r\ge1`$, $`d=2^k`$ and $`m=2^r`$. Use the fixed inner relation with keys $`(1^r,j)`$, $j$ a $k$-bit tag, in a self-delimiting format. The key denotes the following synthetic graph on $`r+2`$ bits. Only the listed edges are nonloops. Unset proposals are self.

```math
0\to 2m,\qquad 2m+2i-1\to2m+2i\quad(1\le i\le m/2).
```

There are $`m+1`$ red replies $`2m,\ldots,3m`$, the same for exact and permissive search. Malformed keys have a prescribed dummy answer. This is a total PPAD relation by explicit comparison and increment circuits, with the tag ignored by those circuits. It still distinguishes keys by tag. Use the low $r$ reply bits as a shift $a$. Each shift occurs. At $`r=1`$ this is literally the [earlier three-bit control at 790b23967](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md#a-repeated-key-test).

Outer names have a colour bit, tag $j$, two phase bits and $r$ payload bits. Blue names give just $`0\to1`$ and loops elsewhere. A red block has phases $`0,1,2,3`$ in cyclic order. Copy the payload on every step except the step from phase zero to one, where the edge is

```math
(j,0,u)\ \longrightarrow\ (j,1,u\oplus a_j).
```

Use the same XOR for the reverse proposal from phase one. One joint evaluation uses **one** gate on the tag, even on blue. The source is unaffected by any replies. The width is $`k+r+3`$ and a bounded fan-in caller needs $`O(k+r)`$ ordinary gates and wires plus the multiwire gate. Its fixed-width wire list has length $`N=\Theta((k+r)\log(k+r+2))`$ with explicit inputs and outputs. No table of $d$ rows is part of the input. All three calls of a test share one key, since the blue edge also retains its tag. The number of possible keys over all names is $d$.

Each global shift vector produces only cycles on red, and the only answer is blue. Take two vectors differing at $j$. In the first table choose $`x=(j,0,0)`$, its successor $`y=(j,1,a_j)`$ and predecessor $`z=(j,3,0)`$. Replace just the row at $y$ by that of the second table. The new predecessor of $y$ has nonzero payload while $`S(z)=x`$ still holds. This gives an exact red endpoint, also a permissive failure. All repeated vertex evaluations can use the same row. The [previous test](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/controls.py) could be repaired by caching **within** an evaluation. That repair has no effect here.

Both conflict graphs are complete on $`m^d`$ distinct tables. The exact state budget is $dr$ bits, attained by storing every shift. For fixed $r$ it is $`2^{\Theta(N/\log N)}`$. The bound also applies to a deterministic common preliminary transcript that must reproduce the original rows whenever all raw replies agree by key. Every by-key choice then supplies a state covering its table. If those are the only preliminary observations, some run must visit every tag. Otherwise two functions differing only at a missed tag produce the same state.

## How much coverage is actually needed?

Retain the original possible local rows. Now demand simultaneous coverage only of any prescribed shifts at the phase-zero, payload-zero probes of any $t$ distinct blocks, $`1\le t\le d`$. Even these sparse probes force a specific cost.

In any safe state, between phases zero and one let $`L(u)`$ and $`R(v)`$ be the nonempty possible sets of forward and reverse partners. Each of these names has its other port fixed and reciprocal. Thus $`v\in L(u)`$ forces $`R(v)=\{u\}`$, and $`u\in R(v)`$ forces $`L(u)=\{v\}`$. Thus the partners form one permutation, which need not be a translation. [Splice.lean](Splice.lean) proves this implication. In particular each state supplies exactly one shift per probe.

Write those shifts as one row with $d$ columns. The coverage condition is exactly a [covering array of strength](https://arxiv.org/abs/1703.05252v2) $t$ on $m$ symbols. Conversely implement each array row by constant shifts throughout the corresponding blocks. This even retains the whole requested blocks. Hence the minimum number of states equals $`\mathrm{CAN}(t,d,m)`$, extending the definition to $`t=1`$ by the same rule. Some useful elementary bounds are

```math
m^t\ \le\ \mathrm{CAN}(t,d,m)\ \le\ \min\left\{m^d,\ 1+\left\lfloor m^t\ln\left(\binom dt m^t\right)\right\rfloor\right\}.
```

One projection proves the lower bound. All vectors give the first upper bound. For the second, use $h$ independent uniform rows where $h$ is one plus the displayed floor. Then the expected number of missing words is at most $`\binom dt m^t\exp(-h/m^t)\lt1`$. This existence argument charges only common bits, leaving the public array free.

For $`t=1`$ the $m$ constant rows suffice. The common $r$-bit shift gives a uniform linear-gate implementation retaining all single-block tests. Even the two raw replies for shift zero can be retained by a common full reply instead, using $`\lceil\log_2(m+1)\rceil`$ bits for all full transcripts of one block. More generally a simple uniform implementation stores $t$ tag and shift pairs with zero default, at $`t(k+r)`$ bits and $`O(t(k+r))`$ local gates by a fixed-priority scan. Invalid or duplicate records simply specify some shift vector. Full coverage at $`t=d`$ costs exactly $dr$ bits.

With only the final colour demanded, the constant zero vector already works here. A budget for retaining all global tables cannot be inferred from one verification or from a separator. In particular a shared state of the model above need not be available to independent calls in an actual nested circuit.

## Checks

From this directory run `python3 -B blocks.py`. It checks strict sources, compares the two repetition tests and exhausts all $`32\,640`$ different pairs on eight binary blocks, among other cases. Enumerating all $`117\,649`$ products of nonempty partner sets at three symbols leaves the six permutations. This last control tests the port lemma with a general alphabet. In the repository's `lean/` directory run Lean 4.19.0 on `Splice.lean` by relative path. Only `one_row` uses `propext`. The other two printed declarations report no axioms. The finite counting, interpretation as graphs and size accounting are paper arguments. No priority or independent review credit is claimed.
