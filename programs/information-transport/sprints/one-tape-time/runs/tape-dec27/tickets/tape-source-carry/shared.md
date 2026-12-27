# Sharp error with ordered observations and shared randomness

Use the [row order, catalogue and increment lists](changes.md). Suppose $n$ is dyadic, $`n\ge256`$ and $`2^{21}n^3\le S\le N/(64n)`$. Write

```math
N=2^n,\quad p=\log_2 n,\quad d=n-p,\quad M=N/n,\quad
f=\lfloor\log_2 S\rfloor,\quad H=(2f+6)S+f+2,\quad J=\log_2(N/H).
```

In particular $`2Sf\le H\le3Sf`$, $`H+1\le3nS`$ and $`J\gt4`$.

## The error being minimized

A schedule is a deterministic chain of $N$ bit layers. Layer $i$ observes just bit $i$ in the prescribed order and takes an incoming state to an outgoing state. There are at most $N$ alternatives at each cut, including the initial and final cuts. The answer is a function of the last state. All maps may depend on the layer and the schedule. A schedule law is fixed for $`n,S`$ before any word. This is a distribution of ordered branching programs. A time index, free table access and the external common randomness are explicit model assumptions.

For a law $`\mu`$ write $`\rho(\mu)=\max_{y\notin Y}\Pr_\mu[\text{accept }y]`$. Take $`\rho_*`$ to be the minimum over laws for which every identity donor $`y_i=\iota(Au_i)`$ with hidden $`A\in\mathrm{GL}(d,2)`$ has acceptance at least $`1/2`$. The space of deterministic maps is finite after relabeling states. Arbitrary real probabilities are allowed.

**Claim.** The optimal negative log error satisfies

```math
\frac{H}{17280 J}\le \log_2(1/\rho_*)\le \frac{224H}{J}+3.
\qquad (1)
```

The law for the left inequality accepts every required word with probability one. It yields $`N^{-\omega(1)}`$ error even at the bottom of the window. The right inequality holds even with only average completeness $`1/2`$ over one specified family of shears in the prescribed order.

## Shared comparison labels and state counts

A comparison joins occurrence $`j=j_k`$ and the next occurrence $`j+2D`$ for $`D=2^h`$. Use a uniform binary linear functional on $n$ bits as the random label of each selected comparison, independently over comparisons and copies. Its argument is the sum of the four rows

```math
y_{j-1}+y_j+y_{j+2D-1}+y_{j+2D}=z_{h,k}+z_{h,k+1}.
```

The accepting event is that every selected evaluation is zero. For fixed $y$ one evaluation on unequal entries has probability $`1/2`$ of being zero, by translating the label in one differing coordinate. Equal entries always pass. Even for shared rows these events are independent at fixed $y$. With one label per comparison in every group the probability would be exactly $`2^{-b(y)}`$. By [the two volume bounds](changes.md) the negative log of that law's worst error has order $`Sf/n`$.

Here is the width charge for the first $m$ groups and $`k_0`$ copies. Cover both rows of each endpoint, so the closed span of a comparison runs from row $`j-1`$ to row $`j+2D`$. At row $i$ at most one live comparison per group can have $`j\lt i`$. Indeed, its right occurrence is at least $i$, precluding another such start. Every other live comparison has $`j=i`$ or $`j=i+1`$, with at most one for each of these two indices over **all** groups. Thus every row meets at most $`m+2`$ spans. In one group any two concurrent starts have consecutive ordinal numbers.

At each bit cut partition the prefixes by a single failed class and, otherwise, by the partial parity for each live label. Partial parity is the sum of its already observed contributions. A completed nonzero parity determines the failed class forever. At a layer, equality of two prefix signatures and equality of the next bit imply equality of the new signatures, by linearity and the fixed position of every first and last contribution. At row boundaries departed spans are complete and future spans have contributed nothing. This proves the existence of consistent local transitions with one final answer, including through the middle of a row. The number of states at any cut is at most

```math
1+2^{k_0(m+2)}\le N\qquad\text{if } k_0(m+2)\lt n.
```

The width excludes the shared labels. Their cost as distinct independent public bits is $`nk_0`$ times the number of selected comparisons, at most $`nk_0(M-1-d)`$. Distant layers use the same coefficients from the schedule. Which partial parities are live also comes from the layer. Fresh local randomness requires separate accounting.

## Concentrating the label budget

Take

```math
m=\min\{d,\lceil\log_2(288N/(Sf))\rceil\},
\qquad k_0=\lfloor(n-1)/(m+2)\rfloor .
```

