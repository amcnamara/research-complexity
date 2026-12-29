# The exact price of preserving every wire

Use [the two operations and full print](law.md). Fix a set $`T'\subseteq Z\subseteq D`$ with even **one** $`x\in E\setminus Z`$. The old exemption $`Z=T'`$ works, as does the whole region $`Z=G`$. We allow the choice of $Z$ to depend on the circuit subject to this condition.

An ordinary circuit must give the correct answer on all of $D$, including $Z$. For each topological order start with ordinary evaluation. One by one freeze each physical gate to the value of its replacement on its already frozen parents. Recompute the remaining gates ordinarily. Require every physical gate to retain its ordinary value on $`D\setminus Z`$ after **every** prefix, for all orders. Call this requirement clean. The ordinary choice on mixed rows remains free. We may even throw out the starting circuit and minimize over new ordinary designs and completions.

Cleanliness is equivalent to absence of local hits off $Z$. In one direction induct on the prefix. In the other, immediately before freezing a gate it is the ordinary gate on the same frozen parents. A hit changes its value at that step. This test would work even with just one order per row. Generated values are independent of the order since every predecessor is already frozen when used. This accounts for fan-out and repeated ports.

Write $`b(A)`$ and $`v(A)`$ for binary and NOT counts of an ordinary DAG, and let $`C_N`$ and $`B_N`$ be respectively the minimum total and minimum binary counts of ordinary separators. The second allows free negations. Write $`F_N(Z)`$ for minimum total cost with cleanliness. Then

```math
F_N(Z)=\min_{A\text{ ordinary separator}} \big(2b(A)+v(A)\big)-1 . \qquad (3)
```

The proof works for any single-output ordinary requirement on $D$ needing at least one binary gate. Here [the sensitive pairs](law.md#common-errors-on-sensitive-pairs) imply $`B_N\ge L-1`$. Indeed in a connected cone with $b$ binary gates and $v$ NOTs, $`2b+v`$ incoming occurrences must connect all $`b+v`$ gates and each of the distinct necessary input positions. Hence there can be at most $`b+1`$ such positions.

## Charging and removing guards

Take the output cone. Trace an input port backwards through only NOTs, stopping at a binary or terminal. Classify each binary as a guard or plain according to the generated rule. Thus a guard is precisely a binary with a port traced to a signed raw constant on $D$ or a free constant. Its result remains tagged as guarded through all NOTs. Every plain binary result stays tagged unprotected through all NOTs.

Let $t$ count plain gates, $g$ guards and $v$ NOTs. If one plain output went to another plain input through just NOTs, the receiving gate would hit every row of $E$, including $x$. This is forbidden. For each plain gate other than possibly the last binary before the root, choose **one** subsequent binary on a path to the root, the first such binary on that path. It must be a guard. At most one port of a guard can trace to a binary. Hence no two chosen predecessors can use the same guard, even if that guard itself fans out to arbitrarily many gates. So $`g\ge t-1`$.

Contract every guard in ordinary evaluation, using a constant or its other input. This works simultaneously on $D$ since the signed constant port was constant on the entire domain, independent of intermediate cancellations. Process the DAG in order and share the surviving wire. This leaves an ordinary separator $A$ with $`b(A)\le t`$ and $`v(A)\le v`$. Consequently $`t+g+v\ge 2b(A)+v(A)-1`$, proving the lower bound after minimizing. The proof allows unused logic to be discarded before charging. It uses neither path counts nor a fixed mixed completion.

[Charge.lean](Charge.lean) checks the physical injection from the terminal-port and guard-consumer hypotheses, and the Boolean substitution for either port. Extracting these hypotheses from a rooted DAG and the domain-wide simultaneous substitution are hand arguments.

## An attaining shared design

Trim any ordinary design to its cone. Insert one OR with zero after each binary except the last. Redirect **all** uses of that output, including inputs to NOTs, through that single copy. The new gates are guards. A remaining binary can have only signed terminal or protected binary inputs, even if the starting DAG has parallel edges. A protected state has phase $31$ after decoding its sign. It cannot launch an instruction. Thus every binary either guards or resets normally and there are no hits off $`T'`$. This preserves every original ordinary signal on every string and in every freezing order off $`T'`$. The cost is $`2b+v-1`$, proving (3).

In particular,

```math
C_N+B_N-1\ \le\ F_N(Z)\ \le\ 2C_N-1 . \qquad (4)
```

Even the direct bound $`L-1`$ on $`B_N`$ rules out generic additive $`O(m)`$ or $`o(N)`$ preservation. For the full promise the earlier [sensitivity and parity restriction](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/cost.md#why-a-passing-circuit-still-pays-twice-the-printed-length) with no exceptions gives $`B_N\ge(2-o(1))N`$, since it charges binary gates even with free negations. Also $`C_N\le 2B_N+N`$ by representing NOTs as signs and materializing any needed negative signal once per binary output and input. Thus $`F_N(Z)\ge(7/5-o(1))C_N`$ using that stronger hand bound. The additive obstruction itself does not need the parity claim.

## Which exemptions matter

An exemption handled by a stand-alone ordinary circuit of $`o(N)`$ gates cannot contain $E$, by (1) and the connected-cone bound. This remains true if the circuit is told it is on the exemption and need only give the label there. All inputs and constants are free, all intermediate helpers of that circuit count. So (3) survives any such enlargement of $`T'`$. This reasoning does not price the incremental cost of a correction allowed to borrow arbitrary internal signals from the main DAG.

The scale is sharp for this example. One may exempt $`G\cup E`$, where the labels cost $`O(N)`$ stand-alone. On $G$ take the first colour successor truth bit. On $E$ the unique noncolour predecessor output $i$ with nonzero table can be located by an OR over each four-bit table. For the successor family compare the predecessor output index $i$ to the nonzero name in the unique noncolour binary successor. For the predecessor family test if either name of the binary predecessor is zero. The family is given by the predecessor arity. The noncolour binary records can be selected by masking each printed bit using its record arity and taking ORs by digit. Recover $i$ likewise from the one-hot indicators. These use $`O(mw)`$ ordinary gates. This gives the labels with membership promised, including the $`O(m)`$ test for $G$.

With this exemption the [old raw copies](https://github.com/amcnamara/research-complexity/blob/02e2a825b48e84a37b6d01fa855d61b54dd5764c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-generated-probes/comparison.md#first-failed-implication-under-redesign) suffice. Copy each of the $`m+1`$ eligible raw positions once by OR with itself and redirect its original uses. Each copy resets because it has only nonconstant raw inputs. Afterward no signed terminal is a token at any original gate. Only name collection can operate, so validation, matching and outside flips cannot start. The added hits on $E$ are exempt. This gives ordinary signal preservation at additive cost at most $`m+1`$. Exempting an arbitrary polynomial-size set for free would lose the lower bound.

Finally, the requirement that **every** wire retain its value matters. A redesign asked only for the ordinary output is entitled to keep a local error. Even the initial ordinary separator already passes the directed correct-to-wrong transition test on every order. No deduction of a stronger ordinary lower bound follows merely by identifying a costly clean implementation.
