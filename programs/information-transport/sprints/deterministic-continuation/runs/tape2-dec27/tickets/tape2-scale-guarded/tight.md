# The only additional case beyond one selected input

Use [the two sets of sections](sections.md). The high set $`\mathcal R_1`$ is already witnessed by one selector. Denote the low sections of one-selector witnesses by $`\mathcal L`$. Feeding the conjunction of two inputs to the one selector proves $`\mathcal L\subseteq\mathcal R_0`$.

**Claim.** Every $`V\in\mathcal R_0\setminus\mathcal L`$ has the following form on some **minimum** circuit for $G$. Use one additional OR and two pairs of gates

```math
 J=z\lor b,\qquad P_i=x_i\lor a_i,\qquad Q_i=P_i\land d_i\quad(i=1,2). \qquad (7)
```

The signal $J$ replaces $b$ at a chosen group of uses. Each $`Q_i`$ replaces $`d_i`$ at a chosen group of uses. Keep topological order. These are insertions on ordinary wires, allowing a later insertion to use an earlier one. Each $`P_i`$ goes to **just one** pin, on its indicated AND. The resulting output must be $G$ at $z=0$ for all $`x_1,x_2`$, and $`G\land x_1\land x_2`$ at $z=1$ off $T$. Collect its table at $`z=1,x_1=x_2=0`$ on $T$.

Write $`\mathcal D`$ for the different tables obtained this way, imposing those output conditions and allowing any topologically legal choices of the old sources. Conversely every such output is in $`\mathcal R_0`$ by its actual price $`c+5`$. Thus

```math
 \mathcal R_0=\mathcal L\cup\mathcal D . \qquad (8)
```

The use groups of $J$ and the $`Q_i`$ may be large. In particular the single use of $`P_i`$ does **not** bound how many input pins can receive $`Q_i`$.

## A second proof of the extra gate and the equality conditions

