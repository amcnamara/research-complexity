# A full receiver with a rare reveal and moving leakage

Use [the same comparison](scores.md) and the [one-port laws](../l3-weak-cuts/balance.md) with the independent auxiliary bits of [the physical installation](../l3-weak-cuts/host.md#exact-signs-and-fixed-responses). This time **one common cut** suffices for all the individual estimates. We show sharpness in order of the information bounds even for complete decisions. The earlier [rare test](../l3-weak-cuts/escapes.md#rare-transmission-attains-the-unconditional-scale) by itself had a guarantee only on two distributions.

Let $`N=2^{\lceil\ell\rceil}`$ and choose **any** integer $`0\le c\lt N`$. There is a positive paired bank of length $`O(P)`$ with

```math
               d=a-b=c+1\text{ on }X,\qquad d=c\text{ on }Y.
```

It satisfies the order condition. All producers have $`O(1)`$ unconditional incoming information under $`\mu`$, including both directions, conditioned on their own raw data. The hit-weighted mean information on positive hits is $`\Theta(P/(1+c))`$. The full decision through [the two tables](scores.md#conflict-count-and-physical-conversion) costs $`O(P^7)`$ gates and $`\ell+O(1)`$ NOTs. This is an obstruction to a stronger inference from information alone. It supplies no growing saving.

## Positive simulation at one weight

Let $`w`$ be the common physical weight on the laws. Use an almost bisection of the marked ports with the auxiliary bits on the left. Each party makes a unary count of its own raw weight and sends it to the other. Given its own inputs, it knows the other weight on the laws because the total is fixed. Thus **even the full unary messages have zero incoming conditional entropy** on this distribution. Compute $`J=[|x|\ge w]`$ and $`Q=[|x|\ge w+1]`$ and both rails for every needed local raw port at the slice. For bit $`x_i`$ use $`[\sum_{j\ne i}x_j\ge w]`$ as its opposite. The foreign contribution is obtained from the foreign count by positive threshold convolution. There is no remote raw bit in this calculation. Even rebuilding counts for each excluded index uses $`O(P^3)`$ gates in total. All these are global positive functions, with the complement interpretation used only at weight $`w`$.

Let $`C`$ be the [signed cubic feasibility test](../l3-projected-budget/budget.md#physical-circuit-cost) on the full graph. It accepts $`U`$ because a coherent row satisfies all hulls. Common covering tables separate the hulls from consistency by summing affine equations, so it rejects $`V`$. Each signed gate can be simulated at the slice with two positive rails, exchanging them at a negation.

## The bank on the slice

Interpret the $`\lceil\ell\rceil`$ auxiliary choices as an index $`j`$ modulo $`N`$. At weight $`w`$ use **one** designated port of each choice, with its opposite obtained as above. This gives a total definition even for malformed auxiliary settings. On the two laws the index is uniform. The fixed layout weight does not depend on the choices and neither does the sign bias. Use one pair for each index $`i`$.

* Put $`E_i=[i=j]`$ and $`F_i=[i-j\bmod N\in\{1,\ldots,c\}]`$. Build the positive slice versions on the left by disjunctions of equality words.
* Send $`E_i`$ right. Send back the right raw rails **after** AND with $`E_i`$, then evaluate the positive simulation of $`C`$ on the left with these rails. Denote its value by $`C_i`$. None of the ungated remote rails is supplied to that computation.
* Output $`A_i=Q\lor(J\land(F_i\lor(E_i\land C_i)))`$ and $`B_i=Q`$.

These pairs are globally ordered. Below the slice they have no hits and above the slice they have no hits. On the slice exactly $`c`$ of them hit through $`F_i`$, with one extra hit at the selected index on a positive. The selected index is disjoint from the baseline there. The simulation is only required to be correct on that enabled branch. Cost for all pairs is $`O(P^4)`$ even with separate simulations.

## Complete both signs everywhere

Use the [old threshold bank from the reviewed full decision](splice.md#the-reviewed-circuit-as-a-full-test) with $`d_{\rm old}=G`$ on the cube, where $`G`$ denotes that decision. Take two copies, ORing lower outputs with $`J`$ and ANDing upper outputs with $`Q`$. As in the [masking construction](splice.md#preserve-arbitrary-off-layout-behavior), also OR or AND each remote raw input **before** it crosses and compute the old copies on the left. Only weight messages and constants cross on the laws in these copies. Add $`c`$ copies each of $`(1,J)`$ and $`(Q,0)`$ by fan-out. This gives $`c+G`$ off the slice. The cost includes $`O(P^7)`$ old threshold gates, all masks, $`O(P^4)`$ slice gates, both count tables and final fused selection. The literal cap holds eventually, with no change of degree as $`c`$ grows.

## Charges and choices

All old, weight and filler pairs have zero hit mass under $`\mu`$. For each of the $`N`$ slice pairs the only extra crossing information comes from the trigger and at most $`2P`$ gated rails. A zero trigger forces every returned bit to zero. Even charging a bit for the trigger in each direction, the individual sum is at most $`2+2P/N`$. On the event $`D_i=1`$ under $`\mu`$ the trigger has probability $`1/(1+c)`$. The corresponding estimate is at most $`2+2P/(1+c)`$. The lower estimate for the hit-weighted average follows from [the unit excess in (3)](scores.md#common-leakage). The order is therefore sharp for every $`c`$, including diverging $`c=o(P)`$. There are $`N`$ possible active branches and one invocation on every sample. At $`c=0`$ a single hit must supply linear information despite bounded unconditional information per producer.

The examples separate several order-of-choice issues.

* For $`c\gt0`$ the leaking indices change with the input. Deleting the same $`c`$ indices once cannot remove their union. Each index misses some baseline even on the negative support. With $`c`$ diverging, the conditional mean on hits can be sublinear while the single unit of excess is always exact.
* Choosing $`i=j`$ **after** seeing the input activates the expensive branch with probability one. Choosing a fixed $`i`$ activates it with probability $`1/N`$. A mixture fixed independently of the input retains the latter probability. The selection index costs only $`\lceil\ell\rceil`$ bits to name. That price alone does not cover the selected computation. Even a mixture chosen from the input must charge its actual conditional records.
* Repeating one selected gate pair $`N`$ times by fan-out would multiply its contribution in the counts by $`N`$ without an additional crossing source. On the law with $`c=0`$ this repeated slot would contribute mean one, while the probability of a nonzero contribution is only $`1/N`$. This last modification illustrates correlated multiplicity. By itself it no longer covers the other positives. Equation (3) charges multiplicity in the **statistical** test, independently of physical sharing.

If one retained only the raw lower requirement $`d\ge1+\lfloor b/M\rfloor`$ on positives while allowing common negative leakage, this example with $`c=\lfloor N/2\rfloor`$ meets it for every divergent $`M=P/g`$ with growing $`g=o(P)`$. Indeed $`b=O(P)`$ while $`c=\Theta(P)`$. The gap above the negative baseline is still just one. Using the zero-leakage conflict estimate on this weakened promise would lose the essential subtraction.
