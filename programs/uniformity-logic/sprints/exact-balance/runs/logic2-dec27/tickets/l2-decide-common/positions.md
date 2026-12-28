# Common corrupt positions change the exponent

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Lean checks](Distance.lean) · candidate for review

**Finite answer.** With $`m=\Theta(N^\sigma)`$ reports per position, $`W=\Theta(N)`$ positions and a common budget of $`E=\Theta(N^{1-\gamma})`$ bad positions, suppose $`0\lt\gamma\lt1/2`$ and $`0\lt\sigma\lt1-\gamma`$. The largest recoverable support cap for fixed disjunctions has order

```math
 \Theta\!\left(\min\!\left\{\frac{mW}{2E+1},\sqrt{mW}\right\}\right)
 =\Theta(N^\kappa),\qquad
 \kappa=\min\{\gamma+\sigma,(1+\sigma)/2\}. \qquad (1)
```

This also holds for arbitrary monotone Boolean rows with the free intermediate replies defined below. The supervisor proposed packing the evaluation buckets across the simultaneous reports and comparing the two bounds in (1). The proof here checks that prediction and combines the two necessary charges into a single inequality. This is a statement about the specified observations. The machine implementation requires a separate description and time argument.

## The distance that the promise supplies

Fix $N$ labels $X$. Before seeing any input choose a layout with cells $`(z,c)`$, $`0\le z\lt W`$, $`0\le c\lt m`$. Write $`F(S)`$ for the cells reporting one on support $`S\subseteq X`$. The rows are monotone, so enlarging $S$ only enlarges $`F(S)`$. For disjunctions with column sets $`C_i`$, $`F(S)=\bigcup_{i\in S}C_i`$. Count repeated cells at their own coordinates.

In the **interval** model require any answer containing $H$ and contained in $S$ on inputs $`H\subseteq S\subseteq X`$ with $`|S|\le d`$. Before errors, the set of ones can be any set between $`F(H)`$ and $`F(S)`$. Thus unforced replies are free independently, including on repeated rows. In the exact model require this only for $`H=S`$. We take $`1\le d\le N`$. The decoder sees the layout and replies alone.

After those choices, all cells in at most $E$ **positions** can be changed arbitrarily. The set of bad positions is unknown. For cells $A$ let $`\pi A`$ be the set of their first coordinates. A received set $Y$ is possible exactly when

```math
 \left|\pi\big((F(H)\setminus Y)\cup(Y\setminus F(S))\big)\right|\le E.
```

Indeed outside those positions the forced bits already agree. Fill the other clean coordinates arbitrarily within the interval and change the conflicting positions. Two clean vectors can be confused exactly when the projection of their symmetric difference has size at most $`2E`$. Split those positions into two parts of size at most $E$, taking whole vectors of $m$ replies from opposite sides on the two parts. The reverse direction follows by union of the two error sets. Distinct inputs may face different choices of the unknown common set. For example, changing three cells at a single position still costs just one.

For the interval model the exact criterion is that for every label $i$ and every $`B\subseteq X\setminus\{i\}`$ of size at most $d$,

```math
 \left|\pi\big(F(\{i\})\setminus F(B)\big)\right|\ge t,\qquad t=2E+1. \qquad (2)
```

Compare the mandatory singleton with $`H=\varnothing,\ S=B`$. These require opposite answers at $i$. On the latter input the intersection of the two vectors in (2) is allowed by monotonicity. Failure of (2) permits a common received vector by the split above. Conversely, keep $i$ exactly if $`|\pi(F(\{i\})\setminus Y)|\le E`$. Mandatory labels always pass. If $`i\notin S`$, acceptance would put every conflict of (2) for $`B=S`$ in the union of at most $E$ missing and $E$ extraneous positions. This contradicts (2).

