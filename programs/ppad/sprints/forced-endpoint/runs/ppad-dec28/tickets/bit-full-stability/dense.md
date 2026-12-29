# A dense extension of the moving grid

Use the [full forced-colour promise](../../../../../../CONTROL.md) $D$ on the ordered locality-two print with $`m=2^w`$ and $`N=2w+1+2m(2w+6)`$. We keep the [basic sparse law](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md) unchanged. All operand columns and probes use $D$. A smaller test family only changes the rows where **output** correctness is required. Both minima range over the whole circuit basis with arbitrary redesign, free mixed answers and no prescribed internal signals.

For any family $`Y\subseteq D`$ let $`C(Y)`$ be ordinary minimum size and $`U(Y)`$ minimum size also requiring the ordinary output throughout every topological freezing order on $`Y\setminus T'`$, with the original control exemption. Every AND, OR and NOT costs one per physical gate. Constants, terminals and reuse are free. The same DAG must pass all required rows and orders.

## The comparison at issue

Let $X$ be the complete [parent grid family](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/grid.md), including the **entire** common error set $E$. The parent's $`U(X)-C(X)=O(m)`$ uses two groupings of the same first gates. Could this physical sharing give an additive $`o(N)`$ conversion from an ordinary optimum on every extension containing $X$, even when the additional rows come in subcubes with linearly many independent, essential input bits?

We construct a nested collection $`Y_{\mathcal A}`$ refuting this conversion. Choose any set $`\mathcal A`$ of the parent's square arrays. Write $a$ for their total number of cells. Then, uniformly in this choice,

```math
C(Y_{\mathcal A})=3k+O(m),\qquad U(Y_{\mathcal A})=3k+a/2+O(m),\qquad 2k=N-O(m). \qquad (1)
```

For all arrays the premium is $`N/4+O(m)`$. The gap concerns a joint implementation. No separately priced label computation is added to the ordinary optimum. See the [port lower bound](ports.md) and [joint circuit](trees.md). Inclusion in the full promise alone cannot transfer this gap to $D$.

## Original positions and new tests

