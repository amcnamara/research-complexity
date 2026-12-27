# Two replacements can save the entire monotone cost

**Candidate for reuse.** On any simple four-regular graph $G$ of even order $v$ with one charged vertex, let $`C_0(G)`$ be the minimum number of binary monotone gates separating the closed two-address vertex promise. There is a correct physical circuit $F$ with one NOT and exactly two outgoing uses of its output for which

```math
E_2(F)=0,\qquad E_1(F)=C_0(G).
\qquad (1)
```

Here $`E_j`$ counts only **new** binary AND and OR gates in a joint network producing at most $j$ distinct replacement signals. Any signal can be assigned to any of the outgoing uses. Every old wire evaluated with all uses of the NOT simultaneously fixed to zero, and again with all simultaneously fixed to one, is available for free. All inputs and constants are also free. The unchanged remainder is evaluated on the real word after rewiring. Gates count once, regardless of fan-out. Neither randomization nor errors are allowed.

This attains the largest possible extra cost at one signal. It works even with **no constant live wire on the promise**. It also works with **no legal pair forced to the NOT** in the traversal model. Thus that model cannot characterize the new cost.

## First test and general bound

For any supplied correct circuit, let $`F_c`$ be its output with the cut uniformly set to $`c\in\{0,1\}`$. It is increasing in $c$. A common signal $r$ works exactly when it accepts all positives with $`F_0=0`$ and rejects all negatives with $`F_1=1`$. Indeed $`F_1`$ already accepts every positive and $`F_0`$ rejects every negative. Compare [the two continuations](https://github.com/amcnamara/research-complexity/blob/60de8f6c624eb7fd450db1a1a07b83c8b1d8a19e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md#the-reverse-region-and-the-restriction).

In particular **every** whole increasing separator works as a common replacement, so $`E_1\le C_0(G)`$. In the [earlier many-entry example](https://github.com/amcnamara/research-complexity/blob/d7ebf0285b6b69093e0469bcd0c667dcabd947bc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries/circuit.md#original-circuit-bill) the old wire $f$ already supplies a whole separator independently of the cut. Hence $`E_1=0`$ there, despite the previous lower bound for a small number of rectangle entries. Distributing the fan-out of that unchanged $f$ would still leave this wire in the library.

## The promise and the producer

Use [the sprint convention](../../../../CONTROL.md#the-promise-matters). Write $P=16v$. A raw row chooses one binary address per edge and has just the selected tuple present at each vertex. A raw column supplies two bits on each edge. At each vertex a tuple is present when the incident table bits at that tuple have the prescribed parity. Write $U$ for the upward closure of raw rows and $V$ for the downward closure of raw columns. A monotone separator of the raw words separates both closures. They are disjoint, since requiring all selected tuples to pass contradicts the odd total charge after summing over vertices.

Fix an ordering of the four edges at every vertex, write $`u_{w,a}`$ for a port, $0$ for the all-zero tuple and $`\delta_1,\delta_2`$ for the first two unit tuples. Build the following increasing producer by **first** computing the binary conjunctions.

```math
h=\bigvee_{w}\bigvee_{\delta\in\{\delta_1,\delta_2,\delta_1+\delta_2\}}
(u_{w,0}\land u_{w,\delta}),\qquad z=\neg h .
```

Every non-input gate of $h$ vanishes on all raw rows. Every raw column has $h=1$. Indeed at the all-zero address an odd number of vertices fail, and the order is even, so some vertex passes. At that vertex the parity difference from its value at zero is linear over the binary field as a function of the tuple. Some nonzero direction in the indicated plane lies in its kernel.

## Replace the inputs of a single copy

Choose any increasing separator $f$ of size $s$ with no constant operands. Such a minimum separator exists by propagating constants. An explicit example is the OR of all $`2^{2v}`$ raw row conjunctions, of size $`v2^{2v}-1`$. Use one copy of the binary gates of $f$ with **only** the following transformed inputs. No untransformed copy is present. Let $`w_*`$ be the charged vertex.

```math
\begin{aligned}
L&=\bigvee_a(h\land u_{w_*,a}), &
D&=\bigwedge_w(h\lor u_{w,0}),\\[0pt]
A&=z_1\lor L, &
B&=z_2\land D,\\[0pt]
m_u&=(A\land u)\lor B, &
F&= f((m_u)_u).
\end{aligned}
```

Compute each parenthesized inner gate **before** the outer tree. The two uses $`z_1,z_2`$ both read the same physical $z$. The order of operations matters to the wire library.

* For every $`x\in U`$, $A=1$. If $h=0$ this is immediate. Otherwise some port at $`w_*`$ is present. Thus the transformed word dominates $x$.
* For every $`y\in V`$, $B=0$. When $h=1$ one has $z=0$. When $h=0$, the word cannot contain the all-zero address row, so $D=0$. Thus the transformed word is below $y$.

This proves correctness on both full closures. Feeding constant one to the first use and constant zero to the second makes the transformation the identity on the entire cube. Hence $`E_2=0`$.

Every actual gate takes both values on the promise. At all zeros and all ones, which are legal, all gates except $z,A,B$ take respectively zero and one, including the whole transformed copy of $f$. The NOT changes in the other direction. The raw zero-address row makes $B=1$, whereas $B=0$ on negatives. The raw column with all table entries zero has no port at $`w_*`$ and has $h=1$, giving $A=0$, whereas $A=1$ on positives.

## Every saved wire and the lower bound

At cut zero every raw row has $A=B=0$, so $`F_0=0`$ there. At cut one every raw column has $B=1$, so $`F_1=1`$ there. Thus any successful common signal must itself separate **all** raw rows and columns. That fact alone would be insufficient, since the network can use the library.

Here is the needed comparison. Suppose that for each free library signal one can select an input or constant which is at least that signal on each specified positive and at most it on each specified negative. Substitute these choices on **all** library references at once. At each new gate the same pair of inequalities holds by monotonicity, in topological order. The resulting signal separates the specified sets with no increase in gates. In particular a wire zero on all specified positives can be replaced by zero and a wire one on all specified negatives by one. The choice is fixed per signal, independently of the word. No direction on words outside the two sets is necessary.

For (1) take all raw words. The complete list for the two saved settings is as follows.

| Wire | Replacement or reason |
|---|---|
| Primary inputs, constants and fixed cut bit | Use that input or constant |
| Inner pairs and OR gates of $h$, all gates forming $L$ | Zero on every raw row |
| Inner ORs and AND gates of $D$ | One on every raw column |
| $A,B$ at cut zero | Zero on every raw row |
| $A,B$ at cut one | One on every raw column |
| Intermediate $`A\land u`$ | Zero on raw rows at cut zero, exactly $u$ at cut one |
| $`m_u`$ and **every** internal wire of $f$ | Zero on raw rows at cut zero, one on raw columns at cut one |

The last line follows because every input to the copy is uniform there and all its gates are AND or OR. All old wires, including the two final outputs and every partially evaluated control, have now been accounted for. The comparison gives an ordinary monotone separator on the raw inputs. It is increasing, hence also correct on the closures. This proves $`E_1\ge C_0(G)`$, even with arbitrary reuse in the new network. The general upper bound gives equality.

## Cost of the old circuit and of the library

The producer costs $6v-1$ gates, $L$ costs 31, and $D$ costs $2v-1$. Add one NOT, two controls and two gates per input. The original cost is at most $s+40v+32$. The bound allows masking every input, even if unused masks are trimmed. The copy of $f$ alone still costs $s$.

Write $`\Lambda`$ for the minimum joint monotone gate cost of materializing **all** saved signals from raw inputs, allowing arbitrary sharing but requiring their values on the full input cube. The following bounds separate the value of that resource from its free use in $`E_j`$.

```math
\frac{C_0(G)-3}{4}\le \Lambda\le 2s+40v+29.
\qquad (2)
```

For the upper bound share $h,L,D$, costing $8v+29$ gates. The two cuts give controls $(L,0)$ and $(1,D)$. Thus just $`L\land u`$ and $`u\lor D`$ suffice at each coordinate, including the intermediate wires. Run both copies of $f$. Separate literal copies without sharing or simplification would cost at most twice the original binary count.

For the lower bound use only the saved output $`F_0`$. It rejects all negatives. It accepts every positive with $h=1$ because $L=1$ there. Four monotone input projections, one for each assignment of addresses to the first two edges at $`w_*`$, recover a separator.

1. In a given group permute each of those address bits, consistently at both endpoints, so the group's two values become $(0,1)$. This permutes input ports and corresponds to permuting the table cells on each of the two edges.
2. Clear every port inconsistent with these fixed values at either endpoint. At $`w_*`$ then set the ports $`0,\delta_1`$ to one. These operations are just projections and constants. A positive containing a row in this group still contains the corresponding row, and now $h=1$.
3. A negative remains below a raw column. Start with a dominating raw column and apply the same permutations. Change the unused first-edge cell at address one to equal its cell at zero. Set the unused second-edge cell at zero to make tuple zero pass at $`w_*`$. Now $`\delta_1`$ passes as well. All other retained ports use only unchanged cells, including at the other endpoints. Thus the altered table word dominates the projected negative.

OR the four projected copies of $`F_0`$. Every positive is covered and every negative rejected. The cost is at most $`4\Lambda+3`$, proving (2). This is an adaptation of the [unused-cell argument](https://github.com/amcnamara/research-complexity/blob/b5114005b21a1e415ef6af8df17354617c5e1c63/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-reverse/ports.md#from-a-named-port-to-a-producer) to the saved monotone library. With $`s=C_0(G)`$, (2) prices the library to within a constant factor whenever $`C_0(G)`$ dominates $v$.

## Why the forced-visit game misses this cost

For any legal pair, trace a forward disagreement in the **abstract** circuit $f$ on the two untransformed words. A path to some forward input always exists. In the actual copy the positive word was only raised and the negative word only lowered. Every gate disagreement on the chosen path persists by monotonicity. At the resulting mask $`m_u`$, the gate $`A\land u`$ still disagrees since $A=1$ on positives and $u=0$ on that negative. One can move to it and then to the input $u$. This path avoids the NOT. The proof works whenever $A=1$ on positives and $B=0$ on negatives for this wrapper.

Consequently the set of pairs forced to the NOT under **all** choices is empty. Its entry problem needs no repair, or at most one valid sink under a nonempty-graph convention. The earlier example has expensive forced-pair repair and free rewiring. The present circuit reverses both conclusions. Neither comparison implies a lower bound for redesign of the entire circuit.

## Verification

[Network.lean](Network.lean) represents an arbitrary shared monotone network by an ordered list of gates, retaining all earlier values. It checks the common-signal condition, simultaneous replacement on both sides with unchanged program, uniform internal values, the two necessary control values and preservation of a disagreement down to a raw input. Lean 4.19.0 with trust zero reports at most `propext` and `Quot.sound` for nine declarations. The geometry of the promise, the table of saved wires, projection argument and gate counts are hand deductions.

[two.py](two.py) uses the degree-two analogue on a four-cycle. It evaluates the 135-gate example on all 65,536 words, including both uniform settings and both actual replacements. It verifies the sign inequalities needed for the avoiding path on the 32,377 positives and 30,487 negatives, classifies all 302 wire slots across the two copies, and tests each as a common replacement. None works. Restoring a free unmasked separator does work. It also checks the four projections on the whole cube and 1,024 explicit column cases. These checks test construction details without inferring general gate minima by finite search.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rewire
python3 -B -Werror "$d/two.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Network.lean")
node graph/github_math.cjs "$d/two.md"
```

This is a fixed-circuit replacement problem. Compare [Mishchenko et al., ACM TRETS 2011, §2](https://people.eecs.berkeley.edu/~alanmi/publications/2011/trets11_mfs.pdf#page=3) on flexibility of a node under the surrounding logic and [Standardizing Boolean Transforms, §IV](https://people.eecs.berkeley.edu/~alanmi/publications/2024/tech24_resub.pdf#page=2) on existing signals and multi-output relations. Here the library consists of both uniform cofactors of every wire, the new gates must be monotone, and the parameter is the number of distinct signals supplied to the uses of one cut. The separation and materialization bounds are deductions here. Priority and independent review are open.
