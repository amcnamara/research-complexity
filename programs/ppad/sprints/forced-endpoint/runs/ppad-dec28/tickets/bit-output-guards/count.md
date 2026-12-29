# An ordinary binary gate bound from compulsory exits

Let $`C_N`$ be minimum ordinary cost for the [full printed promise](feedback.md), charging each physical AND, OR and NOT once, with constants, terminals and fan-out free. Mixed answers are free. Already counting just binary gates with free negations, we get

```math
C_N\ \ge\ 3f-4p-1+3f/2\ =\ (9/4-o(1))N . \qquad (2)
```

The [previous restriction](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md#additive-gate-count-for-a-restriction) charges fixed inputs once and leaves the parity cost, yielding $`(2-o(1))N`$ here. We also count extra uses and the opposite input ports of gates forced constant. The latter step needs a path that can escape other fixed controls.

## The physical graph and the restriction

Take a minimum binary circuit with free signs for the full promise. Keep just the output cone. Merge terminals for the same raw bit and absorb all NOTs into edge signs and a possible output sign. Count individual binary input ports. Thus one value occupying both ports contributes two uses. A literal at a port is **controlling** when its value makes the gate constant regardless of the other port. Each signed raw port has exactly one controlling raw value.

Use $`F,f,p`$ from [the paired blocks](feedback.md#aligned-pairs-of-blocks). Every feedback input is necessary. Let $R$ count those used at least twice. Call the others single. Fix one permutation and the corresponding parity subcube. Mark every fixed terminal, then every binary with both parents marked or a marked parent giving a controlling literal. All marks are constants on this subcube. The root is unmarked by (1). A touched binary has at least one marked input. Every touched binary can be removed in ordinary evaluation by substitution of a constant or a signed wire. Charge every such binary once.

Write $M$ for the set of marked binary gates, $h$ for the number of touched binaries and $`\mathcal P`$ for the ports with marked source **or** marked destination. A marked binary contributes both ports. An unmarked touched binary contributes one and all other binaries contribute none. Consequently

```math
|\mathcal P|=h+|M|,\qquad
h+3f-4p-1\ \le\ \text{original binary count}. \qquad (3)
```

We count extra ports and then cancel the term $`|M|`$. The second inequality restricts the whole circuit to the parity subcube, leaving an implementation of (1) with free signs.

## Which paths are needed

For the given permutation, let $J$ be the set of single feedback inputs whose unique use is controlling. At their first gates forbid the **other** input ports for purposes of tracing paths. Each such gate is marked. For any single feedback input $i$, its first gate's other parent cannot depend only on terminals from $F$. Indeed, that parent is independent of $i$, since the only use of $i$ is at this gate. If it used only $F$, then any controlling value it could take on some assignment would contradict [the single-bit test for that assignment](feedback.md#testing-every-assignment-of-the-second-slots). Neither member of the pair could change the first gate. If it were always neutral we could delete the gate in a minimum ordinary design. The same reasoning works with free constants. Thus every forbidden port has a source with an ancestor outside $F$, counting a terminal as its own ancestor. In particular the first gates are distinct. Write $B$ for the first gates belonging to $J$.

For **each** feedback input, apply the same single-bit test starting at the actual fixed feedback word. At least one path to the output carries a difference between the two ordinary evaluations. This follows by tracing backwards from differing outputs through differing input values. At a gate in $B$ belonging to any other feedback input the controlling port is fixed, so the gate cannot differ. At the tested input's own gate the only possible differing port is the tested port. Thus the path uses no forbidden port. The other printed positions can differ between tests for different digits. All forbidden ports are the same for all these paths. In particular every gate of $B$ can escape along allowed ports to an unmarked vertex, at latest the root.

## Distinct ports even with arbitrary reuse

Call a vertex external if it has a terminal ancestor outside $F$. Let $`A\subseteq M`$ consist of the external marked gates from which **no** allowed path leads to an unmarked vertex. Thus $`A\cap B=\varnothing`$. Count the following ports of $`\mathcal P`$.

1. Take every port sourced by $F$, at least $`f+R`$ ports.
2. Reserve one outgoing port per gate in $`M\setminus A`$. For an external gate choose a first step of an allowed escape. That step is allowed and cannot go into $A$. For a gate without external ancestry use any outgoing port, which exists since the marked gate is in the cone but is not the root.
3. At each gate in $A$ take an incoming port from a parent with external ancestry. Such a parent exists by the definition of external. At each gate in $B$ take the forbidden port.

The third group has distinct destinations. Its sources are external, so it misses the first group. An external source in the second group reserved an allowed exit outside $A$, so its reserved port cannot be selected by the third group. This argument allows any number of outgoing ports and reconvergences. By (3),

```math
h+|M|\ge f+R+|M\setminus A|+|A|+|J|,\qquad h\ge f+R+|J|. \qquad (4)
```

[Feedback.lean](Feedback.lean) checks the selected-port inequality under the reserve and entry hypotheses and the cancellation. Extracting those hypotheses from this circuit is a hand argument.

Now average over the finite family of block permutations. The physical circuit is fixed **before** choosing the restriction. Each of its $`f-R`$ single feedback inputs has probability one half of being controlling. Hence the expected value of $h$ is at least $`f+R+(f-R)/2\ge3f/2`$. Together with (3) this proves (2). No uniformity, symmetry of the circuit or prescribed answer on any mixed row was used.
