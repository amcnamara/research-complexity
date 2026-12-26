# What the comparison and the receiver cost

Use exact nonuniform binary AND and OR and unary NOT, including input negations. Count shared gates once. Constants, wires and fan-out are free. Positive means no NOTs. On $`n=\binom v2`$ bits let $F$ be native HALF-CLIQUE with $`h=\lceil v/2\rceil`$, and use constant zero off those lengths. The obstructions in [degree](degree.md), [partners](partners.md) and [weighted](weighted.md) need **no** ordinary upper bound, even if their particular tests are free. The following ledger is for a conditional construction.

## The two-star inputs

Each pair reads at most $`m=2v-3`$ distinct bits. A nonnegative threshold of the two rows may combine the two coefficients on the shared edge. For $l$ input bits let $P(l)$ be a nondecreasing polynomial gate bound from [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7). Use

```math
B(l)=P(l)(l+P(l)+2).
```

This pays for binary fan-in by eliminating repeated predecessors. For a nonconstant real threshold of nonnegative weights the accepted and rejected sums have a strict gap on the finite domain. Move the cutoff into the gap, omit zero weights, approximate the remaining coefficients and cutoff by rationals sufficiently closely to preserve every answer, and clear denominators. Constant functions are free. This is the [single-star price](https://github.com/amcnamara/research-complexity/blob/870142e1df7268c6eafdf146e6c6f00eb2215fd3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-stars/price.md#the-common-positive-circuit) on a larger input list.

Suppose the pool has $N$ additive comparisons over $M$ distinct Boolean pair features. Let $P_0$ include the complete joint positive implementation of those features. The price for the pool is at most

```math
P_0+N B(M).
\qquad (13)
```

For example, $Z$ different inner weighted thresholds, with another $Y$ binary gates for positive combinations, allow $`P_0\le Z B(m)+Y`$. This charges products with direct edges as well. For the ordinary [maps (1)](degree.md) one can share all degree thresholds at price $`2v(v-1)^2`$ by prefix counting. For each summand, list its distinct values on the at most $`2v^2`$ tuples of degrees and a bit. Each upper cut is an OR of the conjunctions of the coordinate thresholds at its accepted tuples. Use at most $`6v^2`$ binary gates per cut. Weight these cuts by the successive positive jumps between values, absorbing the minimum in the outer cutoff. Thus even arbitrary maps in (1) have a polynomial pool price when $N$ is polynomial.

The same expansion works for any real pair value on two stars by listing its attained values. A Boolean upper cut is increasing on the bits, so an OR over minimal true inputs costs at most $`(m+1)2^m`$ gates. Up to $`2^m-1`$ such cuts may enter the expansion of one value. The joint dimension hypothesis in [the weighted case](weighted.md) alone gives no polynomial price by this enumeration. An arbitrary aggregation in [the sparse case](partners.md) also needs its own positive implementation. For finite real lists one can use all the upper cuts as inputs and OR over accepted tuples of values, testing coordinatewise domination. Charge those gates too.

If all actual rank cuts are supplied by a total of $J$ conjunctions each of length at most $b$, combined by OR separately for each cut, add $`(b+1)J`$ gates to the pool cost. The existence of certificates just at yes inputs of the indicated rank need not give such circuits on the cube. Below $S$ denotes the total positive price of the actual rank cuts, including the comparisons and all other gates they use.

## The tie and the selector

For this same-length construction **assume** ordinary size $`s\le n^A`$ eventually with one fixed $A$. For a common rank with $K$ levels write $`E_i=[R\ge i]`$, including constant endpoints $`E_0=1,E_K=0`$. Take $Q$ raw entries $`(i,T,j)`$ and $`D=\sum |T|`$ occurrences, with names $`0\le j\le n`$. Use the [directional requirements](degree.md#which-implication-fails) at the actual rank. Put $`w=|x|`$.

Count all prefix thresholds on the full input and on each list omitting one input. This needs at most $`2n^2+2n(n-1)^2`$ gates. At weight $j$ the complement of a bit is given by testing for $j$ ones in its omission list. Carry both signs through the ordinary circuit, interchanging them at each NOT. This gives a positive copy $`C_j`$ correct at weight $j$, at total cost $`2(n+1)s`$ for all copies. Form

```math
\begin{aligned}
D_j &= [w\ge j+1]\lor([w\ge j]\land C_j),\\[0pt]
G_i &= \bigvee_{(i,T,j)} \left(D_j \land \bigwedge_{e\in T}x_e\right),\\[0pt]
A_i &= E_{i+1}\lor(E_i\land G_i).
\end{aligned}
```

At the actual rank $i$, a yes has a name at or below its weight, a no has none below its weight and ties are paid by $`C_j`$. Thus $`G_i=A_i=F`$ there. These three lines cost at most $`2(n+1)+D+2Q+2K`$ gates.

Bisect the $K$ ranks by the midpoint cuts. At each depth mask the internal nodes' midpoint bits by their flags, OR these bits, invert once, then split each internal flag by the two signs. Retain finished leaf flags. There is just one active flag. This costs at most $`4(K-1)`$ binary gates. Mask and OR the leaf answers at cost $`2K-1`$. The [same-length construction](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#model-and-same-length-price) therefore uses

```math
S+D+2Q+2(n+1)s+O(n^3+K)
\quad\text{binary gates and at most}\quad
\lceil\log_2 K\rceil\quad\text{NOTs}.
\qquad (14)
```

For [SYNTH's scheduled version (4)–(8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#the-receiver-can-depend-on-the-schedule), let $L$ count leaves and $U$ bound the maximum leaf cost through its answer cuts. Pay at most $`2KL(1+\max(2n^2,U))+2K`$ before the final bisection and output. This includes separate wirings, early threshold failures, AND and OR across splits and prefix conjunctions. Polynomial sizes require a uniform fixed exponent across the leaves. Each increasing list of [weight pairs](degree.md#which-implication-fails) takes one surviving branch in [the anchor splits](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#a-polynomial-number-of-schedules). There is no weight reversal. At least one pair survives, and after renumbering each retained weight lies in its assigned bin. The [retained-pairs argument](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md) applies because the proofs here spend the same resources even at omitted steps. The obstruction is to supplying this leaf in the respective model.

## Where a restriction is essential

Take any exact circuit with $q$ NOTs and read their input bits as an integer $R$, most significant first in topological order. The first change on comparable inputs must be upward since the earlier NOT outputs agree. Hence $R$ is nondecreasing. Suppose that on each yes of rank $i$, at most $b$ true comparisons imply $`2R+F\ge 2i+1`$ on the cube. Then a no keeping them has strictly higher rank. Applying any of the three obstructions with fixed parameters and its specified polynomial pool gives $`2^q=\Omega(n)`$, or $`q\ge\log_2 n-O(1)`$. This version needs no additional guard. The certificate hypothesis is indispensable to this deduction.

If a test can use **all** pairs and a free arbitrary increasing aggregation, use $`x_{ij}`$ as the pair value and $F$ itself as the aggregation. The rank is this one bit, with a true guard of name zero at one and name $n$ at zero. This refutes a representation-only linear lower bound in that model. An explicit positive implementation by listing cliques costs at most $`\binom vh \binom h2`$ gates. If a polynomial positive aggregation is required, passing the raw bits permits every polynomial positive cut as one test. Conversely a polynomial collection of such circuits has a polynomial joint price at one fixed exponent. For all large native lengths the existence of sublinear ranks in this charged model is therefore equivalent to the [general growing scalar saving](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#why-arbitrary-ranks-are-the-core-difficulty). This uses the diagonal at larger lengths for the direction without an ordinary source. The dense **threshold of a sum** of arbitrary pair functions remains a separate question.