Here is a strengthening of [the one-sided propagation count](sections.md#propagate-only-ones). In that argument there are $l$ disjoint selected trees entering at critical ORs. Let $`\sigma`$ be the whole slice with $z=0$ and selected bits high. Let $`\tau`$ be the one address with $z=1$, all selected bits high and core address $`w_*`$ at the marker. Mark every signal constant on $`\sigma`$ that gives **one** at $`\tau`$. In particular the selected bits and $z$ are all marked, although $z$ gives **zero** on $`\sigma`$. The output is unmarked since it computes $G$ there.

Let $h$ gates have a marked input, of which $j$ have two. Every two-marked-input gate has marked output, since it is binary AND or OR. Each critical OR has one marked input and the other operand is zero at $`\tau`$, since otherwise a flip of a leaf would not be observed. Its output is marked as well. Count the receiving pins again. The $`t+1`$ raw inputs, the $j$ two-input gates and the $l$ critical ORs each supply a separate pin. Thus

```math
 h+j\ge t+1+j+l,\qquad h\ge t+l+1 .
```

Every gate with a marked input disappears at $`\sigma`$, proving (6). If $l=2$, the total price cap $`c+t+3`$ forces equality everywhere. In a trimmed circuit this implies all of the following.

1. Each marked wire has exactly one use. There are no other marked wires beyond the $`t+1`$ inputs, the two critical ORs and the two-marked-input gates. An additional marked wire would have to supply another pin.
2. The $c$ gates with no marked input form, after propagating the restriction, a **minimum** circuit for $G$. In particular none can receive an additional constant by propagation on $`\sigma`$, become a constant itself, or become dead. Any further loss contradicts $`C(G)=c`$.
3. An OR with an input marked **and equal to one** on $`\sigma`$ has marked output. If the marked input is instead zero on $`\sigma`$, the other operand may pass through unchanged.

## Proof of the five-gate form

Fix $`V\in\mathcal R_0\setminus\mathcal L`$. By the [cheap missing section construction](sections.md#the-cost-of-one-section), $`C(H_{0,V})=c+3`$. Start with a trimmed two-selector realization at price at most $`c+5`$ having this section. By tight specialization at both bits low the two selected inputs enter at ORs. If they form one tree, retaining just one representative places $V$ in $`\mathcal L`$. Thus there are two separate critical ORs $`P_i=x_i\lor a_i`$. In the notation just used $t=l=2$, so all the equality conditions apply. In particular $`a_i(\tau)=0`$ and each $`P_i`$ has just one consumer. All paths from $`x_i`$ pass through $`P_i`$.

### The unique reader of the guard

The input $z$ has just one use. Its reader cannot have a second marked input. Such an input would have to descend from at least one $`P_i`$ through binary gates with two marked inputs. This follows backwards from condition 1 since the raw selected inputs are used only in their $`P_i`$. All paths from that $`x_i`$ would pass through this join with $z$, since the intervening marked signals have one use each. With an OR at the join, $z=1$ hides the flip. With an AND, flipping $`x_i`$ low at the marker must change the other operand to zero to affect the result. That operand is independent of $z$ by acyclicity and the sole use of $z$. Hence at that missing input the join is zero for both values of $z$, contradicting the required marker change.

The reader cannot be one of the $`P_i`$, since $`a_i(\tau)=0`$. If the reader is NOT, set both selected inputs low, deleting the two ORs. The remaining circuit for $`H_{0,V}`$ has the sole use of $z$ in $`\neg z`$. Replace this signal by $`\neg z\lor x`$, adding one gate. This feeds the old function the effective guard $`z\land\neg x`$, so $V$ is in $`\mathcal L`$, a contradiction.

Suppose the reader is $`z\land b`$. Its output is unmarked by condition 1, yet constant zero on $`\sigma`$. Hence $`b(\tau)=0`$. At the marker with either selected input low, $b$ must be one because changing $z$ changes the answer. So **both** $`P_i`$ are ancestors of this reader. The zero on $`\sigma`$ now cannot escape along any path to the output. To see this, every further gate on a path carrying an unmarked signal zero on $`\sigma`$ and at $`\tau`$ must have a marked other input by condition 2. All marked inputs other than $z$ give one on $`\sigma`$, since $z$ has its sole use in this unmarked reader and all remaining marked gates come from the selected inputs and the $`P_i`$. An AND passes the zero through at both observations. An OR here would be another marked gate with just one marked input, so would have to be one of the $`P_i`$, impossible by acyclicity. A NOT has no other input. This would make the output constant on $`\sigma`$, a contradiction.

The sole reader is therefore $`J=z\lor b`$ with $b$ unmarked. It passes $b$ on $`\sigma`$. All marked wires except $z$ again give one on $`\sigma`$.

### The two selector outputs

If the $`P_i`$ meet at a single binary gate, they have no other uses. Identify the selectors as $x$. The result of the join, for either operation $`\circ`$, is

```math
 (x\lor a_1)\circ(x\lor a_2)=x\lor(a_1\circ a_2).
```

This saves one gate and preserves the two equal-selector cases, putting $V$ in $`\mathcal L`$. Otherwise neither $`P_i`$ can feed a gate having a different marked input. Indeed, a first binary merge of marked wires must join them directly because $z$ is accounted for and the raw selected inputs already feed their own ORs. Neither $`P_i`$ can feed the other directly, since that would hide the latter selector's flip.

An OR with an unmarked operand would make another marked wire outside condition 1. A NOT of $`P_i`$ would give zero on $`\sigma`$ and at $`\tau`$. Follow a path on which changing $`x_i`$ at $`\tau`$ changes the output, which exists by tracing a changed operand backwards. While it carries that unmarked zero, each next gate must have a marked other pin by condition 2. An OR with that pin would hide the change at $`\tau`$, since the remaining marked wires other than $`P_i`$ keep value one there even when $`x_i`$ flips. This holds also for the other selector OR, whose own selected input is high. An AND passes zero at both observations, since $z$ occurs only at $J$. A NOT is again excluded by condition 2. Such a path cannot reach the nonconstant output.

Thus each $`P_i`$ feeds its own AND $`Q_i=P_i\land d_i`$ with an unmarked operand. These two gates, the two $`P_i`$ and $J$ are all five gates with marked inputs. On $`\sigma`$ each $`Q_i`$ passes $`d_i`$ and $J$ passes $b$. Contracting these gates leaves the minimum ordinary circuit in condition 2. Reversing the contractions in topological order gives exactly (7), including any shared uses. This proves (8).
