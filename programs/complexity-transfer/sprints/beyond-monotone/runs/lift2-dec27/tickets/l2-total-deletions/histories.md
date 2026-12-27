# A monotone circuit from a bound on the number of live histories

**Hand lemma for the [total deletion problem](../../../../SPRINT.md#common-experiment).** The input is a vector $x$ of $m$ positive flags. Start at one fixed state of $s$ bits. Use $`r\ge1`$ layers, with a constant alphabet of actions. For each layer and action there are two circuits.

* An enable bit can depend on the state in either polarity but uses the input flags **only positively**. State tests may be arbitrary Boolean circuits. Equivalently, after providing both state rails, the enable bit uses only AND and OR.
* The successor state is a deterministic Boolean function of the old state, layer and action. It need only be correct on enabled transitions. Final acceptance is a Boolean test of the state.

Take $T$ to bound the number of physical binary and unary gates per layer, including all actions, and also the final test. Use binary AND and OR, unary NOT for state tests, and free wires, constants and fan-out. Count each state bit in the cost below even if passed unchanged.

For a fixed input, a **live history** at layer $i$ is any action string of length $i$ whose successive transitions were enabled. Count dead ends up to and including their last enabled step, regardless of whether they can ever accept. Start with the empty history. Suppose that on a set $X$ of interest, each input separately has at most $`W\ge1`$ live histories at each layer.

There is a deterministic nonuniform **monotone** circuit $H(x)$ of size

```math
O\big((m+1)r^2(s+T)W^2\big)
\qquad (1)
```

which accepts if any final history accepts, on every input. It rejects on each input in $X$ having no accepting history. No gate tests membership in $X$. No bound on the union of the possible state sets over different inputs is required. The bound needs only the width on inputs where rejection is required.

## One copy with fixed wiring

Use $B$ buckets. Fix a starting bucket and, for each step and action, a map from old buckets to new buckets. Thus the bucket of a history is defined by the action string alone. These maps are wires. In each bucket store an occupancy bit and **two positive wires** for each state bit, one indicating a possible zero and the other a possible one. Initially just the starting bucket is occupied with its exact state. All wires in unused buckets are zero.

For each bucket evaluate the enable, successor and final tests on these wires. On a state-only gate with opposite rails at the inputs, implement both rails by De Morgan's laws. For example an AND takes the AND of the one rails and the OR of the zero rails. Swapping wires implements the NOT of a state bit. Use the input flags only in the permitted orientation. All resulting gates are monotone even on arbitrary pairs of wires. At an occupied bucket, an action sends occupancy to its target when enabled, and sends each successor rail ANDed with that occupancy message. Implement occupancy messages by AND of old occupancy with enable. At each target take independent ORs of incoming messages on each wire. Empty ORs are zero. The final answer is the OR of occupancy AND acceptance over the last buckets.

For any input the true state of every live history is present in its assigned bucket in the following sense. Occupancy is one and the rail for each of its true bit values is one. This holds initially. The bucket dominates the exact encoding of that state coordinate by coordinate, so all the positive tests and updates carry the actual enabled action and its true successor into the next bucket. The ORs preserve these bits. In particular **no collision can lose a true acceptance**.

If no two distinct live histories at the same layer ever share a bucket, a stronger induction gives the exact states. At the start occupancy and all rails are exact. Empty buckets send nothing. Each occupied bucket computes exactly its enabled actions and their successors. By injectivity each target receives at most one enabled message. This proves the induction, including targets with no messages. In particular there is no first spurious history in this copy. A collision in a different copy can give a spurious acceptance.

There are $O(B)$ messages per layer, each with $O(s+1)$ bits, including those to targets of large fan-in. Summing over incoming wires prices all binary ORs. Each copy costs $`O(r B(s+T))`$ gates, taking $`s+T\ge1`$.

## A common list

Use the least power of two $`B\ge r W^2`$. For every step $i$ and action $a$ choose an independent uniform binary vector $`z_{i,a}`$ of length $`\log_2 B`$. Start at zero. Wire the transition from bucket $u$ to $`u\oplus z_{i,a}`$. The exclusive OR here specifies a fixed destination. It is never a gate on the input.

Two distinct same-length histories collide with probability $1/B$. At a position where their actions differ, expose every vector except the one for the first history at that position. Just one value of the remaining vector gives a collision. For a **fixed input** the true histories were defined before any bucketing. Thus the probability of any collision among them at any level is at most

```math
\frac{r\binom W2}{B}\le\frac12 .
```

In $m+1$ independent copies the probability that some input in $X$ has no good copy is at most $`2^m 2^{-(m+1)}\lt1`$. Fix one successful list, and take the **AND** of its answers. The previous inductions prove (1). No randomness or verification of a good choice is needed on the input. Distinct inputs may rely on different copies. Separate applications of the lemma can use different fixed lists.

## A specified list without the probabilistic method

There is also a direct construction of size $`O(r^5(s+T)W^4)`$. Take a finite field of order $q$, the least power of two strictly above both $`r^2 W^2`$ and the alphabet size. Fix distinct field codes $`c_a`$ for the actions. For every field element $z$ take one copy using $q$ buckets, start at zero and wire $`u\mapsto zu+c_a`$. For two distinct strings of equal length $i$ the difference of final bucket polynomials is a nonzero polynomial of degree at most $i-1$. At most $i-1$ values of $z$ can collide. On any one bounded input the union over layers and pairs excludes fewer than $q$ points, so the AND of all copies suffices. The count is $`O(rq^2(s+T))`$. This uses only the elementary finite-field existence and polynomial root bounds. No field operations on input data occur.

## Scope

A small number of accepting histories alone gives no such argument. Even an input with no accepting history could have many live prefixes. Likewise, neither the decision that an action is uniquely enabled nor the complement of an input flag is available for free. The total deletion application bounds all live histories using the size of the original rows and tests only the positive availability of an individual action.

The hash analysis uses the pair collision principle of [Carter and Wegman, Universal Classes of Hash Functions](https://doi.org/10.1016/0022-0000(79)90044-8). The two-rail construction at a merge represents a set of possibilities by its coordinate projections. Its use here depends on both directions of the induction and the AND over copies. This is an author derivation, with priority and independent review open.
