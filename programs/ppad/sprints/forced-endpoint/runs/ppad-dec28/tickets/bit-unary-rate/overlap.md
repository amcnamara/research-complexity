# Overlapping address tests on a unary clock

**Candidate comparison.** Let $s$ be the minimum number of literal products modulo two and $M$ the minimum sum of absolute real coefficients after arbitrary redesign. Both prices include constants. Use the bits of the explicit unary print on the specified entire image. For the conjunction of arbitrary overlapping affine equations of width at most $`d\ge1`$ we have

```math
 M\le s^{d-1}\qquad(s\ge1).
```

The identically zero case has $`s=M=0`$. Thus sharing input bits among parity addresses cannot beat a quadratic logarithmic exponent at polynomial vertex width in the clock construction. A single affine indicator still suffices for the entire conjunction. There is no assumption that this indicator is a literal product.

## The cut

Substitute the literals, absorb offsets in the right side and cancel even repetitions, giving $`Ax=b`$ over the binary field. Remove zero columns and denote the number of remaining columns by $n$. A product can ignore removed coordinates, and fixing any such coordinates cannot increase either minimum. Assume consistency. Choose a column basis $B$ of size $r$, let $C$ be the remaining columns, and put $`k=\mathrm{rank}(A_C)`$.

1. Group assignments as rows on $C$ and columns on $B$. Each row has a single one because $`A_B`$ maps its input bijectively onto the column space of $A$. There are $`2^k`$ distinct unit rows because $`b+A_Cx_C`$ takes this many values. Each product contributes rank at most one, so $`s\ge2^k`$. This is binary rank of the indicator table.
2. Take $k$ **original** rows whose restrictions give a row basis on $C$. Their union on $C$ covers every column there, since a column missed by the basis would be zero. Each selected row also uses at least one column from $B$. Vanishing on $B$ would force that row to vanish everywhere. Hence $`n-r\le (d-1)k`$. Row reduction on all columns before invoking width could lose this estimate.
3. There are $`2^{n-r}`$ accepting assignments on the retained coordinates. Their point indicators are disjoint, giving $`M\le 2^{n-r}\le s^{d-1}`$. This prices positive flat products. A bound on the rank over the reals alone would give no such construction.

For disjoint odd-parity tests on $r$ blocks of $d$ bits with $`d\ge2`$, one has $`k=r`$ and the point count is tight for real mass. The [edge test](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/blocks.md#the-exact-parity-list-size) gives the stronger $`s=d^r`$ there. For two repeated identical equations the point set is that of just one equation. Multiplying the disjoint lower bounds would be unsound. Two opposite copies can even give the zero function.

## Why the whole image is promised

Here $r$ denotes the number of tests before removing redundancies. In the [aligned array construction](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/blocks.md#unary-records), allow each of the $`r\ge1`$ addresses $`a_j`$ to be any word of $d$ literals and constants. Reuse and negation across or within addresses are allowed. Let $`q_j`$ be any fixed Boolean table of that width. Keep $`D=2^d`$, $`b=\lceil(r+2)/D\rceil`$ and $`m=(b+r)D-1`$. The colour, clock and array outputs are

```math
 \begin{aligned}
 S(c,t,w)&=\big(t_0,\mathbf1,(q_j(a)t_{j-1})_{j,a}\big),\\[0pt]
 P(c,t,w)&=\big(0,(w_{j,a_j})_j,\mathbf0\big).
 \end{aligned}
```

Both maps zero the padding. Coordinate one holds colour, the next $r$ hold the cyclic clock, and array names are $`(b+j)D+a`$ for zero-based indices. Each $`q_j(a)`$ is fixed at print time, selecting a copy or a constant. Only the low $d$ bits of each predecessor name can vary. The print length is $`2m(\lceil\log_2(m+1)\rceil+3)`$. Each visible raw bit has a representative cell up to negation. Any printed product pulls back to a product or zero, and any raw product lifts using representatives. Thus the proof prices exactly these printed literals.

At every setting $`u=S(0)=(0,\mathbf1,\mathbf0)`$ satisfies $`P(0)=P(u)=0`$. All tails have zero colour, array and padding. Their remaining equations are exactly $`t_j=q_j(a_j)t_{j-1}`$. Any failed test forces the all-zero clock, leaving just the edge from zero to the blue sink $u$. Otherwise both constant clocks and no others work, giving just the path $`0\to u\to S(u)`$ to a red sink. This exhausts all components outside isolates. Even inconsistent address requirements only make every setting blue. In particular the construction realizes every conjunction of clauses of width $d$ by choosing OR tables. For this direct print $`2^d\le m+1`$. The affine cut argument uses an additional linear structure that clauses need not have.

## Finite checks

Run `python3 -B overlap_check.py` in this directory. [The script](overlap_check.py) prints and decodes six images, with disjoint, shared, repeated and complemented inputs, parity and OR tables, and a contradictory pair. It checks the literal columns and the complete mutual edge set at all 84 data settings, with 30 red. At vertex width 11 it checks every vertex, and at width 31 it verifies the forced zeros and enumerates all possible clock tails. It also checks the bound on the point count for 4,707 ordered matrices with nonzero rows, 33,806 choices of right side in total and 12,129 column bases after removing zero columns. The growing-family reasoning is a hand proof.
