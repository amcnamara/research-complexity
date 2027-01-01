# One sign space and three retraction bounds

**Confirmed together for every sufficiently large integer $u$.** Take uniform $`x\in\{-1,1\}^u`$ and let $`\mathcal H`$ consist of all $`x\mapsto W^\top x`$ for real $`u\times u`$ matrices $W$. Write $`p(f)=\Pr_x[f(x)\ne0]`$ for activity of the entire vector. A draw is a real linear map $`P:V\to\mathcal H`$ fixing $`\mathcal H`$ pointwise. A hit means $`Pf`$ is nonzero as a function. The factor $`B(V,J)`$ is the least nonnegative $B$ for which one law satisfies $`\Pr_P[Pf\ne0]\le Bp(f)`$ for every $`f\in J`$.

| Test on the same $V$ | Verdict | Guarantee |
| --- | --- | --- |
| Specified generating set $F$ | **Confirmed** | $`\lvert F\rvert\le u^3`$ and $`B(V,F)=\Omega(u^{380/1027})`$, with $`380/1027\gt37/100`$. |
| Every linearly independent list $I$ | **Confirmed** | $`B(V,I)\le 4+\log_2(2u^3)`$. The law may depend on the list. |
| Every finite $`J\subseteq V`$ | **Confirmed** | One law for the whole space gives $`B(V,J)\le n+1=o(\sqrt u)`$, where $n$ is the number of signs used by the nonlinear generators. |

