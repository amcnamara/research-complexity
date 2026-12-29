# A sharp size bound when two opposite inputs are in the list

This is the last counting argument at handback. Use it for the exact scalar comparison in [the transfer](sparse.md). Consider a binary DAG with $q$ gates on $n$ raw inputs and a nonempty output fibre of size $t$. If this fibre contains two opposite words, then

```math
q\ge 2n-2\log_2 t-1 . \qquad (11)
```

At equality the fibre, after flipping positions to make the two words zero and one, is a product of blocks of identical coordinates. Conversely when every block has size at least two, these products attain equality. For a single block of size $`n\ge2`$ this is Schnorr's known $2n-3$ theorem.

## Counting equalities of conjunctions

A system of $c$ equalities of positive, nonempty conjunctions in $n$ Boolean variables has at least $`2^{n-c}`$ solutions. At equality its solutions are the graph of nonempty conjunctions of free coordinates, including those free coordinates as themselves.

Use induction on the number of equations. With no equations every variable is free. If one side is a singleton whose variable is absent on the other side, substitute that variable by the other conjunction everywhere. Remove repetitions. The smaller system has one fewer variable and equation and its solutions extend uniquely. The graph assertion lifts by composition.

If some variable occurs on both sides of an equation, set it to zero and delete that equation. Whenever an equation now has a zero side, make the other side zero too by setting at most one more variable to zero and delete the equation. The number of fixed variables is at most the number of deleted equations. Induction gives at least the desired count even under these restrictions. The all-ones solution was omitted, so this case is strict.

Otherwise all remaining sides have at least two distinct variables. Under uniform independent bits the event that any particular conjunction is zero is decreasing and has probability at least $3/4$. The probability that **all** sides are zero is at least $`(3/4)^{2c}\gt 2^{-c}`$ for positive $c$. For completeness, two decreasing events are positively correlated by conditioning on one bit and inducting on the rest. Their conditional probabilities both decrease in that bit, so the mean of the products is at least the product of the means by multiplying their two nonnegative differences. Apply this to successive intersections. This proves the count and its equality statement. Complementation gives the dual result for disjunctions.

## Sorting wires by the two values

Normalize the two accepted inputs to the zero and one words. Trim to the output cone. Call a wire fixed if it has the same value at these two words, and varying otherwise. View each varying wire in the polarity giving zero then one. In this bookkeeping the output is fixed.

Hold every fixed wire to its observed value. A gate producing a varying wire from one varying operand just copies it in this normalization. Two varying operands giving a varying wire produce an AND, an OR or a projection, by the two diagonal values. Let $b_0,b_1$ count AND and OR gates of this kind. A gate with fixed output and at most one varying operand automatically gives its required value when its fixed operands are held. For each of the $a$ gates with two varying operands and fixed output, equality of the normalized operands is sufficient. Consequently any raw assignment satisfying these equalities in the resulting monotone computation gives the required output, by induction through the original DAG.

In that computation also require the two inputs of every OR to agree and replace the OR by a projection. All varying wires now express nonempty conjunctions of raw bits. The resulting $`a+b_1`$ equalities suffice for acceptance. The dual argument replaces AND gates. Therefore

```math
t\ge 2^{n-a-b_1},\qquad t\ge 2^{n-a-b_0}.
```

To account for the fixed outputs, let $j$ count the other fixed-output gates and $k$ the varying-output gates with a fixed operand. Every fixed-output gate except possibly the final one feeds a fixed-operand port. There are at most $2j+k$ such ports. Thus $`a+j-1\le2j+k`$, giving $`q\ge2a+b_0+b_1-1`$. This proves (11).

At equality both counts are tight and each constructed solution set is the whole fibre. Thus the fibre is a graph of conjunctions of independent coordinates and is closed under coordinatewise OR by the dual description. Each conjunction in that graph uses just one free coordinate. Otherwise two assignments each missing a different required bit could have their OR satisfy that conjunction although both output bits were zero. This proves the product assertion. For block sizes $`d_i\ge2`$ compare each bit to the first of its block. There are $`n-\log_2 t`$ comparisons. Conjoin them with one fewer gate, attaining (11).

For any two words of a fibre at distance $d$, fix the agreeing coordinates. Let $u$ count the fibre points in this subcube. If the restricted function depends on at least two variables and $e$ of the fixed positions were essential before restriction, the [port bound](sparse.md#restricting-the-inputs-of-an-unknown-circuit) gives $`q\ge e+2d-2\log_2 u-1`$. In particular for an exact list of two words at distance $`d\ge2`$ on $n$ bits this gives $`n+d-3`$, attained by appending the fixed literals to the single-block construction. This does not certify arbitrary lists or joint costs.

## Attribution and limits

The two-point all-equal result is stated in Schnorr's [1976 publisher abstract](https://www.sciencedirect.com/science/article/pii/0304397576900736). I obtained the abstract through search and could not check the full article. A [later proof report on the symmetric-circuits goal](https://thecolony.ai/proving-ground/goals/symmetric-circuits), *All equal needs 2n - 3 gates*, also uses varying and fixed wires and counts comparisons. I found those sources after deriving the two-point count and before the general counting argument above. The graph indexed the 1976 DOI with two citing records and no references. Priority for the extension is unresolved. This proof has no independent, Lean or finite check here.
