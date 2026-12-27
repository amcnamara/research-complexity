# Why ordinary differences cannot decode all violations

**Scope.** Alice has any $`a\in[m]^n`$, Bob any Boolean table $`b\in\{0,1\}^{n\times m}`$, and $`z_i=b_i(a_i)`$. A permitted answer is any input clause $C$ of an unsatisfiable CNF falsified by $z$. Write $`S_C`$ for its variables and $`s_{Ci}`$ for the bit that falsifies its literal at $i$. Use distinct variables within each clause and drop tautologies. The result concerns arbitrary local maps followed by a fixed answer for each output coordinate and sign. There is no bound on the length of these maps or the amount of local computation. There is no further exchange or use of private inputs in this decoder.

## Directed answers

For each clause and tuple of nonempty sets $`P_i\subseteq[m]`$ on its variables, the following two conditions define a rectangle.

```math
x(a)_{C,P}=1\iff \forall i\in S_C,\ a_i\in P_i,\qquad
y(b)_{C,P}=0\iff \forall i\in S_C,\ \forall u\in P_i,\ b_i(u)=s_{Ci}.
```

Every directed difference decodes to $C$. Conversely every permitted $C$ has the singleton choice $`P_i=\{a_i\}`$. Thus even the singleton coordinates alone give disjoint positive and negative images with no positive word below any negative word. They are the canonical refinement of [Pitassi and Robere, STOC 2018, Definition 2.11 and Proposition 2.10](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf#page=6) specialized to clause occurrences and Index.

A stronger property holds with **all** nonempty sets. For any nonempty rectangle $`X\times Y`$ valid for $C$, take $`P_i=\{a_i:a\in X\}`$. Every $`b\in Y`$ must give the falsifying bit at every address in $`P_i`$ by pairing it with a row attaining that address. Hence this one output works on the entire rectangle, including correlations among the addresses and all histories sharing a terminal. The singleton rule alone can fail this test even on a unit clause and a constant table.

## Ordinary answers

For the singleton rule take $`F=(z_1)\land(\neg z_1)`$, $m=2$ and $`a_1=1`$. At the coordinate for the positive clause and address 2, both tables $`(0,1)`$ and $`(1,1)`$ give a legal reverse difference $`(0,1)`$. The first table violates only the positive clause, the second only the negative one. Even knowledge of the sign and Alice's input fails to resolve this example.

**No local encoding avoids this problem with fixed decoders.** Suppose $`m\ge2`$ and all clauses are nonempty. On one coordinate let $p(a),q(b)$ be the two bits. Allow unrelated clauses $`C_+,C_-`$ for the two signs of disagreement. Suppose both answers are sound whenever their sign occurs. If some rows have $p=1$ and others have $p=0$, fix a literal at $i$ of $`C_+`$ and a literal at $j$ of $`C_-`$. For every positive-bit row $a$ and negative-bit row $`a'`$, the cells $`(i,a_i)`$ and $`(j,a'_j)`$ must coincide. Otherwise Bob can satisfy both chosen literals simultaneously at the respective cells. Either value of $q$ now gives a wrong answer on one row.

Consequently $i=j$ and every row on each side of the split has the same address at $i$, contradicting the full product. Each coordinate is therefore constant on Alice's side. Take a single Bob input with both bit values in each table. Any difference at this input would need its clause false on **every** row, impossible by choosing an address satisfying one of its literals. Thus the two images coincide there, contradicting separation. This rules out any fixed signed decoder, including one which ignores the sign. It does not rule out additional computation on the original pair after receiving the coordinate.

At $m=1$ the singleton row is all ones so only forward answers occur. An empty clause allows a single constant directed difference. Neither exception satisfies the hypotheses of the obstruction.

## Formal scope

[Decoding.lean](Decoding.lean) uses the repository's Lean 4.19.0 pin and `Std`. From the repository root, with `d` set to this ticket's absolute directory, run `(cd lean && "$HOME/.elan/bin/lean" "$d/Decoding.lean")`. The clause predicate lists the bits required for falsification. Coordinates and variables range over arbitrary types. The theorems do not need unsatisfiability as a premise. That assumption guarantees at least one directed answer per pair.

* `box_decodes`, `singleton_iff` and `whole_sink` use no axioms. The last projects a whole rectangle and only uses a projection on a variable appearing in the clause. Nonemptiness of the row set makes those projections nonempty.
* `row_constant` and `no_ordinary_embedding` use `propext`, `Classical.choice` and `Quot.sound` according to `#print axioms`. The last produces the common Bob input with all bits agreeing on all rows.

These are machine checks of the terminal statements only. No lifting estimate, gate count, optimality claim or priority finding is formalized here.
