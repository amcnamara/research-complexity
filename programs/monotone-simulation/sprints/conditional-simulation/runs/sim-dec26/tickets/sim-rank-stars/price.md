# What a star comparison and the directional receiver cost

Take exact nonuniform binary AND and OR, unary NOT including on inputs, free constants, wires and fan-out. Count a shared gate once. Native HALF-CLIQUE uses all $`n=\binom v2`$ labelled bits at order $`h=\lceil v/2\rceil`$, zero on nontriangular lengths. The lower bounds in [blocks](blocks.md) and [the mixed case](mixed.md) allow free tests and require no ordinary circuit. This ledger concerns the conditional **upper** implication.

## The common positive circuit

A comparison in the question has the form

```math
D(x)=\left[\sum_i w_i
   \left[\sum_{z\ne a_i}\alpha_{iz}x_{\{a_i,z\}}\ge t_i\right]\ge T\right],
\qquad w_i,\alpha_{iz}\ge0 .
\qquad (10)
```

All data may depend on $D$. The centers may repeat. Grouping the summands of (10) by center gives the one increasing local value required by [the replacement proof](rows.md), even if every summand uses its own subset, cutoff and weights. The grouping is only for analysis. A circuit implements the actual Boolean tests.

Use [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7). On $s$ bits let $`P(s)`$ bound the number of positive gates for a nonnegative weighted comparison and take it nondecreasing and polynomial. Zero coefficients may be removed. For a nonconstant threshold with arbitrary real coefficients of the stated signs there is a strict gap between the largest rejected sum and the smallest accepted sum on the finite cube. Move the boundary into that gap, approximate positive coefficients and the cutoff by rationals within the gap margin for every word and clear denominators. Constant outputs are free. A binary upper price per comparison, after removing repeated predecessors of AND or OR gates in the positive implementation, is

```math
B(s)=P(s)(s+P(s)+2).
```

Let $M$ count distinct inner star indicators across the pool and $N$ the outer comparisons. If there are also $Z$ distinct increasing Boolean features of fixed arity at most $a$ entering the outer sums, pay

```math
M B(v-1)+(a+1)2^a Z + N B(M+Z).
\qquad (11)
```

The middle term uses a disjunction of minimal true words for each local feature. Set $Z=0$ for pure stars. If all degrees are ordinary, one may instead pay at most $`2v(v-1)^2`$ for the inner layer by counting all prefixes at each center. This counting recurrence uses one AND and one OR per entry. It computes the entire range of cutoffs. Arbitrary increasing local functions and aggregations in the larger obstruction need their actual prices in any upper bound.

If the positive rank cuts are implemented by unions of at most $J$ conjunctions **in total**, each on at most $b$ comparisons, add at most $`(b+1)J`$ binary gates to (11). Even the full list per cut fits $`\sum_{i=0}^b\binom Ni`$ distinct terms when $b$ is fixed. Certificates only on the indicated yes inputs do not in themselves implement any cut on all inputs. In general let $S$ denote the full joint positive price of the actual cuts $`E_i=[R\ge i]`$, including all their tests and gates.

## Exact answer and selection

At every actual rank $i$ a guard enables a weight name $j$. A yes has some enabled $`j\le |x|`$ and a no has only enabled $`j\ge |x|`$. Take $K$ levels, $`M_0`$ raw entries and $`T_0`$ raw occurrences. For this same-length implication only, assume the ordinary source has size $`s\le n^A`$ eventually for fixed $A$. Share the full and single-omission count tables. On layer $j$ an input's complement is the test for at least $j$ other ones. Carry both signs of every source gate, exchanging at NOTs. This gives a positive copy $`C_j`$ correct on that layer. With $`w=|x|`$ put

```math
D_j=[w\ge j+1]\lor([w\ge j]\land C_j),\qquad
G_i=\bigvee_{(i,T,j)}\left(D_j\land\bigwedge_{e\in T}x_e\right),\qquad
A_i=E_{i+1}\lor(E_i\land G_i).
```

The actual rank gives $`G_i=A_i=F`$ including ties. Use constant endpoints $`E_0=1,E_K=0`$. The tables and copies cost $`2n^2+2n(n-1)^2+2(n+1)s`$, the clippings at most $`2(n+1)`$, the raw lists $`T_0+2M_0`$ and the answer cuts $`2K`$. With general positive guards substitute their joint cost for $`T_0`$.

Bisect the ranks by midpoint tests, using one active flag. At each depth OR the midpoint decisions masked by their internal-node flags, use one shared inversion and split each such flag by the two signs. Finished leaves retain their flags. This costs at most $`4(K-1)`$ binary gates. Masking and combining leaf answers costs at most $`2K-1`$ more. Thus the [directional receiver](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#model-and-same-length-price) uses

```math
S+T_0+2M_0+2(n+1)s+O(n^3+K)
\quad\text{binary gates and at most}\quad
\lceil\log_2 K\rceil\quad\text{NOTs}.
\qquad (12)
```

For scheduled positive implications, with $L$ leaves and maximum retained-leaf price $U$ for the cuts and clipped answers before bisection, [SYNTH (4)–(8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#the-receiver-can-depend-on-the-schedule) charges at most $`2KL(1+\max(2n^2,U))+2K`$ before the final bisection and leaf selection. This pays for separate wirings, threshold failures, gluing and prefix cuts. The obstruction already occurs at one retained leaf.

Polynomial bounds of fixed degrees throughout, including the inner list, give a single fixed receiver exponent. An exponential dictionary in a lower bound confers no free union gate in a positive circuit. No polynomial bound on a required rank implementation, short certificates for general positive circuits, or ordinary source is proved by this accounting.

## A direct necessary condition

Take any exact circuit with $q$ NOT gates. Read the inputs to those gates as an integer $R$ in topological order, most significant first. On comparable words its first change can only be upward, since the earlier NOT outputs agree and the rest up to that bit is positive. On a yes of rank $i$ suppose at most $b$ true tests from the star pool imply the odd cut $`2R+F\ge 2i+1`$. A no satisfying those tests has rank strictly larger than $i$. Apply (6) with $`K=2^q`$ to obtain

```math
2^q b=\Omega(n),\qquad q\ge\log_2 n-\log_2 b-O(1).
```

No extra raw entry is needed for this formulation. The hypothesis about these particular odd cuts is essential. A positive implementation of the cuts alone supplies no bound on the number of simultaneous star tests.
