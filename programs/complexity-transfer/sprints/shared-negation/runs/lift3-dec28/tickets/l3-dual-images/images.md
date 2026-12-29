# Propagate images and certify the rank while the columns arrive

**PRIOR · compare · candidate, unreviewed.** Let $A$ be **any fixed binary matrix** with $n$ ordinary columns and $O(n)$ rows, and $v$ a fixed target. On a permission mask $X$ require the exact bit $`[v\in\mathop{\mathrm{span}}\nolimits A_X]`$ at every weight in one interval $`[a,a+g)`$ inside $`[0,n]`$. For $`1\le g\le O(\log n)`$ one nonuniform circuit of binary AND and OR gates suffices at size

```math
                 n^4\,2^{2g+O(\sqrt{\log_2 n})}.                     \qquad (1)
```

The only inputs are the $n$ permission bits in one polarity. No rank or nullity promise is needed. A single trial of size $`n^3 2^{2g+O(\sqrt{\log_2 n})}`$ errs with probability at most $`2^{-16u}`$ per fixed mask, where $`u=\lceil\log_2(n+2)\rceil`$. All randomness is fixed in (1). The price includes the output. Wires, constants, fan-out and depth are free.

**Application to the assigned dual.** For [the exact test (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement), $`M=16P`$, $`h=g`$, $`m=M+2g`$ and $`16\le g\le\ell=\log_2 P`$, take a matrix $`[A\mid v]`$ whose kernel is the row space of $`[B\mid t]`$. It has $`n=2M`$ ordinary columns. Let $X$ be the disabled set, of weight $`M-g+1`$ through $M$. Then

```math
 v\in\mathop{\mathrm{span}}\nolimits A_X
 \quad\Longleftrightarrow\quad
 \exists y\ \text{supported on }X,\ (y,1)\in\mathop{\mathrm{row}}[B\mid t]
 \quad\Longleftrightarrow\quad
 t\notin\mathop{\mathrm{span}}\nolimits B_T .                         \qquad (2)
```

The middle witness represents a functional killing all enabled columns and taking one on the mark. Conversely separation from a linear subspace gives one. Its ambient annihilator dimension $`m-\mathrm{rank}(B_T)`$ is at most $`9g`$ by the promised upper nullity. Fixing the value one leaves either no solutions or a translate of a space of dimension one smaller. Formula (1) works even when this bound gives little control on earlier prefixes. Exchanging AND with OR and constants with their opposites on the **entire** circuit for the first bit in (2) computes the required answer on the original $T$ ports. No physical complement is used.

## Invariant before compression

[WINDOW's control](https://github.com/amcnamara/research-complexity/blob/bef9da7ab8d39e91a80e31a690f671b8fd67a8e5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md) uses short labels and two kinds of completeness for prefix preimages. [Its later count packing](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md) already shares counts. Here we keep **images**, allow the number of equations tested to move with rank, and certify that rank from both directions. This eliminates any dependence on a supplied nullity bound. It is important that no one short code has to name every image of every right side at once.

Write $`W_i`$ for the span of actually permitted columns through $i$, $`p_i`$ for their count and $`\rho_i=\dim W_i`$. Work first with explicit indices $`(w,r)`$ at each prefix. Think of $w$ as a candidate count and $r$ as a candidate rank, with $`0\le r\le w\le i`$. The true values are used only in the proof. Require the [live count guard](slots.md#live-counts) on $w$. States will have positive activation bits. For every active state maintain

```math
   w\le p_i\le w+g-1,\qquad
   \rho_i\le r+p_i-w,\qquad
   r\le \rho_i+d,                                            \qquad (3)
```

where $d$ is a small auxiliary dimension below. The middle condition says that the real prefix has at least $`w-r`$ independent dependences. The last condition comes from a positive test of which right sides can be attained. At every prefix the true pair is active.

Choose fixed linear maps $C$ from the ambient space of columns into $`\mathbb F_2^n`$, $`E_j:\mathbb F_2^d\to\mathbb F_2^n`$, and $`H_l`$ from the space of pairs $`(Y,z)`$ into $`\mathbb F_2^q`$. There are $b$ choices each of $j$ and $l$ and one $C$ in a trial. The second coordinate $z$ has $d$ bits. Use the common set of names $`0,e_1,\ldots,e_n`$ in the row coordinates. For **any** right side $R$ define

```math
 \mathcal F(i,r,j,R)=
 \{(Y,z):Y\in W_i,\ (CY+E_j z)_{[r]}=R_{[r]}\}.                \qquad (4)
```

A subscript $`[r]`$ means first $r$ coordinates. Zero and all the units are stored, with repetitions after restriction. There is no stored preimage of $Y$ under the permitted columns. The $Y$ coordinate itself may have linear length. It is the **dimension of each fiber** that is small. The fibers at the same $`(i,r,j)`$ are empty or translates of one homogeneous space.

### Good choices for one mask

For this mask require the following three events.

1. At all $`i,r`$ the rank of $`C_{[r]}`$ on $`W_i`$ is at least $`\min(r,\rho_i)-f`$.
2. At every true $`r=\rho_i`$ some $j$ makes the map in (4) onto the first $r$ bits.
3. For every $`i,r,j`$ with $`\rho_i\le r+g-1`$, strictly more than half the $`H_l`$ are injective on $`\mathcal F(i,r,j,0)`$.

They are proved simultaneously below. A good label map is injective on each fiber at its indices, regardless of the name. The circuit never identifies a good map or list.

## Data and two guarantees

For each active state keep tables for each $`j,l`$ and stored name. For each label $`\alpha`$ the exact table of a fiber records whether an image pair has that label, and for every coordinate of the pair whether each of the two values occurs there in the label. A missing label has all bits zero. Tables are compared bit by bit.

* At **each active pair** the table is at most the exact table for (4) on the actual prefix, including for alternatives that skipped enabled inputs.
* At the **true pair** it equals the exact table, for all $`j,l`$ and names.

Inactive states output all zeros. A row is complete if present with at least one sign for every coordinate. On a good map every complete row under the first guarantee describes a unique genuine pair. Gate calculations requiring complete data by the conjunction of these tests, including when only a constant is checked. At the empty prefix use just $`w=r=0`$ and initialize each name by $`(0,z)`$ for every $z$.

### Adding right sides

At fixed $`i,r,j,l`$ add two tables by pairing complete rows with labels $`\alpha,\beta`$ and sending possible coordinate sums to $`\alpha+\beta`$. Compute each sum bit on two signs by OR over the two possible ordered bit pairs of that parity, using AND on the two flags. Gate every output by both complete presences and OR agreeing destinations.

For a good map every such pair sums to a genuine pair in the sum fiber. Even intermediate right sides with no name have this property. Every contribution to the same label at a fixed partial sum is **the same pair** by injectivity on that fiber. Thus one can iterate the construction without recombining unrelated coordinates. If the two input tables are exact and the map in (4) is onto, each member of the sum fiber is obtained. Choose any pair for the second summand and subtract it from the desired member to get the first. This applies with repeated names and with zero. All statements are per good map, with no premise about bad maps.

Use this operation to request any fixed right side by starting from the zero name and adding the units in its support. In particular the membership test for a fixed vector $V$ uses right side $CV$, followed by requiring a complete row equal to $`(V,0)`$. At each list $j$ take a strict majority of the resulting bits over $l$, then OR over $j$. The answer implies $`V\in W_i`$ at every active state, because each true majority contains a good map. At the true pair membership suffices by event 2 and the exact tables there. We will use this for the one incoming column and for the final mark.

## A step of the circuit

There are three kinds of incoming branches to a state at $i$. Every branch needs an active predecessor, a live destination count and the indicated index change. Inclusion always requires positive permission of column $`A_i`$.

* **Skip.** Keep $`(w,r)`$ and copy the tables. This is permitted even on an enabled bit. All old images are still available.
* **Include at the same rank.** Increase $w$ by one and copy the tables. Require the preceding membership test for $`A_i`$. Then $`W_i=W_{i-1}`$, so copying is correct.
* **Include with rank increment.** Increase both $w$ and $r$ by one. Always permit this branch on inclusion, with the table update below. No test of independence is made.

The first two inequalities of (3) now hold. On skip the true rank increases by at most the incoming bit. An increment of both indices allows a possible increase of one. At unchanged rank the inclusion certifies an actual new dependence. Hence even an understated count cannot understate the true rank by more than $`g-1`$. Overestimating rank will be dealt with **after** the update.

### The common correction for a rank increment

Use $r$ for the old rank index. For one destination list $j$, old list $k$, bit $`\lambda`$ and new auxiliary value $c$, form once per old map the table for the correction

```math
                         Q=\lambda C A_i+E_j c
```

from the old unit and zero tables. Share this table across **all** destination names $R$. Add it to the old table for $R$. Require a complete row with old auxiliary part zero. For its real part $Y$ replace the pair by

```math
               (Y',c)=(Y+\lambda A_i,c).
```

Test row $`r+1`$ of $`CY'+E_j c=R`$. For each new map compute the label of the new pair. Deposit its full coordinate flags and presence there. These steps use only tests of possible linear values on the two flags of each input coordinate. Constants, including both signs of the current row selected as below, are used with the same positive truth tables. OR over old rows and choices $`\lambda,c`$. For **each output bit** take a strict majority over old maps. Only then OR over old lists $k$.

For any good old map the old sum row realizes $`(CY+E_k0)_{[r]}=(R+Q)_{[r]}`$. Thus the first $r$ equations for $`(Y',c)`$ hold. The new equation was tested separately and permission gives $`Y'\in W_i`$. No such map sends a bit outside the exact destination table, even for colliding destination labels. Majority preserves this upper bound separately for every old list.

At a true predecessor take an onto old list. Every desired new pair has $`Y'=Y+\lambda A_i`$ for some old image $Y$ and a bit $`\lambda`$. Its old pair $`(Y,0)`$ is a member of the requested sum fiber. Each good old map supplies it through the shared unit additions. Its bits are therefore sent to every destination table by a majority, including every table that has collisions. This proves completeness for the true increment. The update is well-defined under all other rank guesses. It never needs a basis for the unknown prefix.

### Certify that the rank index is not too large

OR contributions for the same destination and require at least one allowed incoming branch. Then demand that for **some single destination list** every stored name has at least one present label, using even one fixed map for all those names. This test is positive. It is safe even at a colliding label because presence alone is bounded by true presence after the preceding votes and ORs. The image in (4) then contains all the unit vectors on the first destination rows, so its rank is the destination index. It is generated from a space of dimension $`\rho_i+d`$. This proves the last inequality of (3). Apply activation to every outgoing flag.

The true path survives. Use skip when disabled, unchanged rank for a dependent column and the increment otherwise. Before the final guard the true destination tables are exact by the preceding arguments. Event 2 makes the guard pass. Other branches joining the same destination were bounded by those tables and cannot spoil them. This finishes both inductions. At the end OR the membership tests for $v$ over active states. Every acceptance is genuine on a good trial and an actual positive succeeds on the true path.

## Pack the rank axis without circularity

Use the $`g+1`$ [count slots](slots.md#live-counts) and rank residues modulo $`g+d+2`$. Carry a one-hot rank index on each active slot, initialized to zero. Rank increments shift those flags by one. Skip and the same-rank inclusion copy them. Do not assume the new activation guard when deciding which index to test.

At a fixed step the actual rank increases by at most one. **All** candidate ranks arising from active old slots, even before the new tests, lie in

```math
               [\rho_i-g,\ \rho_i+d+1].
```

This follows directly from the old (3) and the two possible changes of index. The difference of the endpoints is $`g+d+1`$. Consequently all contributions to a new rank residue have the same exact rank before the new guard. The count rule already ensures the correct old count for each step. Gate copies of the one-hot index by branch permission and take their OR. There is just one resulting index whenever there is an incoming branch. The final guard can be evaluated on the combined tables before releasing anything to the next step.

In particular a step only needs the old exact rank to access row $`r+1`$. Select each bit of that row in both polarities by an OR of old rank flags with the required fixed bit. The total number of entries needed per slot is $`O(n+bd)`$, including unit right sides, and each OR costs $`O(n)`$. Use the same selected coefficients for every occurrence of the row. There is no selector NOT. Only slot locations and the one-hot flags of a passing branch are used. No missed test on a dead slot can affect an active one.

## Simultaneous events

Take

```math
 \begin{aligned}
 u&=\lceil\log_2(n+2)\rceil,\qquad f=\lceil\sqrt{40u}\rceil,\qquad
 d=f+6,\\[0pt]
 q&=g+d+f+6,\qquad b=16u+1 .
 \end{aligned}
```

All entries of the fixed trial matrices are initially independent unbiased bits. Fix an input in the interval. On a basis for $`W_i`$, the first $r$ rows of $C$ give a uniform $`r\times\rho_i`$ rectangle. Loss greater than $f$ from the smaller dimension has probability at most $`4\cdot 2^{-f^2}`$. In fact, transpose to put the smaller dimension $z$ first. A prescribed $f$-space in the left kernel costs probability at most $`2^{-fz}`$ and there are at most $`4\cdot2^{f(z-f)}`$ candidates by counting ordered bases. The factor four follows from $`\prod_{j\ge1}(1-2^{-j})\ge1/4`$ by separating the first factor and subtracting the remaining tail sum. If $`z\lt f`$ the loss is impossible.

Condition on event 1. At the true rank the remaining quotient dimension is at most $f$. One $`E_j`$ fails to fill it with probability at most $`2^{f-d}=1/64`$, by a union bound over surviving nonzero functionals. All lists fail with probability at most $`2^{-6b}`$. There is no requirement of one list working at every prefix.

For $`\rho_i\le r+g-1`$ the kernel of (4) has dimension at most

```math
 \rho_i+d-\min(r,\rho_i)+f\le g-1+d+f=q-7 .
```

A label map fails injectivity on it with probability below $`2^{-6}`$ by a union bound over nonzero vectors. A majority fails with probability at most $`2^b 2^{-3b}=2^{-2b}`$. These bounds apply after fixing the earlier choices and to the mathematical fibers regardless of what the circuit has computed. A union bound for all three events gives failure probability at most

```math
         2^{2u}(4\cdot2^{-40u}+2^{-6b}+b2^{-2b})\le 2^{-16u}
```

for all sufficiently large $n$. In particular no adaptive choice of an index based on a bad map was assumed independent. With $`2n+1`$ independent trials and a positive majority on their decisions, the error at a fixed input is at most $`2^{2n+1}(2^{-16u})^{(2n+1)/2}\lt 2^{-n}`$. Union over masks leaves fixed wiring correct everywhere required.

## Physical cost

There are $`O(ng(g+d+2))`$ slots. Each has $`O(n)`$ stored names, $`b^2`$ list and map pairs, $`2^q`$ labels and $`O(n)`$ coordinate flags per label. For one pair of lists, old map and choice $`\lambda,c`$, the shared correction takes $`O(n)`$ table additions, including the zero name. Adding it separately to all stored right sides takes another $`O(n)`$ additions. Each addition costs $`O(n2^{2q})`$ gates, including checking complete rows and OR of all contributions. The single incoming membership test uses another $`O(n)`$ additions per list and map. For each name the equation and routing of all old rows to all new labels costs $`O(b(q+1)n2^{2q})`$, including multiplication by two-sign row entries. All votes use positive triangular threshold tables of size $`O(b^2)`$ per output bit. Activation, the unit coverage check, row selection and final membership fit these costs.

Overall one trial uses $`O(n^3 u^{O(1)}2^{d+2q})`$ physical binary gates. The leading exponent in the table width is

```math
                   d+2q=2g+5f+30 .
```

The final majority costs $`O(n^2)`$ gates and the stated price (1) follows. This argument still stores linearly many named **images** at a slot. It never requests a simultaneous choice of preimages of later columns, nor compresses their joint span to logarithmic dimension.

## What is checked here

[Ranks.lean](Ranks.lean) checks the index inequalities, the wider range **before** activation, and its separation into slots. [dynamic.py](dynamic.py) tests the recurrence with exact sets in place of label tables, including the shared correction and the order of the two guards. It counts a local transition where dropping one guard would invalidate an inequality, without claiming that every such transition leads to a wrong final answer. On six columns it checked 998,060 tables. Of these 124,392 were strictly smaller than the full fiber. Every true-index table was exact. Among the completed good trials the final checks covered 6,995 hits and 6,829 misses. The program stops a trial at the first failure of the onto premise and counts the earlier prefix checks separately from completed decisions. Neither audit verifies the probability calculation or implements the full circuit.