Replacing the rows by disjunctions with $`C_i=F(\{i\})`$ preserves (2), since $`\bigcup_{j\in B}C_j\subseteq F(B)`$. This is the [singleton comparison](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/cover.md#when-higher-positive-certificates-cannot-help) with projection **after** cell subtraction. Subtracting the sets of occupied positions instead loses distinctions between different reports at the same position. For exact disjunctions it suffices for the converse below to compare $B$ and $`B\cup\{i\}`$ for $`|B|\lt d`$. For general exact monotone rows that step need not give (2), as [two-label rows](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md) illustrate in the previous model.

## Two necessary charges together

Put $`V=mW`$. For disjunctions assume only that (2) holds for $`|B|\lt d`$. Then

```math
 dt\le V,\qquad
 dt+\frac{d(d-1)}{2}\le V
 \quad\text{if }2\lfloor V/t\rfloor\le N. \qquad (3)
```

For the first inequality fix any $d$ labels. Each has at least $t$ cells unique to it among those labels, since at least $t$ distinct positions are required. These sets of cells are disjoint, even if they use some of the same positions.

For the second, call a cell private to a label if it contains that label and no other label from the **whole** universe. At most $`\lfloor V/t\rfloor`$ labels have at least $t$ private cells. By the first inequality and the room condition, choose $d$ distinct labels each with fewer than $t$ private cells. Take them in any order. After $j$ labels let $u$ count the cells through the next label avoiding the preceding $j$. We have $`u\ge t`$. In fact

```math
 u\ge t+d-1-j . \qquad (4)
```

Otherwise choose $`u-t+1\le d-1-j`$ of these cells that are not private. There are enough by the private count. For each, choose one other label in it. Adjoining all these choices to the preceding labels gives at most $`d-1`$ competitors. At most $`t-1`$ cells remain uncovered, hence at most that many positions. This contradicts (2). The fresh cells at successive steps are disjoint. Summing (4) proves (3). This sharpens the separate [earlier cell bounds](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/batch.md#a-matching-exponent-for-one-collection-of-disjunctions). In the interval case one may even substitute $`\min(d+1,N)`$ for $d$ in (3). In (1), $`V/t=\Theta(N^{\gamma+\sigma})=o(N)`$, so the room condition holds eventually.

## Packing a sweep

Use the supervisor's layout. Let $`M=\min(V/t,\sqrt V)`$ and take the first prime $q$ above $`\lfloor M/16\rfloor`$. Bertrand's theorem gives $`M/16\lt q\le M/8`$ for sufficiently large $N$. The ratio $`M/m=\min(W/t,\sqrt{W/m})`$ tends to infinity. We may therefore take $`q\ge m`$. Put

```math
 b=\lceil q/m\rceil,\qquad R=\lfloor W/(qb)\rfloor,\qquad w=qR. \qquad (5)
```

Choose a fixed integer $`D\gt1/\kappa`$, so $`q^D\ge N`$ eventually. Represent each label numbered from zero to $`N-1`$ by its $D$ digits in base $q$, units first, as coefficients of a polynomial $`P_i`$ over the prime field. Distinct labels agree in value at fewer than $D$ points by the polynomial root bound. This is the [earlier evaluation construction](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/batch.md#two-uses-of-polynomial-evaluations), now with one family.

In sweep $`0\le j\lt R`$, point $`0\le x\lt q`$ and value $`0\le y\lt q`$, put the disjunction over $`P_i(x)=y`$ at

```math
 z=(jq+x)b+\lfloor y/m\rfloor,\qquad c=y\bmod m . \qquad (6)
```

An incomplete final group of values uses just the first few tables. Pad its remaining cells and any unused final positions with zeros, or ignore them. Integer division recovers $`j,x`$ from $`\lfloor z/b\rfloor`$, and $`y=(z\bmod b)m+c`$. Each label occurs at **one position** for each point and sweep. The positions for that label are distinct, as the intervals of $b$ positions for different point and sweep pairs are disjoint. Other labels at the same position but in different tables do not mask its cell.

We have $`b\le2q/m`$, so $`qb\le2q^2/m\le W/32`$ and complete sweeps fit. In particular $`R\ge W/(2qb)`$ and

```math
 w\ge W/(2b)\ge V/(4q)\ge 2t . \qquad (7)
```

For $`d=\lfloor q/(2D)\rfloor`$ possible competitors, at most $`dDR\le w/2`$ incident cells are masked. The rest have at least $t$ distinct positions. Thus (2) holds and (1) follows. This one calculation includes the equality case $`2\gamma+\sigma=1`$. Below it the error term controls the exponent. Above it the square root controls it. With a common budget the cost differs from [separate budgets](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/attain.md) because a label can use different tables at different points while paying for the same exceptional positions.

[Distance.lean](Distance.lean) checks the split and readout inequalities, the cell counting and full sum in (3), the rounding and weight estimates from the stated integer inequalities, and the inverse slot calculation. The model interpretation, polynomial encoding and asymptotic comparisons remain hand arguments. There is no lower bound here on a procedure that can inspect the source or make other observations.
