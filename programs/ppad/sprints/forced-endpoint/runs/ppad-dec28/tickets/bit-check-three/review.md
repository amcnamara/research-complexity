# Independent check of the three-to-one obstruction

CHECK · [Promise obligation](../../../../../../OBLIGATIONS.md) · `bit-three-to-one` · [Pinned argument](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md) at `2b89cf0f1af9475c1a7ffc09e79913031baa5163`

| Assertion | Verdict | Scope |
| --- | --- | --- |
| (i) Whole pointers | **Confirmed** | $`4(p+4q+e)\ge n+1`$ for every $`k\ge4`$, $`n=2^{k-2}`$. All duties, including termination and cost, may be restricted to promised inputs. |
| (ii) Full search on tables | **Confirmed nonexistence** | No deterministic promise-preserving many-one reduction with target vertex width, depth per target table bit and decoding depth all polynomial in $k$, even with nonuniform trees. |
| (iii) Full search with oracle circuits | **Confirmed existence of one separating oracle** | One Boolean oracle defeats every uniform deterministic polynomial-time pair for the stated explicit circuit model, with the same oracle available to both machines and all circuits. |

The common witness is an accepting **target vertex**. A test must account for the entire input dependence of generating its target, checking that vertex and decoding it. The count needs some accepting vertex on every control and uniqueness only on the three-answer inputs. It costs nothing here to choose which accepting vertex to count.

**Independence.** Before disclosure I recorded exposure to earlier checks of the model, agreement, locality two, shared parity, ordered gates and unary mass, the two solution conventions, and general decision-tree and oracle methods. I had not read the proof of these assertions. My tests targeted a varying width and divergence outside the promise, the unit in the bound, failures at zero and isolated vertices, and look-ahead to future oracle lengths. I use a fixed first edge and count partial tables with two completions. The argument below also avoids any effective test for divergence.

## (i) The cost of a single accepting test

One input probe at a named vertex reveals both proposals. There is no free input-dependent information. Probes can be adaptive, computation is free, and the finite target width may depend on setup replies. Use the mutual-edge convention. A vertex $x$ is a tail if $`P(S(x))=x`$ and a head if $`S(P(x))=x`$. A genuine answer is a nonzero vertex in exactly one of these sets. The strong source condition is $`P(0)=0\ne S(0)`$ and $`P(S(0))=0`$.

Let $p$ bound setup probes, $q$ the additional probes for one whole target proposal, and $e$ the additional probes to decode a given answer. Take any deterministic transformation satisfying the question on **every** strong-source input with exactly three genuine answers of a common first bit. The target must have a strong source and exactly one genuine answer, from which the decoder returns that bit. Impose **no** syntax, consistency, halting, cost or correctness requirement on any other input. Suppose for contradiction that $`d=p+4q+e`$ satisfies $`4d\lt n+1`$. Thus $`d\le n/4`$ for integer probe budgets. Fractional bounds may first be rounded down.

### Why a control has a usable target

Call first bit one red and zero blue. Of the $4n$ vertices choose $n$ active red vertices $R$, fix $`a\in R`$, and write $s=0$. For each $`t\in R`$ take all bijections

```math
f\colon (\{s\}\cup R)\setminus\{t\}\longrightarrow R,\qquad f(s)=a.
```

Place every arrow $`x\to f(x)`$ by setting its two proposals and use self defaults everywhere else. The $n$ choices of sink and $`(n-1)!`$ choices of remaining arrows give $n!$ controls. Their only genuine answer is the sink $t$. The other components are cycles, including loops on the $n$ spare red and $2n-1$ spare blue vertices. Every vertex has at least one incident direction.

Consider **any** list of at most $d$ probes on such a control, including repeated probes and probes to spares.

* Two untouched spare red vertices can replace their loops by one directed edge between them. Together with $t$ they give three red answers.
* If the list misses $t$, extend the path from $t$ by one untouched spare blue vertex and join two more untouched spare blue vertices by a separate directed edge. The new sink and the latter two vertices give three blue answers.

There is room since $`n-d\ge 2`$ and $`2n-1-d\ge3`$. Both constructions keep the source edge, every observed **pair** of proposals and at least one direction at every vertex. They change only the chosen spares and, for blue, the old sink.

