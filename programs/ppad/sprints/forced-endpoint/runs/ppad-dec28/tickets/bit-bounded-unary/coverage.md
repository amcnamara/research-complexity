# What has been checked

This is author verification of a candidate. From this directory in the checkout run

```sh
python3 -B instances.py
python3 -B controls.py
python3 -B replay.py
```

The two enumerations need only the Python standard library. [Replay](replay.py) runs the checkout's Lean 4.19.0 toolchain with the sibling mathlib workspace built. It compiles the seven files in dependency order with temporary object files, `--trust=0` and warnings as errors. The reported `#print axioms` results use at most `propext`, `Classical.choice` and `Quot.sound`. No review verdict is implied.

## Lean scope

* [Single](Single.lean) gives the actual unary wires, their action at arbitrary probes, joint use at most one for injective address tables and source validity for a nonempty core. Given the single cycle or the broken cycle it derives the complete list of tails and the unique answer of the indicated colour. The argument by reachability includes one-element cycles.
* [Swap](Swap.lean) fixes two lists, the second a function of all first replies. `projected` shows how much of the address data determines the tests. `pair` gives opposite unique answers, equal traces, equal arities and equal tables when the indicated unused address is in the final cell and its target is dead. Each input satisfies the use bound.
* [Likelihood](Likelihood.lean) proves the integer form of the product ratio in [the counting proof](batches.md), normalization, the coarse bound, the bound when few rows exceed the specified density, and summation over observed events.
* [Fibers](Fibers.lean) groups all pairs of address tables by the actual $`\gamma`$ and the first-list parts selected by $`\beta`$. It proves the product count for this grouping and that confinement of **every** row is determined by it. `eligibleCount` bounds the weighted number of intact inputs in a part.
* [Bound](Bound.lean) combines these results. `collision` gives a pair for the actual two-batch tree under $`H\gt0`$ and one finite inequality, spelled out below.
* [Support](Support.lean) proves the weight argument for arbitrary unary maps in essential affine form. It derives the restriction on internal vertices, the first or second sink, the list of possible tails under uniqueness, the retention of each set bit of the first successor at the sink and the colour shortcut under agreement and multiplicity.
* [Choices](Choices.lean) proves that breaking a cycle at an unused address with dead target only removes edges. Given an available break in the appropriate cell on every cycle, `missingChoice` finds a transcript-preserving break invalidating any proposed full answer of the intact input. The count of answers in the two-cycle example and the added colour coordinate are handled by hand.

### The numerical input to collision

Use $`n=|C|`$, $`H`$ signs per group, and fixed signs. In the following counts include **all** pairs of functions $`(\gamma,\beta)`$ unless the event specifies restrictions. Write $R$ for the number of pairs for which every final $`\gamma`$ cell is contained in the used addresses. Write $D$ for the number of pairs with **more** than $`n/H`$ first-list $`\beta`$ parts of live fraction greater than $`2/H`$, counting one selected part per row. Write $G$ for the number of pairs satisfying event $E$ in the proof. Lean's `separation` is

```math
4^n R+H^n D\lt H^n G.
```

Divide by $`M=|B|^n |Z|^{|B|}`$. The first count satisfies $`R/M\le\mathbb P_0(A)`$, since confinement of all rows implies confinement of at least half. With the chosen signs $`D/M\le\mathbb P_0(T)`$ by (1). Every eligible input has $n$ distinct used addresses, all mapped to live labels. Thus $`H^n G/M=\mathbb P_1(E)`$. Inequality (3) and the lower bound for $E$ give the strict inequality for sufficiently large $n$.

The asymptotic estimates, sign selection, simultaneous row estimate, budget truncation and translations between resource models are hand arguments. The affine representation of arbitrary unary records, embedding by padding, the multiple-answer asymptotic variant and the printed-bit arguments are also by hand. The Lean implication by itself does not prove an asymptotic query lower bound.

## Finite checks

[Instances](instances.py) enumerates the sign and injective address choices. The last count in the table counts switches from intact inputs, one for each choice of row and spare. The outside column includes intact cycles omitting the colour address and dependencies outside the two tested cases.

| $`(n,H,\lvert B\rvert)`$ | Blue | Red | Outside | Switches |
|---|---:|---:|---:|---:|
| $`(1,2,2)`$ | 4 | 2 | 2 | 2 |
| $`(2,2,3)`$ | 192 | 32 | 352 | 64 |
| $`(2,2,4)`$ | 384 | 48 | 720 | 192 |
| $`(3,2,4)`$ | 10,368 | 864 | 57,888 | 2,592 |

The first three rows check every vertex for each included input. The last enumerates the entire image of $`P\circ S`$, which contains every tail. All 2,850 switches preserve injectivity and change exactly one record. The check also sets each private zero input to one separately. At $`n=4,8`$ it checks 9 and 28 distinct one-bit changes in printed lengths 384 and 864. A sample with all private bits set in probes has two matching batches followed by a differing continuation bit. A separate exact fraction test compares both laws on 648 projected outcomes for specified masks at $`(2,3,3)`$. These include 200 zero ratios and 216 outcomes with repeated addresses.

[Controls](controls.py) enumerates all essential affine unary forms with joint use at most one and a valid source. It checks the supports, internal vertices and endpoint counts against direct evaluation at all vertices. The gain column counts blue first successors with a unique red answer.

| Width | Unique | Gain | Multiple agreeing | Mixed |
|---:|---:|---:|---:|---:|
| 1 | 2 | 0 | 0 | 0 |
| 2 | 33 | 1 | 0 | 0 |
| 3 | 625 | 10 | 6 | 30 |
| 4 | 14,803 | 129 | 477 | 1,047 |

The controls also include a two-use reversal, a mixed five-answer case, both colours at exactly three answers with the same arities and the two equal cycles with a fixed blue colour. For $`n=2,4,8`$ all single low-bit changes give the expected answer sets. The intact and two broken answer sets have sizes five, three and three, pairwise intersection sizes two, two and one, and empty triple intersection. The checks scan the full cube at two and the entire composition image at four and eight. They establish no tail estimate for arbitrary test lists.
