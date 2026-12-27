# Which primary pairs survive the prescribed distribution?

Use [the same convention](one.md). Outside joint mass $`2^{-\Omega_\epsilon(B)}`$, every nonzero supported answer made with at most two groups of **primary** uses must satisfy the following restrictions. They hold simultaneously for all minimum graphs at that draw.

* Forcing both groups **low** is impossible. A single primary clamp can give at most the one table $`E_\beta`$.
* Forcing both **high** on distinct active sources requires a nonempty proper subset of the uses of $y$ and one other primary. If the other primary belongs to $Z$, the only possible terminal answer is $`E_\beta`$. If it is $v$ among $`r_1,r_2,p`$, the answer agrees with $`E_\beta`$ throughout $v=1$. Only the half $v=0$ can vary. In particular among the $`4\cdot2^a`$ entries, the answers have weight at least $`2\cdot2^a-4`$.
* In the potentially varying cases, the graph must have at least two readers of $y$, including paths of **opposite sign** starting with different uses of $y$. The $y$-clamp does nothing on the terminal slice. Thus the set of supported answers of this pair injects into the tables obtained by changing uses of $v$ **alone on the slice**, even though no $v$-only change can satisfy support globally.

These conclusions for primary pairs leave pairs containing internal wires to separate arguments. If the output designation itself is forced to zero it gives just the zero table.

## Simultaneous event

On $y=0$, for any one or two distinct primary bits other than $y$, every assignment to them occurs on a positive input of $G$. Here is a proof with the original quantifiers.

For any restrictions compatible with $`Z_1=0`$, fix an admissible $Z$ and the high $`a-2\log q`$ bits of $p$ and scratch bits. Such a block exists since $`q^2\le m\le 2^a`$ eventually. The lowest $`\log q`$ bits of $p$ are $x$, the next $`\log q`$ bits are the constant coefficient $s$ of the field polynomial, with all higher coefficients now fixed. In this block the seed names are $`(x,s+c_x)`$ in the field, with $`c_x`$ independent of $s$. These give a permutation of the $`q^2`$ names. At least $`q^2/4`$ distinct independent fair bits survive the restrictions, even if they fix two low bits of $p$. Failure for any such cylinder has probability at most $`O(n^2)2^{-q^2/4}`$ by a union bound. Use one block fixed before the draw for each restriction.

If $`Z_1=1`$ is required, at most one other bit is fixed. The marker $110$ supplies either value of all other free bits except $`Z_2,Z_3`$. For $`Z_2=0`$ use the adjustment region with $`r_1=1`$, which stays one throughout every substitution. For $`Z_3=1`$ use a positive payload position, failing only with probability $`2^{-m}`$. This handles every assignment. In particular by (4) a pair avoiding $y$ cannot give a supported output, even with different polarities.

For each $v$ among $`r_1,r_2,p`$ there is also a positive payload position with $v=1$ and $p$ nonfinal. Indeed the last half of the $p$ addresses is inside the payload and at least $`2^{a-2}-1`$ positions remain for each requirement. The additional failure is at most $`(a+2)2^{1-2^{a-2}}`$. All of the events used are simultaneous for both public experiments, independent of the paired choices, and apply before selecting any minimum circuit.

## Restricting the surviving pair

A $y$ group forced low cannot affect the computation at $y=0$, so the other primary alone would have to invalidate every original positive there, contradicting the simultaneous event. For a single $y$ group forced high, the answer on $T$ stays $`E_\beta`$ if support is achieved. In this special case support by a proper subset of uses is **allowed**, with just one possible table. Forcing every use of $y$ to one removes dependence on $y$, inconsistent with a nonzero supported result. If the other clamped primary is $v$, the output on $T$ is that of the $v$-change alone, and agrees with $`E_\beta`$ wherever $v$ already has its clamped value. In particular when both clamps are high and $v$ is a $Z$ bit the entire terminal slice is unchanged.

For $v$ among $`r_1,r_2,p`$ use the positive nonfinal position just proved, with final $Z$ and $v=1$. Split the direct $y$ pins into the changed group and the rest. On the common core input with these pins jointly driven by two independent bits, the output at $00$ is one, at $10$ it is zero by support, and at $11$ it is one by $`E_\beta`$. This forces both groups nonempty. On each transition trace back a changed path, following an operand with the same direction of change at a binary AND or OR, and reversing the direction at a NOT. Thus a path from the first group contains an odd number of NOTs, one from the second an even number.

By (1) at most $`\Delta`$ direct $y$ readers are available. This follows by specializing $y=0$. The high pair test is therefore empty for varying answers if $`\Delta=1`$ or if all paths from $y$ have the same sign. The argument makes no assumption on the number of direct readers of $v$.
