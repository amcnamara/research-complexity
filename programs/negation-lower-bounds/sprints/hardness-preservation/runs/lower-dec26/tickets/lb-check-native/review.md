# Native HALF-CLIQUE at a fixed polynomial size

**Confirmed under the stated matching premise.** This reviews only the [integer claim in the pinned proof](https://github.com/amcnamara/research-complexity/blob/93befbf9a8b9a266f076c9021e3482284191a891/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#L1-L36) of `lower-dec26/lb-native` for obligation `native`. The seed is an assumption throughout. The conclusion is for one exact output on all assignments to the labelled undirected edges.

All logs are binary. For fixed integers $`c,A\ge 1`$, put

```math
\begin{aligned}
n&=\binom v2,\quad k=\lceil v/2\rceil,\quad L=\lfloor\log n\rfloor,\quad
r=\lfloor\log L\rfloor,\quad H=L-r,\\[0pt]
C&=c(A+1),\qquad e=\lceil\log(2048C)\rceil,\qquad m=C(L+1).
\end{aligned}
```

The output is one exactly when a clique of size at least $k$ exists. For all sufficiently large $v$, a circuit with at most $`H-e`$ NOTs needs **more than** $`n^A`$ gates. Equivalently, size at most $`n^A`$ requires at least $`H-e+1`$ NOTs. The proof uses nonuniform DAGs with free constants, wires and fan-out. Each binary AND, binary OR and unary NOT costs one, including negations of inputs. There is no depth or redesign constraint.

**Exposure.** During the earlier disjoint-block review I saw the reported asymptotic result of Artsemyeu, the three-slot premise, the Cruz reduction and warnings about mixed cliques. I had not seen this parent's proof or implementation. I froze the selector test before disclosure and checkpointed its dimensions before opening the two pinned files. I checked both digests against `git show`. The verdict excludes later work.

## Independent projection using a single selector

For each sufficiently large $m$, take one fixed simple bipartite host on $`h=\lfloor m/3\rfloor`$ vertices per shore with maximum degree at most three on both shores. Each left vertex has three fixed slots, one per neighbor with empty slots allowed. The matching bit $`g_m`$ on $m$ inputs tests for a perfect matching among the selected edges, ignoring unused slots and trailing bits. A certificate chooses one flagged valid slot per left vertex with distinct right partners. Equal shore sizes make the partners a permutation. In particular $`g_m(0)=0`$ for $`h\ge1`$. Assume every positive DAG for this bit has size strictly above $`2^{\lfloor m/c\rfloor}`$ with the same $c$ at all these lengths.

Use $R$ disjoint groups of slot vertices and one independent set of $S$ selectors, where

```math
R=\left\lceil\frac{v}{8m}\right\rceil,\qquad
S=\left\lceil\frac v8\right\rceil,\qquad
u=k-h-1 .
```

Each group has one vertex for each of the $`3h`$ slots. Join two slot vertices exactly when they belong to the same group, describe valid slots and have distinct left and distinct right endpoints. Between selector $j$ and a valid slot in group $a$, use that slot's input bit in copy $`(a,j)`$. Use zero on invalid slots there. Every variable edge has a unique group, selector and slot. No edge asks for two different bits. Different copies may share vertices.

Add $u$ mutually adjacent fillers joined to all core vertices, and isolate the remaining vertices. This fits eventually since $`m=O(\log v)`$, $`u\ge0`$ and

```math
3hR+S\le mR+S\le v/4+m+1\le\lfloor v/2\rfloor .
```

Every one of the $n$ edge positions is now a constant or one free input wire. A matching in one copy supplies $h$ slot vertices, its selector and all fillers. Conversely a clique of size at least $k$ needs at least $`h+1`$ core vertices. It can take at most one slot per left endpoint across **all** groups and at most one selector. Equality forces a selector and one valid slot per left endpoint. Pairwise compatibility puts the slots in a common group with distinct partners. The selected edges therefore belong to a single copy. This establishes the OR for every joint assignment.

The copy count satisfies $`B=RS\ge v^2/(64m)\ge n/(512m)`$. The $m$ inputs of each copy are independent of those in all other copies, including ignored bits that need no wire. Copies beyond the required count can be set to zero. All these choices are fixed before evaluating the circuit.

**Attempts to break it.** In the two-edge diagonal host, give two groups one different diagonal flag each at the same selector. Dropping group equality makes the two slots and that selector a spurious triangle. Alternatively, in one group give two selectors just the same first flag. Joining the selectors makes a spurious triangle with that one slot. Both tests have only losing copies. The intact graph excludes both triangles.

## Audit of the pinned panels

The [parent's construction](https://github.com/amcnamara/research-complexity/blob/93befbf9a8b9a266f076c9021e3482284191a891/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#L38-L65) instead uses opposite words and control vertices. I checked the two directions separately.

* An ordered pair of opposite words determines its unordered symbol pairs and orientation at every coordinate. The left bit-one vertex and two group labels therefore give unique ownership of each variable edge. Crossing different orientations in one panel makes the words agree somewhere, excluding ownership by **any** panel. Thus a passing block can install all $m$ positions on both sides without imposing any other block's flags. Truncating the orientation list preserves these properties.
* With the parent's $D$ positions per side, at most $`2D`$ data vertices fit without controls. Its $`t=2D+1`$ markers make this insufficient. Any control confines both sides to its panel, and the controls are pairwise compatible only in the same panel and different parts. The caps of $m$ on each data side and $`h+t`$ on controls sum to the required core size. Thus every part and every position is present, with a single group on each side. A chosen slot forces its own left bit to one and the corresponding right position is occupied. The resulting flag cannot come from another block.
* Write $`d=\lceil\log m\rceil`$, $`D=(2d)^d`$ and $`J=\binom{2d}{2}^d`$. Bernoulli's inequality gives $`J2^d=D^2(1-1/(2d))^d\ge D^2/2`$, so $`J\ge D^2/(4m)`$. Since $`d=O(\log\log v)`$, the logs of $D$ and $J$ are $`O(d\log d)=o(\log v)`$. Consequently the core threshold $`T=2m+h+t`$ is eventually at most $k$ and $`J(3h+t)+3D+1\le v/4`$. After reserving $`k-T`$ fillers and all controls, dividing the remaining vertex count by $`3D`$ and rounding down leaves $`a\ge v/(12D)`$ groups per side. This charges the lost group and the parity of $v$. Hence the parent's $`B=Ja^2\ge v^2/(576m)\ge n/(512m)`$ too.

## Removing NOTs with shared gates

Let $q$ bound the number of NOTs and suppose $`2^q\le B`$. Substitute the edge labels into any HC circuit. Only input wires and constants change, so no gate cost increases. Keep $`2^q`$ copies and split them into two equal halves when $`q\ge1`$. Denote either half's OR by $F$. If no NOT remains, zeroing all but one copy suffices. Otherwise the first NOT in topological order reads a positive signal $`p(x,y)`$. Let $`W(x,y,z)`$ be the continuation with that gate's output replaced everywhere by $z$.

If a rejecting $x$ has $`p(x,0)=1`$, positivity forces $`p(x,y)=1`$ for all $y$. Fix that $x$ and use zero for $z$ to recover $`F(y)`$. Otherwise $`p(x,0)\le F(x)`$ everywhere. Then

```math
F(x)=p(x,0)\lor W(x,0,1).
```

At zero signal the substitution is exact. At one signal the output must be one, whatever later NOTs do. For example, on two single bits let $`p=x`$ and $`W=\neg z\lor y`$. Replacing $z$ by one and $y$ by zero alone would lose the accepting row $`x=1`$.

Compute the prefix once and fan out the signal to the final OR. Every elimination step drops one NOT and adds at most one binary gate, even if a later NOT reads the replaced wire. Iteration yields a positive DAG for one seed of size at most the starting **total** size. This argument does not require the parent's extra last-gate saving.

## Integer budget and quantifiers

For $`q\le H-e`$ the exact integer inequalities give

```math
\begin{aligned}
L+1 &\le 2^{r+1},\qquad 2048C\le 2^e,\\[0pt]
512m\,2^q &\le 2^{q+e+r}\le 2^L\le n\le 512mB,\\[0pt]
n^A &\lt 2^{A(L+1)}\le 2^{(A+1)(L+1)}=2^{\lfloor m/c\rfloor}.
\end{aligned}
```

Thus there are enough disjoint inputs. An HC circuit of size at most $`n^A`$ would give a positive seed circuit below the assumed lower bound. The test with the smaller length $`CL`$ also works once $`L\ge A`$, since $`A(L+1)\le (A+1)L`$. Neither the seed length nor the wiring changes the HC output being bounded.

Fix any one integer schedule $`w(n)\to\infty`$ with $`0\le w(n)\le H`$ eventually. Given any polynomial cap, first choose $A$ so $`n^A`$ eventually dominates the cap including its leading constant. Then $`w(n)\ge e`$ eventually, and the bound applies at $`H-w(n)`$ on every sufficiently large triangular length. The starting length can depend on the cap. A fixed loss cannot be substituted by this reasoning because $e$ is unbounded in $A$. This review makes no claim for K3, other lengths, randomized circuits or a class separation.

## Verification and prior work

* [Eliminate.lean](Eliminate.lean) proves `NativeCheck.extract` in a Boolean straight-line model. Start with just input projections and constants. A topological ordering gives its instructions, and each instruction adds one available Boolean function while retaining all earlier ones. Conversely each read uses an existing wire with the stated function. Equal functions can share a wire. `simulate` preserves agreement on a specified subset, allowing arbitrary behavior off it during repair. The product recursion doubles the number of independent blocks at each level.
* [Budget.lean](Budget.lean) proves `NativeCheck.transfer` from the displayed capacity, a single full-cube wiring, and the seed bound. It uses the integer identity $`\lceil\log b\rceil=1+\lfloor\log(b-1)\rfloor`$ for $`b=2048C\gt1`$ and expresses the budget by addition. [Selectors.lean](Selectors.lean) independently proves `NativeCheck.Selectors.exactCore` for all positive shore sizes and all slot arrays. The match between its certificates and perfect matchings, padding, counting vertices, indexing copies, passing to sufficiently large lengths and the separate audit of the pinned geometry are hand arguments. The external hardness inequality is assumed, with no proof of it in these files.
* [verify.py](verify.py) replays Lean 4.19.0 with warnings as errors. `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound` for `extract`, `transfer` and `exactCore`. [check.py](check.py) compares the selector core's required flags with permutation certificates on all 530 labelled hosts of shore sizes one through three, with two groups and two selectors. Both parities use the ceiling threshold. It rejects 392,011 maximal losing tuples and detects both graph faults and the omitted repair. Around triangular crossings of powers of two it checks 27,722 nonnegative budgets, including 2,616 cases meeting the explicit panel fit test and 54,070 selector fits across the two lengths. The [pinned fixture](https://github.com/amcnamara/research-complexity/blob/93befbf9a8b9a266f076c9021e3482284191a891/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/fixtures.py) separately reproduced 96 intact and 160 adverse rows and 8,446 arithmetic checks.
* **Attribution.** [Thompson, 13 December 2026, Lemmas 5 and 8](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3) records Cruz's OR reduction and the induced matching construction. I checked the indexed text on pages 3–4 and 9. The [Cslib Frontier declaration](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L201-L221) already gives this asymptotic order in a randomized model with an existential loss. The explicit integer loss here follows from the counts above. I claim no priority and did not rebuild that external artifact.

Replay from the root.

```sh
dir=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-native
python3 -B "$dir/verify.py"
python3 -B "$dir/check.py"
git show 93befbf9a8b9a266f076c9021e3482284191a891:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/fixtures.py | python3 -B -
```
