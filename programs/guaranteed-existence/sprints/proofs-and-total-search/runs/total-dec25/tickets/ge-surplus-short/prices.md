# Short rows, counted hole inputs and exact prices

[Four CNFs and lower bound](projection.md) · [Price and partition checks](prices.py) · [Local algebra](Price.lean)

Use the full cube and unrestricted literal masks of [the projection](projection.md). Take the same balanced ordered tree in each dense row, always splitting a line of length $k$ into $`\lfloor k/2\rfloor`$ and $`\lceil k/2\rceil`$ leaves. Balance the hole trees too. Write $`T_{\mathbb R}`$ and $`T_{\mathbb Z}`$ for minimum absolute real and integer masses, and $`J_{\mathbb R},J_{\mathbb Z}`$ for minimum merged support. These optimizations can use different lists.

**Main comparison.** For all four formulas,

```math
X=2^{\Theta(n)}
\quad\text{for each } X\in\{J_{\mathbb R}, J_{\mathbb Z}, T_{\mathbb Z}, T_{\mathbb Z}/T_{\mathbb R}\}.
\qquad (6)
```

Thus the exponent has order $`\sqrt N`$ for the two dense formulas and order $N$ for the two sparse ones, where $N$ counts every input. Here are simultaneous costs for one rational vector in each case. The leading comparison for $D$ uses a previous signed measure. The other three upper bounds are elementary.

| Formula | Real mass of this vector | Maximum mask degree | Minimum real mass |
|---|---:|---:|---:|
| $D$ | $`\sim(3\sqrt{\pi}/2)n^{5/2}`$ | $`2n^2+n-1`$ | same leading price |
| $`D^+`$ | $`3n^2+O(n\log n)`$ | $`5n-2`$ | $`\Theta(n^2)`$ |
| $S$ | $`\sim(23\sqrt{\pi}/2)\sqrt n`$ | $`6n`$ | between one and this upper bound |
| $`S^+`$ | $`28+16n/(n+1)`$ | $`n+10`$ | $`\Theta(1)`$ |

In particular, adding input trees **without** an assertion that holes are occupied lowers the optimal dense real price by a factor of order $`\sqrt n`$. The integer and real support exponents persist. The same change gives the sparse family constant mass. A separate construction below gives positive integer coefficients of peak one and linear degree on every family.

## Paying for the long source

Take a row with $h$ leaves and a binary OR tree. Write $E$ for the conjunction that every leaf is zero. To expand $E$, keep those leaf tests on every term. Order the internal outputs children first.

1. For each output, require it to be one and all earlier outputs zero. This is a false third clause in [equation (1)](projection.md), since both children are zero.
2. If all outputs are zero, the root unit fails.

These are $h$ disjoint masks, exact even on inconsistent gates. An already assigned empty-row term with extra leaf tests therefore costs at most a factor $h$ in support and mass and at most $`h-1`$ extra bits in degree. This local price is sharp when replacing $E$ by sources of this row alone. With zero leaves, take all outputs zero or set just one internal vertex and its ancestors to one. In the former case only the unit fails, and in each latter case only that vertex's third clause fails. These $h$ inputs require disjoint groups of source terms each of absolute mass at least one. This is a local lower bound on replacement, without a claim that a global identity must implement each $E$.

## Counting surplus with no hole bits

Use the excess-mark construction of [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6), with the accounting of [the original board (12)–(14)](../ge-surplus-unrestricted/cost.md) at `8efb2165427260a5199ea0a8a669903801bc1ce9`. On each line order the available edges. Count marks after the first by specifying the first and a later mark and excluding positions before the first. This costs one mask per pair. With $w$ marks, $p$ occupied rows and $q$ occupied holes, add column excess, add empty rows and subtract row excess. The result is

```math
(w-q)+(2n-p)-(w-p)=2n-q=n+z, \qquad z=n-q . \qquad (7)
```

Use the preceding partition for $D$ and the bare empty triples for $S$. All terms have sources. Subtraction of row excess uses functionality. A single multiply marked row in two distinct holes can have positive excess with no collision there.

Let $`Z_j`$ be the all-negative mask on the leaves of hole $j$. Multiply (7) by the following polynomial, expanding and dropping contradictory products.

```math
\frac{1}{n+z}=\sum_{H\subseteq[n]} a_{|H|}\prod_{j\in H}Z_j,
\qquad a_k=\int_0^1 t^{n-1}(t-1)^k\,dt
=\frac{(-1)^k}{n\binom{n+k}k}. \qquad (8)
```

