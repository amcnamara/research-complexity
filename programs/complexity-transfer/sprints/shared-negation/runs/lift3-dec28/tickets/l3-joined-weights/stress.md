# A largest failure with every apparent zero flag high

**WINDOW · circuit · candidate control.** Both signs occur on the actual [three-condition promise](supplier.md), even in an interval in which the same largest failure activates all the usual lower-layer guesses. This checks the quantifiers of the construction. It imposes no need to reject the apparent zeros individually.

## A simultaneous family

Take $`K=M-g-2`$ always enabled units in the first $K$ rows. Take $g$ additional enabled columns with zero bottom parts. Call these $`M-2`$ positions the common set. In the bottom space choose three coordinates and take four ordinary columns of bottom parts
```math
                011,\qquad 101,\qquad 110,\qquad 100
```
and $`g-2`$ further ordinary columns on distinct unused unit directions there. The target has bottom part $001$. Use independent uniform top parts on these columns, the common nonunits and the target. Complete to $`2M`$ ordinary columns with independent uniform disabled columns of full height $`m=M+2g`$. There is room since $`m-K=3g+2`$.

One fixed completion meets all three hypotheses. Indeed the [regularization estimates](transfer.md#use-the-exact-central-promise) apply directly after the units are in place. The count of random disabled columns is $`F=M-g`$. The upper probabilities for a short dependence, a short row combination including zero, or a subset rank failure are respectively
```math
     2^{M/3-K},\qquad 2^{M/3+m-K-F},\qquad
     4\cdot 2^{2M+1-\lceil3\sqrt M\rceil^2}.
```
Their sum tends to zero. For the third assertion $`m-K\le P+3g`$. The choice works for all masks below at once. No test assumes that a contracted matrix itself retains these global guarantees.

At each weight $`a=M,\ldots,M+g-2`$ enable the common set, $101$ and $100$, and any $`a-M`$ of the further units. The target is attained since $`101+100=001`$ in the bottom coordinates. The enabled nullity is $g$. At weight $`M+g-1`$ enable the common set, $011,101,110$ and all $`g-2`$ further units. This is a failure since the bottom three-bit span has even parity. Those three columns have one dependence modulo the units, so the enabled nullity is $`g+1`$. Both the target and the conclusion are unchanged on quotienting by **any** subset of the common columns, adjusting enabled weight by the size of that subset.

For any such contraction of size $c$ and any lower layer $a$, an exact-layer circuit may use the following genuine accepting term for a low positive $X$ just specified. Require that every position outside the remaining $X$ be zero. On weight $`a-c`$ this forces the remaining $X$ exactly. This term can be included alongside a correct cubic signed test on the entire layer. Implement every zero literal for position $i$ by requiring at least $`a-c`$ ones at the other positions. Gate also by total weight at least $`a-c`$. On the single high failure all those literals and the guard are high. Thus **all** the lower guesses can accept at once, even across any family of the indicated contractions with arbitrary sharing of these thresholds. On the minor with the common set contracted and the disabled positions removed, the term for $101,100$ alone decides the entire weight-two slice. That is the only pair hitting $001$. The literal test fails there too on the high input. This demonstrates the missing implication from exact-layer correctness. Redesigned layer tests remain available.

For the [prefix construction](supplier.md#the-true-sets-for-the-analysis), even the lowest guess against this largest failure uses true prefix spaces with at most $`g-1`$ extra enabled positions. The bound is simultaneous over **every** live prefix count, irrespective of which positions were skipped. There is no union bound over sequences of contractions. Every map certified for a given homogeneous space works for all its right sides, including the intermediate sums. Hence the final check cannot turn a lower guess into an acceptance on this failure when the trial properties hold. The outer choice fixes correctness simultaneously on all required masks of the matrix.

## Where each internal check matters

The structural fixture [toy.py](toy.py) uses the four displayed ordinary columns with target $001$, two guessed weights $2,3$, and one auxiliary coordinate with three alternative columns. It tests both signs without the padding. This small comparison measures the role of the label votes in the scalable proof. Its numerical parameters are not meant to satisfy (1).

The five label maps on the five-bit ambient vector are two invertible maps, the quotient by $00111$, the quotient by $01000$ and a constant. Each quotient uses the representative with its pivot zero, a linear map. The two nonzero omitted directions cannot both belong to a tested kernel since their union uses all four real positions. The good majority may change across prefixes. The test checks that some auxiliary choice is onto and that each auxiliary list has a majority of injective maps on every required prefix kernel.

The fixture evaluates the actual flag operations, including row completeness, addition by matching labels, a change of auxiliary column, the one new equation, independent label routing, bitwise votes before OR over lists, skip without a negative literal and the last full check. It compares the intermediate tables to independently enumerated mathematical sets. At mask $0111$ of weight three, the final votes at lower guess two are $`(0,0,1,0,1)`$ in the stated order. Even a full final equation check on the separate signs at a colliding label need not reject. At exact guess three all five votes are zero. The common circuit rejects. This is why persistence of individual bits can be used for upper bounds while a whole-vector filter needs injectivity.
