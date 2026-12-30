# Keeping the paired cost at a larger radius

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author result.** At balance the leading count $`2pm^2`$ suffices up to active radius $2/(3m)$, a factor $4/3$ larger than the [paired endpoint](../mf-red/radius.md) at `a43f110fe3779b652994747a04c86a705a589c6f`. At full radius $1/m$ the upper bound is $`3pm^2+O(pm)`$. For any designer who admits a common separately affine section on the atoms the full radius costs at least $`7pm^2/3`$, **without** any assumption on which product inequalities hold on the projection.

Here is the comparison at $`C=1/\rho=cm`$ for $`1\le c\le2`$. Entries are coefficients of $`pm^2`$ at $p=m$, with $O(pm)$ additional inequalities on the upper side.

| Class | Lower | Upper |
|---|---:|---:|
| Separately affine section and all lower masks | $4-c$ | $4-c$ |
| Separately affine section only | $`\max(2,3-2c/3)`$ | $`\max(2,5-2c)`$ |
| Arbitrary real lifts of the particular projection in §1 | $2$ | $`\max(2,5-2c)`$ |

The first row is [Grouped sums](lines.md) at `996041492c47f19fc21cb2f6f22f802091e2aa48`. The upper bounds apply also with completely free design. None of these lower bounds settles the free design with arbitrary atom preimages. In particular the interval $`3/2\le c\le2`$ is settled to leading order **within the section model**. No lower bound assumes any selection of multipliers, norms or regularity across tests.

## 1. Construction