This follows by expanding $`\prod_j(1+(t-1)Z_j)=t^z`$. Define

```math
B_j=\sum_{k=0}^{n-j}\binom{n-j}k |a_k|
=\int_0^1 (1-u^2)^{n-1}(1+u)^{1-j}\,du
\sim\frac{\sqrt{\pi}}{2\sqrt n}\quad (j=0,1,2). \qquad (9)
```

Use $`u=1-t`$ and then scale by $`\sqrt n`$. The scaled integrand is bounded by $`2e^{-v^2/2}`$ at $`v=\sqrt n\,u`$ for $`n\ge2`$.

Let $`E_0,P,Q`$ count the empty terms, column pairs and row pairs before multiplying. Their values are

```math
\begin{aligned}
D:\quad &(E_0,P,Q)=\left(2n^2,n\binom{2n}2,2n\binom n2\right),\\[0pt]
S:\quad &(E_0,P,Q)=(2n,15n,6n).
\end{aligned} \qquad (10)
```

The exact mass is $`E_0B_0+PB_1+QB_2`$. The positive **leaf** positions distinguish the three types, including on inconsistent trees. Their occupied holes alone are excluded from $H$. The completely negative holes recover $H$, since earlier exclusions in a row cannot empty a further hole and earlier exclusions in a hole precede required marks. Any coincident empty masks in $S$ have the same sign. In $D$ the internal tests also identify the row and the case of its partition, so there are no mergers. Thus in $D$ the support is $`(4E_0+2P+Q)2^{n-2}`$, the peak is $`1/n`$, and the term using all holes and a full zero gate pattern attains degree $`2n^2+n-1`$. This support expression is an upper bound in $S$, where taking all holes attains degree $`6n`$. The increase from the original board in the real construction's unmerged price is exactly $`2n(n-1)B_0`$.

## Why the dense leading lower bound survives

