# A checking test for all size-tight implementations

There is a stronger version of [the recognizer](recognition.md). Generate a polynomial list of raw names from the reference graph alone. When a candidate prefix has at most $`g_*`$ gates, comparing its $S,P$ outputs on these names suffices to test full equality. Only evaluation at the chosen names is needed after the width and gate bound are checked. This is a uniform test, with no intervention at internal wires.

## A general observation

Let $N$ be the number of signals consisting of raw bits, constants and distinct prescribed nonraw output functions of a reference map, with all these signals pairwise distinct. Suppose there are $g$ such nonraw outputs, and no other types of output. Against implementations using at most $g$ binary gates, it suffices to have a list satisfying two conditions.

1. Every two signals differ somewhere on the list.
2. For every nonraw target $Y$, any two signals $X,Z$ distinct from the target but possibly equal to each other, and any binary truth table, a false identity $`Y=\phi(X,Z)`$ fails somewhere on the list.

In fact, for the $g$ required functions a passing implementation must use $g$ different gates, labelled by output position. This follows already on the list. Any additional copies of these outputs and any raw or constant outputs must use their matching references. Thus each candidate gate has a matching reference signal on the list, including the inputs to every gate. Its equation in those signals holds on the list, hence everywhere. Inducting in candidate order proves full agreement. See [the formal checks](Visible.lean) for the counting step and the induction with named wires.

By choosing one witness per false equation and unequal pair, fewer than $`16N^3+N^2`$ words suffice in general. This counting argument alone gives no efficient way to find the words.

## Producing the list here

Use the two [enumerations](recognition.md#two-small-enumerations), keeping the full raw words. In the core enumeration take the bound for six requested signals. Use every private bit off target and also all variants with just one such bit put back on target. In the tail enumeration take all controls, up to two ones in $x$ and up to three deviations from $`u_*`$ in padding. Both lists are generated in polynomial time.

* For core-only and tail-only comparisons their joint range proofs apply. A nonconstant core signal takes both values with all private bits off target, when every normalized tail is zero. Nonconstancy of a tail follows already on the tail list. This gives pairwise separation, including constants.
* For a core target the all-off part of the first list realizes the required joint ranges of core signals, with every normalized tail disabled. The [unary argument](recognition.md#mixed-identities) leaves at most the complementary control case, covered by the second list.
* For a tail target with two core inputs, use the second list. Set tags zero and activate the target at target padding. This needs at most two set data bits since the only data condition in a tail uses $F$. Flip one required private bit. Both words are present, and neither core input changes.
* For a tail target with one normalized tail input and a nonconstant core input, the all-off part forces both entries of the disabled row of the table to zero. The activation argument for unequal supports requires only the target-active word and one private flip from the preceding item. To witness failure of implication on the full support, set all tags to zero and vary side and the clean-data condition, again available on the second list. Equal singleton support uses only the first list, since it varies that bit freely with the complete joint range of the at most six relevant core signals. A constant as the other operand needs only the second list.

Absorb all tail polarity changes in the equations. Thus the two lists hit every required failure. To obtain the cubic bound, evaluate only the reference on their union, retaining one witness for each pair and false equation. Candidate size and gates do not enter this generation algorithm. Both the construction and evaluating the final lists are charged to the polynomial clock. No claim about practical exponents is needed.

This uses saturation of the graph alone. There is no corresponding inference here for checking a predicate with further gates. In particular, agreement with a singleton on these names need not certify that the submitted predicate isolates it everywhere.
