# Block counts across all seven observations

This is a sharper version of the [common trace restriction](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#conventions-and-precise-statement). We compute the gap left by **all increasing Boolean functions of a column**. It has a matching interpretation that also lower bounds how many different intermediate words a method preserving every structural candidate must accommodate. Finally we attain the adverse rate on a pair of genuine seed inputs by modifying any supplier satisfying the premise.

## Assumptions and rows

Use [the fixed K3 seed and parameters](anchors.md#the-promises-and-what-can-supply-them). Let $`r=\Theta(L)`$, $`s=r-1`$, $`d=r+1`$. Use binary positive AND and OR with constants and fan-out, and count each ordinary unary NOT. Assume ordinary K3 size $`n^A`$ at all sufficiently large lengths. As an **additional premise** use one polynomial positive supplier producing $`Z(x,u)\subseteq x`$, the unary bits of $`0\le a(x,u)\le m+s`$, and a positive head $`P(x,u,b')`$. Addresses $u$ are unary from zero through $`m+r`$. With

```math
 b'=[|Z|+a\gt m+s]\lor([|Z|+a\ge m]\land h(Z))
```

it accepts every true $x$ at $`u=m-|x|`$ and rejects every false $x$ at $`u=m+r-|x|`$. The supplier need not implement the ideal child. Displacement is unrestricted.

Start at $`X,m-p`$ and repeat $`(x,u)\mapsto(Z(x,u),a(x,u)+1)`$ for $d$ steps. Use the following seven words in the [restricted rows](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#conventions-and-precise-statement).

* $X$ is the original word, $Y$ the word just before the selected large loss and $T$ the terminal.
* $R$ is the result of deletion from $Y$ at the common low address of the positive class. $F$ equals $R$ on positives and uses the separate upper address on negatives.
* $U$ is the terminal of a fresh trace from the common deletion with its successor address. $V$ is a minimal true subset of $U$ on positives, and $U$ on negatives.

Every word lies between $V$ and $X$ on both sides. In particular all have the original truth. Each has fixed weights on each side with negative minus positive difference between zero and $r$. The five gaps for $`R,F,T,U,V`$ are at most $s$. The count of $`V^+`$ is between $`k/2`$ and $k$. A false upper word can therefore have more ones than a true lower word, with neither containing the other.

## Price of observing all increasing column tests

A column is in $`\{0,1\}^7`$ in the order $`X,Y,R,F,T,U,V`$. Let $`\mathcal F`$ be all nonconstant increasing functions of a column. They include the seven projections and every nonempty conjunction. The number is an absolute constant, however large. Write $`H_f`$ for applying $f$ at each position. Since $`f(0)=0`$ and $`f(1)=1`$,

```math
 V\subseteq H_f\subseteq X .
```

Fix the total weights of **all** these words by splitting each class, with $`(m+1)^{2|\mathcal F|}`$ pairs. Thresholds separate if any negative weight is smaller. Otherwise every gap is at most $`7r`$. Indeed one can match the positive columns to dominating negative columns on the whole domain by the counting argument below at zero removals. Summing the original seven gaps bounds the number of changed pairs in this matching. All extra words together cost $`O_{\mathcal F}(m)`$ gates by their fixed positive truth tables.

Use the [block transfer](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md) on this fixed enlarged list. Keep $`O_\eta(r)`$ blocks, taking the constant sufficiently large for $`7|\mathcal F|r`$ exceptional blocks in the [partition estimate (9)](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#fixing-the-joint-pattern-and-charging-the-wires). Thus (5) of that result still holds for any fixed $`0\lt\eta\lt1/2`$. In a remaining context each word's counts on either side of each block are fixed, increments nonnegative and the actual bits of that word fixed identically on blocks with zero increment for it. Counts of each column type are fixed too, by subtraction from the counts of principal upper sets in descending order. The empty conjunction uses the known block length. This is reasoning about the context, without a negative data wire.

In block $j$ let $`d_{f,j}`$ be the upper count less the lower count for $`H_f`$ and put

```math
 t_j=\min_{f\in\mathcal F}d_{f,j},\quad\space
 a_j=|V^+\cap j|,\quad b_j=|V^-\cap j| .
 \qquad (1)
```

Here $j$ denotes the block as well as its index. Choosing a minimizing test separately per block gives an intermediate word of gap $`\sum_j t_j\le s`$. So a hard context still requires

```math
 \sum_j t_j\gt\lfloor\alpha L/\log_2\log_2 m\rfloor
 \qquad (2)
```

for arbitrarily large fixed $`\alpha`$ with the hard exponent chosen last. Otherwise the [short bands](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) separate this word. This strengthens the minimum over the seven original views. For a small column example abbreviate a set of ones by its letters. Match two empty columns to $`XYT`$ and $`XYRF`$ and one $`XYRFT`$ column to the full column. Every individual count increases, while $`T\land R`$ has unchanged count. This example concerns the type inequalities only.

## How many direct changes are possible

**Claim.** The largest number of matches from an all-zero column to an all-one column in an order-preserving matching in block $j$ is exactly $`t_j`$.

Each such match contributes one to every proper nonempty upper set. Conversely there are at least $`t_j`$ bottom columns on the low side by considering the complement of the bottom, and at least $`t_j`$ top columns on the high side by considering the top. Reserve that many bottom-to-top matches. In the two remaining equal-length multisets every upward count inequality still holds. Indeed each proper nonempty upward count lost just $`t_j`$ on the high side. For any sublist on the low side its neighbors are all high columns lying in the upward closure of its types. Their count is at least the remaining low count of that closure and hence the sublist size. This is the marriage condition. To see sufficiency, take a maximum matching. From an unmatched left vertex follow unused edges forward and matched edges back. Reaching an unmatched right vertex would enlarge the matching by reversing the path. Otherwise the reachable left vertices have strictly fewer neighbors, a contradiction.

Now fix a negative row $y$. Consider the low seven-word tuples $z$ **under** $y$ coordinate by coordinate with the prescribed low type counts in each block. Enforce the frozen bits of the extra tests too. Call these the structural candidates. A matching supplies such a tuple by placing each low column at its matched position. Equal upward counts force equality in every matched pair for that test, so every frozen bit is respected. This definition includes all within-column relations of the low types. It omits truth, any constraints between positions imposed by the supplier and the row law.

Let a rule return some word $`D(z)`$ between $`V(z)`$ and $`X(z)`$ for every such candidate. Even a rule seeing the entire tuple and the upper row in advance must return at least

```math
 \prod_j\binom{a_j+t_j}{t_j}
 \qquad (3)
```

distinct words. In the matching above there are $`a_j`$ low full columns (exactly the positions in $V$) paired to high full columns. Permute these with the $`t_j`$ reserved empty columns among their $`a_j+t_j`$ high full positions. On every such position the output is forced to the common low bit. All choices are distinguishable, independently across blocks. The conclusion persists if every candidate has several allowed outputs and the rule can choose any one.

For the projection $`D=V`$ the count is exactly

```math
 \prod_j\binom{b_j}{a_j} .
 \qquad (4)
```

Each low full column must go to a high full column. Any prescribed choice can be realized by permuting the high full positions in a single matching. Other views can constrain feasibility, but once feasible the other type counts give **no further saving for this projection**. Formula (3) is tight when $`b_j-a_j=t_j`$ for all $j$.

More generally a rule reading one fixed Boolean function of the low type per block has an exact formula. It may be nonmonotone inside a table of candidates. In a block let $`N_v`$ count high columns of type $v$. Form all nonnegative integer tables with low type row sums and high type column sums, supported on ordered pairs. For each table record $`w_v`$ equal to the number assigned output one in column class $v$. Sum $`\prod_v\binom{N_v}{w_v}`$ over **distinct vectors** $w$, then multiply these sums across blocks. Every vector occurs, and permutations within high types give exactly all placements of its ones. The types are fixed in number, so even direct enumeration per block takes $`m^{O(1)}`$ integer operations on polynomial length numbers. The circuit needs only fixed choices of tests and an upper bound on multiplicity.

## A family of adverse rows on the actual seed

Assume any positive supplier as above, allowing arbitrary address displacement. There is another one, of polynomial price, simultaneously exhibiting the following pairs for every integer start

```math
 \lceil m/32\rceil\le p\le\lfloor m/16\rfloor-r .
```

This is a feasibility control for the **structural candidates**. No hardness or necessity for every supplier is asserted.

Take a false $Q$ of size $`\lfloor m/16\rfloor`$ completed by one position $v$, using [the crossing](anchors.md#a-distance-crossing-on-the-fixed-seed). Choose a minimal true subset $I$ of $`Q\cup\{v\}`$. It contains $v$ and has size $`l\in[k/2,k]`$. In $`Q\setminus I`$ reserve $`s+1`$ positions $D$ and one further position $e$. Put

```math
 I'= (I\setminus\{v\})\cup D,\quad |I'|=l+s,\qquad\space
 X_p^+=I\cup A_p,\qquad X_p^-=I'\cup A_p\cup\{e\}.
```

Here $`A_p`$ consists of $`p-l`$ more positions of $Q$, disjoint from the sets just used. These exist even at the largest start since $`s+1=r`$. The weights are $`p,p+r`$. The positive has pivotal deletion $v$, the negative is a subset of $Q$ missing only $v$ from $I$. One can pad both terminals by the same $`2k-l`$ positions of $`A_p`$ to put the pivotal positive at the first sparse anchor, preserving the gap $s$.

### Interpolation at the required tests

Prescribe the following supplier data on marked pairs of word and address. In each case the output address is $`m-l`$ and the head is the identity on its child.

| Marked input | Retained word |
|---|---|
| $`X_p^+,m-p`$ | $I$ |
| $`X_p^-,m-p`$ | $`I'`$ |
| $`I,m-l`$ and $`I,m-l+1`$ | $I$ |
| $`I',m-l+1`$ | $`I'`$ |

The required test points of **any** supplier form an antichain. Each positive test has bit sum plus address $m$, each negative test $`m+r`$. Within each level comparability implies equality. A positive test cannot lie below a negative test by monotonicity of $h$, and the other direction fails by total. All marked points are required tests except $`(I,m-l+1)`$. The only required point comparable to that extra point is $`(I,m-l)`$. A positive test below it must have the identical word by minimality. A negative above it would contain $I$. The other directions fail by total for $`r\gt1`$. Thus all marked answers respect order. At marked required tests the ideal child equals one for $I$ and zero for $`I'`$, with sums $m$ and $`m+s`$ respectively.

For any output bit with old value $`q(x)`$ on combined word and unary data $x$, let $`b_u`$ be its prescription at marked point $u$. Use

```math
 \bigvee_{u:\,b_u=1}[u\le x]\quad\lor\quad\space
 \left(q(x)\land\bigwedge_{u:\,b_u=0}[x\not\le u]\right).
 \qquad (5)
```

Both guards are positive, an AND over ones of $u$ and an OR over zeros of $u$. The formula respects the marked values by compatibility. It keeps the old value at every point incomparable to all marks. Apply also to both constant-child values of the old head, assembling their patched values as $`P_0\lor(b'\land P_1)`$. These values remain ordered because (5) is monotone in the old value and in the whole vector of prescriptions. The same observation preserves the nesting of unary output bits. Intersect the patched retained word with the input as a final guard. Every unmarked required test is unchanged. With $`O(m)`$ marks and $`O(m+r)`$ outputs the extra cost is $`O(m(m+r))`$ sharing the guards, plus a constant number of original copies. This patch gives no bound on the change of output address at adjacent input addresses.

The loss at step zero is $`p-l`$ on the positive, $`p-l+1`$ on the negative. The two input endpoint addresses agree. All later steps keep $I$ and $`I'`$ at the shared input address $`m-l+1`$, with total $`m+1`$ and $`m+r`$, respectively. This holds on both traces. The [two leaf bounds](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#from-the-original-classes-to-a-second-terminal) remain distinct since $`l\le k`$, every head here is identity and no parent clip is forced. We have $`X=Y`$ and $`R=F=T=U=V`$ on each side.

### A sharp count with every column test

Fix $`0\lt\eta\lt1/2`$. Use $s$ changing blocks each containing

```math
 a=\lfloor\eta l/(2s)\rfloor
```

positions of $I$, with $v$ among those in the first. In the first put two members of $D$ and $e$. In each other changing block put one member of $D$. This uses all $`s+1`$ members. Place all remaining positions in stable blocks. Empty blocks can supplement the partition. For large $n$ the exceptional union has size at most $`\eta m`$, meets at most $`\eta l`$ positive terminal ones and contains **none** of the positive loss. Such a partition can be prepended to the list for its given start and positive class. It satisfies the three assignment tests there.

In each changing block the low profile consists of $a$ full columns and otherwise empty ones. The high profile has $`a+1`$ full columns, with one additional $`XY`$ column in the first block. Thus $`t_j=1`$ in all these blocks. In the others $`t_j=0`$. Even with every upward test's count and every stable bit imposed, the least possible multiplicity over **all** intermediate rules is

```math
 (a+1)^s,\qquad\space
 \log_2((a+1)^s)=(3/2+o(1))s\tau .
 \qquad (6)
```

Indeed (3) and (4) agree, and $`l/s=\Theta(\ell^{3/2})`$. Here all the structural candidates under the negative are false. Requiring complete consistent sign tables for them costs superpolynomially many bindings by [the table bound](calls.md#what-survives-beyond-universal-calls). A test required to distinguish just the designated positive and negative succeeds by the bit $v$. The construction demonstrates exactly why extra information, such as a restriction that can omit many false candidates, matters. It gives neither hard laws nor an example in which all admissible partitions have a high price.

## Checks

[Transport.lean](Transport.lean) verifies interpolation, positivity, unchanged incomparable values, unary order, the residual inequality, distinguishability by forced bits and the terminal totals. [transport.py](transport.py) compares matching and projection formulas on 31,794 small pairs of type profiles. In the 7,670 compatible pairs the minimum over upward counts is strictly stronger 54 times, including 50 where it is zero and all seven original gains are positive. It also tests simultaneous interpolation on a small single-witness seed with three starts and nine marks. All 157,696 order comparisons, 1,024 required answers and 48 steps pass. The asymptotic seed control and matching existence proof are hand arguments.