Keep the exact array layout of [the parent](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/grid.md#two-groupings-of-the-same-physical-bits). Here $`r=w-4`$, $`q=2^r=m/16`$ and $`s=4^{\lfloor w/6\rfloor}`$ for sufficiently large $w$. A bank consists of a list (successor or predecessor), a name slot and a low digit below $r$. On the noncolour index set $H$ of the parent, put consecutive indices in pairs, giving a representative and a partner. In each bank put the pairs in successive row-major $`s\times s`$ arrays. Then $`m-|H|=o(m/w)`$ and $`k=2r|H|`$. Every cell has **two** actual printed bits. Rows and columns include the bank and array identity. The coordinate groups of $`2s`$ indices underlying the rows are the same on all banks.

Keep every old print. For each representative $z$ in a chosen array and **every** partner position $b$ anywhere in the layout, choose either value of $b$. We add cubes where $z$ is a variable, $b$ retains that chosen value, and an entire collection of records is also variable. The extra bits $Z$ are both slots' low $r$ digits at all these records. We require

```math
z\land\neg\bigvee_{\ell\in Z}\ell . \qquad (2)
```

Only $z$ and the bits of $Z$ vary on this cube. Every one is essential. In particular, at $`Z=0`$ the two values of $z$ give opposite answers with either prescribed value of $b$. We will print this function as a forced colour. The role of $b$ is to test whether the ordinary circuit can combine it immediately with $z$.

Set the other representatives of the column of $z$ to the constant sibling values of [the original within-row test](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/grid.md#two-groupings-of-the-same-physical-bits). In the original alternating column tree put the neutral value of each gate on all leaves of the sibling subtree away from the path to $z$. On the **representatives alone** this tree now has output $z$. The partner $b$ can be in that very column. It never occupies a representative's record index, since the first and second members of the coordinate pairs are disjoint.

## Room for a linear number of active records

For $`j=1,2,3`$ define a layout using three consecutive aligned blocks of $q$ coordinates, with high prefixes $`4j,4j+1,4j+2`$. The fourth block is left between layouts. Choose any layout missing both the record indices of the selected column and the index of $b$. Such a layout always exists. Even the whole array spans at most $`2s^2+(m-|H|)=o(q)`$ consecutive coordinate positions, so it meets at most one layout. The partner excludes at most one more.

Choose as the dense records either list and **any** union of complete coordinate groups from $H$ outside this layout, the selected column indices and the index of $b$. Take between $`q/4`$ and $`q/2`$ indices in the union. There are enough groups for all these choices of list, column and partner. Discarding all groups intersecting the three aligned blocks loses at most $`3q+4s`$ indices, as these blocks form an interval. Discarding all groups meeting the column or partner loses at most $`2s(s+1)`$ more. The group size $`2s=o(q)`$ permits rounding inside the range. Thus $`|Z|=\Theta(N)`$ independently of the column and partner, with $`\Theta(m)`$ simultaneous variable records. Selecting a complete group always selects both bits of every pair in its corresponding bank rows.

The first two aligned blocks serve the two dense slots. Give the slots their respective high prefixes and vary every low digit independently. In the third, or work, block reserve the addresses whose low digits have Hamming weight at most three. Use other positions in that block for the following roles, disjointly.

* Two marker positions in $H$, a phase coordinate $t$ and a copy $h$.
* One feedback coordinate per dense record and one for the record of $z$.
* A one-hot selection of the column of $z$, and a mask for the desired dense rows (including all their slot and digit choices on the selected list).

The sparse reservation costs $`O(w^3)`$ addresses. There are at most $`q/2+1`$ feedback positions and $`2k/s=o(q)`$ selector positions. The marker positions exist since $`m-|H|=o(q)`$. Allocate all role locations in advance in each work block, using an initial segment of the feedback positions when fewer are needed. The locations of the roles do not convey any additional free information to the circuit.

## Active and inactive slots

All records below use the actual two ordered names, the indicated truth table and ordinary zero padding if unused. Unspecified records are nullary zero. At each dense record use OR of the two named input coordinates. At the representative indices of the selected column use OR on the column's list with the prescribed digit in the tested slot. Also put an OR record on the indicated list at the index of $b$. The following choices implement the last two instructions.

* The slot of $z$ names the work block with low word zero or $`2^d`$, where $d$ is the tested digit. These two names differ only at that digit.
* For fixed digits in the other column records and for $b$, use a work address with low weight two and the desired digit value. In each such record put a different low-weight-two work address in its companion slot. Addresses may be reused across records. There are enough choices for large $r$. At the untested slot of the $z$ record use a low-weight-two work address as well.

All of those weight-two addresses have both proposals zero. Their names can carry either digit value on the print while contributing zero at any mutual edge. The prescribed sibling values are **raw** digits. They are used by the tested circuit even though the graph only needs to enforce the selected bit. No fill digit of a selected column occurs in a dense record.

## All mutual edges

Use vertex variables $x,y$ with $`S(x)=y`$ and $`P(y)=x`$. The phase and colour proposals are

```math
S_t=\neg x_t,\quad S_h=x_t,\quad S_0=x_t,\qquad P_t=y_h,\quad P_h=P_0=0 .
```

At a marker or selector position $i$ with stored bit $`d_i`$ set $`S_i=d_i`$ and $`P_i=d_i\land y_h`$. Set both markers of the selected layout to one. The other layouts' markers have zero first successor truth entries, since they are outside this layout and any specified record there is OR or nullary zero. Old grid tests have OR records throughout $H$ and $E$ has at most one noncolour first successor entry equal to one. Hence these marker pairs distinguish the new layouts from each other and the whole old family.

Give each address $i$ in either dense slot block a constant $`D_i`$ equal to one just when its low word is nonzero. For the two low words at the slot of $z$ in the work block take $`D_i`$ equal to one just for low word zero. Their records depend on the side they serve.

| Side being read | $`S_i(x)`$ | $`P_i(y)`$ |
|---|---|---|
| Successor | $`D_i`$ | $`D_i\land y_h`$ |
| Predecessor | $`D_i\land x_t`$ | $0$ |

Use nullary or unary rules as appropriate. For each dense record and for the record containing $z$, let $j$ denote the output index and $v$ its private feedback coordinate. Set

| Record | $`S_v(x)`$ | $`P_v(y)`$ |
|---|---|---|
| Successor | $`x_t\land\neg x_v`$ | $`y_j\land y_v`$ |
| Predecessor | $`x_j\land\neg x_v`$ | $`y_v`$ |

This is the [two-step control of the parent](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/grid.md#all-possible-tails) with simultaneous dense data and a column test. All addresses are distinct within each record. The selected and dense lists need not agree.

Write $`A=S(0)`$. We have $`A_t=1`$, $`A_0=A_h=0`$ and $`P(0)=P(A)=0`$. At a possible tail put $`u=x_t=y_h`$. At a dense record the measured bit ($`y_j`$ for successor or $`x_j`$ for predecessor) is $u$ times the OR of all its low digits. At the special record it is $`u\land\neg z`$. All other column and partner measurements are zero. Calling the corresponding failure bits $`F_j`$, the feedback equations read

```math
x_v=u\land F_j\land\neg x_v .
```

At $`u=0`$ only the source remains. At $`u=1`$ all failures must vanish. Then the feedback and measured tail coordinates are zero and the remaining tail is exactly $A$, including the stored marker, selector and data bits. Its head has colour one and is distinct from zero and $A$. Thus every row has exactly the source path of length one or two, with no other edges. Its last colour is (2). All other printed bits, including every record type and the full selector mask, are fixed while the independent cube varies.