A deterministic computation with a probe cap can be viewed as a tree with a failed leaf for an attempted excess, a malformed action or divergence before the next action. This is a mathematical description. At any fixed history the action, or absence of one, depends only on that history and fixed parameters. The depth and branching are finite. A promised input agreeing on all probes so far replays even a failed prefix. In particular, merely capping the number of probes would not by itself detect a silent infinite computation.

1. Run setup on a control. Failure under its own cap $p$ would replay on a red completion. Thus setup returns a legal description and a finite width. Widths on different controls need not agree.
2. From that same setup state take a fresh deterministic evaluation of each requested proposal. For each one, the combined prefix costs at most $p+q$, so the same reasoning forces a value in range. This defines one table on the control. Consistency on promised inputs lets us use fresh evaluations throughout. We never require one completion to reproduce the entire table.
3. Check $`P'(0), S'(0), P'(S'(0))`$ jointly. Setup and those calls cost at most $p+3q$. A single red completion for that list forces the strong target source. On a finite table the successor maps tails bijectively onto heads, with the predecessor as inverse. Zero belongs only to the tails, so some nonzero vertex belongs only to the heads.
4. Use names consisting of a width and vertex. The source check in step 3 establishes existence separately and is never part of a named test. Reject width mismatches. Check a proposed nonzero endpoint by both compositions, at most four proposal evaluations. Decode only on success. The cost including setup is bounded by $d$. For an endpoint on the control, a failure under the decoder cap $e$ would replay on a red completion that also preserves the endpoint check. This forces a returned bit. No decoder guarantee on an invalid answer is needed.

There are finitely many inputs at fixed $k$, hence finitely many widths and names needed on the promise and controls. For a fixed name take a fixed evaluation order. On a promised input exactly one name accepts and it gives the required bit. Equivalently, summing the indicator functions of accepting leaves over those names counts one, because a deterministic tree takes only one branch per reply. There is no corresponding upper bound needed on a control. Choose one accepting name on each. Its list must include the sink $t$, since otherwise both colours of completion replay the same accepted bit. This already rules out $d=0$.

### Counting without moving the first edge

Choose an unordered pair of missing rows $`\{t,r\}\subset R`$, a missing image $`u\in R\setminus\{a\}`$ and a bijection of the remaining rows onto the remaining images, keeping $`s\to a`$. There are exactly two ways to complete this partial assignment to a control. Add $`r\to u`$ with sink $t$, or $`t\to u`$ with sink $r$. Conversely, from any control delete one of the $n-1$ assigned red rows. Thus there are $`n!(n-1)/2`$ paired choices, counting each partial assignment once. We count assignments even when self defaults could hide a deleted loop.

Charge a side if its chosen list reads the added row or its image. Each pair receives a charge.

* If $u=t$, the first side reads $t$. If $u=r$, the second side reads $r$. These cases include a loop on one side and an edge into the sink on the other. There is no need to claim that deleting either yields a promised input.
* Otherwise the partial assignment with self defaults has sources $s,u$ and sinks $t,r$. Its three nonzero answers are red and it has no isolated vertices. This description uses only the sets of rows and images, so deletion on a separate cycle is covered. Relative to the first control exactly records $r,u$ change, and relative to the second exactly $t,u$ change. If neither side is charged, both accepting tests replay on the same promised table. Uniqueness there forces the same name. Determinism on that table then forces the same ordered probes. This is impossible since the first list includes $t$ and the second avoids it.

Each control can pay for at most $d-1$ deletions by row, since the mandatory probe of $t$ cannot name a deleted row. It can pay for at most $d$ more by image, since the images are distinct. Counting charges gives

```math
\frac{n!(n-1)}{2}\le n!(2d-1)\quad\Longrightarrow\quad n+1\le4d.
```