Use the same [one-selector coordinates, mixed readings and tests](../../../../SPRINT.md#the-common-experiment) as in [Grouped sums, §1](lines.md#1-construction-on-the-active-piece), with $`m\ge2`$. Keep the scaled selector-bank bounds, private matrices per label and summed mixed output. Write $u$ for a line's own scaled bit, $`v_i`$ for the opposite bits and $`z_i`$ for the entries of the private matrix along this line, at a label of weight $`\lambda`$. Impose these entrywise rules **once**, independently of which line is considered.

* At even $a+b$ use the two lower bounds $`z_i\ge0`$ and $`z_i\ge u+v_i-\lambda`$.
* At odd $a+b$ use the two upper bounds $`z_i\le u`$ and $`z_i\le v_i`$.

Each row and each column has color sizes $k$ equal to $`\lfloor m/2\rfloor,\lceil m/2\rceil`$ in some order. Let $`D=C-m\ge0`$. Partition each color along each line into

```math
 h_k=\max(1,\lceil(k-D)/2\rceil)
```

parts of sizes differing by at most one. In each of the following rules the whole sum is over the **one color** on the line, and $I$ is one part within it. Use both rows and columns, for every label.

| Entry rule | Whole sum | Each part |
|---|---|---|
| Lower | $`\sum_i z_i\le ku`$ | $`\sum_{i\in I}z_i\le\sum_{i\in I}v_i`$ |
| Upper | $`\sum_i z_i\ge\sum_i(u+v_i-\lambda)`$ | $`\sum_{i\in I}z_i\ge0`$ |

Impose also the ordinary four pooled product bounds on the output, costing $`4m^2`$. All atoms have their true lift and each inequality slack at those lifts is separately affine in the two words. The one-sided bounds and sum constraints give bounded private matrices with zero entries at zero weight. Counting the bank bounds, two whole sums per line and all the part constraints gives

```math
   2pm^2+8pm+2pm(h_{\lfloor m/2\rfloor}+h_{\lceil m/2\rceil})+4m^2 .     \qquad (1)
```

At balance this is $`\max(2,5-2c)pm^2+O(pm)`$. At every position one of the two mask families is valid in full by summing the chosen entrywise bounds over labels, with the choice of bound per label free. The [all-hit rectangle count](lines.md#33-disjoint-cost-of-the-visible-lower-masks) still gives $`2pm^2`$ for **every** replacement of this projection. Indeed the one parity used can vary with the position, since at a fixed label a hit still specifies both incident bits. This proves the last row of the table.

### Radius and sharp examples

Write $d$ for the mismatch mass on a prescribed line and $q$ for its prescribed bit. For the lower entries $q=0$ costs at most $kd$ by the whole sum. For $q=1$ the part variables $`g_i=z_i-v_i+d`$ are nonnegative and sum to at most $td$ on a part of size $t$. The reading is $`g_i-d`$.

For the upper entries $q=1$ gives nonpositive readings $`z_i-v_i`$ with absolute sum at most $kd$ by the whole sum. For $q=0$ put $`g_i=u-z_i`$. The part constraints give $`g_i\ge0`$ and $`\sum_{i\in I}g_i\le td`$, and the reading is $`d-g_i`$. Thus **only one color** needs the simplex estimate at a given bit. By [Grouped sums, §1](lines.md#1-construction-on-the-active-piece) the total absolute sum on the line is at most

```math
            \left(m+\max(0,k-2h_k)\right)d\le Cd
```

where $k$ is the size of that color. Summing over labels and the selected lines gives $`\|A\|_1\le CL`$ and complete winning faces as before. In this specific construction the same part multipliers of [Grouped sums, §2](lines.md#2-multipliers-as-a-separate-check) work on upper entries for $q=0$ with reversed perturbation signs. For upper entries with $q=1$, use the whole-sum slack and $`v_i-z_i`$ with coefficients one and $`1-H_i`$, respectively. Pay any unused center budget by the corresponding marginal slacks. This is a separate construction check.

The sharp inverse radius of (1) is

```math
            C_* = m+\max_{k\in\{\lfloor m/2\rfloor,\lceil m/2\rceil\}}
                              \max(0,k-2h_k).
```

Choose a row with the maximizing lower-color size and prescribe its unit vector on the left. Give that row mean $1-d$ for $d=1/(2m)$, all other rows mean zero, and all columns mean $1/2$, at a single positive label. Other rows have zero mixed entries. On the chosen row set all entries to $1/2-d$, then add $td$ to one entry of each lower part of size $`t\ge2`$. Every raised entry is at most $1-d$ and the sum on each lower part is at most $t/2$. The lower column caps follow. Upper entries satisfy their individual bounds, the whole lower sum on each line since each upper entry meets its individual lower envelope, and the part nonnegativity constraints. Mix equally with a second label with all left bits zero, prescribed that way, and all right bits one. Now each displayed nonzero-row entry lies in the pooled interval $[1/4-d/2,(1-d)/2]$. Loss and absolute error are respectively $d/2$ and $`C_*d/2`$. This uses $`p\ge2`$, as at balance.

## 2. Lower bound with only the section assumption

Assume one lift with $B$ inequalities and a fixed preimage for each one-selector atom such that every inequality slack at each label has the form

```math
       F(x,y)=b+u\cdot x+v\cdot y+\sum_{a,b'}M_{ab'}x_a y_{b'} .
```

The atom values are nonnegative. Allow any additional variables, equations and unbounded fibers. Require $`\|A\|_1\le CL`$ everywhere for all tests. There is **no** mask premise. Put $`P_0=pm^2`$. We prove

```math
                  B\ \ge\ \max(2,3-2c/3)\,P_0.                         \qquad (2)
```

Take independent fair side choices and uniform prescribed words at every label. A slack is available if it vanishes on every chosen winning atom lift of the test. Count available slacks at each label where their mixed matrix $M$ is nonzero, with multiplicity over labels. For a fixed test let

* $N$ be this total count.
* $R$ count those occurrences with some nonzero coefficient on a prescribed-one line.
* $H$ count certain positions, with truncation separately on each line of each such occurrence. On a prescribed line with bit $q$ count positions where $`(1-2q)M_{ab}\gt0`$, truncating the count on that line at two. Sum the truncated counts.

Two rank bounds give $`N\ge P_0`$ and $`\mathbb E R\ge P_0/2`$. Indeed the available mixed matrices span the whole mixed space at each label. Otherwise a nonzero matrix orthogonal to all of them can be added in a signed change of atom weights at that label that preserves singles and total mass. Each entry uses the four atoms with the two incident bits varied, all other bits zero, in signs $+,-,-,+$. Starting at the uniform winning mixture, the available slacks stay tight and all others remain feasible for a sufficiently small change. All equations are preserved. This changes a mixed entry at zero loss, impossible. Restricting the spanning matrices to the prescribed-one lines requires at least $m$ times the number of such lines at that label. Their expected number is $m/2$.

### Why truncation at two suffices

We claim $`H\ge (2-c)P_0`$ for **every** test. Work at one label and one line, for example a left bit prescribed $q$. For a tight slack, after flipping that bit its affine function of the opposite bank has coefficient vector $w$ given by $(1-2q)$ times the corresponding row of $M$. This follows by subtracting its zero function before the flip. The positions counted before truncation are exactly those with $`w_i\gt0`$.

Write $u$ for the number of available slacks with exactly one positive position on this line and $v$ for the number with at least two. Delete all positions hit by the first kind, leaving a set $S$ of $`n\ge m-u`$ positions. Let $W$ have the $v$ rows of positive parts of the second kind, restricted to $S$. For $`z\ge0`$ on $S$ with $`Wz\le W\mathbf1`$ extend $z$ by zero on the deleted positions.

Use the [signed change of one line](lines.md#31-perturbing-one-prescribed-line-in-a-signed-mixture), with signed opposite means $`\mathbf1-z`$. At a tight slack the new value of its free affine function exceeds or equals its binary minimum by

```math
             \sum_{i:w_i\gt0} w_i(1-z_i)+\sum_{i:w_i\lt0}(-w_i)z_i
                   \ \ge\ 0 .
```

The first sum is nonnegative by deletion or by $`Wz\le W\mathbf1`$. Thus after a sufficiently small positive change all slacks are feasible. Each component of the line reading divided by the loss is $`(1-2q)(1-z_i)`$, and all other readings are zero. Consequently $`\sum_i|1-z_i|\le C`$. An uncovered column of $W$ would contradict this. Choose $`Wz=W\mathbf1`$ on $S$ with sum at least $n$ and at most $v$ nonzeros, by maximizing that sum at an extreme point as in Grouped sums. For $n=0$ the zero vector suffices. Including the deleted positions gives

```math
      C\ge m+n-2v\ge 2m-u-2v .
```

So the truncated count $u+2v$ on this line is at least $2m-C$. Summation proves the claim.

### How much one inequality can contribute

The two estimates we need are

```math
     \mathbb E N\le B/2,\qquad
     \mathbb E(2N+R+H)\le 3B/2 .                                        \qquad (3)
```

Consider one inequality at one label with nonzero mixed matrix. Initially check availability only at this label. As in [Grouped sums, §3.2](lines.md#32-expected-number-of-lines-served-by-one-inequality), words giving local availability on either bank form an empty set or a subcube fixing all lines incident to nonzero mixed coefficients. In particular local availability has probability at most half. Suppose both subcubes are nonempty, with $r,s$ fixed positions of which $a,b$ are ones respectively. Thus $`r,s\ge1`$.

A nonzero mixed coefficient has sign equal to the product of the two fixed signs, since flipping both bits from the two vanishing words gives a nonnegative value and the other three corners vanish. Hence a counted position on the left requires a fixed **zero** on the right, and conversely. The conditional expected contribution to $2N+R+H$ when choosing the left bank is at most

```math
              \frac{2+[a\gt0]+r\min(2,s-b)}{2^r}.                       \qquad (4)
```

The other bound exchanges $(r,a)$ with $(s,b)$. Their sum is at most three. Here are the cases, taking $`r\le s`$.

* If $r=s=1$, the two indicators for fixed ones and the two counts of opposite zeros sum to two, giving total three.
* For $r=1$, $`s\ge2`$, if $a=0$ the first term is at most two and the second at most $`(3+s)/2^s`$. At $s=2$, distinguish $b=0$ (second term at most one) and $`b\ge1`$ (first at most $3/2$). At $`s\ge3`$ the second is at most $3/4$. If $a=1$ the first is at most $5/2$ and the second at most $`3/2^s`$. At $s=2$ and $b=0$ the latter improves to $1/2$, and if $`b\ge1`$ the first is at most two. At $`s\ge3`$ the second is at most $3/8$.
* For $r=s=2$, multiplying the sum by four gives at most $`12+[a\gt0]+[b\gt0]-2(a+b)\le12`$. For $`r\ge2`$, $`s\ge3`$ use the decreasing bound $`(3+2r)/2^r`$ and its transpose, at most $`7/4+9/8\lt3`$ together.

If one subcube is empty its contribution is zero. The crude bound on the other side is at most $5/2$. Averaging the orientation therefore always gives at most $3/2$.

Finally, if the inequality has nonzero mixed matrices at $k$ labels, for any one such contribution availability also requires local success at the other $k-1$ labels. Independence discounts by at least a factor $`2^{k-1}`$. Since $`k2^{-(k-1)}\le1`$, summing the local estimates proves (3). Combining with the three lower estimates gives

```math
       \tfrac32 B \ge (2+1/2+2-c)P_0,
       \qquad B\ge 2P_0 ,
```

as claimed. The argument controls the cost of changing product bounds when the atom section remains separately affine. A nonlinear section can invalidate both the truncation argument and the subcube count.

## 3. Checks, evidence and scope

* [Exact replay](alternating.py) checks 858 sharp matrices with both orientations and the pooled bounds after mixing for $`2\le m\le40`$ and integer $`0\le C-m\le m`$. It verifies the two-sided expression (4) over 23,104 subcube parameter choices through 16 fixed lines per side. On two bits per bank it checks 6,480 separately affine slacks with nonzero mixed matrix, nonconstant coefficients in $`\{-1,0,1\}`$ and the least valid intercept, including one-sided availability. Twenty-five attain the single-label charge $3/2$.
* [Lean](Alternating.lean) proves the upper slack conversion, truncated-count arithmetic, three bounds on the geometric tails and the final implication given the expectation estimates. Lean 4.19.0 at trust zero with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The constructions, rank, truncation and incidence arguments are hand proofs. The results are author candidates.
* This combines [the line-sum comparison and source notes](lines.md#4-verification-and-attribution) with the projected cell rectangles of [PAYMENT, §2](../mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. Relative to the aggregated linearizations cited there and in Grouped sums, the issue is simultaneous quantitative control over fractional mixtures with either prescribed bank. The [separate comparison of joint tests](joint.md#5-adding-an-arbitrary-independent-formulation) at `ffeb18e388dbf2c78afc50893ad1b13542cf5432` rules out forcing the accurate masks on all designers by radius plus cheap independent intersections. Coverage limits and priority remain as in those source notes.
* For a next test, keep the signed change from §2 but allow a nonlinear slack on the opposite free bank. The needed implication is a bound on the number of positions one such available slack can control, compatible with the probability it vanishes on the other winning fibers. The upper coefficients and the partial lower bound here do not imply an unrestricted cancellation or signed-computation result.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-active-radius
python3 -B "$d/alternating.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Alternating.lean")
```