The first $m$ groups use every comparison in those groups. If $`m\lt d`$, all higher groups together have fewer than $`M/2^m`$ occurrences, by counting positive multiples of $`2^m`$ below $M$. Hence they can account for at most $`Sf/(288n)`$ changes. When $`m=d`$ the omission costs zero. By [the circuit certificate](changes.md#paying-for-each-correction), every fixed NO has more than $`Sf/(288n)`$ unequal comparisons remaining. Since $`m+2\le d+2\lt n`$, we have $`k_0\ge n/(4(m+2))`$. Thus the negative log error is at least $`Sf/(1152(m+2))`$. Now $`m+2\le J+\log_2(864)+3\le5J`$, proving the first inequality of (1).

This step matters when $S$ is near its upper endpoint. The statistic counts so many required changes that a bounded number of the most frequent groups must already contain many of them.

## A fixed word for every law

Fix $L$ promised parents and partition the input into $r$ consecutive nonempty segments. Suppose that in **each** segment all $L$ restrictions are distinct. The word formed by choosing parents independently in the different segments then determines the entire tuple of choices. At most $`|Y|`$ tuples give YES words.

For a positive integer $t$ suppose

```math
4rN^2t\lt L,\qquad 2|Y|\le t^r.
\qquad (2)
```

For every schedule law with average completeness at least $`1/2`$ on the parents, some single NO word in this fixed product has acceptance probability at least

```math
\frac{1}{6}\left(\frac{t}{L}\right)^r.
\qquad (3)
```

Indeed let $C$ count accepted parents in a schedule. The event $`C\gt L/4`$ has probability at least $`1/3`$ by averaging. In such a schedule, for any one segment, give each accepted parent the ordered pair of states it has on entering and leaving that segment. At most $`N^2 t`$ parents can lie in classes of size below $t$. By (2) one accepted parent avoids all these small classes over all segments. For each segment take any parent with its same boundary pair **on that segment alone**. Every resulting word follows the chosen parent's boundary states and accepts, by induction over segments. No comparison of interior states is needed. There are at least $`t^r`$ tuples, hence at least $`t^r/2`$ accepted NO tuples in this schedule.

Average the count of accepted NO tuples over all schedules, then over the $`L^r`$ tuples. This proves (3). The parent and its alternatives may depend on the schedule. The averaging space of words was fixed beforehand. Recording a single state transcript shared by several parents over all segments would require a much stronger collision.

## Shears and segment lengths

Set

```math
a=\max\{5,\lfloor J/4\rfloor\},\qquad
B=M/2^a,\qquad v=a(d-a),\qquad e=v-3n-3,
\qquad r=\lfloor H/e\rfloor+1.
```

Split each row address into $a$ low bits $u$ and $`d-a`$ high bits $w$. Take all $`L=2^v`$ shears $`(u,w)\mapsto (u,w+Cu)`$, with $C$ an arbitrary $`(d-a)`$ by $a$ binary matrix. Each is invertible. Every aligned block of $`2^a`$ consecutive rows contains all low arguments, including each basis vector, with fixed high bits. Its restriction distinguishes all the parents. Use one block for each of the first $`r-1`$ segments and all remaining blocks for the last.

Here are the parameter checks. We have $`16p\le n`$, $`5\le a\le n/4`$, $`e\ge n`$ and $`6e\ge an`$. For $`a=5`$ we even have $`2e\ge3n`$ since $`e=2n-5p-28`$. For $`a\ge6`$ use $`d-a\ge11n/16`$. There is room for all the segments.

* If $`a=5`$, then $`Be\ge3N/64\ge H+1`$.
* If $`a\ge6`$, then $`2^{4a}H\le N`$, so $`Be\ge N/2^a\gt H`$.

Hence $`r\le B`$ and $`r\le N`$. With $`t=2^e`$, the first condition in (2) follows from $`4rN^2\lt 2^{3n+3}`$. The second follows from $`re\ge H+1`$ and $`|Y|\le2^H`$. Thus (3) gives negative log error at most $`(3n+3)r+\log_2 6`$. Since $`rna\le6H+na\le7H`$ and $`a\ge J/8`$, this proves the other inequality of (1).

The converse applies also to independent random transition coins, by freezing the coins for all layers. It does not require any upper bound on the size of the tables describing a schedule. Both the boundary labels and the segment lengths refer to observations in address order. Arbitrarily reordered queries or hidden work tape contents would change this argument.

## What Lean checks

* [Capacity.lean](Capacity.lean) gives the interval injection, parity of concurrent starts and width bound given distinct left occurrences across groups. Distinctness follows here from the unique odd part of a positive integer.
* [Periods.lean](Periods.lean) gives the simultaneous large classes and their product in an arbitrary deterministic chain of segment maps. [FixedWord.lean](FixedWord.lean) proves (3) for pointwise completeness by the equivalent count inequality $`4t^r C\le t^r L+6L W`$ with $W$ accepted tuples outside the excluded set. Its use of pointwise completeness is only to sum the parent masses.
* [Thresholds.lean](Thresholds.lean) gives the numerical segment, width and power inequalities assuming the stated elementary size bounds. `CarryCuts.fixedWord` uses the set of tuples spelling YES words as its excluded set.

The ordered branching interpretation, linear labels, probability product, shear restrictions, gate count, conversion of logarithms and application to the physical input are by hand. Use the [same Lean environment](changes.md#formal-coverage). Compile GrayRows, GateBudget, Capacity, Periods, FixedWord and Thresholds in this order. The fifteen new axiom queries used only the standard axioms.