This contradicts the assumed budget. The extra unit comes from the compulsory sink read. The [pinned count](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md#L26-L55) uses an involution over all first steps and allows a failure name. The completion argument here discharges the possible failure on controls directly, even with off-promise divergence. A test for the extra input source alone could reject on every control and would not satisfy the coverage premise.

## (ii) Full End-of-Line tables

Full End-of-Line requires only $`P(0)=0\ne S(0)`$ at the source. Unique-End-of-Line promises exactly one full solution. A deterministic many-one reduction must produce such an instance on every legal input and decode any target solution to a source solution. The full predicate is $`P(S(v))\ne v`$ or both $`v\ne0`$ and $`S(P(v))\ne v`$. Away from zero, either single direction gives a genuine answer, neither direction gives an additional full answer, and both give no answer. In particular a loop counts as both. Zero is a full answer exactly when the first edge fails. For example, take self proposals everywhere except $`S(0)=a\ne0`$. Zero alone solves this full instance. An endpoint test that excluded zero could lose the unique target answer.

Use the disjunction on **every** target label, including zero, within the same four-call budget. The separate weak source check takes two calls. A broken first edge supplies zero, and a valid first edge supplies a nonzero sink by the finite count above. Thus control coverage still holds. Leave all target proposals intact.

On the **input** side the controls, both spare completions and all proper joint deletions have a valid first edge and no isolated vertex. Here the full answers coincide exactly with the genuine answers. A full-search decoder on the three-answer inputs therefore yields the common bit by reading the first bit of its returned vertex. All the tests used for the count work with this validator. This proves the bound for full search even if success is assumed only on these three-answer inputs.

A source table has $`2k2^k`$ bits. Let $h$ be the target vertex width, $`a_0`$ the depth per target bit, and $b$ the depth for decoding a given target solution. A source-bit query costs at most one whole input probe. Concatenating $h$ bit trees for one target proposal costs at most $`ha_0`$, including when a subsequent call depends on the result. The decoder costs at most $b$ when its queries are to the source. Separate depth bounds per decoded bit cost at most $kb$ for the whole vertex. Any charged target-bit reads in decoding can likewise be simulated by their trees. In the usual fixed-output format setup is free. A width computed by a polynomial-depth preprocessing tree can instead be charged to $p$. No input-dependent metadata is supplied as free advice.

If all indicated bounds are polynomial in $k$, then $d$ is polynomial in $k$, impossible for all large $k$ by (i) with the full validator. The count is separate at each width and allows arbitrary trees fixed for that width. This proves the [table assertion](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md#L59-L67) even with nonuniformity. Polynomial depth in the **table length** would be a different budget.

## (iii) A single Boolean oracle for explicitly encoded circuits

Fix the source circuits **before** choosing the replies. For a $k$-bit vertex $v$, direction bit $b$ and output position $`0\le j\lt k`$, address the Boolean string

```math
1^k\,0\,v\,b\,\mathrm{bin}_k(j).
```

Here $`\mathrm{bin}_k`$ pads to $k$ bits. The addresses are injective, have length $3k+2$ and are disjoint across widths. All unused indices of the fresh block can be zero. Two fixed circuits with $k$ oracle gates each and $3k+2$ explicitly listed input pins per oracle gate read arbitrary proposals. Their encoded length is polynomial in $k$, including the wiring indices. A legal table in this block makes these circuits a legal instance.

Enumerate pairs of deterministic oracle machines together with polynomial clocks for construction and decoding, including arbitrary constants and degrees. Count timeout on a required run as failure. Any reduction polynomial on the relevant runs relative to the final oracle has a clocked representative with identical behaviour there. For each pair define success on the fixed source to be vacuous on illegal inputs. Otherwise require a timely well-formed legal target, exactly one full solution and timely correct decoding of any such solution. Consider an arbitrary prefix fixing all oracle strings shorter than $L$.

**A fresh failure exists.** Choose $`k\ge\max(4,L)`$. Vary the fresh block over tables and use the fixed prefix or zero for every other query. Old answers may be built into a test, independently of the fresh table. Each new table bit costs at most one whole probe, even for adaptive machine queries. Evaluate the bounds in order.

1. The construction clock on the encoded source bounds $p$ and the length of the entire target description by polynomials in $k$.
2. Invalid encoding or a missing required output already fails on a legal source. For a well-formed output, explicit gates, pins and outputs bound the vertex width, each oracle query length and the number of oracle gates by polynomial functions of the description length. Evaluating a proposal once in circuit order costs at most one fresh probe per oracle gate, giving a polynomial bound for $q$.
3. The decoder's encoded inputs, including a target label and any constructed description, have polynomial length in $k$. Its clock bounds $e$ polynomially as well. All these bounds are uniform over fresh tables for the fixed pair.

Take $k$ large enough that these budgets violate (i). If this pair succeeded for every normalized three-answer block, the simulation would give the tests of (ii) with those budgets, a contradiction. Hence some such block causes a failure. This conclusion includes an illegal target or a failure of uniqueness, even when there is no decoder output to inspect.

**Preserve the failure.** Fix that block. In addition to the source, protect the construction run and, for a well-formed target, the evaluations on **all** its vertices and the required decoder runs. The set may be exponential but is finite. Circuit pins bound the lengths of circuit queries. Machine clocks bound the lengths of written queries, including any address looking ahead to another block. On malformed output one can stop at the syntax failure. Choose a new exclusive cutoff greater than $L$, $3k+2$ and all lengths inspected. Freeze all strings below it to their current values, including provisional zeros. Deterministic replay now preserves the legal source, the failure and, when defined, the full solution set under every extension. Preserving only one successful endpoint test could lose a violation of uniqueness.

Start with the empty prefix and perform this step for each clocked pair. The increasing prefixes agree and cover every string. Their union witnesses $`\exists A\,\forall i\,\exists k`$ such that pair $i$ fails at width $k$ relative to $A$. In particular a machine can query the same oracle as both input and output circuits. This proves the [oracle assertion](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md#L68-L70). No uniformity in the choice of bad block is required. The enumeration does not address arbitrary nonuniform advice.

## Independent checks and limits

[Finite checks](tables.py) enumerate all weak-source tables at widths $1$ and $2$ (respectively $4$ and $`12{,}288`$ tables). At width $2$, the $90$ unique full instances include $18$ with zero as sole solution. For the counting test, the script uses actual first-bit colours and the largest budget $d=n/4$ compatible with the contradiction. It checks each partial assignment, the records that change, and both special cases. For each control it maximizes the number of charges over all possible active probe sets containing the sink within budget. Probes to spares cannot improve that maximum. The spare test separately covers all touched spare subsets of size at most $d$ on a representative control.

| $k$ | Controls | Proper pairs | Special pairs | Spare subsets | Sum of individual maximum charges | Charges needed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 24 | 18 | 18 | 12 | 18 | 36 |
| 5 | 40,320 | 105,840 | 35,280 | 277 | 115,870 | 141,120 |

These finite tests target boundary cases. The proofs above supply the quantifiers over all sizes and all deterministic transformations.

* [Replay.lean](Replay.lean) checks bounded deterministic tests, including failed leaves, ordered replay, inheritance of a promised run given list coverage, the compulsory sink read given both completion properties, the collision and charge given a shared table, and stability under a sufficiently long prefix of Boolean replies.
* [Directions.lean](Directions.lean) checks the exact split of the full predicate, coincidence under coverage and a valid first edge, existence of a nonzero sink for a strong finite source, and full totality for a weak one.
* [Stages.lean](Stages.lean) checks address length, injectivity at fixed width and fresh access. Its `diagonal` derives a single oracle given finite dependence of success and a failing block above every prefix. The identification of machines and circuits with finite experiments, construction of the promised completions, incidence count and resource conversions are hand arguments. Lean does not certify the whole reduction theorem.
* I also replayed the [pinned checks](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md#L72-L80). The parent script passed $`24{,}328`$ directed exchanges. The parent's Lean proof verifies the involution and count given the probe budget, sink read and equality of probe sets on a double miss. The independent check above supplies the implications underlying those assumptions.

Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound` across the printed axiom lists. Reproduce the independent tests from the repository root with the checkout toolchain and the indicated Mathlib build.

```sh
set -e
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-three
python3 -B "$here/tables.py"
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Replay Directions Stages
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/$f.lean"
done
```

## Decision and attribution

Use these three conclusions under the promise obligation with their respective access models. A transfer to an unrestricted map reading a printed description would first need to price the information read from that description in the probe model. This review gives no verdict on the parent's separate printed costs or on ordinary class separations.

The [parent's comparison](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/evidence.md#L24-L31) relates the full-search question to Ghosh, Goldberg and Hollender, v1, open problem 1 and Definitions 2.5, 2.7 and 2.8. It attributes the decision-tree convention to Göös et al., v3, Definition 4, adding promise preservation, and distinguishes Goldberg and Hollender, v3, Theorem 14, where the sources are supplied explicitly. These are locators reported by the pin. This check uses the assigned definitions directly and makes no independent literature or priority determination.