I checked [the mixed schedule, (1)](https://github.com/amcnamara/research-complexity/blob/4e4dc9ea2a38fb08fa6e0406953ea1787e14030a/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract/schedule.md#L1-L58) with [the underlying table and rank argument](https://github.com/amcnamara/research-complexity/blob/4e4dc9ea2a38fb08fa6e0406953ea1787e14030a/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract/retention.md#L14-L126). The sole source is `ql-vector-retract` at `4e4dc9ea2a38fb08fa6e0406953ea1787e14030a`. I inspected all 23 pinned files including the result, checked their SHA-256 values against the Git objects and verified byte equality on `origin/main` at `3b99dd83df4f51e0569ea20a4f642d3f24552b3b`. I had previously reviewed the opening transfer and the full-grid construction in this run and seen their program context. I froze a new test of joint kernels, weighted hits and sparse cancellations before receiving this source. I had no known prior exposure to this proof.

## Adverse test of the quantifiers

For a finite list there are only finitely many hit vectors, even though there are infinitely many allowed maps. Their convex hull is compact and a zero-activity member is the zero function, so the optimum is attained.

For any subfamily $T$, killing every member by the same retraction is equivalent to

```math
 \mathop{\mathrm{span}}\nolimits T\cap\mathcal H=\{0\}.
```

Necessity follows from fixation. For sufficiency use zero on the given span and the identity on $`\mathcal H`$, then extend to a basis of $V$. Thus for weights $`w_f\ge0`$ the minimum hit weight is the least weight removed to reach this condition. This tests whether separate choices of kernel have been silently combined.

On four signs let $A,B,C,D$ be the first-output indicators of $`(++),(--),(+-),(-+)`$ on the first two signs. Put $`E=A+C`$ and $`F_0=B+D`$. Each of the pairs $`(A,B),(C,D),(E,F_0)`$ differs by a nonzero linear function. Each pair costs at least one hit. The span of $`A,C,E`$ vanishes on the half with $`x_1=-1`$, which spans the input space. Thus those three functions can be killed together, so the minimum is **three** hits with unit weights. The full six-function span consists of all scalar functions of the first two signs in the first output and meets $`\mathcal H`$ in dimension **two**.

In particular $`A,C,F_0`$ and $`A,C,E`$ give **identical triples of quotient classes**, with a minimal three-term dependency. Their ranks before taking the quotient differ. The first triple is independent and $`A+C-F_0=x_1e_1`$, so it cannot be killed together.

[families.py](families.py) adds a function with simultaneous activity in two outputs, a linear function and three singleton refinements on the first three signs. Include a basis of $`\mathcal H`$ at zero weight. Five more singleton indicators can then be tested in the very same space by cancellation. The quotient has dimension five both before and after adding them.

* Across all 65,536 subfamilies of the 16 test entries, exact ranks identified 2,902 simultaneously killable subfamilies. This agreed with containment in the 276 maximal zero sets obtained by extending independent quotient bases. The fixed linear basis always contributes zero weight.
* For each of 20 nonnegative weightings, including weights of $`10^{30}`$, I compared the exact minimum hit weight against the weighted sum of whole-vector activities and the integral of the intersection dimensions over weight thresholds. That integral equaled the minimum on all 21,488 independent sublists. Across dependent sublists it fell strictly short in 567,667 sublist and weighting pairs.
* The law in the third verdict passed on all 16 test functions at once. In particular the mixed function was active on 10 words and its image was nonzero for 12 of the 16 anchors. With weight one only on the eight singleton indicators the minimum hit weight was three and weighted activity was one.

These are checks of the common-kernel criterion, separate from the growing construction.

## The common space

Let $`C=20\cdot2048^5`$, $`D=104\cdot2880^{41/6}`$ and take the largest nonnegative integer $h$ such that $`CD^h\le u^3`$. We only need sizes with $`h\ge1`$. Put $`n=2880^h`$ and take $q$ equal to 1024 times the least power of two at least $`n^{7/6}`$. The size estimates below give $`n\le u`$.

A signal assigns one color in $`[q]`$ to each word. A table lists the color indicators times the first output unit vector. Start with signals recording each of the first $n$ signs in two colors. At each level group consecutive signals within each path. The arities $`a_i`$ in order are $5$ for $h$ levels, then $4,3,2$ for $`2h`$ levels each. There are $`m=7h`$ levels, with product of arities $`(5\cdot4^2\cdot3^2\cdot2^2)^h=n`$.

For each group include in the generating list the **joint** table of all $`q^{a_i}`$ color tuples. There are $`b_i=104a_i`$ fixed maps from tuples to one color, chosen below. For each map create a new path by applying that map to every group on this path. At the end include the terminal one-signal tables. Adjoin the $`u^2`$ linear basis functions $`x_k e_j`$. Their independence follows by flipping one sign at a time. Take $F$ to be the set after merging coincidences and deleting zeros, and $`V=\mathop{\mathrm{span}}\nolimits F`$. Every incoming marginal and each outgoing indicator is a sum of joint entries. These equalities hold after **every** linear retraction on this one $V$, even if different paths give identical functions.

## First verdict · a fixed weighted obstruction

### Maps that handle every sparse support

For arity $a$ set $`b=104a`$, $`d=7a-6`$ and draw $b$ independent maps $`g_\ell:[q]^a\to[q]`$ with all values uniform and independent. For a fixed set $T$ of $s$ cells, expose its values in order for each map. At a given step the conditional chance of repeating an earlier value of that map is at most $`s/q`$. The total repeats are $`\sum_\ell(s-|g_\ell(T)|)`$. Specifying $`ds`$ of the $`bs`$ positions as repeats therefore costs probability at most $`(s/q)^{ds}`$ by conditioning successively.

For $`1\le s\le n`$, the probability that some such $T$ has at least $`ds`$ repeats is at most

```math
 \binom{q^a}{s}\binom{bs}{ds}(s/q)^{ds}
 \le \left(e(eb/d)^d s^{d-1}q^{a-d}\right)^s
 \le \left(\frac{3(3b/d)^d}{1024^{d-a}}\right)^s .
```

The first estimate uses $`\binom Mr\le(eM/r)^r`$, which follows by bounding the term of order $r$ in $`(1+r/M)^M\le e^r`$. Here $`6(d-1)=7(d-a)`$. For each arity, $`6(3b)^d\lt d^d\,1024^{d-a}`$ by integer comparison. The failure probabilities sum to less than one. Fix successful maps separately for the four arities. The strict repeat bound now applies to any occupied subset selected after seeing these maps, including subsets selected by a retraction.

### Capped ranks with unrelated omissions

Fix a retraction $P$. Treat table entries after applying $P$ as vectors in a common real space. For tables indexed by $j$ with caps $`c_j`$, define

```math
 \Phi=\min_U\left(\dim\mathop{\mathrm{span}}\nolimits
      \{\text{rows of tables in }U\}+\sum_{j\notin U}c_j\right).
```

Suppose each table has at most $n$ nonzero rows. For each map $`\ell`$ sum rows within each color fiber of each table, obtaining $`\Phi_\ell`$ with unchanged caps. I checked the inequality

```math
 \sum_\ell\Phi_\ell\ge (b-D_0)\Phi,\qquad D_0=2d-1.
```

Choose minimizing tables separately for every map and call the span of their compressed rows $`W_\ell`$. Write $`S_j`$ for the maps that include table $j$ and $`m_j=|S_j|`$. Order the tables by decreasing $`m_j`$. Within a table consider its remaining nonzero rows. A fiber of size $`k\ge2`$ involves $`k\le 2(k-1)`$ rows for $`k-1`$ repeats. Thus the average number of maps with a collision at a remaining row is strictly below $`2d`$. Consequently, some remaining row shares a color with another remaining row for at most $`D_0`$ maps. Place it next and continue.

Scan the resulting order and mark the rows that increase the span, with $`p_j`$ marks in table $j$. For a mark included by map $`\ell`$ and alone in its remaining fiber, the compressed row belongs to $`W_\ell`$ and differs from the mark by an element of the preceding span. Thus **the intersection of $`W_\ell`$ with the growing span increases in dimension**. Each map can be charged at most $`\dim W_\ell`$ such increases. This checks arbitrary cancellations among the earlier terms without assuming disjoint spans for different tables.

Each mark of table $j$ earns at least $`(m_j-D_0)_+`$ increases across the maps. Omission pays its cap, so

```math
 \begin{aligned}
 \sum_\ell \Phi_\ell
 &\ge \sum_j\big((m_j-D_0)_+p_j+(b-m_j)c_j\big)\\[0pt]
 &\ge \sum_{t=D_0}^{b-1}
    \left(\sum_{m_j\gt t}p_j+\sum_{m_j\le t}c_j\right)
 \ge (b-D_0)\Phi .
 \end{aligned}
```

Indeed each threshold selects an initial segment, whose marked rows span all its rows. An omitted table is charged on at most $`b-m_j`$ thresholds. [FiberRank.lean](FiberRank.lean) proves this bound starting from the strict repeat condition, using the pinned [threshold summation](https://github.com/amcnamara/research-complexity/blob/4e4dc9ea2a38fb08fa6e0406953ea1787e14030a/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract/Retention.lean).

### Propagation for every retraction

Use incoming cap $`c_i=\prod_{j\lt i}a_j`$ and joint cap $`c_{i+1}`$ per group. Let $`R_i`$ be the mean incoming $`\Phi`$ over the paths at level $i$. Let $`M_i`$ be the mean number of hits per joint table across those paths and groups, using the terminal tables for $`M_m`$. Each leaf difference is a distinct fixed $`x_k e_1`$. Any chosen leaf subset has rank at least its size and every omission costs one, so $`R_0=n`$. At the end $`R_m\le M_m`$ by taking all terminal rows.

Passing to joint tables cannot decrease $`\Phi`$. Each choice of groups covers all their child marginals with the same outside cost. Temporarily erase each joint table with more than $n$ hits. Its cap bounds the loss since we can omit it in the original minimum. With $`t=n/c_{i+1}`$ groups on a path, the total loss is at most $`c_{i+1}\sum_j \mathrm{hits}_j/n=\sum_j\mathrm{hits}_j/t`$. Apply the sparse bound with the heavy tables zeroed. Restoring complete tables after projection can only increase each cost. Averaging over maps and then paths gives

```math
 R_{i+1}\ge \rho_i(R_i-M_i),\qquad
 \rho_i=\frac{b_i-(2d_i-1)}{b_i},\qquad d_i=7a_i-6 .
```

The four rates in order are $`463/520`$, $`373/416`$, $`283/312`$ and $`193/208`$. Put $`w_i=\prod_{i\le k\lt m}\rho_k`$, including $`w_m=1`$. At each level split $`w_i`$ equally across its tables and give that share to **every entry** of its table. Assign zero weight to the extra linear basis. Merging coincident entries adds their weights. There is one active entry per table at every word. Thus weighted activity is $`\sum_iw_i\le16`$ since all rates are below $`15/16`$. Multiplying each transition by $`w_{i+1}`$ and telescoping gives, for every $P$,

```math
 \sum_{i=0}^m w_i M_i \ge n w_0 = G^h,
 \qquad G=\frac{463(373\cdot283\cdot193)^2}{104^7}\gt1460.
```

The weights do not depend on $P$. Every law on retractions induces a distribution on finitely many hit patterns, so averaging forces $`16B(V,F)\ge G^h`$.

## Storage and passage to every size

The number of signals across all paths before level $i$ is $`n\cdot104^i`$ because grouping divides by $`a_i`$ and branching multiplies by $`104a_i`$. Charge $`q^{a_i}`$ entries to each joint table, even for colors that never occur. Charge $q$ entries to each terminal signal. The total before adding the linear basis is

```math
 N=\sum_{i=0}^{7h-1} n\cdot104^i q^{a_i}/a_i + n\cdot104^{7h}q .
```

Since $`104^{12}\lt2880^7`$, we have $`104^{2h}\le q`$. For a phase of arity $a$ ending at the exclusive index $`t=h+2h(5-a)`$, summing the geometric series costs at most $`n\cdot104^t q^a/103\le n\cdot104^h q^5/103`$. The terminal term is at most $`n\cdot104^h q^5/q`$. As $`q\lt2048n^{7/6}`$,

```math
 N\le (4/103+1/q)n\cdot104^h q^5 \lt 2048^5 D^h.
```

Hence $`N+u^2\le u^3/20+u^2\le u^3`$ throughout the chosen range. Removing duplicates and zero functions only reduces the count.

For the strict exponent, use $`T=356515000`$ and the integer certificates

```math
 (42\cdot2880^2)^{18}\lt D^6=104^6\cdot2880^{41}\lt T^{18},
 \qquad T^{380}\lt 1460^{1027},\qquad 37\cdot1027\lt100\cdot380 .
```

With $`\beta=380/1027`$ and $`CD^h\le u^3\lt CD^{h+1}`$ the **upper** endpoint gives $`u^\beta\lt C^{\beta/3}1460^{h+1}`$ and hence $`B(V,F)=\Omega(u^\beta)`$. The **lower** endpoint gives $`n^2/u\lt42^{-h}`$. In particular $n$ fits among the $u$ input signs and $`n=o(\sqrt u)`$ as $`h\to\infty`$. This uses the very same height for all three assertions.

## Second verdict · independent lists

I used a generating function for the probabilities of active sets. Consider a scalar list of length $`L\ge1`$ with total activity $s$ whose span contains $r$ independent homogeneous linear forms. Assume $`r\gt0`$. Then $`s\ge1/2`$ since a nonzero linear form is active with probability at least half by pairing words differing in one sign.

Write $`A(x)`$ for the active set. Express the $r$ forms in this list by one fixed coefficient matrix. For $`A(x)=S`$ the vector of their values lies in the span of the columns in $S$. The map of real inputs to these $r$ values has rank $r$. The preimage of that column span has dimension at most $`u-r+|S|`$. A real subspace of dimension $k$ contains at most $`2^k`$ sign words, since projection to some $k$ coordinates is injective on it. Thus $`\Pr[A(x)=S]\le 2^{|S|-r}`$, including when $`|S|\gt r`$. By the geometric mean bound,

```math
 (2L)^{-s}\le \mathbb E_x\left[(2L)^{-|A(x)|}\right]
 \le 2^{-r}\sum_{S\subseteq[L]}L^{-|S|}
 =2^{-r}(1+1/L)^L \lt 2^{2-r}.
```

So $`r\le(4+\log_2(2L))s`$. Zero rank and the empty list pose no constraint.

In the constructed $V$, every output after the first is linear. In any sublist of $I$ remove the functions having a nonzero such output. Each removed function has activity at least half, and removing it lowers the dimension of the intersection with $`\mathcal H`$ by at most one. Apply the scalar estimate to what remains. Since $`|I|\le\dim V\le u^3`$, every sublist $U$ satisfies

```math
 \dim(\mathop{\mathrm{span}}\nolimits U\cap\mathcal H)
 \le\sum_{f\in U} b_f,\qquad b_f=(4+\log_2(2u^3))p(f).
```

To see why this estimate suffices, order the independent list by decreasing arbitrary nonnegative weights. Retain the entries increasing the span modulo $`\mathcal H`$. One retraction kills all retained entries by the common-kernel criterion. In any prefix the retained count is its quotient rank. By independence in $V$ the omitted count equals the dimension on the left above. Conversely, every retraction must hit at least that many entries in this prefix. Summing the prefix inequalities with successive weight differences shows the weighted minimum is at most $`\sum_{f\in I}w_fb_f`$ for **every** weighting.

If no distribution worked simultaneously, the compact convex hull of the finitely many hit vectors would be disjoint from the closed orthant $`\{z:z\le b\}`$. Strict separation with the hull on the larger side gives a linear functional with nonnegative coefficients, since the orthant is unbounded downward in every coordinate. These weights contradict the weighted minimum estimate. A point of intersection gives a finite mixture of actual retractions. Dependence could invalidate the omitted-count identity, as in the six-function test.

## Third verdict · arbitrary cancellations

For a uniform sign word $y$, let $`y^{(i)}`$ flip coordinate $i$. Use the same linear map on the entire space,

```math
 (P_y f)(x)=\sum_{i=1}^u x_i\,\frac{y_i}{2}
                      \left(f(y)-f(y^{(i)})\right).
```

It lands in $`\mathcal H`$ and fixes it by direct subtraction. For $`i\gt n`$ the vector coefficient of $`x_i`$ is independent of $y$ since each nonlinear generator ignores this input. If even one such coefficient is nonzero, in every pair of words along that coordinate at least one evaluation is nonzero. Then $`1\le2p(f)`$. Otherwise all those coefficients vanish identically. A hit requires activity at $y$ or at one of its first $n$ flips. Each word is marginally uniform, so the probability is at most $`(n+1)p(f)`$. This covers zero functions, arbitrary real linear combinations and any number of simultaneous tests. The size estimate above gives $`(n+1)/\sqrt u\to0`$.

## Verification boundary and attribution

[replay.py](replay.py) verifies the complete 23-file manifest, runs the relevant parent tests (`retention.local`, `retention.tree` and `schedule.growth`), runs the two independent tests, and compiles the pinned `Retention.lean` followed by the four review modules in isolation. The relevant parent tests include 6,561 assignments with varying minimizing sets and signed cancellations and 30 height counts. [sizes.py](sizes.py) checks the four collision constants, separate integer certificates for growth and decay, every entry count and both endpoints with neighbors in 40 consecutive height intervals. The tests use exact arithmetic. They do not instantiate the growing random maps.

```sh
python3 -B programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-check-retract/replay.py
```

I used Lean 4.19.0, `--trust=0`, warnings as errors and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All reported axioms belong to `propext`, `Classical.choice` and `Quot.sound`.

| Review file | Formal coverage | Hand inputs and remaining steps |
| --- | --- | --- |
| [FiberRank.lean](FiberRank.lean) | `fromRepeats` proves the capped inequality for occupied rows with the strict collision hypothesis. It derives the ordering, intersection charges and count bounds and applies the parent's `Retention.survive`. | Existence of the maps and identification of table images and minimizing subspaces. |
| [Charge.lean](Charge.lean) | `erased` checks the cap charge. `propagate` telescopes the given one-step bounds. `average` transfers a fixed hit bound to a law. `parameters` and `growth` certify the strict integer inequalities. | Marginal containment, restoring tables, the path averages giving the recurrence, merging, actual storage sum and asymptotic conversion. |
| [Independent.lean](Independent.lean) | `simultaneous` proves existence of a finite law from the given sublist inequalities. The proof includes rank-nullity, quotient pivots, extension, weighted summation and convex separation. | Sign-word count, geometric mean inequality and reduction from vector to scalar activity in this space. |
| [OneAnchor.lean](OneAnchor.lean) | `lands`, `fixes` and `common` check the linear maps, fixation and whole-vector cardinality bound on the span of local and homogeneous linear functions. | The constructed generators satisfy locality. Dividing by the cube size and using the height estimate give the stated asymptotic. |

This is a hand proof with the indicated formal components. It uses elementary counting, finite-dimensional linear algebra and standard convex separation. No external research result is assumed. In particular no auxiliary comparison of family sizes or compatibility theorem is needed. The construction and the assigned joint assertion are credited to the pinned parent. Its [attribution note](https://github.com/amcnamara/research-complexity/blob/4e4dc9ea2a38fb08fa6e0406953ea1787e14030a/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract/retention.md#L144-L146) compares the collision requirement to lossless expansion as in Zimand and the rank estimate to the rank-condenser framework of Forbes and Guruswami. These are the parent's comparisons. I did not independently audit those references or assess priority. The verdict is confined to the three tests on this space.
