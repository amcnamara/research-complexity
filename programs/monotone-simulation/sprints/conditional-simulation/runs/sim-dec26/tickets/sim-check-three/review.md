# Keeping one majority face and replacing its circuit

**Confirmed** for (1), (2) and the replacement criterion in [the hour-three report, lines 14–51](https://github.com/amcnamara/research-complexity/blob/c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-125218-hour-03.md#L14-L51). Both restrictions exist with the prescribed graph face. The three supplied circuits can be combined at the stated size and NOT budget. The graph replacement criterion is sufficient even at equality. The replacement itself is an extra hypothesis.

This review addresses [reuse and the family consequence](../../../../../../OBLIGATIONS.md). I checked exact nonuniform single-output DAGs of arbitrary depth. Each binary AND or OR and each unary NOT costs one, including negations of inputs. Constants, wires and fan-out are free. All logs are binary.

## Scope and prior exposure

The [result record](../../results/sim-check-three.json) preserves the statement-only test and exposure frozen before disclosure. I had substantial exposure to the ingredients, including the earlier transcript, splice and deterministic window reviews. I reused earlier proofs on subsequences and binary readout. This verdict concerns the full-cube three-child extension only. It gives no new verdict on the window, other parent applications or the rest of the report.

I checked the default `sim-band-faces` manifest including its [result record](https://github.com/amcnamara/research-complexity/blob/c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/results/sim-band-faces.json) against all 14 files from `git show` at `c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7` on main. The parent supplies the [endpoint argument](https://github.com/amcnamara/research-complexity/blob/c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/face.md#proof-at-the-original-gate-price). The following files were outside that manifest. I read them with `git show` at the same revision and separately computed SHA-256.

| Additional file | SHA-256 |
|---|---|
| [`programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-125218-hour-03.md`](https://github.com/amcnamara/research-complexity/blob/c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-125218-hour-03.md) | `6134119bd841789dc0663dd4be4f55153d3d2684620704337e0dbe0b8fd72e1e` |
| [`programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/three_runs.py`](https://github.com/amcnamara/research-complexity/blob/c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/three_runs.py) | `6f901007178748f094018d19f4cd1a20c5caeea16c88eb5b821ea45da109ffbf` |

## 1. Three actual restrictions

Let $`X,G,Y`$ be nonconstant increasing bits on disjoint blocks. They take values zero and one at bottom and top. Use a fixed topological order of the $q$ NOT gates in a circuit for their majority. Sort the **distinct attained** keys consisting of their input word and then the answer. Let $D$ count adjacent output transitions from one to zero. Each fall crosses a boundary between different words since within a word zero precedes one. Hence $`1+D\le 2^q`$. Let $R$ be the number of falls through a row, starting at zero.

Comparable inputs have nondecreasing keys. At the first differing NOT input, the preceding NOT outputs agree, so that wire is positive in the raw inputs after those substitutions. If no such wire differs the same argument applies to the answer. Thus $R$ is nondecreasing on the input cube. Preserve **all** gates and their order after fixing inputs. The new row list is a subsequence, even with repeated occurrences of one key or missing addresses. Ignored coordinates can be fixed to zero first.

Each retained fall crosses a full fall, and the sets of steps crossed by different retained falls are disjoint. Thus a sublist with $`k\gt0`$ falls has a first yes $u$ and a last no $v$ with $`R(u)+k\le R(v)`$. A sublist in any rank interval has at most the length of that interval in falls, including zero.

Prescribe $X$ bottom and $Y$ top. Write $`D_G`$ for the falls of this restriction. The following choices are made **separately** for the other two restrictions.

* If $`D_G\gt0`$, take graph words attaining the first yes $u$ and last no $v$ of the prescribed list. With the yes word and $X$ bottom, the answer is $Y$. Every rank there is at most $`R(u)`$. With the no word and $Y$ top the answer is $X$. Every rank there is at least $`R(v)`$. Therefore $`D_Y\le R(u)`$ and $`D_X\le D-R(v)`$.
* If $`D_G=0`$, put $G$ at bottom and $Y$ at top for the $X$ restriction. When $`D_X\gt0`$, take the first yes $u$ of that restriction. Its rank is at most $`D-D_X`$. Keep its $X$ word and keep $G$ bottom while varying $Y$. This gives $Y$ in ranks at most $`R(u)`$. When $`D_X=0`$, take $X$ top and $G$ bottom for the $Y$ restriction. Its entire count is at most $D$.

The second case covers both ties and strict separation of the graph ranks. No rank clipping, fresh gate order or circuit redesign enters the three counts. In all cases

```math
D_X+D_G+D_Y\le D. \qquad (1)
```

**Why the other pins matter.** On each block use one vote bit and one auxiliary bit. Let $F$ be the majority of the votes and $H$ the majority of the auxiliaries. Implement $`(F\land H)\lor(F\land\neg H)`$ with one NOT. Each value of the incoming bit occurs with both answers, so $`D=1`$. Exposing each vote by setting the other two blocks to opposite endpoints also gives one fall on **each** restriction. This would charge three falls. On the prescribed graph face choose the yes graph word with auxiliary zero for the $Y$ face and the no word with auxiliary one for the $X$ face as above. The counts become $`(D_X,D_G,D_Y)=(0,1,0)`$.

## 2. Cost of combining three circuits

Now use any three supplied exact child circuits. Let $`s_i,q_i,D_i`$ be their sizes, NOT counts and falls, and $`r_i,f_i`$ their drop ranks and answer bits. Assume $`L=\log_2 n`$ for the full length $n$, $`q_i=O(L)`$ and $`1+\sum_i D_i=O(n)`$. Put $`S=\sum_i r_i`$ and $`F=\mathrm{Maj}(f_1,f_2,f_3)`$. We will use

```math
d=\left\lceil\log_2\left(1+\sum_i D_i\right)\right\rceil,\qquad
O\left(\left(nL+1+\sum_i s_i\right)L^3\right)
\quad\text{gates including at most }d\text{ NOTs}. \qquad (2)
```

### A positive circuit for one variable cut

On a child's ordered list $`2r_i+f_i`$ increases by one when the answer changes and stays fixed otherwise. For each requested rank $a$ and fixed parity $`e\in\{0,1\}`$, the test $`[2r_i+f_i\ge 2a+e]`$ is a suffix. Store its first key, or an empty flag, as nonuniform advice for $`0\le a\le D_i`$. Only these entries are needed even if the set of attained addresses is much larger.

A signed address is supplied with each bit and its complement on two wires, called rails. Use $`w=d+2`$ bits. Form an equality indicator for each in-range rank by AND of the corresponding rails. From these indicators OR together each complemented digit of the selected key and an enable for a nonempty suffix. At most one indicator is high on valid rails. A negative rank returns one. A nonnegative rank above the table returns zero. Handle this before doubling an address.

Let $`c_1,\ldots,c_{q_i},c_*`$ be the selected complemented digits. Use one copy of the child's binary gates, replacing the NOT outputs by the corresponding $`c_j`$. Let $`u_j`$ be the resulting entering wires and $g$ the resulting output. Start at $`g\lor c_*`$ and sweep backwards, replacing the continuation $z$ by

```math
(u_j\land c_j)\lor((u_j\lor c_j)\land z).
```

At the first differing incoming bit, all previous substitutions agree with the original evaluation. Here $`u_j=c_j`$ forces the correct comparison. Earlier matches pass it through. On complete agreement the last key bit decides. Gate by enable and OR with the negative sign. This argument holds even when the address depends on the input. The [variable cutoff proof](https://github.com/amcnamara/research-complexity/blob/c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs/review.md#reading-a-variable-cutoff) gives the same test.

With separate equality chains even without prefix sharing, one call costs at most

```math
B_i=s_i+3q_i+3+(D_i+1)(w+q_i+2).
```

Indeed the source contributes $`s_i-q_i`$ binary gates and each fold uses four. The last term allows $w$ gates per equality and one per contributing indicator in each control column. Each query uses one copy of the source across all table entries.

### One comparison of the sum

At integer $T$ compute $`[S\gt T]\lor([S=T]\land P)`$. Use $`P=0`$ for a strict comparison and $`P=F`$ for readout. In recursive calls, already recovered answers supply part of the majority. All inner gates are positive.

For a head rank $x$ with remaining sum $y$, process $d$ digits from high to low. Append one to the current head prefix, followed by zeros, to form a trial $m$. Wire two signals

```math
a=[x\ge m],\qquad b=[y\gt T-m].
```

The first is one even cut. The second is a recursive **strict** comparison. Feed $`(a,b)`$ forward as the next two rails without testing agreement. Fold the pairs back from last to first by majority with the continuation.

| Pair at a valid prefix | Consequence |
|---|---|
| Both one | The sum is strictly above $T$. The fold forces one. |
| Both zero | $`x\lt m`$ and $`y\le T-m`$ force the sum strictly below $T$. The fold forces zero. |
| Different | $a$ is the true next bit and $b$ its complement. The fold passes the continuation. |

At a first equal pair, even a wholly incorrect continuation cannot affect the result. Otherwise the head rank is known in both signs. Query the odd cut at that rank to obtain its actual answer and continue on the tail at $`T-x`$ with that answer included. The forward wires supply only earlier results to each new comparison. The reverse folds use the stored pairs, so the circuit is acyclic. It never requires a NOT to detect an equal pair.

For a single remaining child write $`E(t)=[r\ge t]`$, $`O(t)=[2r+f\ge2t+1]`$. With the previous answers supplied, let $p$ denote the majority as a function of the last answer or the constant zero in strict mode. Use

```math
E(T+1)\lor\left(E(T)\land p(O(T))\right).
```

Only at equality is the odd query needed, and there it returns $f$. This closes both recursive levels.

For the outer sum, start with an empty prefix and ask a strict comparison at each trial minus one. This yields the next digit of $S$. Use **one NOT** on that digit, retaining both wires for subsequent trials. After $d$ steps call the comparison with equality enabled at the actual sum. The answer is $F$. If $`d=0`$ only this final call is present, at zero. Individual zero widths also require no special inverse wire.

### Signed arithmetic and duplication

The relevant top-level cutoffs are between $`-1`$ and $`2^d-1`$. At most two trials or head ranks, each in $`[0,2^d-1]`$, are subtracted along a path. Hence the residual is at least $`1-2^{d+1}`$, and even adding one at the singleton gives at most $`2^d`$. Both fit the stated signed word. With both rails present, subtraction uses a ripple adder with the second operand's rails swapped and initial carry one. Per bit, form each sign of an exclusive OR by OR of two products, at six gates for both signs. Two such operations and two carry majorities cost at most 20 binary gates per bit, or $`20w`$ in total. The controls for $`T+1`$ can subtract the constant minus one. Raw data bits are never assumed available in both signs.

Let $`h=d+1`$. For a two-child comparison there are $h$ head calls and $h$ singleton comparisons, counting the exit. For three children there are $h$ head calls and $h$ two-child comparisons. Including all $h$ outer calls, even charging three probes for every singleton, the child call counts are

```math
h^2,\quad h^3,\quad 3h^3,\qquad h^2+4h^3\le5h^3.
```

Charge a subtraction and up to six additional binary gates per call for folds and final logic. An explicit bound is $`d+h^2 B_1+h^3 B_2+3h^3 B_3+5h^3(20w+6)`$. Since $`h,w=O(L)`$, this proves (2). This counts every recursive copy, with no assumption of a shared circuit for independent child queries.

## 3. Graph replacement

Start with a size $s$ majority circuit with $`q\ge1`$ NOTs and $`2^q=O(n)`$. Retain the two sibling restrictions from (1), each of size at most $s$ and with at most $`q=O(L)`$ NOTs. Supply an exact graph circuit of size $`s'_G`$ with $`O(L)`$ NOTs and $`D'_G\le D_G-\Delta`$ for $`0\le\Delta\le D_G`$. The decrement is measured against the **prescribed original graph restriction**. Then

```math
1+D_X+D'_G+D_Y \le 1+D-\Delta \le 2^q.
```

Thus (2) stays within $q$, at size $`O((nL+1+2s+s'_G)L^3)`$. The cap drops to at most $`q-1`$ when $`1+D-\Delta\le2^{q-1}`$. This includes $`q=1`$ in the example above, where replacing the graph circuit by its vote wire leaves no drops. For polynomial inputs the logarithmic factors increase the exponent above the maximum of one and the supplied degrees by at most $`o(1)`$. There is no guarantee here of finding such a replacement or obtaining a growing saving.

## Reproduction and verification boundary

Run from the checkout root with the pinned Lean 4.19.0 toolchain.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-three
sh "$dir/check-lean.sh"
python3 -B "$dir/gates.py"
```

[Split.lean](Split.lean) proves key monotonicity under equal earlier substitutions and constructs the restrictions, including the exact exposed outputs and counts from representative row listings. It uses [Window.lean](https://github.com/amcnamara/research-complexity/blob/c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-faces/Window.lean) for the subsequence lemma. [Compare.lean](Compare.lean) verifies a scan allowing arbitrary continuation off valid prefixes, both nested levels, the equality rule, joint score cuts, sum readout, the arithmetic probe bound, residual range and replacement threshold. [The runner](check-lean.sh) also extracts [Read.lean](https://github.com/amcnamara/research-complexity/blob/c7e5bc0afdeb9d3d3c1be19afff2b47bf37bc6b7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-runs/Read.lean) for the key semantics and readout. All 13 new and 11 imported axiom reports passed at trust zero with warnings as errors. Each uses a subset of `propext`, `Classical.choice` and `Quot.sound`. The passage from a physical DAG to the row model, the positive implementation of the cut and control wires, and the gate ledger connecting the recurrence to the circuit are hand proofs.

The pinned `three_runs.py` replay returned `[711, 1037, 652] 12288`. It tests rank arithmetic and the two possible continuation bits after forcing. The independent [gate replay](gates.py) retains all gates, including forced continuations, and tests the following cases.

* Of 124 source DAGs, 61 had graph falls, 45 needed an $X$ pivot after no graph falls and 18 needed neither. All 61 positive graph counts were exercised with an actual replacement and rebuild. The condition certified a saving in 54, including 21 crossing the power boundary.
* On 48 additional rebuilt circuits all 52,088 inputs had the correct output and the correct sum on the NOT input wires. In 51,224 evaluations a forcing pair occurred. The largest test used 101,303 gates. The checks include missing addresses, nested negations, unequal child sizes, zero widths and exact powers of two.
* The independent comparison circuits passed 106,848 evaluations at signed cutoffs in strict and equality modes. The replacement calculation passed 52,704 parameter tuples through six NOTs.

## Attribution and remaining decision

[Fathi v1, Lemmas 7–8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) give fixed transcript tests, overlap and quota addition. [Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11) sums ranks and gives polynomial size with the logarithmic NOT count. [Nunley, Section 11](https://hexagonmath.org/pdf/2612.04373v1#page=18) also uses a backward comparison. [GLOBAL, equations (4)–(7)](https://github.com/amcnamara/research-complexity/blob/b3c59c521c81532e37acabf565078b1d15f26a0e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md) extracts intervals and pairs a variable comparison with a unary tail. Here the prescribed child keeps its actual occupied rows and the two recursive levels price all three variable comparisons. The [related face report](https://github.com/amcnamara/research-complexity/blob/c0a12eeae2e071e5661f84122bf548f2fc07a391/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/face-runs.md) also considers error in expectation, outside this verdict.

Priority remains open. I compared shared program, lexical, semantic and academic results on occupied runs, inversion complexity and rank comparisons. Some local vectors were stale. Offline coverage included arXiv updates through 25 December 2026, S2AG CS v2 dated 10 November 2026 and Crossref links to arXiv through July 2026. Citation searches did not resolve the recent Fathi record in S2AG. I checked the Zenodo text directly. Nunley's citation is to the Hexagon manuscript. The same numerical identifier in the local arXiv index names a different paper.

The next decision for the family is whether the prescribed graph restriction admits the required fall reduction at one fixed polynomial size exponent. The proof above takes those replacement resources as given.
