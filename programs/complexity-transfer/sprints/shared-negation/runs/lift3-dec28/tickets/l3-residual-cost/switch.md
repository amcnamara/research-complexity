# One early choice can cost nearly the entire NOT budget

This is a conditional obstruction to a specific way of saving the large producer copies. It concerns the final decision even with **no report** requested. Use the [mixed face, graph and three lower premises](paths.md) and the [full residual specification](interval.md). A circuit can choose either the local pair or the residual answer, run that choice at its own budget and reuse the answer. Choosing between the branches first would be especially attractive because a known branch bit and its complement let the two networks use the same physical NOTs without replay.

## Model and bound

The outside circuit reads the raw word, decides which reply to use and may keep all its wires. It receives just the chosen reply on that **same word**, either $`(F_-,F_+)`$ or $G$. It may finish with arbitrary raw inputs, gates and fan-out. Its selector is computed before the reply. For definiteness give the replies disjoint slots with the unused slots filled by constants, or use a constant multiplexer controlled by the selector. Count all outside gates once. No internal wire of the called circuit is available for free. This abstraction even allows the reply itself to cost zero.

For a rule that must work from the residual specification alone, independently of all unspecified answers, an outside circuit of size at most $`P^8`$ requires

```math
 t\ \ge\ \log_2(M+1)-2
  =\ell-\log_2\ell-O(1)
```

physical NOTs **outside** the call, where $M$ is the number of disjoint locked/free pairs in [the construction](paths.md). The same test holds for rules tailored to a specific supplied residual whose behavior on this face is as follows. Write $A,B$ for all locked and all free successes respectively. The replies and the correct answer on the face are

| Task outcomes $(A,B)$ | Local pair $`(F_-,F_+)`$ | Residual $G$ | Decision $Y$ |
|---|---|---|---|
| $(1,1)$ | $(1,1)$ | $0$ | $1$ |
| $(1,0)$ | $(0,1)$ | $1$ | $1$ |
| $(0,1)$ or $(0,0)$ | $(0,1)$ | $0$ | $0$ |

The only free choice for $G$ in this table is the first row, which lies outside $Z$. The bound needs no requirement to identify membership, preserve a transcript, choose the same branch at different words, or pass a reply through unchanged. Below we realize the table from a given residual with a precise extra budget.

## A test with fixed replies

In a diagnostic copy of the outside circuit supply zero for the residual or $(0,1)$ for the pair, according to the selector. Call the resulting output $d$, and the selection bit $b$ with one meaning residual. Append two physical NOT gates with inputs $b,d$ so their values appear in the NOT-input word, regardless of whether their complements were otherwise needed. The copy for analysis costs at most the original outside budget plus two gates for dedicated slots. A fixed-size encoder for a common slot would cost only a constant more. There is still **one copy** of the outside computation. Write $p$ for the binary integer of the resulting $t+2$ inputs of NOTs in topological order.

Begin with every permission present. Maintain success of every block. At the current word, if $b=1$ then $d=1$, since the actual residual reply here equals the dummy and the required answer is one. Take an unused pair of tasks.

* If $d=1$, vary its locked task. On failure both actual replies equal the dummies and the decision must reject. Hence $d$ must change.
* If $d=0$, then $b=0$. Vary its free task. On failure the local reply equals its dummy and the decision must accept. Either the selector changes or $d$ changes.

Thus **every** failure of the selected task changes $p$. Since the selected task was at top, changing it only removes permissions. The NOT input word cannot increase. Indeed at the first difference earlier NOT outputs agree, leaving a monotone producer on the two words. It follows that every failure gives a strict decrease.