This step uses [the signed measure (10)–(14)](../ge-surplus-cube/cube.md) at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402` and its [independent check](../ge-check-eight/review.md) at `18a4fce018db13d4aa7393dfa7f1f1cd96a1b0b7`. Use that measure on maps and on a single two-mark row isolated from all other rows. Complete every row gate truthfully. All gate and unit columns vanish. Within-row pair columns still pin the double uniquely. Each remaining row in such a column is a singleton and its tests define an arbitrary allowed set, already priced there. On a column pinning a collision, the two pinned rows are singletons and the other rows have independent local tests.

The one step that needs attention is equation (12) there. Denote by $`f_i(U)`$ the zero-one result of the extra tests in outside row $i$ with mark set $U$. Singletons again give arbitrary allowed sets. On the support, root tests are either constant or kill the column. For negative tests alone,

```math
f_i(\{s,t\})=f_i(\{s\}) f_i(\{t\}) .
```

This holds because a negative gate precisely excludes its descendant leaves. Any remaining positive test allows at most $`\lceil n/2\rceil`$ singleton holes, by the balanced top split. In the large-bracket case of [the box estimates (5)](../ge-surplus-cube/boxes.md), the majority allows all but $`O(\sqrt{n\log n})`$ holes and the total number of row-hole disagreements is $`O(n\log n)`$. Therefore only $`O(\log n)`$ outside rows can have such a positive test. Charge every pair in those rows and at most $n$ pairs per disagreement elsewhere. This gives exactly the $`O(n^2\log n)`$ error of the earlier (12) in replacing

```math
\tfrac12(f_i(\{s\})+f_i(\{t\}))-f_i(\{s,t\})
```

by half the indicator of opposite majority signs. The negligible-bracket case needed only the trivial modulus bound one. The rest of the proof uses just singleton allowed sets and this error. Its peak and objective therefore still give the lower bound in the table. This transfer is new work for review. A top split leaving just one leaf on a side need not give the exceptional-row count. Hole bits can couple different rows, so the argument has no such conclusion for $`D^+`$.

## An input that reports occupancy changes the price

In the plus versions let $`y_j`$ be the hole root, with $`r=\sum_j y_j`$. The root may disagree with the leaves. Add $`q-r`$ to (7) by the following signed terms separately in each hole.

* If all leaves are zero and the root is one, subtract one. Use the first true internal output as above and require the root to be one. The all-zero-output case is impossible. This costs $`h-1`$ terms for a hole with $h$ leaves.
* If some leaf is one and the root is zero, add one. Specify the first marked leaf by prefix exclusions. Follow its path from the root. Specify the first true bit below the root by forcing each earlier bit of the path to zero. The parent is false and the child true, violating one of the first two clauses of (1). The path includes the chosen leaf at its end, so this partitions the event for every input. The cost summed over leaves is their total depth.

Now the numerator is $`2n-r`$ on **all** assignments. Multiply by

```math
\begin{aligned}
\frac{1}{2n-r}&=\sum_{H\subseteq[n]} b_{|H|}\prod_{j\in H}y_j,\\[0pt]
b_k&=\int_0^1 t^{2n-1-k}(1-t)^k\,dt
=\frac{1}{2n\binom{2n-1}{k}}.
\end{aligned} \qquad (11)
```

Indeed the integrand sums to $`t^{2n-1-r}`$. Every coefficient is positive. When all roots equal one the total is $`1/n`$. Omitting all products testing a specified root gives $`1/(n+1)`$. Thus the reciprocal is cheaper than (8) because the inputs give a single positive literal per reported occupancy. Inconsistencies were paid locally before this multiplication.

Set $`R=E_0+P+Q`$, let $`A=n(h-1)`$ and let $B$ be total leaf depth across all hole trees. The merged support, mass, peak and degree of the resulting list are respectively

```math
(2R+A+B)2^{n-1},\qquad
\frac{R+A}n+\frac B{n+1},\qquad
\frac1{2n-1},\qquad n+2h-2 . \qquad (12)
```

To see this, the $R$ old terms have all root choices. They are distinguished by leaf positives and, in $`D^+`$, row gates. Terms with a false hole root have exactly one positive leaf and record the path uniquely. In these terms half the root subsets die. Terms with a true hole root and empty leaves have no positive leaves, identify a whole negative hole, and record their first true gate uniquely. They merge the two choices on that root with equal sign. They cannot duplicate a bare empty row. All other root choices can be read from each mask. The maximum coefficient is $`b_0+b_1`$ from the merged pairs since $`b_k`$ is nonincreasing. A mask uses at most all $`2h-1`$ bits of one hole plus the other $`n-1`$ roots in the correction terms. Choosing the root as the first true output attains this with every other root included. The original terms need at most $`2n`$ line bits in $`D^+`$ or six line bits in $`S^+`$ besides the roots.

In $`S^+`$ we have $`h=6`$, $`R=23n`$, $`A=5n`$, $`B=16n`$ and support $`67n2^{n-1}`$. In $`D^+`$ we have $`h=2n`$, $`R=3n^3`$ and $`B=O(n^2\log n)`$. This proves the upper table entries. For a dense lower bound draw a uniform independent singleton in each row and complete every tree truthfully. Only collision sources can fire and each has probability $`1/n^2`$. Taking expectations forces real mass at least $`n^2`$. In the sparse case even evaluation at one point gives at least one.

## A positive integer partition at linear degree

On either dense formula use $`n+1`$ rows. First partition at the first false root, retaining the true prefix. If all these roots are true, the following recursion has a common subtree with $k$ holes and $`k+1`$ rows whose corresponding current bits are all fixed true. At one hole the two bits already form a collision. For $`k\ge2`$ let $`a=\lfloor k/2\rfloor`$ and $`b=k-a`$. Process the current rows in order, keeping every prefix test.

* If both child bits are zero, charge the third clause of (1) and stop.
* If the left child is one, send the row left.
* If left is zero and right is one, send the row right.

The first side with more assigned rows than holes receives exactly its capacity plus one. Recurse on these rows and this side alone. No suffix of the current rows needs testing. The next call's true bits are present by construction. This is a description of a fixed expansion into disjoint masks. Each branch uses only conjunctions, and one branch applies at every input, irrespective of other inconsistencies. The masks are consistent because the children in a fresh call have never been tested. Therefore all coefficients are positive units and support equals mass. Neither within-row pairs nor the extra hole trees are used.

Let $`U(k)`$ count terms below the true-bit condition, with $`U(1)=1`$. Write $`u=\binom{k+1}{a+1}`$ and $`v=\binom{k+1}{b+1}`$. Summing over the number of opposite-side choices before the last choice gives $u$ left stops and $v$ right stops. This binary tree has $`u+v-1`$ internal nodes, each emitting one failure. The full count and recurrence are

```math
L(n)=n+1+U(n),\qquad
U(k)+1=u(U(a)+1)+v(U(b)+1). \qquad (13)
```

The total $`u+v=\binom{k+2}{a+1}`$ is of order $`2^k/\sqrt k`$. Bound the two child factors by their minimum or maximum and iterate along either resulting path. There are $`\log_2 n+O(1)`$ levels with $`k_i=n/2^i+O(1)`$. Summing $`k_i\log2-\tfrac12\log k_i+O(1)`$ up to the terminal call gives

```math
\log L(n)=2n\log 2-\frac{(\log n)^2}{4\log 2}+O(\log n).
\qquad (14)
```

The degree charge at this split is at most $`k+b+2`$ bits. Each row tests at most one left bit and at most $`b+1`$ rows test the right bit, including the possible failure. With the initial $`n+1`$ roots this sums to at most $`4n+O(\log n)`$. The [original first-overflow construction](../ge-surplus-unrestricted/overflow.md) has the same two leading logarithmic terms for the functional count. It pays signed within-row corrections and uses quadratic degree on the original bits. At $`n=64`$ the bit lengths of the **counts** are $`126`$ here and $`127`$ for that functional construction. A literal replacement of its empty terms costs up to a further factor $n$. The ordered gates allow the positive partition directly. These are comparisons of upper bounds on different inputs.

On either sparse formula take $`n+1`$ rows. Partition each into no mark or the first of its three marks. Stop at the first empty row or at the first repeated selected hole. By the last row one must have occurred. This uses degree at most $`3(n+1)`$ and at most $`\sum_{j=0}^{n+1}3^j`$ positive masks, counting one possible empty output per prefix and terminal selections. Extra inputs remain free. These upper bounds together with the [support lower bound](projection.md) and $`T_{\mathbb R}\ge1`$ prove (6). The minimum degrees of real and integer lists are both $`\Theta(n)`$ on all four formulas. For $D$ the quoted minimum degree and the real price in the table come from separate lists.

## Precision and explicit length

The differences defining $`a_k`$ and $`b_k`$ are integer combinations of reciprocals of $`n,\ldots,2n`$. The common denominator divides $`\mathrm{lcm}(1,\ldots,2n)`$, which has $`O(n)`$ bits by [the doubling argument](../ge-surplus-unrestricted/cost.md). In $D$ and both plus versions all differences occur unmerged on suitable terms of the original numerator, so the common denominator is exactly this lcm by triangular inversion. In $S$, duplicated empty terms have at most $`2n`$ copies since $H$ is readable. A duplicate needs $`|H|\ge3`$ to cover a complete row, so even their combined magnitude is at most $`1/n`$. The peak is $`1/n`$ there too.

For any rational list let $M$ be its mass. If $`J\ge e^{cn}`$, at most $`Me^{cn/2}`$ terms have magnitude at least $`e^{-cn/2}`$. At polynomial mass exponentially many **individual** reduced denominators therefore need $`\Omega(n)`$ bits. The lists above attain $`O(n)`$ bits per rational coefficient, including its numerator. The integer partitions need only the positive unit. Clearing a denominator changes the target of the identity.

Each mask takes $`O(N)`$ bits in a ternary array. Thus the explicit rational lists cost $`O(n^5 2^n)`$ bits dense and $`O(n^2 2^n)`$ bits sparse. The integer bounds are $`O(n^2 L(n))`$ and $`O(n3^n)`$ bits respectively. Given the incidence lists and trees, enumeration, sorting and combining rational products or writing the partitions takes $`2^{O(n)}`$ bit operations. Any explicit list already takes $`2^{\Omega(n)}`$ entries. These results leave open the cost of converting a **short explicit binary proof** into a unary proof.

## Exactly three distinct literals

For the sparse plus example split each binary clause $C$ into $`C\lor z`$ and $`C\lor\neg z`$ with its own fresh **input**. There are $`21n`$ binary pairs and $`10n`$ binary gate clauses. All other clauses are ternary. The resulting CNF has $`42n`$ inputs, $`69n`$ clauses and at most eighteen occurrences per input. An edge has eight binary and two ternary occurrences before splitting, an internal gate has at most five total, and a new pad has two afterwards. Every clause now has three distinct variables.

For each mask choose one source. A split source costs two disjoint extensions fixing its pad, so mass and support at most double and degree grows by at most one. Integer partitions remain disjoint. Conversely, fix all pads to zero. Each surviving mask still has an old source and the list is exact on the old cube. Hence real mass is bounded by $`88`$, real support and integer mass are both $`2^{\Theta(N)}`$, and minimum degree is $`\Theta(N)`$. This bounded occurrence claim does not assert equal occurrence counts. The same splitting principle works with two pads and four cases for a unit. On the dense board one can pad each short clause with existing inputs outside that clause, branching on the missing tests only. Every surviving mask still certifies the original clause, and the upper costs increase by at most four with at most two more literals.
