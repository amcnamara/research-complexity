# Forcing changes on coherent enlargements of a common base

Use the [fixed ordered split experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) and the [actual reviewed disagreement](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md). Retain every label, split tree, request, matching and the singleton first-core charge at the indicated Lift2 revision. Write $P=16v$ and $`\ell=\log_2 P`$. Require the two full closures $U,V$ intersected with $`Z=\{(F_-,F_+)=(0,1)\}`$, with zero error. Correctness of a full separator implies this requirement. The reverse implication needs the two-output conversion.

One nonuniform physical circuit is used throughout. Count each binary AND, OR and unary NOT once including input complements, observations, flags, any regional calculations and shared producers. Inputs, wires, constants, fan-out and depth are free. The argument concerns actual choices of gate values on the mixed masks, with no assumption that a mixed mask stays in its donors' record.

## Signals and proof cost

Choose any $g+1$ central weights

```math
 4v\le w_0\lt w_1\lt\cdots\lt w_g\le12v,\qquad
 1\le g\le 8v .
```

Substitute the same values for any flags guaranteed to have these values on the tested promise at these weights. Those guarantees are required on both signs. The reviewed regional outputs are also available with their true values as explained below. The circuit with the remaining $q$ NOT outputs cut is positive. Allow the [previous extra checks](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md#additional-conjuncts) as final conjuncts. All still cost their physical gates. Any use of their other internal wires is part of the circuit.

Record the actual remaining NOT outputs $`t=(t_1,\ldots,t_q)`$ in a fixed topological order. The input $`A_i`$ of the $i$-th NOT is positive in the raw ports and earlier recorded bits after the substitutions. Allow arbitrary dependence on the earlier bits, subject to circuit order. Let $I$ contain precisely the indices whose output can reach a later NOT input through the remaining positive gates, including a direct wire. The main continuation $C$ is positive in raw ports and recorded bits. At an accepting input choose one proof of **each** of

```math
 C(x,t)=1,\qquad A_i(x,t)=1\quad (i\in I,\ t_i=0).
```

Call these the joint proofs. A high proof takes both children at AND, one successful child at OR, and unfolds down to raw leaves, fixed observations, constants or the cut bits. Charge the **sum** of raw ordinary parity occurrences across these proofs. No read bound on other rows is imposed. The counting proof can join the roots by a virtual AND, with a slot per index and constant one at unused slots. This introduces at most $q$ additional names for counting, no required physical gates. If gates really are added they must be paid.

If no remaining NOT depends on another, $I$ is empty. In this parallel case there is **no** read bound on the producers of the negative bits, however widely they read, as long as any positive computations also used by the continuation are unfolded in its proof. For dependent observations, certifying upstream zeros prevents the [rise before a drop](observations.md#first-challenge-on-the-actual-masks). This is stronger than counting only the final proof in that case.

## The common test family

Let $`n=4\lfloor v^{1/4}/4\rfloor`$, $`M=4(1+\lceil\ell\rceil)`$ and take an integer $`1\le R\le(\log_2 n)/256`$. Install $M$ independent copies of [the common-parity placement](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md#a-common-placement) with the same matching list for read allowance $r=2R$. In each copy the list has $T=64B$ perfect matchings on $n$ ordinary positions, where $`B=256r^2+1`$. The $N=Tn/2$ independent information bits in a copy are indexed by matching edges with their matching indices. The bit at an ordinary position is the XOR of its incident information bits. One additional common parity in the copy is the XOR of all its information bits.

All the physical paths have more than $`J=\lceil v^{1/8}\rceil`$ internal rows. The number of segments in the [simultaneous routing proof](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-two-uses/placement.md#why-the-whole-graph-fits) is $`O(MTnJ)=O(v^{3/8}MT)`$. The probability bound for any nonincident meeting is $`O(v^{-1/4}M^2T^2\log^2 v)=o(1)`$, since both $M$ and $T$ are polylogarithmic. The earlier prescribed-set avoidance estimate still applies because the segment count times $`\log^2 v/v`$ tends to zero polynomially. Use disjoint copies, including their private pinned paths. Choose this one placement after any listed checks, before looking at proofs.

At each leaf two possible tuples encode zero or one with the private bit fixed to one. Start from a coherent base with one enabled tuple per leaf and the earlier equality, XOR and relay menus. The base index $x$ ranges over the full product of the $M$ information strings. Use fixed exterior padding to $`w_0`$ including all zero tuples there. A history $A$ is a set of leaves to double, at most $g$ in number. Write $X(x,A)$ for the positive keeping the base and enabling both values at these leaves. A mixed mask also allows a different choice of singletons. With $j$ doubled leaves, always append

```math
 w_j-w_0-j
```

further exterior ports in a single fixed order. These counts are nonnegative and nondecreasing in $j$. Thus inclusion of the leaf menus yields inclusion of the whole masks, even for widely separated selected weights. Exterior capacity reaches $16v-o(v)$ by the routing estimate.

On **every** such mask all free regional answers are one because choices can be repaired at unobserved relays on the last wires of the parity trees. This works simultaneously in every copy at the same weight. The unit answers at leaves and along private paths are zero by the forced bit on a private edge. All others are one by the zero tuple. Hence all regional answers are fixed and all these masks are in $Z$. The same private obstruction keeps the repaired positives in $Z$, so the allowed additional checks pass as well. Whenever a selection of parity equations in just one copy gives an odd contradiction with all surviving leaf coefficients pinned, unit slopes propagated back through that copy and zero slopes elsewhere give a negative. The [common offset construction](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md#the-negative-test) uses the original connected host and singleton charge. Nothing about the other copies needs to be inferred from an observed submask.

## Change theorem

Fix $`s\le P^a`$ physical gates, $`a\ge1`$, and $`b\ge0`$ constant. Put

```math
 k=\lceil 20(a+b+12)B\rceil,\qquad
 d_j=6k(2^j-1),\qquad
 D=\left\lfloor\log_2\left(1+\frac{g}{6k}\right)\right\rfloor .
```

Call a base covered if **at every history of size at most** $g$ its actual accepting computation has some joint proofs with total ordinary parity occurrences at most $RMn$. The choices can be different at every history. It suffices to have the bound on a common fraction of bases uniformly over their enlargements. We make no inference from a possibly different exceptional set at each history.

For all sufficiently large orders, outside a fraction at most $`P^{-b-2}`$ of all bases, **each covered base admits a chain of histories**

```math
 \varnothing=A_0\subsetneq A_1\subsetneq\cdots\subsetneq A_D,\qquad |A_j|\le d_j ,
```

on which the recorded NOT output word strictly decreases in lexicographic order at every step. In particular if coverage is at least $`P^{-b}`$ and at most $H$ strict changes are possible on **any** such positive chain, then

```math
 g\lt6k(2^{H+1}-1)=O_{a,b}(R^2 2^H).
 \qquad (1)
```

The count of distinct records over all the masks of the selected weights is at least $D+1$ under this coverage. The witnesses determine the chain. Testing only a predetermined exterior padding chain would miss this conclusion.

## Why the mixed mask is constrained

Write $t(Y)$ for the actual word on a promised mask $Y$ with the common flags. For comparable such masks the word is lexicographically nonincreasing under inclusion. Indeed at the first differing bit all earlier values agree and its input can only rise.

Suppose two positive donors have record $t$ and admit a common positive enlargement $W$ still having record $t$. Suppose a mixed negative $`Y\subseteq W`$ supports a spliced proof of all the required roots with the bits artificially set to $t$. This would force the actual main answer high at $Y$.

To prove this, proceed through the indices in $I$ in topological order. If $`t_i=0`$ the splice certifies the input high with the earlier bits set. All bits feeding this input are in $I$, so by induction the input really is high. If $`t_i=1`$ the input is low on $W$, hence low on $Y$ by positivity with earlier bits fixed. This proves exact agreement on $I$. At all remaining NOT outputs, the same comparison with $W$ guarantees at least the bit prescribed by $t$, coordinate by coordinate. Only positivity of the main continuation is now needed. The permitted checks pass, contradicting rejection. When $I$ is empty, the whole argument is just dominance of the negative bits on $Y$ over their values on $W$.

This implication does not assume $Y$ contains either donor. Such inclusion is generally impossible on the opposite closure.

## Bases with no further change

Fix $`j\lt D`$ and put $`d=d_j`$. Call a covered base stuck at this step if it has **some** history $A$ with $`|A|\le d`$ meeting at most $j$ copies for which the word is unchanged on every $X(x,A')$ with $`A\subseteq A'`$, meeting at most $j+1$ copies and satisfying

```math
 |A'|\le 2d+6k=d_{j+1}.
```

Choose such a history and qualifying joint proofs for every stuck base. At most $`j\le \lceil\ell\rceil`$ copies meet the history. At most half the copies can have more than $2Rn$ ordinary visits in the chosen proofs. Thus choose a fresh copy for each base with no history there and at most $rn$ visits, $r=2R$. The choice can depend on the entire base.

Group these bases by the chosen copy. For a fixed copy hold all **base information bits** outside it fixed. It is essential that the past histories are still allowed to depend arbitrarily on the bits in this copy. Conditioning on all previous histories as well could cost too much in the count.

### The records of the proofs

On this fiber of the base product apply [the proof cutting and matching argument](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/splice.md#pieces-of-one-proof), marking only the ordinary reads in the fresh copy. Here are the details needed for this application.

* With $`\delta=1/(128r)`$, repeatedly remove a deepest residual subtree having at least $`\lceil\delta n/2\rceil`$ marked leaves, leaving a hole. Binary fan-in gives fewer than $`\delta n`$ marks in each piece. There are at most $`B=256r^2+1`$ pieces including the residual root. Record their count and each removed piece's parent number and physical root name, in removal order. Allowing the virtual AND slots, put $S=s+P+2+q$. There are at most $`B(BS)^{B-1}`$ such patterns. For equal cut bits and equal patterns a donor can be chosen independently at each piece, since its numbered children prove the very producers required in its holes.
* The incident piece sets of the $n$ rows have total size at most $rn$ and any number appears at most $`\delta n`$ times. They **may be empty**. No claim that every row is read is needed for this step. The [matching list](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/splice.md#many-pairs-separated-by-the-same-two-colors) works for arbitrary sets with these two bounds. It gives a matching with at least $n/32$ pairs of disjoint sets of sizes at most $16r$. Coloring the piece numbers by independent fair coins gives a first endpoint entirely red and second entirely blue with probability at least $`2^{-32r}`$ per such edge. Empty sets satisfy either color requirement. Fix a coloring and retain

```math
 m=\left\lfloor\frac{n}{32\cdot2^{32r}}\right\rfloor
```

split edges. For each $k$-subset $F$ of them, record the set of copies meeting the history, pattern, coloring, matching index and the center $z$ obtained by flipping those $k$ bits of the fresh copy. The actual NOT word and the locations of the doubled leaves within those copies are **omitted** from this record.

### A common enlargement before splicing

Take any two pairs $(x,F)$ and $(y,E)$ with the same record and histories $A,A'$ as chosen above. Only information indices in $`F\mathbin\triangle E`$ differ. They are in one matching, so for $`l=|F\setminus E|`$ there are $2l$ differing information leaves and $4l$ differing ordinary parity leaves. The common parity agrees since both flip sets have size $k$. The base outside this copy agrees.

Double all these differing leaves in the fresh copy and use $`A\cup A'`$ elsewhere. At most $2d+6k$ leaves are doubled. The two prior sets of touched copies agree by the record, so the union including the fresh copy meets at most $j+1$ copies. This defines the **same** positive mask $W$ as an enlargement of either base with its respective history. By stuckness, $W$ has the word of each donor. Thus the donors' cut bits agree, even when the range of possible records is enormous. All virtual slots now have the same interpretation.

Take red pieces from $x$ and blue from $y$. Keep the union of past histories outside this copy. On every edge in $`F\setminus E`$, use the endpoint all of whose first-proof occurrences are blue and pin it to the second donor's value. On every edge in $`E\setminus F`$ use the endpoint all of whose second-proof occurrences are red and pin it to the first value. Both choices are the ordinary parity of the center. No incompatible raw leaf was retained there. On all other leaves take the union of the donor menus. This mask $Y$ doubles at most $2d+4k$ leaves. It supports the spliced proofs, **including their past observations**, and it is a submask of $W$ by the padding rule.

Sum the fresh copy's common parity equation and the $2l$ selected ordinary equations. Each differing information bit occurs twice. Every surviving information bit is unchanged, since the fresh copy had no earlier doubling. Relative to the first donor, exactly $l$ selected ordinary pins changed. Thus odd $l$ would give a negative mask in $Z$, which the [mixed-mask implication](#why-the-mixed-mask-is-constrained) excludes. Consequently $`k-|F\cap E|`$ is even. This argument controls the first change on the actual mixed input, even when histories differ and every extra read of one proof is concentrated on the other proof's changed blocks.

### Density and iteration

For one record, flip sets identify its members because the center and exterior base are fixed and just one history and proof choice was used per base. The [intersection count](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/splice.md#counting-a-record-by-its-intersections) bounds that number by $`(1+n/2)^{\lfloor k/2\rfloor}`$. Indeed the matrix with entries

```math
 \prod_{i=1}^{\lfloor k/2\rfloor}\big(|F\setminus E|-2i\big)
```

is diagonal with nonzero diagonal. Each factor is a dot product in dimension $1+n/2$. Expanding the product gives the rank bound, also [checked in Lean](https://github.com/amcnamara/research-complexity/blob/7c471e9bb215ef3b527472987a2d50a081694d65/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/Intersection.lean). If $p$ denotes the fraction of the entire $`2^N`$ fiber assigned to this copy as stuck, counting records and cancelling the number of centers gives

```math
 p\binom mk \le
 2^M T\,2^B B (BS)^{B-1}(1+n/2)^{\lfloor k/2\rfloor}.
 \qquad (2)
```

Since $`m\ge n^{3/4}/64`$ eventually and $k$ is polylogarithmic, the ratio of the left binomial coefficient to the last factor on the right is at least $`(m/(k\sqrt n))^k\ge P^{k/20}`$ for sufficiently large orders. All earlier factors on the right multiply to at most $`P^{(a+7)B}`$ since $`q\le s`$ and $`2^M\le 256P^4`$. Hence $`p\le P^{-b-4}`$. Average over exterior bases and sum over $M$ choices of fresh copy and at most $`\lceil\ell\rceil`$ steps. The total excluded fraction is less than $`P^{-b-2}`$ eventually.

For any remaining covered base start with the empty history. At step $j$ the current history has size at most $`d_j`$ and meets at most $j$ copies. The base is not stuck at this step, so there is an enlargement of size at most $`d_{j+1}`$ meeting at most $j+1$ copies with a different word. It is strictly smaller lexicographically. This proves the chain theorem. For $D=0$ the chain just starts at the base, and (1) is immediate.