At least one success of that task must also give a strict decrease. Otherwise wire all other blocks to their current values and compare the diagnostic word to its old value. This is a monotone separator for the task. Explicitly substitute complements of the old word at every cut and use terminal one. Sweep the guessed producers backwards, ANDing in the producer at each guessed one and ORing at each guessed zero. The first mismatch controls the comparison and has a correct producer. This costs at most one binary gate per deleted NOT and no extra original binary gates. Even charging all outside gates and the diagnostic additions, the result uses fewer than $`P^9`$ gates, contradicting the [individual hardness input](paths.md#inputs-and-attribution).

Keep such a successful completion and retire the pair. Earlier choices remain successful and every unused task is still at top. After $M$ steps there are $M+1$ strictly ordered codes, proving the claim. It is important that the adverse member of each pair is chosen using the present positive completion. A fixed choice of only locked tasks would allow the outside circuit simply to use the local bit on that restriction.

## Put the adverse answers in one actual residual

Let the original residual have $k$ NOTs and $u$ binary gates. Recognize the mixed face by ANDing the required fixed ones into $x$ and ORing the required fixed zeros into $y$, leaving all permission ports free. Use two NOTs and two gates for $`J=x\land\neg y`$ and $`\bar J=\neg x\lor y`$. This works because each permission is one independent physical bit. With $a,b$ fixed ones and zeros the binary cost is $`C_J=\max(0,a-1)+\max(0,b-1)+2`$.

On the face implement $`A\land\neg(A\land B)`$. One local test per block asks if the original piece is feasible with the original unit pin and no bypass, using its permission ports only. Its support fits in the same neighborhood bound, and the old local signed elimination applies. It is monotone in the permissions. Apply [the common weight shift](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) at the same $w$ to all such tests. Its shifted outside count uses the true raw weight even though the local incident constants describe the old, pinned piece. Both conjunctions are available. Use one extra NOT and the final AND. Denote the binary price of this face circuit by $`U_f=O(P^{7/2})`$, including the selector's binary gates and final readout.

Now for $`K=\max(k,k_0+1)`$ cut and pad both branches to $K$ positions. At each position apply one common NOT to the selected producer, using $`J,\bar J`$ and three binary gates for the selection. Feed the resulting wire to both branches. By induction the selected branch is exact. Its choice was made before either circuit and the other branch cannot affect its producers. Use a final three-gate selection. Off the face this returns the original residual. On the face it realizes the table exactly and satisfies the residual promise. The total price is

```math
 u+U_f+C_J+3K+3+(K+2),\qquad K+2\ \text{NOTs}.
```

Thus this example also fits the stipulated range whenever $`P^8-s\ge U_f+C_J+4K+5-k`$ and $`K+2\le\lceil\ell\rceil`$, in particular at subcap size with a growing NOT saving. This implication requires a supplied residual of that quality. It does not assert one exists. The switch lower bound against arbitrary legal residual answers needs no such existence assumption.

## Why the obstruction stops here

If calls are implemented as separate internal networks with no shared signals except their common input and the selector, the outside cost is additional. This excludes a constant-NOT outside decoder for the stated interface even with arbitrary positive postprocessing. A blended implementation can share intermediate gates or change the messages. The proof cannot charge an internal producer twice if it also serves the outside computation.

On the entire mixed face, the locked conjunction alone is a correct implementation at $`k_0`$ NOTs and $`O(P^{7/2})`$ size by the local tests just priced. In particular it can ignore both reports and all free pieces. This is a concrete escape from the switch obstruction on the test family. For the **full** promise the [interval circuit](interval.md) uses both replies at once and avoids the early decision. Neither argument settles linear gate cost with arbitrary redesign.

## Checks

Run from the root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost
python3 -B "$d/switch.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switch.lean"
)
```

[switch.py](switch.py) checks 7,656 neighborhood choices on one-permission paths of two through seven core vertices with both endpoint rules, with and without an open bypass. It checks affinity, ordinary feasibility, free-boundary tests and all zero-extended responses. It also tests contradictory paths, all sixteen top-correct choices of branch and Boolean readout tables on the mixed face, and 4,096 conditional shared-NOT evaluations. These are small models of the identities, without the large-host hardness hypothesis.

[Switch.lean](Switch.lean) passed Lean 4.19 at trust zero. It proves the global bypass equivalence, propagation of a forced zero, incompatibility of the two diagnostic bits with the adverse failure, descent given the monotone comparison obstruction, and the final word count. The axiom report for `forced` uses only `propext`. The others use `propext` and `Quot.sound`, plus `Classical.choice` for `global` and `nextDrop`. The graph, cut-to-code translation, affine tests and physical implementation are hand arguments.
