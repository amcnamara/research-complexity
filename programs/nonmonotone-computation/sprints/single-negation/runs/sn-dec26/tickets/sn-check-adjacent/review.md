# CHECK of one deletion at arbitrary budgets

**Confirmed for the assigned statement.** At [the pinned reduction](https://github.com/amcnamara/research-complexity/blob/8041018bf9978daf56a5c09e6609292cd6e0aa8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing/reduction.md#L13-L56) of `sn-first-crossing`, one increasing function suffices for every receiver budget. The maxima are finite and satisfy $`W(s)\le A(s)\le s+W(4s)`$. A polynomial bound for the last NOT on linear sources is equivalent to a uniform polynomial bound for one deletion. Both versions of the single-family lower-bound transfer hold.

This is a comparison of minimum gate counts for one total increasing bit on the full cube. Allow arbitrary nonuniform redesign, depth and fan-out. Charge one per binary AND, binary OR or unary NOT, including input complements. Constants, raw inputs and wires are free. Use at most the indicated number of NOTs. No other result about circuit lower bounds is a premise.

Write $`S_i(f)`$ for the minimum size at allowance $i$. Over all lengths and increasing bits, $`W(s)`$ maximizes $`S_0(f)`$ subject to $`S_1(f)\le s`$. The quantity $`A(s)`$ maximizes $`S_{q-1}(f)`$ subject to $`S_q(f)\le s`$, also ranging over all $`q\ge1`$.

## Independent attack and exposure

I froze the test before opening the target proof. During an earlier pair-identification review I had seen the sprint question, the repeated-squaring example, program background, fixed-loss and Cslib comparisons, and [shared history wires](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md). That exposure suggested making the prefix independent and testing consistency. The first test combined a doubled pair and a missing pair in the presence of dependent NOTs. I also required a proof covering all padded lengths for eventual hardness.

The [independent calculation](independent.md) gives a reconvergent example where each one-sided test fails. With only conflict, complete occupancy and the residual bit visible, exactly two universal rules survive. Their opposite decisions on simultaneous errors are both valid. I checked arbitrary residual completions by projecting onto pairs of comparable words and proved the rule classification in Lean. The comparison at every padded length then gives one family of maximizing tables, chosen independently of the requested power.

After the freeze I saw the same conflict-first rule for one remaining NOT in [the supervisor calculation](https://github.com/amcnamara/research-complexity/blob/4598765cee4bedde1776b958a980fc61acc50a0f/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/surplus.md#L43-L61). [Another sprint derivation](https://github.com/amcnamara/research-complexity/blob/e34279c89142ed8efe2902c2b73ab9edcc144afc/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-one-fall/lift.md#L15-L23) uses successive majorities. These arguments overlap. The adverse tests and the exact-length proof here provide separate checks of a single comparison.

## Audit of the pinned proof

**One witness.** Start with a size $s$ circuit on $n$ bits with exactly $`k+d`$ NOTs. The auxiliary function $`H(x,z)`$ has $`n+k`$ independent inputs. When raw inputs increase, consider the first change among the true output bits of the initial $k$ NOTs. All earlier bits agree. The incoming wire at the change is positive in the raw inputs and those earlier bits, so the output changes downward. Thus the word $`U(x)`$ can only decrease lexicographically. A threshold at this word with increasing tie answer $`f(x)`$ is increasing jointly in $x$ and the proposed word $z$, including unrealized words.

Cut all uses of each prefix output. At the earliest mismatch the modified guard equals the true guard and hence the proposed bit. Majority forces this bit independently of every later gate. The reverse sweep makes the earliest mismatch decisive, since complementary pairs pass the accumulated bit through. With no mismatch the result is $`f(x)`$. Every gate outside the cut is paid once and the sweep adds four binary gates per cut. This gives size $`s-k+4k=s+3k`$ with $d$ NOTs. Reattach the original prefix once ahead of any receiver for this same function. Its size $p$ satisfies $`p+d\le s`$. A receiver using $`j'\le j`$ NOTs costs its actual size plus $p$ and uses $`k+j'\le k+j`$ NOTs. Minimization gives $`S_{k+j}(f)\le s-d+S_j(H)`$ simultaneously for all $j$. Empty cuts and empty suffixes require no strict positivity assumption on either budget.

**Worst costs.** Count distinct raw inputs in the connected output cone. With $B$ binary and $h$ unary gates the $`2B+h`$ wires cover every nonoutput node at least once, giving at most $`B+1`$ raw inputs. Padding and fixing unused inputs preserve every minimum, even with unrestricted redesign. Increasing truth tables have finite positive implementations. This bounds both nonempty integer ranges by a finite maximum at length $`s+1`$. Taking $`q=1`$ gives the lower inequality. A circuit of cost at most $s$ using fewer than $q$ NOTs already works, including for $`q\gt s`$ or $`s=0`$. In the remaining case use $`k=q-1,d=1,j=0`$. The auxiliary cost is at most $`s+3(q-1)\le4s`$. Reattachment costs at most $`s-1`$ beyond the positive rewrite.

**Uniform upper.** Apply the bound at $`s=\lceil n^a\rceil`$, even for sources whose actual sizes stay bounded. A linear-source guarantee with exponent $`b\ge1`$ bounds $`W(4s)`$ by $`(4s+1)^b`$ eventually. This yields exponent $`ab+1`$ for large $n$, with the same onset for every budget and function. The reverse implication takes $`a=q=1`$.

**One family.** Choose an integer $`c\ge\max(1,a)`$ once. At each large $n$ choose a cheap source once. If it spends its budget, its lifted input count and size fit at every length $`4n^c\le m\lt4(n+1)^c`$. Pad the lift throughout that interval. Use zero in slack cases and at undefined initial lengths. For any fixed nonnegative integer $b$, eventually $`n^c+m^b\le n^{1+\max\{c,(2c+1)b\}}`$. A larger adjacent cost forces full expenditure by every cheap source and leaves positive cost above $`m^b`$ after subtracting the prefix. Infinitely many qualifying $n$ give arbitrarily large left endpoints. Eventual qualification gives a whole tail because the intervals abut. Neither the choices nor the family depend on $b$.

## Formal and computational coverage

The [formal note](https://github.com/amcnamara/research-complexity/blob/8041018bf9978daf56a5c09e6609292cd6e0aa8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing/formal.md) and [Lean source](https://github.com/amcnamara/research-complexity/blob/8041018bf9978daf56a5c09e6609292cd6e0aa8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing/Lift.lean#L215-L305) agree on the existential claim. A bank lists wire functions. Every step is charged, including repetitions. Label a DAG in topological order, or choose an earlier representative of each required bank operand to recover a DAG. Iterate the product with a Boolean coordinate to identify the enlarged cube. These interpretations are hand arguments.

* `Run.split` can include extra positive gates in the prefix. The inequality $`p+d\le s`$ suffices. `Run.extend` needs equality only on the true section. `repair` allows every continuation off it. `Has.subst` supports arbitrary receivers.
* `openPrefix` can append later majorities outside earlier ones. This need not give the explicit lexicographic table. For constant guards $`(1,0)`$ and proposed bits $`(1,0)`$, the true word is $`(0,1)`$. The reverse sweep forces one and the forward sweep forces zero, even with constant residual output. Both agree at the true word. The theorem requires one fixed increasing extension.
* [Receiver.lean](Receiver.lean) derives the at-most-budget version from `reduction`, including slack on either side. `adjacentCeiling` assumes a positive ceiling only on the enlarged cubes in the tight case. The cone count, minima and identification of that ceiling with a bound from $`W(4s)`$ remain hand arguments. [Padding.lean](Padding.lean) proves the three arithmetic transfers from the bound at all padded lengths. [Rules.lean](Rules.lean) checks the two-point criterion. Together these are partial formal coverage.

The pinned [test](https://github.com/amcnamara/research-complexity/blob/8041018bf9978daf56a5c09e6609292cd6e0aa8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing/check.py) reproduced 720,416 gate lists, 334,666 eligible sources, 434,258 lifts and 900,832 point checks, plus three rejoining lifts with 24 point checks. Removing the sweep gave 15,706 tables with at least one fall. Changing its order changed 7,390 tables. This enumeration leaves at least one NOT.

[empty.py](empty.py) checks the missing case $d=0$ by taking the entire NOT prefix of each eligible source in that same enumeration. For prefix lengths one through four there were 246,946, 76,418, 10,732 and 570 lifts respectively. All 3,578,160 points matched the lexicographic formula, including recovery. All counts and monotonicity checks passed. Neither enumeration measures minimum size.

**Revision check.** Among the four pinned files, only [the later test](https://github.com/amcnamara/research-complexity/blob/14cb91265d4d4f988b0780453199bda4ee8e4cff/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing/check.py#L99-L107) changed. It adds five lines checking monotonicity and recovery for the forward order. I replayed it separately with the same counts. The automated digest comparison will flag this difference as stale. The pin and verdict remain at `8041018bf9978daf56a5c09e6609292cd6e0aa8e`.

### Replay from the repository root

```sh
set -eo pipefail
r=8041018bf9978daf56a5c09e6609292cd6e0aa8e
p=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-adjacent
for v in "$r" 14cb91265d4d4f988b0780453199bda4ee8e4cff
do
  git show "$v:$p/check.py" | python3 -B -
done
git show "$r:$p/check.py" | python3 -B "$d/empty.py"
{ git show "$r:$p/Lift.lean"
  cat "$d/Receiver.lean"
} | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --stdin)
```

Lean 4.19.0 reported only `propext` and `Quot.sound` for the four pinned results and both receiver theorems. See the [standalone replay](independent.md#replay) for the other files and axiom checks.

## Comparison and decision

[Fathi v1, Lemma 7, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) fixes a full transcript and sweeps backward at one binary gate per fixed bit. Here the prefix varies across independent coordinates, the suffix can contain NOTs and the answer must increase on the whole enlarged cube. The [earlier repair identity](https://github.com/amcnamara/research-complexity/blob/4a70c256a84d8588b8c95538b141699f5a1ba60d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/interface.md) supplies a monotone test on fixed data. [Cslib transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) allows falls in the controlled bit. [Kardeş v1, Theorem 5.2 and Corollary 6.4](https://arxiv.org/pdf/2612.00464v1#page=10) treats fixed savings from the logarithmic allowance and a separate class threshold.

I compared the program index, semantic matches and academic records including S2AG computer science v2 of 2026-11-10, Crossref links to arXiv through July 2026 and arXiv through 2026-12-25. Citation coverage was sparse. An S2 match for `2608.07611` pointed to a different article. I used the indexed primary pages for Fathi. Priority remains open.

**Decision for saving.** No premise failed in the assigned comparison. A polynomial answer for linear one-NOT sources would settle one deletion even for growing budgets. The open step is to prove such a bound or exhibit a superpolynomial gap there. Repeated deletion need not preserve one fixed degree. This verdict excludes the separate same-length construction, EVEN estimates, further parent results and class consequences.
